"""Decide every masking instance at all widths with lib/ (via tools/rulecheck.decide), one
subprocess per instance with a time limit, and cross-check every verdict independently.

    python -I experiments/masking/run_tool.py [--timeout S] [--only SUBSTR] [--out out/masking_tool.jsonl] [--jobs J]

Cross-checks (none of them uses lib/):
  * proved     -> rulecheck's own checks (exhaustive at widths 1-5 when small, random at 8..64)
                  plus 200 random inputs per width 1..12, 16, 32, 64, 128 with instances.evaluate;
  * different  -> witness re-evaluated with instances.evaluate and rulecheck.ev and z3 folding;
                  rulecheck searches the smallest failing width below the reported one;
  * upto:W     -> additionally every width <= W is decided by z3 (or exhaustively if small).
"""
import argparse, json, multiprocessing as mp, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, "tools")); sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.setrecursionlimit(100000)
import instances as INS


def work(name, q, xor_linear):
    import rulecheck
    I = {J.name: J for J in INS.all_instances()}[name]
    t0 = time.perf_counter()
    try:
        out = rulecheck.decide(I.lhs, I.rhs, I.vars, xor_linear=xor_linear)
    except Exception as e:
        out = {"verdict": "error", "method": repr(e)[:200], "tool_seconds": time.perf_counter() - t0}
    q.put(out)


def independent(I, out):
    rng = random.Random(7)
    notes = []
    if out["verdict"] == "proved":
        for n in list(range(1, 13)) + [16, 32, 64, 128]:
            for _ in range(200):
                env = {v: rng.getrandbits(128) for v in I.vars}
                if INS.evaluate(I.lhs_e, env, n) != INS.evaluate(I.rhs_e, env, n):
                    return f"INDEPENDENT EVALUATOR DISAGREES at width {n}: {env}"
        notes.append("random 200x16 widths ok")
    elif out["verdict"] == "different":
        n, env = out["smallest_width"], out["smallest_inputs"]
        env = {v: env.get(v, 0) for v in I.vars}
        ok = INS.evaluate(I.lhs_e, env, n) != INS.evaluate(I.rhs_e, env, n)
        notes.append(f"smallest width {n} witness confirmed by instances.evaluate: {ok}")
        if I.expect.startswith("upto:"):
            W = int(I.expect[5:])
            import rulecheck
            tl, tr = rulecheck.parse(I.lhs), rulecheck.parse(I.rhs)
            holds = [rulecheck.holds_at(tl, tr, I.vars, m) for m in range(1, W + 1)]
            notes.append(f"widths 1..{W} hold (exhaustive or z3): {holds}")
    return "; ".join(notes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--timeout", type=float, default=120)
    ap.add_argument("--only", default="")
    ap.add_argument("--skip", default="")
    ap.add_argument("--baseline", action="store_true", help="switch lib/xorlin.py off (the tool as before Part B)")
    ap.add_argument("--out", default=os.path.join(ROOT, "out", "masking_tool.jsonl"))
    args = ap.parse_args()
    done = set()
    if os.path.exists(args.out):              # resume: skip instances already in the output file
        done = {json.loads(l)["name"] for l in open(args.out)}
    insts = [I for I in INS.all_instances() if args.only in I.name and not (args.skip and args.skip in I.name)
             and I.name not in done]
    with open(args.out, "a") as fh:
        for I in insts:
            q = mp.Queue()
            p = mp.Process(target=work, args=(I.name, q, not args.baseline)); t0 = time.perf_counter(); p.start()
            p.join(args.timeout)
            if p.is_alive():
                p.terminate(); p.join()
                out = {"verdict": "timeout", "tool_seconds": args.timeout}
            else:
                out = q.get() if not q.empty() else {"verdict": "crash", "tool_seconds": time.perf_counter() - t0}
            out.pop("lhs", None); out.pop("rhs", None); out.pop("names", None)
            out["indep"] = independent(I, out) if out["verdict"] in ("proved", "different") else ""
            rec = {"name": I.name, "family": I.family, "expect": I.expect, "vars": len(I.vars), "dag": I.size(), **out}
            fh.write(json.dumps(rec, default=str) + "\n"); fh.flush()
            w = f" smallest_width={out.get('smallest_width')}" if out["verdict"] == "different" else ""
            print(f"{I.name:34} expect={I.expect:7} {out['verdict']:9} {out.get('tool_seconds', 0):8.3f}s"
                  f" {out.get('method', '')[:40]:40}{w}  | {out['indep'][:150]}", flush=True)


if __name__ == "__main__":
    main()
