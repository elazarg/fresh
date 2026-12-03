"""Familiar costs written as demands on generators, each checked against a count made here.

Every row gives the usual number, the generator that produces it, and what was counted to check
the row (by running the procedure, or by listing the cases).  'exact' means equal for every size
tried; otherwise the relation is stated.

Run:  .venv/bin/python -B complexity/complexity-generators/experiments/readings.py      (about 15 s)
"""
import itertools
import math
import os
import sys
from fractions import Fraction
from functools import lru_cache

import numpy as np
import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from gen import Any, Each, Forget, Fun, Inj, Known, Lev, One, Order, Sub, h, name, per, visit

n_, k_, m_, B_, M_, u_ = sp.symbols("n k m B M u", positive=True)
ROWS = []


def row(number, generator, relation, checked):
    ROWS.append((number, str(generator), relation, checked))


def cases(g):
    """Number of cases as a float, for generators whose size involves logarithms."""
    return float(sp.N(g.size(), 30))


def clog2(x):
    return (x - 1).bit_length()          # ceil(log2 x) for integers x >= 1


# ------------------------------------------------------------------ names
def binary_search():
    for n in range(1, 400):
        worst = 0
        for gap in range(n + 1):
            lo, hi, c = 0, n, 0
            while lo < hi:
                mid = (lo + hi) // 2
                c += 1
                if mid < gap:
                    lo = mid + 1
                else:
                    hi = mid
            worst = max(worst, c)
        assert worst == clog2(n + 1)
    row("ceil(log2(n+1))  search among n sorted keys", name(One(n_ + 1)), "exact, rounded up",
        "binary search run on all gaps, n < 400")


def sorts():
    def insertion_binary(p):
        out, c = [], 0
        for x in p:
            lo, hi = 0, len(out)
            while lo < hi:
                mid = (lo + hi) // 2
                c += 1
                if out[mid] < x:
                    lo = mid + 1
                else:
                    hi = mid
            out.insert(lo, x)
        return c

    def merge_sort(p):
        if len(p) <= 1:
            return list(p), 0
        half = (len(p) + 1) // 2
        a, ca = merge_sort(p[:half])
        b, cb = merge_sort(p[half:])
        out, i, j, c = [], 0, 0, ca + cb
        while i < len(a) and j < len(b):
            c += 1
            if a[i] < b[j]:
                out.append(a[i]); i += 1
            else:
                out.append(b[j]); j += 1
        return out + a[i:] + b[j:], c

    def insertion_linear(p):
        out, c = [], 0
        for x in p:
            i = len(out)
            while i > 0:
                c += 1
                if out[i - 1] < x:
                    break
                i -= 1
            out.insert(i, x)
        return c

    def quick(p):
        if len(p) <= 1:
            return 0
        return len(p) - 1 + quick([x for x in p[1:] if x < p[0]]) + quick([x for x in p[1:] if x > p[0]])

    for n in range(1, 9):
        perms = list(itertools.permutations(range(n)))
        rounded = sum(clog2(k) for k in range(1, n + 1))
        assert max(insertion_binary(p) for p in perms) == rounded
        assert max(merge_sort(p)[1] for p in perms) == rounded
        assert max(insertion_linear(p) for p in perms) == math.comb(n, 2)
        harmonic = sum(Fraction(1, k) for k in range(1, n + 1))
        assert Fraction(sum(quick(p) for p in perms), len(perms)) == 2 * (n + 1) * harmonic - 4 * n
        assert rounded >= clog2(math.factorial(n))
    row("sum_{k<=n} ceil(log2 k)  binary insertion, worst case", name(Each(1, n_, lambda k: One(k))),
        "exact, each factor rounded up", "all orders, n <= 8")
    row("the same sum  top-down merge sort, worst case", name(Each(1, n_, lambda k: One(k))),
        "exact, each factor rounded up", "all orders, n <= 8")
    row("n(n-1)/2  insertion sort, worst case", visit(Sub(One(n_), 2)), "exact", "all orders, n <= 8")

    # the merge tree factorises an order of n; the waste of merge sort sits in the factors
    def merges(n):
        if n <= 1:
            return []
        half = (n + 1) // 2
        return [n] + merges(half) + merges(n - half)

    for n in range(1, 200):
        ms = merges(n)
        assert math.prod(math.comb(m, m // 2) for m in ms) == math.factorial(n)
        assert sum(m - 1 for m in ms) == sum(clog2(k) for k in range(1, n + 1))
    n = 1 << 16
    waste = sum(m - 1 - math.log2(math.comb(m, m // 2)) for m in merges(n)) / n
    assert abs(waste - (1 / math.log(2) - 1)) < 1e-3
    row("log2 n! = sum over merges of log2 C(m, m/2)", "Ord [n]  =  Each_{merges} Sub_{m/2} [m]",
        "exact (n < 200)", f"merge sort spends m-1 where the factor holds log2 C(m,m/2): {waste:.4f} n wasted in all")

    # average of quicksort: every comparison is a question; an even question is worth one answer
    u = sp.Symbol("u", positive=True)
    plain = sp.integrate(h(u), (u, 0, 1))
    med3 = sp.integrate(6 * u * (1 - u) * h(u), (u, 0, 1))
    assert sp.simplify(plain - 1 / (2 * sp.log(2))) == 0 and sp.simplify(med3 - 7 / (12 * sp.log(2))) == 0
    row("2(n+1)H_n - 4n  quicksort, average", "name Ord [n] / (mean of h(split))",
        "exact count; leading term matches",
        f"all orders, n <= 8; mean of h is 1/(2 ln 2) = {1 / (2 * math.log(2)):.4f}, with median of three 7/(12 ln 2) = {7 / (12 * math.log(2)):.4f}")


def waste_identity():
    """For any procedure that sorts by comparisons: (mean number of comparisons) - log2 n! equals the
    mean, over inputs, of the sum of (1 - h(p)) over the comparisons made, where p is the fraction of
    the still possible orders that answer 'yes'.  Checked on three procedures."""
    def by_insertion(n, less):
        out = []
        for x in range(n):
            lo, hi = 0, len(out)
            while lo < hi:
                mid = (lo + hi) // 2
                if less(out[mid], x):
                    lo = mid + 1
                else:
                    hi = mid
            out.insert(lo, x)

    def by_merging(n, less):
        def rec(items):
            if len(items) <= 1:
                return items
            half = (len(items) + 1) // 2
            a, b, out = rec(items[:half]), rec(items[half:]), []
            while a and b:
                out.append(a.pop(0) if less(a[0], b[0]) else b.pop(0))
            return out + a + b
        rec(list(range(n)))

    def by_pivot(n, less):
        def rec(items):
            if len(items) > 1:
                small = [x for x in items[1:] if less(x, items[0])]
                rec(small)
                rec([x for x in items[1:] if x not in small])
        rec(list(range(n)))

    results = []
    for label, proc in (("binary insertion", by_insertion), ("merge", by_merging), ("first-item pivot", by_pivot)):
        for n in (5, 7):
            nodes = {}                                   # history -> [inputs reaching it, of which 'yes']
            perms = list(itertools.permutations(range(n)))
            for perm in perms:
                history = []

                def less(a, b, perm=perm, history=history):
                    ans = perm[a] < perm[b]
                    node = nodes.setdefault((tuple(history), a, b), [0, 0])
                    node[0] += 1
                    node[1] += ans
                    history.append((a, b, ans))
                    return ans

                proc(n, less)
            total = len(perms)
            mean = sum(c for c, _ in nodes.values()) / total
            ent = lambda q: 0.0 if q in (0, 1) else -q * math.log2(q) - (1 - q) * math.log2(1 - q)
            waste = sum(c * (1 - ent(y / c)) for c, y in nodes.values()) / total
            assert abs(mean - math.log2(total) - waste) < 1e-9
            if n == 7:
                results.append(f"{label} {mean:.3f}")
    row("(mean comparisons) - log2 n!  for any comparison sort", "sum over the questions asked of (1 - h(split))",
        "exact identity", f"three procedures, n = 5 and 7; at n = 7, log2 7! = {math.log2(5040):.3f}: " + ", ".join(results))


def merge_and_multisets():
    def merge_count(pattern):                       # pattern: which list each output comes from
        a = [i for i, s in enumerate(pattern) if s == 0]
        b = [i for i, s in enumerate(pattern) if s == 1]
        i = j = c = 0
        while i < len(a) and j < len(b):
            c += 1
            if a[i] < b[j]:
                i += 1
            else:
                j += 1
        return c

    for m, n in itertools.product(range(1, 6), repeat=2):
        patterns = [tuple(1 if i in s else 0 for i in range(m + n)) for s in itertools.combinations(range(m + n), n)]
        assert len(patterns) == Sub(m + n, m).count()
        assert max(merge_count(p) for p in patterns) == m + n - 1 >= clog2(len(patterns))
    row("log2 C(m+n, m)  merging m with n", name(Sub(One(m_ + n_), m_)), "lower bound; the plain merge spends m+n-1",
        "all interleavings, m, n <= 5")
    for mult in ((2, 2, 1), (3, 1, 1, 2), (4, 4)):
        word = [i for i, c in enumerate(mult) for _ in range(c)]
        g = Order(sum(mult))
        for c in mult:
            g = g / Order(c)
        assert len(set(itertools.permutations(word))) == g.size()
    mult = (300, 200, 500)
    g = Order(1000) / (Order(300) * Order(200) * Order(500))
    entropy = -sum(c / 1000 * math.log2(c / 1000) for c in mult)
    exact = float(sp.N(g.bits(), 20))
    assert 0 < 1000 * entropy - exact < 2 * math.log2(1000)
    row("n H(m_1/n, ..., m_r/n)  sorting n keys with repeats", "name (Ord [n] / (Ord [m_1] x ... x Ord [m_r]))",
        "leading term; exact count of arrangements", f"listed for three small cases; (300,200,500): {exact:.1f} against {1000 * entropy:.1f}")


def heaps_and_trees():
    def sizes(n):                                   # subtree sizes of the array heap on n nodes
        s = [1] * (n + 1)
        for v in range(n, 1, -1):
            s[v // 2] += s[v]
        return s[1:]

    for n in range(1, 10):
        heaps = sum(all(p[v - 1] > p[v // 2 - 1] for v in range(2, n + 1)) for p in itertools.permutations(range(n)))
        assert heaps * math.prod(sizes(n)) == math.factorial(n)
    d = 40
    const = sum(2.0 ** -j * math.log2(2 ** j - 1) for j in range(1, d + 1))
    assert abs(const - 1.3644) < 1e-4
    row("1.3644 n  building a heap, lower bound", "name Each_{nodes v} [size of the subtree of v]",
        "exact count of heaps; constant computed", "heaps listed, n <= 9: n!/prod(sizes); sum_j 2^-j log2(2^j - 1) = 1.3644")
    row("log2 n! - 1.3644 n  emptying a heap", "name (Ord [n] / Each_v [s_v])", "same count", "as above")

    @lru_cache(None)
    def trees(n):
        return 1 if n == 0 else sum(trees(i) * trees(n - 1 - i) for i in range(n))

    for n in range(1, 15):
        assert Forget(Sub(2 * n + 1, n), One(2 * n + 1)).size() == trees(n)
    row("2n - (3/2) log2 n  bits for a binary tree with n nodes", name(Forget(Sub(One(2 * n_ + 1), n_), One(2 * n_ + 1))),
        "exact", "trees counted by recursion, n < 15 (n marks among 2n+1 on a circle, rotations forgotten)")


def rates():
    # coin weighing: counts (a, hv, lt, g) = coins that may be heavy or light / only heavy / only light / good
    @lru_cache(None)
    def solvable(a, hv, lt, g, k):
        if 2 * a + hv + lt <= 1:
            return True
        if k == 0 or 2 * a + hv + lt > 3 ** k:
            return False
        for a1 in range(a + 1):
            for a2 in range(a - a1 + 1):
                for h1 in range(hv + 1):
                    for h2 in range(hv - h1 + 1):
                        for l1 in range(lt + 1):
                            for l2 in range(lt - l1 + 1):
                                left, right = a1 + h1 + l1, a2 + h2 + l2
                                if left + right == 0:
                                    continue
                                pad = abs(left - right)          # good coins fill the lighter pan
                                if pad > g:
                                    continue
                                rest_good = g + (a - a1 - a2) + (hv - h1 - h2) + (lt - l1 - l2)
                                if (solvable(0, a1 + h1, a2 + l2, rest_good + h2 + l1, k - 1)
                                        and solvable(0, a2 + h2, a1 + l1, rest_good + h1 + l2, k - 1)
                                        and solvable(a - a1 - a2, hv - h1 - h2, lt - l1 - l2,
                                                     g + a1 + a2 + h1 + h2 + l1 + l2, k - 1)):
                                    return True
        return False

    best = []
    for k in (1, 2, 3):
        most = max(n for n in range(0, 3 ** k) if solvable(n, 0, 0, 0, k))
        assert most == (3 ** k - 3) // 2 and (3 ** k) // 2 == most + 1
        assert solvable(most + 1, 0, 0, 1, k)             # one extra coin known to be good closes the gap
        best.append(most)
    row("log3(2n)  weighings for one odd coin among n", name(One(n_) * One(2)) / name(One(3)),
        "bound; one coin short at every size", f"search over all weighing plans: {best} coins for 1, 2, 3 weighings, bound allows {[3 ** k // 2 for k in (1, 2, 3)]}")

    # Euclid: the worst case is the rate of [N] against words with no two adjacent ones
    words = lambda k: sum(1 for w in itertools.product((0, 1), repeat=k) if all(not (x and y) for x, y in zip(w, w[1:])))
    count = [words(k) for k in range(0, 16)]

    def steps(a, b):
        c = 0
        while b:
            a, b, c = b, a % b, c + 1
        return c

    worst = 0
    for N in range(2, 500):
        worst = max(worst, max(steps(N, b) for b in range(1, N)))
        assert worst == max(k for k in range(16) if count[k] <= N)
    row("log_phi N  Euclid's algorithm, worst case", "name [N] / name (a symbol of the words with no two ones adjacent)",
        "exact: the largest k with (number of such words of length k) <= N", "all pairs below 500")

    # sorting with blocks: orders of n records, known up to the order inside each block,
    # against the choice of where B incoming records fall among M
    n, M, B = 10 ** 9, 10 ** 6, 10 ** 3
    target = Order(n) / (Order(B) ** (n // B))
    counting = float(sp.N(target.bits(stirling=True) / Sub(M, B).bits(stirling=True), 20))
    usual = n / B * math.log(n / B) / math.log(M / B)
    assert 0.5 < counting / usual < 1.5
    row("(n/B) log_{M/B}(n/B)  block transfers to sort", "name (Ord [n] / (Ord [B])^(n/B)) / name Sub_B [M]",
        "the counting bound itself; same order", f"n=1e9, M=1e6, B=1e3: {counting:.3g} against {usual:.3g}")
    row("log_B n  probes in a tree with B-way nodes", name(One(n_)) / name(One(B_)), "by definition", "-")


def levels():
    def depth(w):                                   # search that halves the length of the name
        return 0 if w <= 1 else 1 + depth(w // 2)

    for j in range(0, 12):
        w = 2 ** j
        assert depth(w) == j and abs(float(sp.N(Lev(Lev(One(2) ** w)).size())) - j) < 1e-12
    row("log2 log2 u  search by halving the name", name(Lev(One(u_))), "exact for names of 2^j bits",
        "recursion depth, j < 12")
    tower, count = 1, 0
    for expected in range(1, 6):
        tower, count = 2 ** tower, count + 1          # 2, 4, 16, 65536, 2^65536
        g, times = Fun(tower.bit_length() - 1, 2), 0   # [2]^(log2 tower) = tower cases
        size = sp.Integer(tower)
        while size > 1:
            size, times = sp.log(size, 2), times + 1
            size = sp.nsimplify(size)
        assert times == expected
    row("log* n", "how many times Lev can be applied before one case is left", "exact on 2, 4, 16, 65536, 2^65536", "-")


# ------------------------------------------------------------------ visits
def visits():
    def hanoi(n):
        return 0 if n == 0 else 2 * hanoi(n - 1) + 1

    for n in range(0, 16):
        assert hanoi(n) == Sub(n).size() - 1
    row("2^n - 1  moves of the tower puzzle", "visit Sub [n], less the empty set", "exact", "n < 16")

    for n in range(3, 13):
        trans = sum(1 for size in range(2, n) for s in itertools.combinations(range(n - 1), size)
                    for j in s for i in s if i != j) if n <= 10 else None
        formula = (Inj(2, n - 1) * Sub(n - 3)).size()
        assert formula == (n - 1) * (n - 2) * 2 ** (n - 3)
        assert trans is None or trans == formula
    row("(n-1)(n-2) 2^(n-3)  steps of the subset method for tours", visit(Inj(2, One(n_ - 1)) * Sub(One(n_ - 3))),
        "exact", "transitions listed, n <= 10: an end, the one before it, and any set of the others")

    for n in range(1, 13):
        f = list(range(1 << n))
        adds = 0
        for i in range(n):
            for s in range(1 << n):
                if s >> i & 1:
                    f[s] += f[s ^ (1 << i)]
                    adds += 1
        assert adds == (One(n) * Sub(n - 1)).size()
        if n <= 6:
            assert all(f[s] == sum(t for t in range(1 << n) if t & s == t) for s in range(1 << n))
    row("n 2^(n-1)  additions to sum over all subsets", visit(One(n_) * Sub(One(n_ - 1))), "exact",
        "loop counted and result checked: an element and a set of the others")

    # recursions: a branch for every level of the name
    def karatsuba(x, y, bits):
        if bits == 1:
            return x * y, 1
        hb = bits // 2
        x1, x0, y1, y0 = x >> hb, x & ((1 << hb) - 1), y >> hb, y & ((1 << hb) - 1)
        a, ca = karatsuba(x1, y1, hb)
        b, cb = karatsuba(x0, y0, hb)
        s1, s2 = x1 + x0, y1 + y0                   # may carry one bit; multiply the carries directly
        c1, c2 = s1 >> hb, s2 >> hb
        t1, t2 = s1 & ((1 << hb) - 1), s2 & ((1 << hb) - 1)
        mid, cm = karatsuba(t1, t2, hb)
        mid += ((c1 * t2 + c2 * t1) << hb) + ((c1 * c2) << (2 * hb))
        return (a << bits) + ((mid - a - b) << hb) + b, ca + cb + cm

    rng = np.random.default_rng(1)
    for j in range(0, 7):
        bits = 2 ** j
        x, y = (int(rng.integers(0, 2 ** min(bits, 62))) for _ in range(2))
        prod, count = karatsuba(x, y, bits)
        assert prod == x * y and count == 3 ** j and abs(cases(Fun(Lev(One(bits)), 3)) / count - 1) < 1e-12

    def strassen(A, Bm):
        n = len(A)
        if n == 1:
            return [[A[0][0] * Bm[0][0]]], 1
        hn = n // 2
        q = lambda X, r, c: [row[c * hn:(c + 1) * hn] for row in X[r * hn:(r + 1) * hn]]
        add = lambda X, Y: [[a + b for a, b in zip(r, s)] for r, s in zip(X, Y)]
        sub = lambda X, Y: [[a - b for a, b in zip(r, s)] for r, s in zip(X, Y)]
        a11, a12, a21, a22 = q(A, 0, 0), q(A, 0, 1), q(A, 1, 0), q(A, 1, 1)
        b11, b12, b21, b22 = q(Bm, 0, 0), q(Bm, 0, 1), q(Bm, 1, 0), q(Bm, 1, 1)
        prods = [strassen(add(a11, a22), add(b11, b22)), strassen(add(a21, a22), b11),
                 strassen(a11, sub(b12, b22)), strassen(a22, sub(b21, b11)),
                 strassen(add(a11, a12), b22), strassen(sub(a21, a11), add(b11, b12)),
                 strassen(sub(a12, a22), add(b21, b22))]
        m1, m2, m3, m4, m5, m6, m7 = (p[0] for p in prods)
        c11, c12 = add(sub(add(m1, m4), m5), m7), add(m3, m5)
        c21, c22 = add(m2, m4), add(add(sub(m1, m2), m3), m6)
        top = [r + s for r, s in zip(c11, c12)]
        bot = [r + s for r, s in zip(c21, c22)]
        return top + bot, sum(p[1] for p in prods)

    for j in range(0, 4):
        n = 2 ** j
        A = rng.integers(-9, 10, (n, n)).tolist()
        Bm = rng.integers(-9, 10, (n, n)).tolist()
        C, count = strassen(A, Bm)
        assert (np.array(C) == np.array(A) @ np.array(Bm)).all() and count == 7 ** j
        assert abs(cases(Fun(Lev(One(n)), 7)) / count - 1) < 1e-12
    row("n^(log2 3), n^(log2 7)  products in the recursions for numbers and for matrices",
        f"{visit(Fun(Lev(One(n_)), 3))},  {visit(Fun(Lev(One(n_)), 7))}", "exact",
        "both recursions run and counted: one of 3 (of 7) branches for each level of the name of n")

    # the transform that is tight for volume
    for j in range(1, 6):
        n = 2 ** j
        butterflies, size = 0, 2
        while size <= n:
            butterflies += (n // size) * (size // 2)
            size *= 2
        F = np.exp(-2j * np.pi * np.outer(np.arange(n), np.arange(n)) / n)
        logdet = np.linalg.slogdet(F)[1] / math.log(2)
        assert abs(cases(One(n // 2) * Lev(One(n))) - butterflies) < 1e-9
        assert abs(logdet - butterflies) < 1e-6 * butterflies + 1e-9
        assert abs(logdet - float(sp.N(Fun(n, sp.sqrt(n)).bits()))) < 1e-6 * butterflies + 1e-9
    row("(n/2) log2 n  butterflies of the fast Fourier transform", f"{visit(One(n_ / 2) * Lev(One(n_)))}  =  {name(Fun(One(n_), One(sp.sqrt(n_))))}",
        "exact, and equal to log2 |det|", "n <= 32: each of n directions is stretched by sqrt(n); a butterfly doubles the volume")


def recursions():
    # dividing recursions: T(x) = T(x/3) + T(2x/3) + x  has the exact solution x ln x / H + C x
    x, C = sp.symbols("x C", positive=True)
    H = -(sp.Rational(1, 3) * sp.log(sp.Rational(1, 3)) + sp.Rational(2, 3) * sp.log(sp.Rational(2, 3)))
    T = lambda y: y * sp.log(y) / H + C * y
    assert sp.simplify(sp.expand_log(T(x / 3) + T(2 * x / 3) + x - T(x), force=True)) == 0
    assert sp.simplify(H / sp.log(2) - h(sp.Rational(1, 3))) == 0
    row("n log2 n / h(1/3)  for T(n) = T(n/3) + T(2n/3) + n", "visit [n] * name [n] / h(1/3)",
        "exact solution", "each pass over the data settles h(1/3) answers per item")

    # subtracting recursions: number of leaves = number of ways to write n with the given steps;
    # growth rate x with sum x^-a = 1, i.e. log2 x answers per unit of length
    for steps in ((1, 2), (1, 3), (2, 3), (1, 1, 2), (1, 2, 4)):
        @lru_cache(None)
        def leaves(n):
            return 1 if n == 0 else sum(leaves(n - a) for a in steps if n >= a)

        root = sp.nsolve(sum(sp.Symbol("x") ** -a for a in steps) - 1, 1.6)
        rate = math.log2(leaves(400) / leaves(399))
        assert abs(rate - math.log2(root)) < 1e-9
        if steps == (1, 2):
            listed = sum(1 for k in range(0, 13) for w in itertools.product(steps, repeat=k) if sum(w) == 12)
            assert listed == leaves(12)
    row("x^n with sum_i x^(-a_i) = 1  for T(n) = sum_i T(n - a_i)", "visit (ways to write n as a sequence of the steps a_i)",
        "exact", "five step sets, n = 400: log2 x answers per unit of length (the rate of a code whose symbols last a_i)")


def other_generators():
    # first repeat among samples from N equally likely values: pairs must cover the N values
    N = 365
    alive, expect = Fraction(1), Fraction(0)
    for i in range(0, N + 1):
        expect += alive                                # P(no repeat among the first i samples)
        alive *= Fraction(N - i, N)
    pairs = math.sqrt(2 * N)
    assert abs(float(expect) - (math.sqrt(math.pi * N / 2) + 2 / 3)) < 0.01
    assert 0.85 < float(expect) / pairs < 0.95
    row("sqrt(N)  samples until two agree", "visit S, where Sub_2 S has as many cases as [N]",
        "up to the factor sqrt(pi)/2", f"N = 365: exact mean {float(expect):.2f}, sqrt(2N) = {pairs:.2f}")

    n = 10 ** 6
    sieve = bytearray([1]) * (n + 1)
    crossings, primes, reciprocals = 0, 0, 0.0
    for p in range(2, n + 1):
        if sieve[p]:
            multiples = len(sieve[2 * p::p])
            sieve[2 * p::p] = bytearray(multiples)
            crossings, primes, reciprocals = crossings + multiples, primes + 1, reciprocals + 1 / p
    assert abs(reciprocals - (math.log(math.log(n)) + 0.2615)) < 1e-3
    assert abs(crossings - n * reciprocals) <= 2 * primes
    row("n ln ln n  crossings in the sieve for primes", "sum over primes p of  visit [n] / visit [p]",
        "exact up to one unit per prime; leading term",
        f"n = 1e6: {crossings} crossings; sum of 1/p = {reciprocals:.4f} against ln ln n + 0.2615 = {math.log(math.log(n)) + 0.2615:.4f}")


if __name__ == "__main__":
    binary_search()
    sorts()
    waste_identity()
    merge_and_multisets()
    heaps_and_trees()
    rates()
    levels()
    visits()
    recursions()
    other_generators()
    width = max(len(r[0]) for r in ROWS)
    for number, generator, relation, checked in ROWS:
        print(f"* {number}\n      = {generator}\n      [{relation}; {checked}]")
    print(f"{len(ROWS)} rows")
    print("ALL PASS")
