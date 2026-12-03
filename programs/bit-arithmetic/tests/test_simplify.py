"""Tests for simplify.py.   python test_simplify.py   (about 20 s on an idle machine)"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import ast, itertools, os, random, sys
from mbatool import MBA
import simplify as S
from simplify import simplify, size, show, parse, ast_to_tree, tsize, bit_table, bit_expr, verify


def ev(expr, env, mask):
    return S._eval_int(parse(expr), env) & mask

def rand_bitwise(rng, vs, depth):
    if depth == 0 or rng.random() < 0.3:
        v = rng.choice(vs)
        return v if rng.random() < 0.7 else "~" + v
    op = rng.choice("&|^")
    e = f"({rand_bitwise(rng, vs, depth - 1)}{op}{rand_bitwise(rng, vs, depth - 1)})"
    return e if rng.random() < 0.8 else "~" + e

def rand_poly(rng, vs, terms=4, deg=2):
    out = []
    for _ in range(rng.randint(1, terms)):
        fs = [rand_bitwise(rng, vs, 2) for _ in range(rng.randint(1, deg))]
        out.append(f"{rng.randint(-5, 5)}*" + "*".join(fs))
    if rng.random() < 0.4:
        out.append(str(rng.randint(-9, 9)))
    return "+".join(out)

def rand_nested(rng, vs, depth):
    if depth == 0:
        return rng.choice(vs + [str(rng.randint(1, 3))]) if rng.random() < 0.9 else "~" + rng.choice(vs)
    r = rng.random()
    a, b = rand_nested(rng, vs, depth - 1), rand_nested(rng, vs, depth - 1)
    if r < 0.15:
        return f"~({a})"
    if r < 0.25:
        return f"-({a})"
    return f"({a}{rng.choice(['+', '-', '&', '|', '^', '+', '-', '*'])}{b})"


def test_printer_roundtrip():
    rng = random.Random(1)
    for _ in range(400):
        e = rand_nested(rng, ["x", "y", "z"], 4)
        t = ast_to_tree(parse(e))
        s = show(t)
        assert tsize(ast_to_tree(parse(s))) == tsize(t), (e, s)
        env = {v: rng.getrandbits(64) for v in "xyz"}
        assert ev(e, env, 2**64 - 1) == ev(s, env, 2**64 - 1), (e, s)

def test_conjunction_basis():
    """the bit-by-bit change of basis agrees with direct substitution of the defining forms and
    is inverted by from_conj; x*y is one monomial in the conjunction basis"""
    rng = random.Random(7)
    for vs in (["x", "y"], ["x", "y", "z"], ["a", "b", "c", "d"]):
        k = len(vs)
        M = MBA(vs)
        for _ in range(8):
            P = M.poly(rand_poly(rng, vs, terms=3, deg=3))
            Q = S.to_conj(P, k)
            assert Q == S.subst(P, S._conj_forms(k)[0], M.nv)
            assert S.from_conj(Q, k) == P
    assert len(S.to_conj(MBA(["x", "y"]).poly("x*y"), 2)) == 1

def test_lin_tree_cost():
    """the cost formula used during the search is the true node count"""
    rng = random.Random(2)
    for _ in range(500):
        parts = [(rng.choice([-3, -1, -1, 1, 1, 2]), ('v', 'x')) for _ in range(rng.randint(0, 3))]
        const = rng.choice([-2, 0, 0, 3])
        tree = S.lin_tree(parts, const)
        assert tsize(tree) == S._sum_cost([(a, 1) for a, _ in parts], const), (parts, const, show(tree))
        assert size(show(tree)) == tsize(tree)

def test_bit_table_exact():
    """k = 2: the table is correct and no formula with fewer nodes exists (brute force)"""
    for k in (1, 2, 3):
        M = 1 << k
        names = ["x", "y", "z"][:k]
        for tt, (cost, tree) in bit_table(k).items():
            e = show(S._reindex(tree, names))
            assert tsize(tree) == cost
            for c in range(M):
                env = {v: -((c >> i) & 1) for i, v in enumerate(names)}
                assert (S._eval_int(parse(e), env) & 1) == (tt >> c) & 1, (e, tt)
    full = 15
    seen = {S.var_tt(0, 2): 1, S.var_tt(1, 2): 1}
    by = {1: list(seen)}
    for c in range(2, 9):
        new = set()
        for a in by.get(c - 1, []):
            new.add(full & ~a)
        for ca in range(1, c - 1):
            for a in by.get(ca, []):
                for b in by.get(c - 1 - ca, []):
                    new |= {a & b, a | b, a ^ b}
        by[c] = [t for t in new if t not in seen]
        for t in by[c]:
            seen[t] = c
    for tt, c in seen.items():
        if tt not in (0, full):
            assert bit_table(2)[tt][0] == c, (tt, c, bit_table(2)[tt])

def test_bit_expr_many_variables():
    rng = random.Random(3)
    for k in (4, 5):
        names = ["a", "b", "c", "d", "e"][:k]
        for _ in range(60):
            tt = rng.getrandbits(1 << k)
            cost, tree = bit_expr(tt, k)
            e = parse(show(S._reindex(tree, names)))
            for c in range(1 << k):
                env = {v: -((c >> i) & 1) for i, v in enumerate(names)}
                assert (S._eval_int(e, env) & 1) == (tt >> c) & 1

KNOWN = [
    ("(x^y) + 2*(x&y)", "x + y"),
    ("(x|y) + (x&y)", "x + y"),
    ("(x&y)*(x|y) + (x&~y)*(~x&y)", "x*y"),
    ("x*y + x + y + 1", "~x*~y"),
    ("-x-1", "~x"),
    ("2*(x|y) - (x^y)", "x + y"),
    ("(x|y) - (x&y)", "x^y"),
    ("x + y - 2*(x&y)", "x^y"),
    ("(x^y) - (x|~y)", "(x^y) - (x|~y)"),
    ("x - x", "0"),
    ("(x+y)*(x+y) - x*x - 2*x*y", "y*y"),
    ("((x+y)&z) + ((x+y)|z)", "x + y + z"),
    ("(x+y) - ((x+y)&z)", "(x + y)&~z"),
    ("(x - y)&~((y - x)&(2*y - 2*x))", "x - y"),
    ("(~x&(y^z))-2*(x&(y^z))-(a&t)-2 + 5*(a&t) - 5*(t&a)", None),
    # the relation-free generalisation step: x*y written out, with nested arguments
    ("((x+y)&(z*z))*((x+y)|(z*z)) + ((x+y)&~(z*z))*(~(x+y)&(z*z))", "z*z*(x + y)"),
    # ... and with one argument's complement written arithmetically (found by fingerprint, then proved)
    ("((-x)&(y*y)) + ((x - 1)&(y*y))", "y*y"),
    ("(x&1) + (x|1)", "x + 1"),
    ("14*~(x|(y|(z|t)))", "14*~(x|y|z|t)"),
    ("-2*(x|~y)-1*(x&~y)", "-2*~y - (x&y) - x"),
]

def test_known():
    for e, want in KNOWN:
        r = simplify(e)
        assert r['verified'] in ('minterm', 'nested', 'automaton') or r['output'] == e, (e, r)
        if want is not None:
            assert r['size_out'] <= size(want), (e, r['output'], want)

def test_canonical_output():
    """equal polynomial MBAs get the same output string, whatever the input syntax"""
    groups = [["x + y", "(x^y) + 2*(x&y)", "(x|y) + (x&y)", "2*(x|y) - (x^y)", "y - ~x - 1"],
              ["x*y", "(x&y)*(x|y) + (x&~y)*(~x&y)", "y*x + 0"],
              ["(x&y) + z*z", "z*z + x - (x&~y)"]]
    for g in groups:
        outs = {simplify(e)['output'] for e in g}
        assert len(outs) == 1, outs

def test_random_polynomial():
    rng = random.Random(4)
    for it in range(250):
        vs = ["x", "y", "z"][:rng.choice([2, 2, 3])]
        e = rand_poly(rng, vs)
        r = simplify(e)
        assert r['verified'] in ('minterm', 'identity'), (e, r)
        assert r['size_out'] <= r['size_in']
        M = MBA(vs)
        assert M.poly(e) == M.poly(r['output']), (e, r)
        for _ in range(3):
            env = {v: rng.getrandbits(64) for v in vs}
            assert ev(e, env, 2**64 - 1) == ev(r['output'], env, 2**64 - 1), (e, r)

def test_random_nested():
    """nested inputs: whatever is reported agrees with the input on all 5-bit values of 2 variables
    (exhaustive) and on random 64-bit values; an end-to-end unproved result is labelled as such"""
    rng = random.Random(5)
    kinds = {}
    for it in range(60):
        vs = ["x", "y"]
        e = rand_nested(rng, vs, 3)
        try:
            r = simplify(e)
        except ValueError:
            continue
        kinds[r['verified']] = kinds.get(r['verified'], 0) + 1
        assert r['size_out'] <= r['size_in']
        ti, to = parse(e), parse(r['output'])
        for x in range(32):
            for y in range(32):
                env = {"x": x, "y": y}
                assert (S._eval_int(ti, env) - S._eval_int(to, env)) & 31 == 0, (e, r, env)
        for _ in range(3):
            env = {v: rng.getrandbits(64) for v in vs}
            assert ev(e, env, 2**64 - 1) == ev(r['output'], env, 2**64 - 1), (e, r)
    return kinds

def test_oracle_table():
    """every entry is correct, its recorded size is its node count, and the sizes are minimal:
    compared with a brute-force enumeration of ALL trees of the grammar up to 5 nodes (k = 2)"""
    from mbatool import NotBitwise
    for k in (1, 2, 3):
        names = [f"v{i}" for i in range(k)]
        M = MBA(names)
        for key, (sz, tree) in S.oracle(k).items():
            assert tsize(tree) == sz
            if sz <= 6:
                assert frozenset(M.poly(show(S._reindex(tree, names))).items()) == key
    names = ["v0", "v1"]
    M = MBA(names)
    table = S.oracle(2)
    leaves = [('v', 'v0'), ('v', 'v1'), ('c', 0)] + [('c', c) for c in S.ORACLE_CONSTS]
    by = {1: leaves}
    for sz in range(2, 6):
        cur = [(u, t) for t in by[sz - 1] for u in ('~', 'neg') if not (u == 'neg' and t[0] == 'c')]
        for sa in range(1, sz - 1):
            for a in by[sa]:
                for b in by[sz - 1 - sa]:
                    cur += [(op, a, b) for op in '+-*&|^']
        by[sz] = cur
    best = {}
    for sz in range(1, 6):
        for t in by[sz]:
            try:
                key = frozenset(M.poly(show(t)).items())
            except NotBitwise:
                continue
            best.setdefault(key, tsize(t))
            best[key] = min(best[key], tsize(t))
    for key, sz in best.items():
        assert key in table and table[key][0] == sz, (sz, table.get(key))
    return f"{len(best)} classes among {sum(len(v) for v in by.values())} trees checked against brute force"

def test_verify_rejects():
    assert verify("x + y", "x | y") is None
    assert verify("(x+y)&z", "x&z") is None
    assert verify("(x+y)&z", "(y+x)&z") in ('nested', 'automaton')
    assert verify("x*y", "(x&y)*(x|y) + (x&~y)*(~x&y)") == 'minterm'


if __name__ == "__main__":
    import time
    for name, f in sorted(globals().items()):
        if name.startswith("test_"):
            t0 = time.time()
            out = f()
            print(f"ok  {name}  ({time.time() - t0:.1f}s)" + (f"  {out}" if out else ""))
