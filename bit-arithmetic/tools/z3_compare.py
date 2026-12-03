"""Timing: this directory's exact checks versus an SMT solver (z3) on the same equalities.

    python z3_compare.py FILE [count] [timeout_seconds]

For the first `count` polynomial pairs of a benchmark file, at widths 8/16/32/64:
  - z3: prove lhs == rhs for bit-vectors of that width (unsat of the negation), with a timeout;
  - here: minterm normal form (one proof for all widths) and the fixed-width fingerprint.
Dataset text is parsed with ast and translated node by node; nothing is eval'ed.
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import ast, os, re, sys, time
import z3
from mbatool import MBA, p_add, p_deg, fingerprint

def to_z3(n, env, w):
    if isinstance(n, ast.Expression): return to_z3(n.body, env, w)
    if isinstance(n, ast.Name): return env[n.id]
    if isinstance(n, ast.Constant): return z3.BitVecVal(n.value, w)
    if isinstance(n, ast.UnaryOp):
        a = to_z3(n.operand, env, w)
        return ~a if isinstance(n.op, ast.Invert) else (-a if isinstance(n.op, ast.USub) else a)
    if isinstance(n, ast.BinOp):
        a, b = to_z3(n.left, env, w), to_z3(n.right, env, w)
        t = type(n.op)
        return {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b,
                ast.BitAnd: lambda: a & b, ast.BitOr: lambda: a | b, ast.BitXor: lambda: a ^ b}[t]()
    raise ValueError(type(n).__name__)

def syn_deg(n):
    """degree of the expression as written (before any cancellation)"""
    if isinstance(n, ast.Expression): return syn_deg(n.body)
    if isinstance(n, ast.Constant): return 0
    if isinstance(n, ast.Name): return 1
    if isinstance(n, ast.UnaryOp): return max(1, syn_deg(n.operand)) if isinstance(n.op, ast.Invert) else syn_deg(n.operand)
    if isinstance(n, ast.BinOp):
        a, b = syn_deg(n.left), syn_deg(n.right)
        return a + b if isinstance(n.op, ast.Mult) else max(a, b, 1 if not isinstance(n.op, (ast.Add, ast.Sub)) else 0)
    raise ValueError(type(n).__name__)

def main(path, count, timeout):
    rows = []
    for line in open(path, errors="replace"):
        line = line.strip()
        if not line or line.startswith("#"): continue
        l, r = line.split(",")[:2]
        names = sorted(set(re.findall(r"[A-Za-z_]\w*", l + " " + r)))
        M = MBA(names)
        try:
            t0 = time.perf_counter()
            p = p_add(M.poly(l), M.poly(r), -1)
            t_generic = time.perf_counter() - t0
        except ValueError:
            continue
        deg = max(syn_deg(ast.parse(l.strip(), mode='eval')), syn_deg(ast.parse(r.strip(), mode='eval')))
        if deg < 2: continue
        rows.append((l, r, names, M, p, deg, t_generic))
        if len(rows) >= count: break
    print(f"{len(rows)} polynomial pairs of degree >= 2 from {os.path.basename(path)}; z3 {z3.get_version_string()}, timeout {timeout}s")
    for w in (8, 16, 32, 64):
        solved = 0; tz = 0.0; tf = 0.0; tg = 0.0
        for l, r, names, M, p, deg, t_generic in rows:
            env = {v: z3.BitVec(v, w) for v in names}
            s = z3.Solver(); s.set("timeout", int(timeout * 1000))
            s.add(to_z3(ast.parse(l.strip(), mode="eval"), env, w) != to_z3(ast.parse(r.strip(), mode="eval"), env, w))
            t0 = time.perf_counter(); res = s.check(); dt = time.perf_counter() - t0
            tz += dt; solved += (res == z3.unsat)
            t0 = time.perf_counter()
            same = fingerprint(M.poly(l), w, M.nv, deg) == fingerprint(M.poly(r), w, M.nv, deg)
            tf += time.perf_counter() - t0; tg += t_generic
            assert same and not p
        print(f"  width {w:2}: z3 proved {solved}/{len(rows)} in {tz:7.1f}s total;  fingerprint check {len(rows)}/{len(rows)} in {tf:6.2f}s;  all-width normal form {tg:6.2f}s")

if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 20, float(sys.argv[3]) if len(sys.argv) > 3 else 10)
