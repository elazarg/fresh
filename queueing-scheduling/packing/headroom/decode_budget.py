"""Calculate finite-trace bounds and a causal two-speed decode schedule."""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from functools import cache
from heapq import heappop, heappush
from fast_frontier import frontier_cost


@dataclass(frozen=True)
class Decoder:
    # Integer microseconds. Prompt costs use the fitted, aligned 1024-token cap.
    slow: int = 46750
    fast: int = 23375
    deadline: int = 30_000_000
    setup: int = 0

    def minimum(self, slack, length):
        """Least fast steps a clairvoyant needs. None means individually impossible."""
        excess = length * self.slow - slack
        if excess <= 0:
            return 0
        h = (excess + self.setup + self.slow - self.fast - 1) // (self.slow - self.fast)
        return h if h <= length else None

    def block(self, slack, cap):
        """Return the number of initial slow steps and the length of the fast block."""
        if slack < 0:
            return 0, 0
        gain = self.slow - self.fast
        k = max(slack // self.slow, min((slack - self.setup) // self.fast,
                                        (slack - self.setup + cap * gain) // self.slow))
        h = self.minimum(slack, k)
        assert h is not None and h <= cap
        return k - h, h


@cache
def prefill(blocks):
    return 11280 * ((blocks + 7) // 8) + 35470 * blocks


def lengths(path, first_hour_csv=None):
    days, tags = defaultdict(Counter), Counter()
    dest = open(first_hour_csv, "w", newline="") if first_hour_csv else None
    try:
        writer = csv.writer(dest) if dest else None
        first_hour = None
        with open(path, newline="") as src:
            rows = csv.reader(src)
            assert next(rows) == ["TIMESTAMP", "ContextTokens", "GeneratedTokens"]
            if writer:
                writer.writerow(["TIMESTAMP", "ContextTokens", "GeneratedTokens"])
            for stamp, p, g in rows:
                p, g = int(p), int(g)
                if p < 1 or g < 1:
                    raise ValueError("Expected positive observed prompt and generated token counts")
                first_hour = first_hour or stamp[:13]
                if writer and stamp[:13] == first_hour:
                    writer.writerow([stamp.removesuffix("+00:00"), p, g])
                d = g - 1
                days[stamp[:10]][((p + 127) // 128, d)] += 1
                tags[850 <= p < 1450, d >= 500] += 1
    finally:
        if dest:
            dest.close()
    return days, tags


def ceiling_and_cost(counts, model):
    """Smallest uniform per-request cap and least clairvoyant total fast work."""
    demand, solo = Counter(), Counter()
    for (blocks, d), n in counts.items():
        a = prefill(blocks)
        demand[model.minimum(model.deadline - a, d)] += n
        solo[a + model.slow * d] += n
    n = sum(counts.values())
    need = n - n // 100
    for t, m in sorted(solo.items()):
        need -= m
        if need <= 0:
            p99 = t
            break
    need = n - n // 100
    oracle = 0
    budget = None
    for h in sorted(key for key in demand if key is not None):
        take = min(demand[h], need)
        oracle += h * take
        need -= take
        if not need:
            budget = h
            break
    return n - demand[0], demand[None], p99, budget, oracle if budget is not None else None


def operating_point(counts, model, budget):
    n = sum(counts.values())
    steps = misses = touched = premium = 0
    rules = {b: model.block(model.deadline - prefill(b), budget) for b, _ in counts}
    for (b, d), count in counts.items():
        start, h = rules[b]
        used = min(h, max(0, d - start))
        elapsed = prefill(b) + d * model.slow - used * (model.slow - model.fast)
        if used:
            elapsed += model.setup
        misses += (elapsed > model.deadline) * count
        steps += d * count
        touched += (used > 0) * count
        premium += used * count
    return dict(n=n, cap=budget, misses=misses, touched=touched, fast=premium, steps=steps)


def report(label, counts, model, inherited=None):
    slow_miss, irreparable, p99, budget, oracle = ceiling_and_cost(counts, model)
    n = sum(counts.values())
    print(f"{label}: n={n} slow_misses={slow_miss} p99_floor_s={p99/1e6:.6f} "
          f"all_fast_misses={irreparable} optimal_cap={budget} oracle_min_steps={oracle}")
    if budget is not None:
        print("  fitted", operating_point(counts, model, budget))
        if budget:
            print("  one_less", operating_point(counts, model, budget - 1))
    if inherited is not None:
        print("  frozen", operating_point(counts, model, inherited))
    return budget


def fast_concurrency(path, model, budget):
    """Peak unbatched fast slots for immediate service, with unlimited ordinary service."""
    rule = {}
    events = []
    last = -1
    active = peak = 0
    previous_day = None
    with open(path, newline="") as stream:
        rows = csv.reader(stream)
        next(rows)
        for stamp, p, g in rows:
            b, d = (int(p) + 127) // 128, int(g) - 1
            if b not in rule:
                rule[b] = model.block(model.deadline - prefill(b), budget)
            start, h = rule[b]
            used = min(h, max(0, d - start))
            if not used:
                continue
            # Azure 2024 release gives integer microsecond UTC timestamps.
            value = datetime.fromisoformat(stamp)
            if value.utcoffset() is not None and value.utcoffset().total_seconds() != 0:
                raise ValueError("Expected UTC")
            day = value.date()
            if day != previous_day:
                midnight = day.toordinal() * 86400_000_000
                previous_day = day
            now = midnight + ((value.hour * 60 + value.minute) * 60 + value.second) * 1_000_000 + value.microsecond
            if now < last:
                raise ValueError("Expected time-ordered releases")
            last = now
            while events and events[0][0] <= now:
                _, change = heappop(events)
                active += change
                peak = max(peak, active)
            begin = now + prefill(b) + start * model.slow + model.setup
            heappush(events, (begin, 1))
            heappush(events, (begin + used * model.fast, -1))
        while events:
            _, change = heappop(events)
            active += change
            peak = max(peak, active)
    assert active == 0
    return peak


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--first-hour-csv", help="export first UTC hour for the frozen fleet replay")
    p.add_argument("--frontier", action="store_true",
                   help="also compute the optimal empirical mean-work frontier for the whole trace")
    p.add_argument("--setup-us", type=int, default=0, help="time to enter fast mode, in microseconds")
    p.add_argument("--fast-us", type=int, default=23375, help="decode time per fast step in microseconds")
    p.add_argument("--concurrency-cap", type=int, help="only measure peak fast slots at this cap")
    args = p.parse_args()
    if args.setup_us < 0 or (args.concurrency_cap is not None and args.concurrency_cap < 0):
        p.error("expected nonnegative setup and cap")
    if not 0 < args.fast_us < Decoder.slow:
        p.error("fast step time must be positive and below the ordinary step time")
    model = Decoder(fast=args.fast_us, setup=args.setup_us)
    if args.concurrency_cap is not None:
        print("peak_fast_slots", fast_concurrency(args.csv, model, args.concurrency_cap))
        return
    days, tags = lengths(args.csv, args.first_hour_csv)
    ordered = sorted(days)
    total = sum(days.values(), Counter())
    print("prompt_band,long_decode counts", sorted(tags.items()))
    report("all", total, model)
    if args.frontier:
        n = sum(total.values())
        cost = frontier_cost(total, model, prefill, n - n // 100)
        print("minimum expected total fast steps (prefill-block classes):", cost,
              float(cost) if cost is not None else "infeasible")
    trained = report(ordered[0], days[ordered[0]], model)
    if len(days) > 1:
        report("subsequent days pooled", total - days[ordered[0]], model, trained)
        for day in ordered[1:]:
            report(day, days[day], model, trained)


if __name__ == "__main__":
    main()
