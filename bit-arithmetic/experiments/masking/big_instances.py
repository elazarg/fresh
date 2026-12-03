"""The 6-share conversions (about 100 kB as flat text): rulecheck's cross-check (a recursive AST
interpreter on the flat string) is too slow there, so they are timed directly:
xorlin.prove on the flat string, then instances.evaluate (DAG evaluator, independent of lib/) on
200 random inputs at each of widths 1..12, 16, 32, 64, 128.  For the printed-parity variants the
failure is shown by the same evaluator (first failing random input per width).

    python -I experiments/masking/big_instances.py >> out/masking_tool.jsonl
"""
import json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "..", "lib"))
import instances as INS, xorlin

for I in INS.all_instances():
    if "C6" not in I.name: continue
    t0 = time.perf_counter(); ok = xorlin.prove(I.lhs, I.rhs); dt = time.perf_counter() - t0
    rng = random.Random(7); fails = {}
    for n in list(range(1, 13)) + [16, 32, 64, 128]:
        for _ in range(200):
            env = {v: rng.getrandbits(128) for v in I.vars}
            if INS.evaluate(I.lhs_e, env, n) != INS.evaluate(I.rhs_e, env, n):
                fails[n] = True; break
    rec = {"name": I.name, "family": I.family, "expect": I.expect, "vars": len(I.vars), "dag": I.size(),
           "verdict": "proved" if ok else "unknown", "method": "xor-linear normal form (direct)" if ok else "xorlin: not proved",
           "tool_seconds": dt,
           "indep": ("INDEPENDENT EVALUATOR DISAGREES" if ok and fails else
                     "random 200x16 widths ok" if ok else f"instances.evaluate finds failures at widths {sorted(fails)}")}
    print(json.dumps(rec), flush=True)
