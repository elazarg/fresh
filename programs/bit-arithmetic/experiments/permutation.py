"""Rivest-type criterion for polynomial MBA.

Theorem C.  Let P be an integer polynomial in the free minterms of k variables.  The map
x_v -> P(x_1..x_k) is a bijection of Z/2^n for every choice of the other variables, for all n >= 2
(equivalently for n = 2), iff the following parity conditions hold.  Write c' for the colour c with
the v-bit flipped, e_c for the unit vector of colour c (e_0 = 0), d_c for d/dt_c (d_0 = 0):
  (i)  P(e_c') - P(e_c) is odd                         for every colour c;
  (ii) (d_c' - d_c) P evaluated at e_c0 is odd         for all colours c0, c.
For k = 1 this is Rivest's criterion for permutation polynomials mod 2^n.
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import itertools, random
from mbatool import MBA, p_eval

def p_diff(p, i):
    out = {}
    for m, c in p.items():
        if m[i]:
            mm = list(m); mm[i] -= 1
            out[tuple(mm)] = out.get(tuple(mm), 0) + c * m[i]
    return out

def is_permutation_in(p, k, v):
    """criterion; colours are 0..2^k-1, free variable index = colour-1, bit v of the colour = variable v"""
    M = 1 << k; nv = M - 1
    def unit(c):
        e = [0] * nv
        if c: e[c - 1] = 1
        return e
    def d(c):
        return p_diff(p, c - 1) if c else {}
    for c in range(M):
        c2 = c ^ (1 << v)
        if (p_eval(p, unit(c2)) - p_eval(p, unit(c))) % 2 == 0:
            return False
        dc, dc2 = d(c), d(c2)
        for c0 in range(M):
            if (p_eval(dc2, unit(c0)) - p_eval(dc, unit(c0))) % 2 == 0:
                return False
    return True

def brute(p, mba, v, n):
    mod = 1 << n
    others = [i for i in range(mba.k) if i != v]
    for rest in itertools.product(range(mod), repeat=len(others)):
        seen = set()
        for x in range(mod):
            xs = [0] * mba.k
            xs[v] = x
            for i, r in zip(others, rest): xs[i] = r
            seen.add(p_eval(p, mba.minterms(xs, n), mod))
        if len(seen) != mod:
            return False
    return True

if __name__ == "__main__":
    random.seed(7)
    # k = 1: Rivest
    m1 = MBA(["x"])
    for trial in range(300):
        coeffs = [random.randrange(8) for _ in range(6)]
        p = {(i,): c for i, c in enumerate(coeffs) if c}
        a = coeffs
        rivest = a[1] % 2 == 1 and (a[2] + a[4]) % 2 == 0 and (a[3] + a[5]) % 2 == 0
        assert is_permutation_in(p, 1, 0) == rivest == brute(p, m1, 0, 3)
    # k = 2
    m2 = MBA(["x", "y"])
    mons = [e for e in itertools.product(range(4), repeat=3) if sum(e) <= 3]
    stats = [0, 0]
    for trial in range(1500):
        p = {e: random.randrange(1, 8) for e in mons if random.random() < 0.25}
        # bias towards permutations: start from x = t1 + t3 and add even noise half of the time
        if trial % 2:
            p = {e: 2 * c for e, c in p.items()}
            for e in [(1, 0, 0), (0, 0, 1)]:
                p[e] = p.get(e, 0) + 1
            if trial % 4 == 1:      # odd but structured perturbation
                extra = m2.poly(random.choice(["(x&y)*(x|y)*2 + y", "y*y + (x^y)*(x^y)", "(x|y)*(x|y)-(x&y)", "x*y"]))
                for e, c in extra.items(): p[e] = p.get(e, 0) + c
        for v in (0, 1):
            crit = is_permutation_in(p, 2, v)
            for n in (2, 3, 4):
                assert crit == brute(p, m2, v, n), (p, v, n)
            stats[crit] += 1
    print("k=2: criterion == brute force on n=2,3,4;  non-perm / perm cases:", stats)
    # examples
    for e in ["x + 2*(x&y)*(x|y)", "x + (x&y)", "x ^ y", "x + y*y", "x*(2*y+1)", "x + 2*x*x + (y&x)*(y|x)*4", "(x|y) - (~x&y) + 6*x*y"]:
        print(f"  {e:34s} permutation in x at every width: {is_permutation_in(m2.poly(e), 2, 0)}")
