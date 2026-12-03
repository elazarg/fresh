"""Markdown tables for MASKING.md from out/masking_tool*.jsonl and out/masking_solvers*.jsonl.

    python -I experiments/masking/tables.py
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "out")


def load(name):
    p = os.path.join(OUT, name)
    rows = {}
    if os.path.exists(p):
        for l in open(p):
            r = json.loads(l)
            rows[r.get("name") or (r["file"], r["solver"])] = r       # later lines win
    return rows


def fmt_tool(r):
    if r is None: return "-"
    v = r["verdict"]
    if v == "proved": return f"proved {r['tool_seconds']:.3g} s"
    if v == "different": return f"fails at width {r.get('smallest_width')} ({r['tool_seconds']:.2g} s)"
    if v == "timeout": return f"timeout {r['tool_seconds']:.0f} s"
    return v


def fmt_solver(r):
    if r is None: return "-"
    if r["result"] in ("unsat", "sat"): return f"{r['result']} {r['seconds']:.2g}"
    if r["result"] == "timeout": return f"t/o {r['timeout']:.0f}"
    return r["result"][:12]


def main():
    new, base = load("masking_tool.jsonl"), load("masking_tool_base.jsonl")
    sol = load("masking_solvers.jsonl"); merged = load("masking_solvers_merged.jsonl")
    names = list(new) or list(base)
    print("| instance | expect | before Part B | after Part B | z3 32/64/128 | bitwuzla 32/64/128 | cvc5 32/64/128 |")
    print("|---|---|---|---|---|---|---|")
    for n in names:
        cells = []
        for s in ("z3", "bitwuzla", "cvc5"):
            cells.append(" / ".join(fmt_solver(sol.get((f"{n}_w{w}.smt2", s))) for w in (32, 64, 128)))
        print(f"| {n} | {new.get(n, base.get(n, {})).get('expect', '')} | {fmt_tool(base.get(n))} | {fmt_tool(new.get(n))} | " + " | ".join(cells) + " |")
    if merged:
        print("\n| benchmark | solver | before (s) | after psi_merge (s) |")
        print("|---|---|---|---|")
        for (f, s), r in sorted(merged.items()):
            print(f"| {f} | {s} | {fmt_solver(sol.get((f, s)))} | {fmt_solver(r)} |")


if __name__ == "__main__":
    main()
