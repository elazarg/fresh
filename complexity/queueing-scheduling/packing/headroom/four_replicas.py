"""Emit and independently verify a causal four-replica schedule for the Azure trace."""
import argparse
from collections import defaultdict, deque
from dataclasses import dataclass, field
from heapq import heappop, heappush

from audit import Machine, SECOND, read_trace


@dataclass
class Prompt:
    request: int
    left: int
    priority: bool


@dataclass
class Replica:
    latency_lane: bool
    prompts: deque = field(default_factory=deque)
    ready: deque = field(default_factory=deque)
    partial: Prompt | None = None
    pending_tokens: int = 0
    busy_until: int = 0
    visible_decoders: int = 0

    def enqueue(self, request, length, priority):
        prompt = Prompt(request, length, priority)
        if priority:
            index = next((i for i, p in enumerate(self.prompts) if not p.priority), len(self.prompts))
            self.prompts.insert(index, prompt)
        else:
            self.prompts.append(prompt)
        self.pending_tokens += length

    def score(self, now, priority):
        # In seconds: residual batch time + queued prompt tokens / 2000
        # + visible decoders / 8 + 3 for routing away from the preferred lane.
        decoders = self.visible_decoders if self.busy_until > now else len(self.ready)
        return (max(0, self.busy_until - now) + self.pending_tokens * 500_000
                + decoders * (SECOND // 8) + (priority != self.latency_lane) * 3 * SECOND)

    def select(self):
        # An operation is (request id, prompt token count). Zero denotes one decode.
        self.visible_decoders = len(self.ready)
        target = 1024 if not self.ready else 128
        if not self.latency_lane and self.ready and self.pending_tokens >= 4000:
            target = 384
        count = min(len(self.ready), 32 - int(self.pending_tokens > 0))
        operations = [(self.ready.popleft(), 0) for _ in range(count)]
        tokens = count
        for _ in range(32 - count):
            if tokens == target or not self.pending_tokens:
                break
            prompt = self.partial or self.prompts.popleft()
            chunk = min(target - tokens, prompt.left)
            operations.append((prompt.request, chunk))
            tokens += chunk
            self.pending_tokens -= chunk
            prompt.left -= chunk
            self.partial = prompt if prompt.left else None
        return operations, tokens

    def complete(self, operations, ended):
        # Only the final prompt in a batch can be partial. Every other
        # surviving request is eligible for a decode in a later batch.
        for request, width in operations:
            if request in ended:
                continue
            if width == 0 or self.partial is None or self.partial.request != request:
                self.ready.append(request)


def batches(jobs, machine, learn=False):
    """Only the event driver sees hidden output work. The policy receives EOS at batch end."""
    replicas = [Replica(i < 2) for i in range(4)]
    rotate = [0, 0]
    prompt_left = [j.prompt for j in jobs]
    decode_left = [j.decode for j in jobs]
    events = []
    observed = defaultdict(lambda: [0, 0])
    produced = [0] * len(jobs)
    index = 0
    while index < len(jobs) or events:
        if index == len(jobs):
            now = events[0][0]
        elif not events:
            now = jobs[index].arrival
        else:
            now = min(jobs[index].arrival, events[0][0])

        while events and events[0][0] == now:
            _, server, operations = heappop(events)
            ended = set()
            for request, width in operations:
                if width:
                    prompt_left[request] -= width
                else:
                    decode_left[request] -= 1
                    if learn:
                        produced[request] += 1
                if not (prompt_left[request] or decode_left[request]):
                    ended.add(request)
                    if learn:
                        history = observed[jobs[request].prompt // 256]
                        history[0] += 1
                        history[1] += produced[request]
            replicas[server].complete(operations, ended)

        while index < len(jobs) and jobs[index].arrival == now:
            length = jobs[index].prompt
            if learn:
                count, total = observed[length // 256]
                priority = count >= 8 and total >= 320 * count
            else:
                priority = 850 <= length < 1450
            order = [(rotate[priority] + k) % 4 for k in range(4)]
            server = min(order, key=lambda k: replicas[k].score(now, priority))
            replicas[server].enqueue(index, length, priority)
            rotate[priority] = (server + 1) % 4
            index += 1

        for server, replica in enumerate(replicas):
            if replica.busy_until > now or not (replica.pending_tokens or replica.ready):
                continue
            operations, tokens = replica.select()
            replica.busy_until = now + machine.time(tokens)
            heappush(events, (replica.busy_until, server, operations))
            yield server, now, operations


def verify(jobs, machine, schedule, cache_limit=65_536):
    """Check an arbitrary stream of proposed operations using the original request data."""
    prompt_left = [j.prompt for j in jobs]
    decode_left = [j.decode for j in jobs]
    owner = [None] * len(jobs)
    end = [0] * 4
    live = [0] * 4
    delays = []
    peak = batch_count = 0
    for server, start, operations in schedule:
        if not 0 <= server < 4 or start < end[server]:
            raise ValueError("Invalid replica or overlapping batches")
        ids = {i for i, _ in operations}
        if not 1 <= len(operations) <= machine.requests or len(ids) != len(operations):
            raise ValueError("Repeated request or invalid batch request count")
        tokens = sum(width or 1 for _, width in operations)
        if not 0 < tokens <= machine.tokens:
            raise ValueError("Invalid batch token count")
        batch_count += 1
        end[server] = start + machine.time(tokens)
        live[server] += tokens
        peak = max(peak, live[server])
        if live[server] > cache_limit:
            raise ValueError("KV allocation exceeds capacity before batch-end release")
        for i, width in operations:
            if not 0 <= i < len(jobs):
                raise ValueError("Invalid request ID")
            job = jobs[i]
            if job.arrival > start or owner[i] not in (None, server):
                raise ValueError("Request unavailable or migrated")
            owner[i] = server
            if width > 0 and width <= prompt_left[i]:
                prompt_left[i] -= width
            elif width == 0 and prompt_left[i] == 0 and decode_left[i] > 0:
                decode_left[i] -= 1
            else:
                raise ValueError("Illegal prompt or decode operation")
            if not (prompt_left[i] or decode_left[i]):
                delays.append(end[server] - job.arrival)
                live[server] -= job.prompt + job.decode
    if len(delays) != len(jobs) or any(live):
        raise ValueError("Schedule did not drain all requests")
    return sorted(delays), peak, batch_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--learn", action="store_true",
                        help="learn which prompt lengths to prioritize from completed requests")
    parser.add_argument("--timing-bps", type=int, default=10000,
                        help="batch cost in basis points of the fitted time, e.g. 10100 for +1%%")
    args = parser.parse_args()
    if args.timing_bps <= 0:
        parser.error("batch times must be positive")
    jobs = read_trace(args.csv, first_in_prefill=True)
    machine = Machine(1024, 32, 128, 1128 * args.timing_bps, 3547 * args.timing_bps)
    delays, peak, count = verify(jobs, machine, batches(jobs, machine, args.learn))
    p99 = delays[(99 * len(delays) + 99) // 100 - 1]
    misses = sum(d > 30 * SECOND for d in delays)
    print(f"{count} batches verified, {misses}/{len(jobs)} misses, p99={p99 / SECOND:.8f}s, "
          f"peak KV tokens per replica={peak}")


if __name__ == "__main__":
    main()
