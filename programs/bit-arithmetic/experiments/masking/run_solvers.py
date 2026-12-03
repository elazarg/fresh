"""Write the masking instances as SMT-LIB (QF_BV, 'lhs != rhs') and time z3 / bitwuzla / cvc5.

    python -I experiments/masking/run_solvers.py gen                       # -> upstream/benchmarks/*.smt2
    python -I experiments/masking/run_solvers.py run [--timeout 20] [--jobs 4] [--only S] [--solvers z3,bitwuzla,cvc5]
                                                   [--widths 32,64,128] [--dir upstream/benchmarks] [--out out/masking_solvers.jsonl]

Each solver call is a separate process killed at the time limit (result 'timeout').
"""
import argparse, json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import instances as INS
PY = os.path.join(ROOT, "..", "..", ".venv", "bin", "python")


def gen(d, widths=(32, 64, 128)):
    os.makedirs(d, exist_ok=True)
    k = 0
    for I in INS.all_instances():
        if I.family == "width":           # loop count fixed independently of the width: false at 32+
            continue
        for wdt in widths:
            with open(os.path.join(d, f"{I.name}_w{wdt}.smt2"), "w") as fh:
                fh.write(INS.to_smt2(I.lhs_e, I.rhs_e, wdt, I.name,
                                     f"expected: {'unsat' if I.expect == 'all' else 'sat'} ({I.source})",
                                     'unsat' if I.expect == 'all' else 'sat'))
            k += 1
    for wdt in widths:
        for I in INS.paper_parameter_instances(wdt):
            with open(os.path.join(d, f"{I.name}_w{wdt}.smt2"), "w") as fh:
                fh.write(INS.to_smt2(I.lhs_e, I.rhs_e, wdt, I.name, "expected: unsat (loop count as in the paper for this width)", "unsat"))
            k += 1
    print(k, "files in", d)


def one(solver, path, timeout):
    t0 = time.perf_counter()
    try:
        p = subprocess.run([PY, "-I", os.path.join(HERE, "solve_one.py"), solver, path],
                           capture_output=True, text=True, timeout=timeout)
        out = p.stdout.strip().split()
        if p.returncode != 0 or not out:
            return "error:" + (p.stderr.strip().splitlines() or ["?"])[-1][:80], time.perf_counter() - t0
        return out[0], float(out[1])
    except subprocess.TimeoutExpired:
        return "timeout", timeout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode")
    ap.add_argument("--dir", default=os.path.join(ROOT, "upstream", "benchmarks"))
    ap.add_argument("--timeout", type=float, default=20)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--only", default="")
    ap.add_argument("--skip", default="")
    ap.add_argument("--solvers", default="z3,bitwuzla,cvc5")
    ap.add_argument("--widths", default="32,64,128")
    ap.add_argument("--out", default=os.path.join(ROOT, "out", "masking_solvers.jsonl"))
    a = ap.parse_args()
    if a.mode == "gen":
        gen(a.dir); return
    widths = a.widths.split(",")
    files = sorted(f for f in os.listdir(a.dir) if f.endswith(".smt2") and a.only in f
                   and not (a.skip and a.skip in f) and f.rsplit("_w", 1)[1][:-5] in widths)
    done = set()
    if os.path.exists(a.out):                 # resume: skip (file, solver) pairs already measured
        for line in open(a.out):
            r = json.loads(line); done.add((r["file"], r["solver"]))
    tasks = [(s, f) for f in files for s in a.solvers.split(",") if (f, s) not in done]
    with open(a.out, "a") as fh, ThreadPoolExecutor(a.jobs) as ex:
        futs = {ex.submit(one, s, os.path.join(a.dir, f), a.timeout): (s, f) for s, f in tasks}
        for fu in futs:
            s, f = futs[fu]
            r, dt = fu.result()
            rec = {"file": f, "solver": s, "result": r, "seconds": round(dt, 3), "timeout": a.timeout}
            fh.write(json.dumps(rec) + "\n"); fh.flush()
            print(f"{f:44} {s:9} {r:8} {dt:7.2f}", flush=True)


if __name__ == "__main__":
    main()
