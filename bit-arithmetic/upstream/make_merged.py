"""Apply psi_merge.py (mode merge) to every benchmark: benchmarks/X.smt2 -> benchmarks_merged/X.smt2,
and record the preprocessing time and whether the assertion became syntactically false.

    python -I upstream/make_merged.py
"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import psi_merge

src, dst = os.path.join(HERE, "benchmarks"), os.path.join(HERE, "benchmarks_merged")
os.makedirs(dst, exist_ok=True)
rows = []
for f in sorted(os.listdir(src)):
    if not f.endswith(".smt2"): continue
    text = open(os.path.join(src, f)).read()
    t0 = time.perf_counter()
    out, st = psi_merge.process(text, "merge")
    dt = time.perf_counter() - t0
    status = "unsat" if "status unsat" in text else "sat"
    out = f"; {f} after psi_merge.py (mode merge); expected {status}\n(set-info :status {status})\n" + out
    open(os.path.join(dst, f), "w").write(out)
    rows.append({"file": f, "merges": st["merges"], "seconds": round(dt, 4), "trivial": "(assert false)" in out})
with open(os.path.join(HERE, "merge_stats.jsonl"), "w") as fh:
    for r in rows: fh.write(json.dumps(r) + "\n")
print(len(rows), "files;", sum(r["trivial"] for r in rows), "became (assert false);",
      "max preprocessing time", max(r["seconds"] for r in rows), "s")
