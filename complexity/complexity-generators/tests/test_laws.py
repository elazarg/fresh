"""Checks of the calculus in lib/gen.py.

1. Enumeration: for every constructor, listing the cases gives as many distinct cases as size() says.
2. Identities between generators (each is the skeleton of a way to organise a computation):
   equal numbers of cases on a grid of small parameters.
3. The rewriting of `name A` (function expand) keeps the measure.
4. Inequalities with a reason: an explicit way to send cases of the smaller generator to
   different cases of the larger one.
5. Stirling form of the standard entropies.

Run:  .venv/bin/python -B complexity/complexity-generators/tests/test_laws.py      (about 5 s)
"""
import itertools
import math
import os
import sys

import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from gen import (Any, Both, Copies, Each, Either, Forget, Fun, Inj, Known, Lev, One, Order, Sub,
                 approx, expand, h, log2, name, per, visit)


def same(a, b):
    assert sp.nsimplify(a.size() - b.size()) == 0, (str(a), str(b), a.size(), b.size())


def check_enumeration():
    samples = [One(5), One(2) + One(3), One(2) * One(3), One(3) ** 3, Fun(3, 4), Fun(One(2) + One(1), 2),
               Sub(5), Sub(6, 2), Sub(One(2) * One(3), 3), Order(4), Order(One(2) + One(2)), Inj(2, 5),
               Each(1, 5, lambda k: One(k)), Any(0, 4, lambda k: Sub(4, k)), Lev(One(8)),
               Sub(Sub(One(4), 2))]
    for g in samples:
        cases = list(g.elements())
        assert len(cases) == g.count() == len(set(cases)), str(g)
    print(f"1  enumeration agrees with size() for {len(samples)} generators")


def check_identities():
    n_checked = 0
    for a, b, c in itertools.product(range(1, 5), repeat=3):
        A, B, C = One(a), One(b), One(c)
        pairs = [
            (Sub(A + B), Sub(A) * Sub(B)),                       # I1 split the ground set
            (Fun(A + B, C), Fun(A, C) * Fun(B, C)),              # I2 split the arguments
            (Fun(A * B, C), Fun(A, Fun(B, C))),                  # I3 tabulate one argument
            (Fun(A, B * C), Fun(A, B) * Fun(A, C)),              # I4 split the value
            (Sub(A), Fun(A, 2)),                                 # I5 a subset is a yes/no for each
            (Sub(A), Any(0, a, lambda k: Sub(A, k))),            # I5' ... or a size and a set of that size
            (Order(A + B), Sub(A + B, a) * Order(A) * Order(B)),  # I7 merge / split around a pivot
            (Order(A), Each(1, a, lambda k: One(k))),            # I6 insert one at a time
            (Sub(Lev(One(2 ** a))), One(2 ** a)),                # I10 a case is the set of its 'yes' answers
            (Lev(A * B), Lev(A) + Lev(B)),                       # questions of independent parts add
            (Lev(Sub(A)), A),                                    # one question per element
        ]
        if a <= c:
            pairs.append((Inj(A, C), Sub(C, a) * Order(A)))      # I9 choose, then arrange
        for k in range(0, a + b + 1):                            # I8 Vandermonde
            pairs.append((Sub(A + B, k), Any(max(0, k - b), min(a, k), lambda j, k=k: Sub(A, j) * Sub(B, k - j), var="j")))
        for lhs, rhs in pairs:
            same(lhs, rhs)
            n_checked += 1
    # binary trees with n nodes: n of 2n+1 marks on a circle, forgetting the 2n+1 rotations
    cat = lambda n: math.comb(2 * n, n) // (n + 1)
    for n in range(1, 12):
        assert Forget(Sub(One(2 * n + 1), n), One(2 * n + 1)).size() == cat(n)
        n_checked += 1
    print(f"2  {n_checked} instances of the identities between generators")


def check_expand():
    n_checked = 0
    samples = [Sub(7, 3), Sub(9), Fun(4, 5), Order(6) / (Order(2) * Order(4)), One(3) + One(5),
               (One(3) + One(5)) + One(8), Each(1, 7, lambda k: One(k)), Inj(3, 9), Copies(Sub(5, 2), 4),
               One(6) * Sub(4), Fun(3, One(2) + One(5)), Order(One(3) + One(4)), Lev(One(64))]
    for g in samples:
        d = expand(g)
        assert abs(d.value() - float(sp.N(log2(g.size())))) < 1e-9, (str(g), str(d))
        n_checked += 1
    # the entropy law in general form: name(A + B) = h(p) + p name A + (1 - p) name B
    for a, b in itertools.product(range(1, 9), repeat=2):
        p = sp.Rational(a, a + b)
        assert abs(float(h(p) + p * log2(a) + (1 - p) * log2(b)) - math.log2(a + b)) < 1e-12
    # bridges between the two demands
    for a in range(1, 8):
        assert name(Sub(a)).measure() == visit(One(a)).measure()
        assert sp.simplify(name(One(2 ** a)).measure() - visit(Lev(One(2 ** a))).measure()) == 0
        assert sp.simplify(per(One(a), name(One(8))).measure() - name(Fun(a, 8)).measure()) == 0
    print(f"3  expand keeps the measure on {n_checked} generators; entropy law; name Sub A = visit A; "
          "name A = visit Lev A")


def check_injections():
    """Each line: (smaller, larger, reason).  Checked as numbers on a grid; the reasons are the content."""
    count = 0
    for n in range(1, 13):
        for k in range(1, n + 1):
            N, K = One(n), One(k)
            rows = [
                (Order(K), Fun(K, K), "an order is a function 'who comes i-th'"),
                (Inj(K, N), Fun(K, N), "different choices are in particular choices"),
                (Sub(N, k), Sub(N), "k of them is a subset"),
                (Sub(N), One(n + 1) * Sub(N, n // 2), "a subset is a size and a set of that size; the middle size has most"),
            ]
            if n % k == 0:
                rows.append((Fun(K, One(n // k)), Sub(N, k), "one from each of k equal blocks"))
            for small, large, _ in rows:
                assert small.size() <= large.size(), (str(small), str(large))
                count += 1
            # C(n,k) <= n^k / k!   as  Sub_k x Ord_k = Inj  and  Inj <= Fun
            assert Sub(N, k).size() * Order(K).size() == Inj(K, N).size() <= Fun(K, N).size()
    print(f"4  {count} instances of inequalities that come with a map (order -> function, "
          "block choice -> subset, ...)")


def check_stirling():
    n, a = sp.symbols("n a", positive=True)
    # k of n with k = a n:   n h(a) - (1/2) log2(2 pi a (1-a) n)
    target = n * h(a) - log2(2 * sp.pi * a * (1 - a) * n) / 2
    diff = sp.simplify(sp.expand_log(approx(Sub(One(n), a * n)) - target, force=True))
    assert diff == 0, diff
    for nn, kk in ((100, 30), (1000, 500), (4000, 37)):
        exact = float(sp.N(Sub(nn, kk).bits(), 30))
        est = float(approx(Sub(One(n), a * n)).subs({n: nn, a: sp.Rational(kk, nn)}))
        assert abs(exact - est) < 0.2 / min(kk, nn - kk) + 1e-9, (nn, kk, exact, est)
    # an order of n:  n log2 n - n log2 e + (1/2) log2(2 pi n)
    for nn in (10, 100, 1000):
        assert 0 < float(sp.N(Order(nn).bits() - approx(Order(One(n))).subs(n, nn), 30)) < 0.13 / nn
    print("5  Stirling forms: k of n is n h(k/n) - (1/2) log2(2 pi (k/n)(1 - k/n) n) + small; an order of n")


if __name__ == "__main__":
    check_enumeration()
    check_identities()
    check_expand()
    check_injections()
    check_stirling()
    print("ALL PASS")
