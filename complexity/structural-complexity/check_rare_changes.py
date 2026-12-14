"""DT158–160. Exact local laws on small cubes and energy checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import log2, sqrt
from random import Random


def cube(n):
    return [(x, x ^ (1 << j)) for x in range(2**n)
            for j in range(n) if not x >> j & 1]


def rows(n, p):
    size = 2**n
    for b in range(2):
        yield F(1, 4), b, None, (b,)*size
        for j in range(n):
            pairs = [(x, y) for x, y in cube(n) if x ^ y == 1 << j]
            for coins in product(range(2), repeat=len(pairs)):
                w = F(1, 4*n)
                out = [b]*size
                for bit, (x, y) in zip(coins, pairs):
                    w *= p if bit else 1-p
                    out[x] = out[y] = b ^ bit
                yield w, b, j, tuple(out)


def local():
    n, L = 3, 4
    size = 2**n
    p = F(1, 2*L)
    prior = list(rows(n, p))
    assert sum(w for w, *_ in prior) == 1
    parity = [x.bit_count() % 2 for x in range(size)]
    for x in range(size):
        assert sum(w for w, _, _, row in prior if row[x] != parity[x]) == F(1, 2)
    for count in range(4):
        for obs in combinations(range(size), count):
            compatible = [(w, b, j, a) for w, b, j, a in prior if not any(a[x] for x in obs)]
            total = sum(w for w, *_ in compatible)
            fail = [[x for x in range(size) if a[x] != parity[x]] for _, _, _, a in compatible]
            masses = [sum(w for (w, *_), f in zip(compatible, fail) if x in f)/total
                      for x in range(size)]
            for lev in ([1]*size, [2**x for x in range(size)]):
                scale = sum(x*y for x, y in zip(lev, masses))
                weights = [x/scale if masses[i] else 0 for i, x in enumerate(lev)]
                density = [sum(weights[x] for x in f) for f in fail]
                assert sum(w*r for (w, *_), r in zip(compatible, density)) == total
                hell = sum(float(w/total)*(sqrt(r)-1)**2 for (w, *_), r in zip(compatible, density))
                z = [min(1, t) for t in weights]
                energy = 0
                for j in range(n):
                    branch = {a: r for (_, b, s, a), r in zip(compatible, density) if b == 0 and s == j}
                    assert sum(w for w, b, s, _ in compatible if not b and s == j)/total >= F(1, 8*n)
                    for x, y in cube(n):
                        if x in obs or y in obs or x ^ y != 1 << j:
                            continue
                        energy += (z[x]-z[y])**2
                        for a in branch:
                            other = list(a)
                            other[x] ^= 1
                            other[y] ^= 1
                            assert abs(branch[tuple(other)]-branch[a]) == abs(weights[x]-weights[y])
                assert float(energy) <= 1024*n*L*hell+1e-10


def expansion():
    for n in range(1, 5):
        neighbors = [sum(1 << (x ^ (1 << j)) for j in range(n)) for x in range(2**n)]
        for mask in range(1, 1 << (2**n)):
            s = mask.bit_count()
            twice = sum((mask & nb).bit_count() for x, nb in enumerate(neighbors) if mask >> x & 1)
            assert twice <= s*log2(s)+1e-12
    # More deletions than the proof needs, to exercise the closure rule.
    rng = Random(740)
    for n in (8, 10):
        points = set(range(2**n))
        edges = cube(n)
        L = 2**(n//2-1)
        gamma = .5-log2(L)/n
        for _ in range(50):
            removed = set(rng.sample(range(2**n), L))
            degrees = defaultdict(int)
            stack = list(removed)
            while stack:
                v = stack.pop()
                for j in range(n):
                    u = v ^ (1 << j)
                    degrees[u] += 1
                    if 2*degrees[u] >= n and u not in removed:
                        removed.add(u)
                        stack.append(u)
            assert len(removed) < 3*L
            z = {x: rng.random()**8 for x in points-removed}
            top = sorted(z, key=z.get, reverse=True)[:L]
            g = {x: max(0, z[x]-z[top[-1]]) for x in z}
            surviving = [(x, y) for x, y in edges if x in z and y in z]
            energy = sum((g[x]-g[y])**2 for x, y in surviving)
            coarea = sum(abs(g[x]**2-g[y]**2) for x, y in surviving)
            norm = sum(v*v for v in g.values())
            assert gamma*n*norm <= coarea <= sqrt(energy*2*n*norm)+1e-10


if __name__ == "__main__":
    local()
    expansion()
    print("Posterior densities, edge switches, induced edges, closure and level sets passed.")
