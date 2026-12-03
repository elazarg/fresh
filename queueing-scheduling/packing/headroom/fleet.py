"""Replay a causal, nonmigrating fleet policy on the recorded arrival stream."""
import argparse
from collections import deque

from audit import Machine, SECOND, read_trace


def run_replica(machine, jobs):
    if not jobs:
        return [], 0
    prompts, ready = deque(), deque()
    delays = []
    index = live_cache = peak_cache = 0
    now = jobs[0].arrival
    while index < len(jobs) or prompts or ready:
        if not prompts and not ready:
            now = max(now, jobs[index].arrival)
        while index < len(jobs) and jobs[index].arrival <= now:
            job = jobs[index]
            prompts.append((job, job.prompt))
            index += 1

        target = min(machine.block, machine.tokens) if ready else machine.tokens
        # Reserve one position for prompts, then cycle through eligible decoders.
        decode_slots = min(target, machine.requests - int(bool(prompts)), len(ready))
        tokens = slots = decode_slots
        completed = []
        for _ in range(decode_slots):
            job, left = ready.popleft()
            if left == 1:
                completed.append(job)
            else:
                ready.append((job, left - 1))
        while prompts and slots < machine.requests and tokens < target:
            job, left = prompts.popleft()
            chunk = min(left, target - tokens)
            tokens += chunk
            slots += 1
            if left > chunk:
                prompts.appendleft((job, left - chunk))
            elif job.decode:
                ready.append((job, job.decode))
            else:
                completed.append(job)

        now += machine.time(tokens)
        peak_cache = max(peak_cache, live_cache + tokens)
        live_cache += tokens - sum(job.prompt + job.decode for job in completed)
        delays.extend(now - job.arrival for job in completed)
    assert len(delays) == len(jobs) and live_cache == 0
    return delays, peak_cache


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("replicas", type=int)
    parser.add_argument("--requests", type=int, default=32)
    parser.add_argument("--deadline-seconds", type=int, default=30)
    parser.add_argument("--fixed-ns", type=int, default=11_280_000)
    parser.add_argument("--block-ns", type=int, default=35_470_000)
    args = parser.parse_args()
    if min(args.replicas, args.requests, args.deadline_seconds, args.block_ns) <= 0 or args.fixed_ns < 0:
        parser.error("expected positive capacities and times, allowing zero fixed overhead")
    jobs = read_trace(args.csv, first_in_prefill=True)
    machine = Machine(1024, args.requests, 128, args.fixed_ns, args.block_ns)
    delays = []
    peak_cache = 0
    for shard in range(args.replicas):
        local_delays, local_peak = run_replica(machine, jobs[shard::args.replicas])
        delays.extend(local_delays)
        peak_cache = max(peak_cache, local_peak)
    delays.sort()
    p99 = delays[(99 * len(delays) + 99) // 100 - 1]
    misses = sum(t > args.deadline_seconds * SECOND for t in delays)
    print(f"{args.replicas} replicas, {misses}/{len(jobs)} misses, p99={p99 / SECOND:.6f}s, "
          f"peak KV tokens on any replica={peak_cache}")


if __name__ == "__main__":
    main()
