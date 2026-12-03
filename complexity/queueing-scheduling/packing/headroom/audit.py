"""Throughput and deadline certificates for a token-count batch timing model.

Reads Azure-format request lengths and UTC arrival timestamps. All certificate
calculations use integer nanoseconds or rational arithmetic. GPU times are
modeled; no observed hardware throughput is required to run the calculation.
"""
import argparse
import calendar
import csv
from bisect import bisect_left, bisect_right
from collections import Counter, deque
from dataclasses import dataclass
from datetime import datetime
from fractions import Fraction as F
from itertools import combinations
from math import lcm

SECOND = 1_000_000_000


@dataclass(frozen=True)
class Job:
    arrival: int
    prompt: int
    decode: int


@dataclass(frozen=True)
class Machine:
    tokens: int
    requests: int
    block: int = 128
    fixed_ns: int = 11_280_000
    block_ns: int = 35_470_000

    def time(self, b):
        assert 0 < b <= self.tokens
        return self.fixed_ns + self.block_ns * ((b + self.block - 1) // self.block)


def parse_time(value):
    # Azure has seven fractional digits. Keep all of them when testing windows.
    whole, _, subseconds = value.strip().partition(".")
    stamp = datetime.strptime(whole, "%Y-%m-%d %H:%M:%S")
    if len(subseconds) > 9 or (subseconds and not subseconds.isdigit()):
        raise ValueError(f"Unsupported fractional UTC time {value}")
    return SECOND * calendar.timegm(stamp.timetuple()) + int(subseconds.ljust(9, "0"))


def read_trace(path, first_in_prefill):
    with open(path, newline="") as stream:
        jobs = [Job(parse_time(row["TIMESTAMP"]), int(row["ContextTokens"]),
                    int(row["GeneratedTokens"]) - int(first_in_prefill))
                for row in csv.DictReader(stream)]
    if not jobs or any(j.prompt <= 0 or j.decode < 0 for j in jobs):
        raise ValueError("Expected a nonempty trace with positive prompts and nonnegative decode work")
    return sorted(jobs, key=lambda j: j.arrival)


def certified_prices(machine, jobs):
    # For total-token price x and extra decode price y, y>=0, the most
    # expensive b-token batch has this many decode positions.
    def max_decodes(b):
        return b if b <= machine.requests else machine.requests - 1

    # In each staircase plateau both coefficients increase up to the request
    # cap, then the decode coefficient drops once and stays constant.
    B = machine.tokens
    ends = set(range(machine.block, B, machine.block)) | {B, min(B, machine.requests)}
    lines = [(b, max_decodes(b), machine.time(b)) for b in sorted(ends)]
    lines.extend([(1, 0, 0), (0, 1, 0)])  # both price axes as potential vertices
    vertices = set()
    for (a, b, c), (d, e, f) in combinations(lines, 2):
        det = a * e - b * d
        if det:
            x, y = F(c * e - b * f, det), F(a * f - c * d, det)
            if x >= 0 and y >= 0 and all(x * i + y * j <= k for i, j, k in lines[:-2]):
                vertices.add((x, y))
    tokens = sum(j.prompt + j.decode for j in jobs)
    decodes = sum(j.decode for j in jobs)
    x, y = max(vertices, key=lambda v: (v[0] * tokens + v[1] * decodes, v))
    assert all(x * b + y * max_decodes(b) <= machine.time(b) for b in range(1, B + 1))
    return x, y


def replay_with_cache(machine, jobs, feedback, token_target=None, cache_limit=None,
                      decode_bound=None, admission="reserve", threshold=None):
    """Drain a fully backlogged finite list, seeing output lengths only at EOS."""
    K, B = machine.requests, machine.tokens
    ready = deque()
    i = total_decode = total_prompt = 0
    remaining = jobs[0].prompt
    batches = Counter()
    live_cache = peak_cache = 0
    reserved = 0
    use_reservations = cache_limit is not None and admission == "reserve"
    threshold = 2 * K if threshold is None else threshold
    if cache_limit is not None:
        if decode_bound is None or any(j.decode > decode_bound or
                                       j.prompt + decode_bound > cache_limit for j in jobs):
            raise ValueError("Declared decode bound or single-request cache budget exceeded")

    def can_prefill():
        return i < len(jobs) and (not use_reservations or remaining < jobs[i].prompt or
                                  reserved + jobs[i].prompt + decode_bound <= cache_limit)

    while ready or i < len(jobs):
        if cache_limit is not None and admission == "drain" and live_cache + B + decode_bound > cache_limit:
            # Under pressure, run one eligible request until EOS. The simulator
            # aggregates its consecutive single-token passes, each chosen causally.
            if ready:
                left, j = ready.popleft()
                assert live_cache + left <= cache_limit
                peak_cache = max(peak_cache, live_cache + left)
                batches[1] += left
                total_decode += left
                live_cache += left - (j.prompt + j.decode)
            else:
                # The only possible live request is the unfinished FIFO prompt.
                j = jobs[i]
                assert live_cache == j.prompt - remaining
                chunks, tail = divmod(remaining, B)
                batches[B] += chunks
                if tail:
                    batches[tail] += 1
                total_prompt += remaining
                batches[1] += j.decode
                total_decode += j.decode
                peak_cache = max(peak_cache, j.prompt + j.decode)
                live_cache = 0
                i += 1
                if i < len(jobs):
                    remaining = jobs[i].prompt
            continue
        have_prompt = can_prefill()
        budget = B if token_target is None else token_target
        if feedback and have_prompt and len(ready) >= threshold:
            budget = min(B, machine.block)
        # Identical round-robin decode ordering and two reserved prompt slots
        # in both policies. A fresh request can only decode in a later batch.
        count = min(len(ready), budget, max(0, K - 2) if have_prompt else K)
        release = release_reserved = 0
        for _ in range(count):
            left, j = ready.popleft()
            if left > 1:
                ready.append((left - 1, j))
            else:
                release += j.prompt + j.decode
                if use_reservations:
                    release_reserved += j.prompt + decode_bound
        total_decode += count
        b = count
        positions = count
        while b < budget and positions < K and can_prefill():
            if use_reservations and remaining == jobs[i].prompt:
                reserved += jobs[i].prompt + decode_bound
            step = min(remaining, budget - b)
            b += step
            total_prompt += step
            remaining -= step
            positions += 1
            if remaining == 0:
                if jobs[i].decode:
                    ready.append((jobs[i].decode, jobs[i]))
                else:
                    release += jobs[i].prompt
                    if use_reservations:
                        release_reserved += jobs[i].prompt + decode_bound
                i += 1
                if i < len(jobs):
                    remaining = jobs[i].prompt
        assert 1 <= b <= B and 1 <= positions <= K
        batches[b] += 1
        peak_cache = max(peak_cache, live_cache + b)
        if use_reservations:
            assert live_cache + b <= reserved <= cache_limit
            reserved -= release_reserved
        live_cache += b - release
    assert total_prompt == sum(j.prompt for j in jobs) and total_decode == sum(j.decode for j in jobs)
    assert live_cache == reserved == 0
    assert cache_limit is None or peak_cache <= cache_limit
    return sum(n * machine.time(b) for b, n in batches.items()), peak_cache


def isolated_time(machine, job):
    # For aligned caps, full chunks followed by the remainder attain both minima.
    B, block = machine.tokens, machine.block
    chunks = (job.prompt + B - 1) // B
    blocks = (job.prompt + block - 1) // block
    return chunks * machine.fixed_ns + blocks * machine.block_ns + job.decode * machine.time(1)


def forced_misses(prices, capacity_ns):
    """Least removals needed to bring summed charges within a time window."""
    if sum(prices) <= capacity_ns:
        return 0
    prices = sorted(prices, reverse=True)
    excess = sum(prices) - capacity_ns
    for count, price in enumerate(prices, 1):
        excess -= price
        if excess <= 0:
            return count
    raise AssertionError("Negative window capacity")


def window_certificate(jobs, machine, prices, deadline_s, servers):
    """Sum mandatory misses on disjoint service windows; retain their witness."""
    x, y = prices
    deadline = deadline_s * SECOND
    impossible = sum(isolated_time(machine, j) > deadline for j in jobs)
    others = [j for j in jobs if isolated_time(machine, j) <= deadline]
    arrivals = [j.arrival for j in others]
    # Common denominator avoids millions of Fraction additions inside a scan.
    scale = lcm(x.denominator, y.denominator)
    prompt_price, decode_price = int(x * scale), int((x + y) * scale)
    bills = [prompt_price * j.prompt + decode_price * j.decode for j in others]
    step = machine.time(1)
    start, end = jobs[0].arrival, jobs[-1].arrival + deadline
    windows = {(start, end)}
    for a in range(start, end, deadline):
        for multiplier in (1, 2, 4, 8, 16, 32, 64):
            b = min(a + multiplier * deadline, end)
            if b - a >= deadline:
                windows.add((a, b))
    intervals = []
    for a, b in windows:
        lo, hi = bisect_left(arrivals, a), bisect_right(arrivals, b - deadline)
        due = bills[lo:hi]
        # A later deadline can still force the entire prompt and some decode
        # steps to finish within this window. Count only releases inside it.
        for j in others[hi:bisect_left(arrivals, b)]:
            time_after_window = j.arrival + deadline - b
            if time_after_window <= j.decode * step:
                remaining_steps = (time_after_window + step - 1) // step
                due.append(prompt_price * j.prompt + decode_price * (j.decode - remaining_steps))
        cost = forced_misses(due, servers * (b - a) * scale)
        if cost:
            intervals.append((b, a, cost))
    intervals.sort()
    ends = [b for b, _, _ in intervals]
    score, decisions = [0], []
    for i, (_, a, cost) in enumerate(intervals):
        predecessor = bisect_right(ends, a, 0, i)
        take = score[predecessor] + cost > score[i]
        score.append(score[predecessor] + cost if take else score[i])
        decisions.append((take, predecessor))
    chosen = []
    i = len(intervals)
    while i:
        take, predecessor = decisions[i - 1]
        if take:
            b, a, cost = intervals[i - 1]
            chosen.append(((a-start)/SECOND, (b-start)/SECOND, cost))
            i = predecessor
        else:
            i -= 1
    return impossible, score[-1], list(reversed(chosen))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--requests", type=int, default=32)
    parser.add_argument("--tokens", type=int, default=1024)
    parser.add_argument("--block", type=int, default=128)
    parser.add_argument("--fixed-ns", type=int, default=11_280_000)
    parser.add_argument("--block-ns", type=int, default=35_470_000)
    parser.add_argument("--decode-every-output", action="store_true",
                        help="charge a decode batch for the first generated token as well")
    parser.add_argument("--deadline-seconds", type=int, default=30)
    parser.add_argument("--test-servers", type=int, default=4)
    parser.add_argument("--show-windows", action="store_true")
    parser.add_argument("--fixed-sweep", action="store_true",
                        help="compare fixed token targets at all timing block boundaries")
    parser.add_argument("--cache-tokens", type=int,
                        help="limit saturated replay KV occupancy using the selected admission rule")
    parser.add_argument("--decode-bound", type=int,
                        help="configured maximum post-prefill decode steps per request for cache admission")
    parser.add_argument("--admission", choices=("reserve", "drain"), default="reserve",
                        help="reserve every maximum or finish one request at a time under pressure")
    parser.add_argument("--feedback-threshold", type=int,
                        help="decode-ready count that switches to small batches (default twice the request cap)")
    a = parser.parse_args()
    if min(a.requests, a.tokens, a.block, a.block_ns, a.deadline_seconds, a.test_servers) < 1 or a.fixed_ns < 0:
        parser.error("expected positive capacities and times, allowing zero fixed overhead")
    if a.tokens % a.block:
        parser.error("token cap must be an integer multiple of block size")
    if a.feedback_threshold is not None and a.feedback_threshold < 1:
        parser.error("feedback threshold must be positive")
    if (a.cache_tokens is None) != (a.decode_bound is None) or (a.cache_tokens is not None and
            (a.cache_tokens < 1 or a.decode_bound < 0)):
        parser.error("specify both a positive --cache-tokens and a nonnegative --decode-bound")
    jobs = read_trace(a.csv, not a.decode_every_output)
    n = len(jobs)
    machine = Machine(a.tokens, a.requests, a.block, a.fixed_ns, a.block_ns)
    x, y = certified_prices(machine, jobs)
    lower = x*sum(j.prompt+j.decode for j in jobs) + y*sum(j.decode for j in jobs)
    options = dict(cache_limit=a.cache_tokens, decode_bound=a.decode_bound,
                   admission=a.admission, threshold=a.feedback_threshold)
    baseline, fixed_cache = replay_with_cache(machine, jobs, False, **options)
    adaptive, adaptive_cache = replay_with_cache(machine, jobs, True, **options)
    assert lower <= min(baseline, adaptive)
    p99 = sorted(isolated_time(machine, j) for j in jobs)[(99*n+99)//100-1]
    print(f"requests={n}, cap={a.requests}, prices (ns)={x}, {y}, certified minimum seconds={float(lower/SECOND):.5f}")
    print(f"fixed={n*SECOND/baseline:.5f}, feedback={n*SECOND/adaptive:.5f}, oracle ceiling={float(n*SECOND/lower):.5f} req/s")
    print(f"feedback gain={100*(baseline/adaptive-1):.4f}%, remaining headroom <= {float(100*(adaptive/lower-1)):.4f}%")
    print(f"peak live KV tokens before batch-end release: fixed={fixed_cache}, feedback={adaptive_cache}")
    if a.fixed_sweep:
        best_fixed = None
        for target in range(a.block, a.tokens+1, a.block):
            duration, _ = replay_with_cache(machine, jobs, False, target, **options)
            print(f"fixed target {target}: {n*SECOND/duration:.5f} req/s")
            if best_fixed is None or duration < best_fixed:
                best_fixed = duration
        print(f"feedback vs best fixed target in sweep: {100*(best_fixed/adaptive-1):.4f}%")
    print(f"isolated empirical p99 floor={p99/SECOND:.5f}s")
    for servers in range(1, a.test_servers+1):
        solo, overload, chosen = window_certificate(jobs, machine, (x, y), a.deadline_seconds, servers)
        print(f"{servers} servers, {a.deadline_seconds}s deadline: >= {solo}+{overload}={solo+overload} misses "
              f"({100*(solo+overload)/n:.3f}%), from {len(chosen)} disjoint overload windows")
        if a.show_windows:
            for start, end, misses in chosen:
                print(f"  [{start:.7f}, {end:.7f}] seconds from first arrival: +{misses}")


if __name__ == "__main__":
    main()
