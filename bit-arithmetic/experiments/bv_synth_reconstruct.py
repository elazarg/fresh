"""What does a rule synthesiser that validates at a small fixed width accept?

    python -I experiments/bv_synth_reconstruct.py VARS MAXSIZE WIDTH [--ops OPS] [--z3 SAMPLE]

Ruler/Enumo (uwplse/ruler, `impl_bv!`) group terms by their value vectors and accept a candidate
rule when z3 proves it AT THE SYNTHESIS WIDTH (4 bits for the bv4 recipes).  Their generated
rule sets are not committed to the repository, so this script re-creates the candidate space
for their in-fragment grammar (constants 0 1, unary ~ -, binary & | * - +, optionally ^;
the shifts << >> of their grammar are outside our fragment and left out), enumerates all terms
up to MAXSIZE nodes bottom-up, and reports every pair that is EQUAL at WIDTH bits (exhaustively:
exactly what z3 validation at WIDTH accepts) but NOT equal at every width.

Each such pair is then decided by rulecheck.decide (the tool), the smallest failing width and
inputs are found by exhaustive search and confirmed by two independent evaluators.

Also reports, for the all-width-TRUE pairs that contain a product of non-constant terms, how
z3 fares at 32 bits (1 s, Ruler's validation timeout) and 64 bits (10 s) -- with --z3.
"""
import itertools, json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from rulecheck import decide, parse, names_of, z3_check, ev

def main(nvars, maxsize, width, ops, do_z3, out):
    names = ["a", "b", "c"][:nvars]
    rng = np.random.default_rng(7)
    small = np.array(list(itertools.product(range(1 << width), repeat=nvars)), dtype=np.uint64).reshape(-1, nvars)
    rand = rng.integers(0, 2**63, size=(256, nvars), dtype=np.uint64) * np.uint64(2) + rng.integers(0, 2, size=(256, nvars), dtype=np.uint64)
    mid = np.array(list(itertools.product(range(1 << (width + 1)), repeat=nvars)), dtype=np.uint64).reshape(-1, nvars) if (width + 1) * nvars <= 12 else np.zeros((0, nvars), np.uint64)
    pts = np.concatenate([small, mid, rand])
    ns = len(small); mask = np.uint64((1 << width) - 1)
    leaves = [(v, pts[:, i].copy()) for i, v in enumerate(names)] + [("0", np.zeros(len(pts), np.uint64)), ("1", np.ones(len(pts), np.uint64))]
    un = {"~": lambda x: ~x, "-": lambda x: np.uint64(0) - x}
    bi = {"&": lambda x, y: x & y, "|": lambda x, y: x | y, "^": lambda x, y: x ^ y,
          "*": lambda x, y: x * y, "+": lambda x, y: x + y, "-": lambda x, y: x - y}
    bi = {k: v for k, v in bi.items() if k in ops}
    by_size = {1: []}
    wide = {}          # wide key -> (size, expr)
    alt = {}           # wide key -> a second expression with products (for true rules)
    narrow = {}        # narrow key -> {wide key: (size, expr)}
    def add(size, expr, val):
        wk = val.tobytes()
        if wk in wide:
            if wk not in alt and "*" in expr and "*" in wide[wk][1] and wide[wk][1].count("*") + expr.count("*") >= 3:
                alt[wk] = (size, expr)
            return
        wide[wk] = (size, expr)
        nk = (val[:ns] & mask).tobytes()
        narrow.setdefault(nk, {})[wk] = (size, expr)
        by_size[size].append((expr, val))
    with np.errstate(over="ignore"):
        for e, v in leaves: add(1, e, v)
        for s in range(2, maxsize + 1):
            by_size[s] = []
            for e, v in by_size[s - 1]:
                for o, f in un.items():
                    add(s, f"{o}({e})" if len(e) > 1 else f"{o}{e}", f(v))
            for s1 in range(1, s - 1):
                s2 = s - 1 - s1
                for (e1, v1) in by_size[s1]:
                    for (e2, v2) in by_size[s2]:
                        for o, f in bi.items():
                            add(s, f"({e1} {o} {e2})", f(v1, v2))
            print(f"size {s}: {len(by_size[s])} new distinct functions, total {len(wide)}", file=sys.stderr, flush=True)
    # candidate rules: equal at `width`, different wide key; pair every wide class with the
    # smallest member of its narrow class
    cands = []
    for nk, cls in narrow.items():
        if len(cls) < 2: continue
        items = sorted(cls.values())
        rep = items[0]
        for other in items[1:]:
            cands.append((other[0] + rep[0], other[1], rep[1]))
    cands.sort()
    print(f"{len(wide)} distinct functions (64-bit sampled), {sum(len(c) > 1 for c in narrow.values())} {width}-bit classes "
          f"that split; {len(cands)} rules valid at {width} bits but not at all widths")
    rows = []
    from collections import Counter
    widths = Counter(); verdicts = Counter()
    for tot, l, r in cands:
        d = decide(l, r, names)
        tl, tr = parse(l), parse(r)
        nm = sorted(set(names) | set(names_of(tl, tr)))
        # independent: valid at `width` exhaustively
        valid_at = all(ev(tl, dict(zip(nm, x)), width) == ev(tr, dict(zip(nm, x)), width)
                       for x in itertools.product(range(1 << width), repeat=len(nm)))
        d["valid_at_synthesis_width"] = valid_at; d["size"] = tot
        verdicts[d["verdict"]] += 1; widths[d.get("smallest_width")] += 1
        rows.append(d)
    print("tool verdicts:", dict(verdicts), " smallest failing width:", dict(sorted((k, v) for k, v in widths.items() if k)))
    print("all valid at synthesis width (independent check):", all(r["valid_at_synthesis_width"] for r in rows),
          " all failures confirmed:", all(r.get("smallest_confirmed") for r in rows if r["verdict"] == "different"))
    for r in rows[:25]:
        print(f"  size {r['size']:2}  {r['lhs']:28} == {r['rhs']:14}  {r['verdict']:9} first fails at width {r.get('smallest_width')} on {r.get('smallest_inputs')}")
    # all-width-true pairs with products: how does z3 do?
    z3rows = []
    if do_z3:
        import random
        pool = sorted((wide[k][0] + alt[k][0], wide[k][1], alt[k][1]) for k in alt)
        random.Random(3).shuffle(pool)
        pool = sorted(pool[:do_z3], reverse=True)
        zc = Counter(); tc = Counter(); slow = []
        for tot, l, r in pool:
            d = decide(r, l, names)
            tc[d["verdict"]] += 1
            if d["verdict"] != "proved": continue
            tl, tr = parse(r), parse(l); nm = names_of(tl, tr) or ["_d"]
            r32, t32 = z3_check(tl, tr, nm, 32, 1.0)
            r64, t64 = z3_check(tl, tr, nm, 64, 10.0)
            zc[("32bit/1s", r32)] += 1; zc[("64bit/10s", r64)] += 1
            row = dict(lhs=r, rhs=l, size=tot, tool=d["method"], tool_seconds=d["tool_seconds"], z3_32=r32, z3_32_s=t32, z3_64=r64, z3_64_s=t64)
            z3rows.append(row)
        print(f"true-rule sample with >= 3 products ({len(pool)} pairs equal on all sample points): tool {dict(tc)}")
        print("  z3 on the tool-proved ones:", dict(zc))
        for row in sorted(z3rows, key=lambda r: -r["z3_64_s"])[:12]:
            print(f"   {row['lhs']} == {row['rhs']}   z3 32b/1s {row['z3_32']} {row['z3_32_s']:.2f}s, 64b/10s {row['z3_64']} {row['z3_64_s']:.2f}s; tool {row['tool']} {row['tool_seconds']*1000:.1f} ms")
        with open(out.replace(".jsonl", "_true_z3.jsonl"), "w") as f:
            for row in z3rows: f.write(json.dumps(row) + "\n")
    with open(out, "w") as f:
        for r in rows: f.write(json.dumps(r) + "\n")

if __name__ == "__main__":
    a = sys.argv[1:]
    ops = "&|*-+"
    if "--ops" in a:
        i = a.index("--ops"); ops = a[i + 1]; del a[i:i + 2]
    z = 0
    if "--z3" in a:
        i = a.index("--z3"); z = int(a[i + 1]); del a[i:i + 2]
    nv, ms, w = map(int, a[:3])
    out = os.path.join(HERE, "..", "out", f"synth_v{nv}_s{ms}_w{w}_{''.join({'&':'and','|':'or','^':'xor','*':'mul','-':'sub','+':'add'}[c] for c in ops)}.jsonl")
    main(nv, ms, w, ops, z, out)
