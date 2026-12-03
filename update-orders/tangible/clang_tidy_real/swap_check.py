#!/usr/bin/env python3
"""For every fuzz function, compare clang-tidy 18 and 19 on the two loop forms m2 (exit is the
first successor of each while-test) and m3 (body first).  #80030 reverses the DFS child order,
so if it were the only relevant change, 19 on m2 would behave like 18 on m3 and vice versa
("swap").  usage: swap_check.py FUZZDIR [TIMEOUT]"""
import glob, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
d = sys.argv[1]
TO = int(sys.argv[2]) if len(sys.argv) > 2 else 30


def run(v, path):
    try:
        out = subprocess.run([f"clang-tidy-{v}", "-checks=-*,bugprone-unchecked-optional-access",
                              path, "--", "-std=c++17", "-isystem", os.path.join(HERE, "mock")],
                             capture_output=True, text=True, timeout=TO).stdout
    except subprocess.TimeoutExpired:
        return None
    lines = open(path).read().splitlines()
    ids = set()
    for ln in re.findall(r":(\d+):\d+: warning: unchecked access", out):
        m = re.search(r"// (A\d+|S)$", lines[int(ln) - 1])
        ids.add(m.group(1))
    return frozenset(ids)


bases = sorted({p[:-6] for p in glob.glob(os.path.join(d, "fz*_2.cpp"))})
jobs = [(b, m, v) for b in bases for m in (2, 3) for v in (18, 19)]
with ThreadPoolExecutor(6) as ex:
    res = dict(zip(jobs, ex.map(lambda j: run(j[2], f"{j[0]}_{j[1]}.cpp"), jobs)))
cat = {}
for b in bases:
    r = {(m, v): res[(b, m, v)] for m in (2, 3) for v in (18, 19)}
    if None in r.values():
        k = "timeout"
    elif r[(2, 18)] == r[(3, 18)] and r[(2, 19)] == r[(3, 19)]:
        k = "order-insensitive in both versions"
    elif r[(2, 18)] == r[(3, 19)] and r[(3, 18)] == r[(2, 19)]:
        complete = all("S" in s for s in r.values())
        k = "exact swap (" + ("both forms complete" if complete else "one form hits the visit limit") + ")"
        print("swap", os.path.basename(b), {f"m{m}v{v}": sorted(s) for (m, v), s in r.items()})
    else:
        k = "other"
        print("other", os.path.basename(b), {f"m{m}v{v}": sorted(s) for (m, v), s in r.items()})
    cat[k] = cat.get(k, 0) + 1
for k, n in sorted(cat.items()):
    print(f"{n:4d}  {k}")
