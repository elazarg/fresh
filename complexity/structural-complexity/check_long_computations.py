"""Finite checks for DT195. Standard library only."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def cubes():
    """All raw names and every small set of available probes."""
    checks = 0
    for r, bits in [(2, 1), (2, 2)]:
        L = 2**bits
        assert L >= r  # Fewer than r probes must leave an unused index.
        d = r*(1+bits*r)
        rows = []
        for x in range(1 << d):
            def parity(j):
                return ((x >> (r*j)) & ((1 << r)-1)).bit_count() % 2
            f = parity(0)
            z = {sum(parity(1+i*bits+j) << j for j in range(bits))
                 for i in range(r)}
            flags = [f ^ (i in z) for i in range(L)]
            assert sum(g != f for g in flags) <= r
            rows.append((f, [(x >> i) & 1 for i in range(d)]+flags))
        for s in range(r):
            for tests in combinations(range(d+L), s):
                labels = {}
                for f, row in rows:
                    labels.setdefault(tuple(row[i] for i in tests), set()).add(f)
                assert all(signs == {0, 1} for signs in labels.values())
                checks += len(labels)
    return checks


def posteriors():
    checked = 0
    for r, L in [(3, 4), (3, 10), (4, 12), (5, 8)]:
        # Symmetry permits fixing the queried indices to an initial segment.
        for s in range((r+1)//2):
            mass = Counter()
            for z in product(range(L), repeat=r):
                for f in (0, 1):
                    answers = tuple(f ^ (i in z) for i in range(s))
                    mass[answers, f] += 1
            for v in product((0, 1), repeat=s):
                a, b = mass[v, 0], mass[v, 1]
                assert min(a, b) > 0 and F(min(a, b), a+b) >= F(1, 4*L**s)
                checked += 1
    return checked


if __name__ == "__main__":
    print("Two-sign transcripts on whole cubes", cubes())
    print("Local posterior bounds", posteriors())
