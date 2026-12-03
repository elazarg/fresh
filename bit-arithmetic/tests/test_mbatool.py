"""Brute-force validation of the claims in NOTES.md.  Run: python test_mbatool.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import itertools
import random
from math import comb

from mbatool import (MBA, equivalent, fingerprint, generic_zero, light_sets, null_mod,
                     null_mod_bruteforce, null_mod_universal, p_add, p_const, p_deg, p_eval, p_mul)
from universal import universal_points
from zmod import _echelon_mod, _in_span

random.seed(1)


def eval_expr(expr, env, n):
    return eval(expr, {}, env) % (1 << n)


def test_parser_semantics():
    """minterm polynomial agrees with direct machine evaluation"""
    exprs2 = ["x*y", "(x&y)*(x|y) + (x&~y)*(~x&y)", "x+y-2*(x&y)", "(x^y)*(x|y) - 3*~x*y + 7",
              "(x|~y)*(x&y)*(x^y) - x", "-(x&y) + ~(x|y)*5"]
    M = MBA(["x", "y"])
    for e in exprs2:
        p = M.poly(e)
        for n in (1, 3, 5):
            for _ in range(60):
                x, y = random.randrange(1 << n), random.randrange(1 << n)
                assert p_eval(p, M.minterms([x, y], n), 1 << n) == eval_expr(e, {"x": x, "y": y}, n), e
    M3 = MBA(["x", "y", "z"])
    for e in ["(x&y|z)*(x^y^z) - (x&~z)*y", "x*y*z - (x|y|z)*(x&y&z)"]:
        p = M3.poly(e)
        for _ in range(100):
            v = [random.randrange(64) for _ in range(3)]
            assert p_eval(p, M3.minterms(v, 6), 64) == eval_expr(e, dict(zip("xyz", v)), 6)


def test_generic_identities():
    V = ["x", "y"]
    assert equivalent("x*y", "(x&y)*(x|y) + (x&~y)*(~x&y)", V)
    assert equivalent("x+y", "(x|y)+(x&y)", V)
    assert equivalent("x^y", "x+y-2*(x&y)", V)
    assert equivalent("x-y", "(x&~y)-(~x&y)", V)
    assert not equivalent("x*y", "(x&y)*(x|y)", V)
    assert equivalent("x*y*z", "((x&y)*(x|y) + (x&~y)*(~x&y))*z", ["x", "y", "z"])


def test_light_theorem_random():
    """light-test-set decision == exhaustive decision, on polynomials built to be near-null"""
    for nv, n, d in [(1, 4, 5), (2, 3, 4), (2, 4, 3), (3, 3, 3), (3, 2, 4), (2, 5, 3)]:
        mons = [e for e in itertools.product(range(d + 1), repeat=nv) if sum(e) <= d]
        agree_null = agree_non = 0
        for trial in range(150):
            # random combination with large 2-power content so that null polynomials are common
            p = {}
            for e in mons:
                if random.random() < 0.5:
                    c = random.randrange(1, 1 << n) << random.randrange(0, n)
                    p[e] = c % (1 << n)
            p = {e: c for e, c in p.items() if c}
            a, b = null_mod(p, n, nv), null_mod_bruteforce(p, n, nv)
            assert a == b, (nv, n, p)
            agree_null += a; agree_non += (not a)
        print(f"  nv={nv} n={n} deg<={d}: {agree_null} null / {agree_non} non-null, all agree")


def test_light_theorem_structured():
    """exotic null polynomials (not consequences of ring axioms + linear MBA identities)"""
    M = MBA(["x", "y"])
    q = M.poly("(x&y)*(x&~y)*(~x&y)*(~x&~y)")          # 4 disjoint terms: divisible by 2^6
    for n in range(1, 9):
        assert null_mod(q, n, M.nv) == (n <= 6), n
        if n <= 5:
            assert null_mod_bruteforce(q, n, M.nv) == (n <= 6)
    assert not generic_zero(q)
    # scaled versions: 2^(n-6) * q is null on n bits
    for n in (7, 8, 12):
        assert null_mod({e: c << (n - 6) for e, c in q.items()}, n, M.nv)
        assert not null_mod({e: c << (n - 7) for e, c in q.items()}, n, M.nv)
    # ab(a+b-3) = -(e3 + 4ab) is divisible by 8 (not 16) whenever a&b == 0
    r = M.poly("(x&~y)*(~x&y)*((x&~y)+(~x&y)-3)")
    assert null_mod(r, 3, M.nv) and null_mod_bruteforce(r, 3, M.nv) and not null_mod(r, 4, M.nv)
    # chain relation: e3*(e2+2)/64 is integer valued for three disjoint complete minterms
    M1 = MBA(["x", "y"])
    e2e3 = M1.poly("((x&~y)*(~x&y)*~(x^y)) * ((x&~y)*(~x&y) + (x&~y)*~(x^y) + (~x&y)*~(x^y) + 2)")
    assert null_mod(e2e3, 6, M1.nv) and not null_mod(e2e3, 7, M1.nv)
    assert null_mod_bruteforce(e2e3, 5, M1.nv)


def test_light_theorem_complete():
    """For given (nv, n, d): EVERY evaluation functional at an n-bit point is a Z/2^n-combination
    of evaluations at light points, on polynomials of degree <= d.  (Equivalent to the theorem
    for all polynomials of that degree at once.)"""
    for nv, n, d in [(1, 5, 6), (2, 4, 4), (2, 5, 3), (3, 3, 3), (3, 4, 2), (7, 3, 2)]:
        mons = [e for e in itertools.product(range(d + 1), repeat=nv) if sum(e) <= d]
        mod = 1 << n
        def row(vals):
            return [p_eval({e: 1}, vals, mod) for e in mons]
        light = []
        for J in light_sets(n, d):
            for cols in itertools.product(range(nv), repeat=len(J)):
                vals = [0] * nv
                for j, c in zip(J, cols):
                    vals[c] |= 1 << j
                light.append(row(vals))
        ech = _echelon_mod(light, n)
        npts = 0
        pts = itertools.product(range(nv + 1), repeat=n)
        if (nv + 1) ** n > 5000:
            allp = list(pts); pts = random.sample(allp, 5000)
        for col in pts:
            vals = [0] * nv
            for j, c in enumerate(col):
                if c:
                    vals[c - 1] |= 1 << j
            assert _in_span(ech, row(vals), n), (nv, n, d, col)
            npts += 1
        print(f"  nv={nv} n={n} d={d}: {len(light)} light points span all {npts} tested evaluations")


def test_parser_power():
    """regression (found by Codex's review): x**(x+0) used to parse as x**0"""
    M = MBA(["x", "y"])
    for bad in ["x**(x+0)", "x**y", "x**(-2)", "x**(-1)", "2**x"]:
        try:
            M.poly(bad)
        except ValueError:
            continue
        raise AssertionError(f"{bad} should be rejected")
    assert M.poly("x**0") == p_const(1, M.nv) and M.poly("(x&y)**3") == M.poly("(x&y)*(x&y)*(x&y)")
    assert equivalent("(x+y)**2", "x*x + 2*x*y + y*y", ["x", "y"])
    for e in ["(x^y)**2 - x", "(x|y)**3 + 2"]:
        p = M.poly(e)
        for _ in range(50):
            x, y = random.randrange(32), random.randrange(32)
            assert p_eval(p, M.minterms([x, y], 5), 32) == eval_expr(e, {"x": x, "y": y}, 5)


def test_nested_bitwise_arguments():
    """arithmetic subexpressions that are secretly bitwise are accepted under bitwise operators"""
    M = MBA(["x", "y"])
    assert equivalent("((x^y) + 2*(x&y) - y) | y", "x|y", ["x", "y"])
    assert equivalent("(x + y - (x&y)) & ~(-x - 1)", "x", ["x", "y"])
    assert equivalent("((x|y) - (x&y)) ^ (x+y-2*(x&y))", "0", ["x", "y"])
    for e in ["((x^y) + 2*(x&y) - y) | y", "(-(~x) - 1) & (x + y - (x|y))", "~(x + (~x&y)) ^ ((x&y)+(x^y))"]:
        p = M.poly(e)
        for _ in range(100):
            x, y = random.randrange(256), random.randrange(256)
            assert p_eval(p, M.minterms([x, y], 8), 256) == eval_expr(e, {"x": x, "y": y}, 8), e
    for bad in ["(x+y)&x", "(2*x)|y", "(x*y)^x", "(x+1)&y"]:
        try:
            M.poly(bad)
        except ValueError:
            continue
        raise AssertionError(f"{bad} should be rejected")


def test_universal_points_complete():
    """Width-independent minimal test set: for small n, EVERY evaluation at an n-bit point is a
    Z/2^n-combination of the evaluations at the C(r+d,d) universal points (reduced mod 2^n)."""
    for nv, d, widths in [(1, 6, (1, 3, 5)), (2, 4, (1, 2, 4)), (2, 6, (3,)), (3, 3, (1, 2, 3)), (3, 4, (2,)), (7, 2, (1, 2))]:
        pts, need, W = universal_points(nv, d)
        assert len(pts) == comb(nv + d, d)
        mons = [e for e in itertools.product(range(d + 1), repeat=nv) if sum(e) <= d]
        for n in widths:
            mod = 1 << n
            row = lambda vals: [p_eval({e: 1}, vals, mod) for e in mons]
            ech = _echelon_mod([row([t % mod for t in pt]) for pt in pts], n)
            allp = list(itertools.product(range(nv + 1), repeat=n))
            for col in (allp if len(allp) <= 3000 else random.sample(allp, 3000)):
                vals = [0] * nv
                for j, c in enumerate(col):
                    if c:
                        vals[c - 1] |= 1 << j
                assert _in_span(ech, row(vals), n), (nv, d, n, col)
        print(f"  nv={nv} d={d}: {len(pts)} universal points suffice at widths {widths}")
    # agreement of the three decision procedures on the structured examples
    M = MBA(["x", "y"])
    q = M.poly("(x&y)*(x&~y)*(~x&y)*(~x&~y)")
    for n in range(1, 10):
        assert null_mod_universal(q, n) == null_mod(q, n) == (n <= 6)
    r1, r2 = M.poly("x*y"), M.poly("(x&y)*(x|y) + (x&~y)*(~x&y)")
    assert fingerprint(r1, 64, M.nv, 2) == fingerprint(r2, 64, M.nv, 2)
    assert fingerprint(r1, 64, M.nv, 2) != fingerprint(M.poly("(x&y)*(x|y)"), 64, M.nv, 2)


def test_disjoint_product_valuation():
    """product of k pairwise disjoint values is divisible by 2^(k(k-1)/2); sharp"""
    for k in range(2, 6):
        best = None
        for _ in range(3000):
            n = 12
            col = [random.randrange(k + 1) for _ in range(n)]
            vals = [sum(1 << j for j in range(n) if col[j] == c) for c in range(1, k + 1)]
            pr = 1
            for v in vals:
                pr *= v
            if pr:
                v2 = (pr & -pr).bit_length() - 1
                best = v2 if best is None else min(best, v2)
        assert best == comb(k, 2), (k, best)
    # consequence: any 12 pairwise disjoint 64-bit words multiply to 0 mod 2^64
    assert comb(12, 2) >= 64 > comb(11, 2)


def test_test_set_sizes():
    for n, d in [(8, 3), (32, 3), (64, 2), (64, 3), (64, 4), (64, 6)]:
        L = light_sets(n, d)
        by = {}
        for J in L:
            by[len(J)] = by.get(len(J), 0) + 1
        print(f"  n={n} d={d}: light position sets by size {dict(sorted(by.items()))}")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            print(name)
            fn()
    print("all ok")
