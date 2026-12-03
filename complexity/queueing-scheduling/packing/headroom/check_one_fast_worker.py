"""Compare the compressed fleet certificate with an explicit token-by-token replay."""
import csv
from collections import Counter
from datetime import datetime, timedelta, timezone
from heapq import heappop, heappush
from pathlib import Path
import subprocess
import sys
import tempfile

from decode_budget import Decoder, prefill

S, F, DEADLINE = 46750, 23375, 30_000_000
ORIGIN = 1_700_000_000_000_000


def align(t, step):
    return (t + step - 1) // step * step


def explicit(rows, cap, prefill_limit, handoff, fast_tick=F):
    jobs = [dict(arrival=ORIGIN + r, p=p, d=d, done=0) for r, p, d in rows]
    ordinary, prompt_availability = [], []
    premium = [0, 0]
    counts = Counter(requests=len(jobs), cap=cap, fast_workers=1, fast_denied=0, misses=0,
                     fast_requests=0, fast_steps=0, fast_peak_slots=0, fast_peak_reserved_kv=0)
    batches = Counter()
    order = {"token":0, "prompt":0, "release":1, "step":2, "admit":3, "arrival":4}
    events = [(j["arrival"], order["arrival"], i, "arrival") for i, j in enumerate(jobs)]

    def queue(t, i, kind):
        heappush(events, (t, order[kind], i, kind))

    while events:
        t, _, i, kind = heappop(events)
        j = jobs[i]
        if kind == "arrival":
            regular_res = j["p"] + 2048
            w = next((k for k, (n, mem) in enumerate(ordinary)
                      if n < 32 and mem + regular_res <= 65536), len(ordinary))
            if w == len(ordinary):
                ordinary.append([0, 0])
            ordinary[w][0] += 1
            ordinary[w][1] += regular_res
            j["worker"] = w
            while prompt_availability and prompt_availability[0] <= t:
                heappop(prompt_availability)
            start = heappop(prompt_availability) if len(prompt_availability) == prefill_limit else t
            end = start + prefill((j["p"] + 127)//128)
            heappush(prompt_availability, end + handoff)
            counts["prefill_workers"] = max(counts["prefill_workers"], len(prompt_availability))
            queue(end, i, "prompt")
        elif kind == "release":
            premium[0] -= 1
            premium[1] -= j["reserve"]
        elif kind == "step":
            if not j["attempted"] and j["h"] and j["done"] == j["prefix"]:
                queue(t, i, "admit")
                continue
            fast = j["on_fast"]
            cost = fast_tick if fast else S
            worker = -1 if fast else j["worker"]
            assert t % cost == 0
            batches[worker, t] += 1
            assert batches[worker, t] <= 32
            counts["fast_steps"] += fast
            queue(t + cost, i, "token")
        elif kind == "admit":
            j["attempted"] = True
            if premium[0] < 32 and premium[1] + j["reserve"] <= 65536:
                premium[0] += 1
                premium[1] += j["reserve"]
                counts["fast_requests"] += 1
                counts["fast_peak_slots"] = max(counts["fast_peak_slots"], premium[0])
                counts["fast_peak_reserved_kv"] = max(counts["fast_peak_reserved_kv"], premium[1])
                j["on_fast"] = True
                queue(align(t + handoff, fast_tick), i, "step")
            else:
                counts["fast_denied"] += 1
                queue(t, i, "step")
        else:
            if kind == "token":
                j["done"] += 1
            if j["done"] == j["d"]:
                counts["completed"] += 1
                counts["misses"] += t - j["arrival"] > DEADLINE
                ordinary[j["worker"]][0] -= 1
                ordinary[j["worker"]][1] -= j["p"] + 2048
                if j.get("on_fast"):
                    queue(t, i, "release")
            elif kind == "prompt":
                begin = align(t + handoff, S)
                slack = DEADLINE - (begin - j["arrival"])
                # Independently find the longest feasible prefix by exhaustive length search.
                entry = align(handoff, fast_tick) if S % fast_tick == 0 else handoff + fast_tick - 1
                model = Decoder(fast=fast_tick, setup=entry)
                k = max((length for length in range(max(0, slack//fast_tick)+1)
                         if model.minimum(slack, length) is not None
                         and model.minimum(slack, length) <= cap), default=0)
                h = model.minimum(slack, k) or 0
                j.update(prefix=k-h, h=h, reserve=j["p"]+min(2048,k), attempted=False, on_fast=False)
                queue(begin, i, "step")
            elif j["on_fast"] and j["done"] == j["prefix"] + j["h"]:
                j["on_fast"] = False
                queue(t + handoff, i, "release")
                queue(align(t + handoff, S), i, "step")
            else:
                queue(t, i, "step")
    counts["ordinary_decode_workers"] = len(ordinary)
    counts["all_decode_steps"] = sum(j["d"] for j in jobs)
    assert not any(premium) and not any(n or mem for n, mem in ordinary)
    return dict(counts)


def main():
    exe = str(Path(sys.argv[1]).resolve())
    rows = [(0, 500, 701)] * 48 + [(2_000_000, 3400, 0), (2_000_000, 2000, 27),
                                     (15_000_010, 7432, 1500), (80_000_000, 1400, 1)]
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "trace.csv"
        with path.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["TIMESTAMP", "ContextTokens", "GeneratedTokens"])
            for r, p, d in rows:
                stamp = datetime(1970,1,1,tzinfo=timezone.utc) + timedelta(microseconds=ORIGIN+r)
                writer.writerow([stamp.isoformat(" ", timespec="microseconds"), p, d+1])
        for cap, limit, handoff, tick in [(0,8,0,F), (156,60,0,F), (301,4,50000,F),
                                           (300,1,700000,F), (301,4,50000,25270)]:
            expected = explicit(rows, cap, limit, handoff, tick)
            output = subprocess.check_output([exe, str(path), str(cap), "-", str(limit), str(handoff), str(tick)], text=True)
            actual = dict((k,int(v)) for k,v in (part.split("=") for part in output.split()))
            assert actual == expected, (actual, expected)
        assert explicit(rows, 156, 60, 0)["fast_denied"] > 0
    print("All five explicit tick schedules agree with every counter in the compressed fleet replay.")


if __name__ == "__main__":
    main()
