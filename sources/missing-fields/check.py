"""MSC2020 inventory and independent small checks for the field survey."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
from math import factorial
import re
import subprocess

import numpy as np
from sympy import Matrix, eye, ones, symbols, Poly


def inventory():
    pdf = Path(__file__).resolve().parents[1] / "msc2020.pdf"
    pages = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True)
    entries = {}
    for i, page in enumerate(pages.split("\f"), 1):
        for code, title in re.findall(r"^[ \t]*(\d\d[A-Z-]\d\d)[ \t]+([^\n]+)", page, re.M):
            assert code not in entries
            entries[code] = i, title.strip()
    assert len(entries) == 6006
    leaves = {k: v for k, v in entries.items() if '-' not in k and not k.endswith('99')}
    print(len(entries), "codes,", len(leaves), "subject entries in", len({c[:2] for c in leaves}), "families")
    for query in ('percolation', 'removab', 'summability', 'ramsey', 'galois',
                  'homogeniz', 'deform', 'inverse problem', 'scattering', 'stochastic'):
        hits = [c for c, (_, title) in leaves.items() if query in title.lower()]
        print(query, len(hits), 'entries in', len({c[:2] for c in hits}), 'families')
    for c in "20P05 82B43 40D25 62B15 12F12 14H30 91A10 32D20 91B03 05D10 60J10 14G12 15A69".split():
        print(c, *entries[c])


def group_masks():
    # Up to isomorphism the only groups of order 4 are C4 and the Klein four.
    # Enumerate all labelled possibilities, then all possible observation masks.
    n = 4
    cells = list(product(range(n), repeat=2))
    laws = set()
    for perm in permutations(range(n)):
        for op in (lambda i, j: (i+j) % n, lambda i, j: i ^ j):
            laws.add(tuple(perm.index(op(perm[i], perm[j])) for i, j in cells))
    assert len(laws) == 16
    for target in (tuple((i+j) % n for i, j in cells), tuple(i ^ j for i, j in cells)):
        agree = [sum((a == b) << i for i, (a, b) in enumerate(zip(law, target))) for law in laws]
        mentions = [sum((v in (a, b, z)) << i for i, ((a, b), z)
                        in enumerate(zip(cells, target))) for v in range(n)]
        extra = 0
        for mask in range(1 << (n*n)):
            unseen = sum(not mask & support for support in mentions)
            count = sum(mask & a == mask for a in agree)
            if unseen < n//2:
                assert count >= factorial(unseen)
                extra += count > factorial(unseen)
        # The result is asymptotic. Small tables really do have further ambiguities.
        assert extra > 0
        print("Order four, target row 1:", target[4:8], "extra ambiguities with <=1 unseen:", extra)


def clocks():
    def call_law(weights, t, k):
        return sum(max(F(0), 1-t/F(2**sum(ix))) * F(weights[ix[0]], 100) *
                   (1 if k == 1 else F(weights[ix[1]], 100))
                   for ix in product(range(5), repeat=k))
    def gaps(q):
        def values(a):
            return [q*call_law(a, 2**i, 1)+(1-q)*call_law(a, 2**i, 2) for i in range(9)]
        return [x-y for x, y in zip(values([11, 56, 16, 5, 12]), values([9, 64, 4, 15, 8]))]
    assert gaps(F(1, 2)) == [F(i, 500) for i in [0, 6, 0, 1, 6, 1, 0, 1, 0]]
    assert gaps(F(501, 1000))[2] == -F(1, 25000)
    print("Direct rational call comparison passed for both clocks.")


def copies():
    # Compute the distribution of the weighted noise increments by exact convolution.
    from math import prod
    for p in (5, 7, 11, 13):
        beta = F(2**p+1, 3**p)
        for symmetric in (False, True):
            weights = range(1, (p+1)//2 if symmetric else p)
            steps = [(-1, 2), (0, 5), (1, 2)] if symmetric else [(0, 2), (1, 1)]
            dist = Counter({0: 1})
            for w in weights:
                nxt = Counter()
                for y, count in dist.items():
                    for step, mass in steps:
                        nxt[(y+w*step) % p] += mass*count
                dist = nxt
            for b in range(p):
                assert F(dist[b], sum(dist.values())) == (1-beta)/p + beta*(b == 0)

    # At p=5 enumerate all smaller nonzero frequency multisets. Test constancy
    # under scaling by rational reduction modulo the fifth cyclotomic polynomial.
    from itertools import combinations_with_replacement
    z = symbols('z')
    cyclo = Poly(sum(z**i for i in range(5)), z)
    for symmetric, cutoff in [(False, 4), (True, 2)]:
        for size in range(1, cutoff):
            for v in combinations_with_replacement(range(1, 5), size):
                def term(b):
                    a = 2 + z**b
                    return a * (2 + z**(5-b)) if symmetric else a
                assert Poly(prod(term(b) for b in v), z).rem(cyclo).degree() > 0
    print("Copy thresholds: p=5 lower tests and four primes' exact transition laws passed.")


def game_loops():
    # n=3. Track the 3+2 roots by numerical continuation, independently of
    # the symbolic argument. A common base point lies between the clusters
    # of critical values on the imaginary axis.
    def roots(w):
        return [np.roots([1, 0, -.25, -w]), np.roots([1, -1/128, -w])]
    p = 1/(12*np.sqrt(3))
    critical = [-p, p, -1/65536]
    base = .08j
    generators = []
    for a in critical:
        radius = .003
        start = a + radius*1j
        stem = np.linspace(base, start, 100)
        loop = np.r_[stem, a + 1j*radius*np.exp(2j*np.pi*np.arange(1, 301)/300), stem[::-1]]
        initial = current = roots(base)
        for w in loop:
            nxt = []
            for old, new in zip(current, roots(w)):
                idx = abs(old[:, None]-new).argmin(axis=1)
                assert len(set(idx)) == len(idx)
                nxt.append(new[idx])
            current = nxt
        perm = tuple(int(abs(initial[g]-z).argmin()) + 3*g
                     for g in range(2) for z in current[g])
        assert sum(i != j for i, j in enumerate(perm)) == 2
        generators.append(perm)
    group = {tuple(range(5))}
    while True:
        new = group | {tuple(g[i] for i in sigma) for g in generators for sigma in group}
        if group == new:
            break
        group = new
    assert len(group) == 12
    print("Numerical continuation, three loops:", generators, "group order", len(group))


def ramsey():
    # Doubled coefficients are in {-2,-1,0,1,2}. Parseval forces sum of squares 4.
    edges = list(combinations(range(4), 2))
    inputs = list(product((-1, 1), repeat=4))
    counts = Counter()
    for a in product(range(-2, 3), repeat=len(edges)):
        if sum(i*i for i in a) != 4 or next(i for i in a if i) < 0:
            continue
        if all(abs(sum(c*x[i]*x[j] for c, (i, j) in zip(a, edges))) == 2 for x in inputs):
            counts[len({i for c, e in zip(a, edges) if c for i in e})] += 1
    assert counts == {2: 6, 4: 12}
    print("Quadratic types after compressing ordered supports:", counts[2]//6 + counts[4])


def holes_and_arithmetic():
    for bits in product((1, 2), repeat=3):
        mat = Matrix.diag(*bits)-F(3, 8)*ones(3)
        assert bool(mat.is_positive_definite) == (bits != (1, 1, 1))
        assert (eye(3)-mat/2).is_positive_semidefinite
    t = symbols('t')
    poly = Poly((t*t-13)*(t*t-17)*(t*t-221), t)
    assert not poly.ground_roots()
    for mod in (8, 13, 17):
        assert any(poly.eval(k) % mod == 0 for k in range(mod))
    print("All eight dust derivatives and exceptional prime base cases passed.")


if __name__ == '__main__':
    inventory()
    group_masks()
    clocks()
    game_loops()
    copies()
    ramsey()
    holes_and_arithmetic()
