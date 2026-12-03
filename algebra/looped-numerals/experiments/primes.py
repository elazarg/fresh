"""Where looped numbers vanish.   .venv/bin/python algebra/looped-numerals/experiments/primes.py [bound=200000]

1. The set D of primes at which M = 1 + 2^M is exactly zero:
       p in D  <=>  ord_p(2) = 2d, d odd, every prime factor of d in D.
   Lists D below the bound, counts it, and checks M = 0 mod p^6 for p in D and M != 0 mod p
   for the other primes below 20000.
2. T - 1 (T = 2^T): divisible by p exactly when ord_p(2) is a power of two (p divides a
   Fermat number); the exponent of p is that in 2^ord - 1.
3. One-node numbers N = c + k 2^N with c, k < 6: for which primes p < 200 is N = 0 mod p^6?
   Prediction (NOTES.md section 6): only when c = k.
"""
import os
import sys

from sympy import factorint, primerange

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from looped import System, one_plus, ord2, tower  # noqa: E402

_memo = {}


def in_D(p):
    if p not in _memo:
        e = ord2(p)
        _memo[p] = e % 4 == 2 and all(in_D(q) for q in factorint(e // 2))
    return _memo[p]


if __name__ == "__main__":
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    D = [p for p in primerange(3, bound) if in_D(p)]
    print(f"1. D below {bound}: {len(D)} primes; first ones {D[:20]}")
    for x in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
        if x <= bound:
            n_odd = len(list(primerange(3, x)))
            print(f"   below {x:>8}: {sum(p < x for p in D):>5} of {n_odd} odd primes")
    s, m = one_plus()
    for p in primerange(3, min(bound, 20000)):
        r = s.residue(m, p)
        assert (r == 0) == in_D(p)
        if r == 0:
            assert s.residue(m, p ** 6) == 0
    print("   M = 0 mod p^6 for p in D, M != 0 mod p otherwise: checked for p < 20000")

    s, t = tower()
    hits = []
    for p in primerange(3, min(bound, 200000)):
        e = ord2(p)
        if (s.residue(t, p) == 1) != (e & (e - 1) == 0):
            raise AssertionError(p)
        if e & (e - 1) == 0:
            v = 1
            while s.residue(t, p ** (v + 1)) == 1:
                v += 1
            w = 1
            while pow(2, e, p ** (w + 1)) == 1:
                w += 1
            assert v == w
            hits.append((p, v))
    print(f"2. T = 1 mod p exactly for p = {[p for p, _ in hits]} below {min(bound, 200000)} "
          f"(divisors of Fermat numbers), each to the power {sorted(set(v for _, v in hits))}")

    print("3. one-node numbers N = c + k 2^N vanishing modulo p^6 (p < 200):")
    for c in range(0, 6):
        for k in range(1, 6):
            sy = System()
            n = sy.node({0: k}, c)
            zeros = [p for p in primerange(3, 200) if sy.residue(n, p ** 6) == 0]
            if zeros:
                print(f"   c = {c}, k = {k}: {zeros}")
            assert not zeros or c == k
