"""Finite checks of the interpolation, truncation and column choice in TM17–18."""
from fractions import Fraction as F
from itertools import product
from math import log, sqrt
from random import Random


def run(matrices):
    law = [F(1)] + [F(0)]*(len(matrices[0])-1)
    for matrix in matrices:
        law = [sum(a*b for a, b in zip(law, col)) for col in zip(*matrix)]
    return law[0]


def shifted(p, g, scale):
    return [[x+scale*y for x, y in zip(row, delta)] for row, delta in zip(p, g)]


def stochastic(rows):
    return all(sum(row) == 1 and min(row) >= 0 for row in rows)


def interpolation(rng, r=5, w=3):
    """Product-rule derivative versus exact singleton Fourier sum."""
    pairs = []
    for _ in range(r):
        p, g = [], []
        for _ in range(w):
            counts = [rng.randrange(4, 13) for _ in range(w)]
            i, j = rng.sample(range(w), 2)
            p.append([F(n, sum(counts)) for n in counts])
            g.append([F((t == i)-(t == j), sum(counts)) for t in range(w)])
        pairs.append((p, g))
    v = F(1, 4)
    for theta in [-1, F(-1, 3), 0, F(3, 5), 1]:
        center = [shifted(p, g, theta) for p, g in pairs]
        derivative = sum(run(center[:i] + [g] + center[i+1:])
                         for i, (_, g) in enumerate(pairs))
        singleton_sum = 0
        for signs in product([-1, 1], repeat=r):
            mats = [shifted(p, g, theta+x/(2*v))
                    for (p, g), x in zip(pairs, signs)]
            assert all(stochastic(m) for m in mats)
            singleton_sum += run(mats)*sum(signs)/2**r
        assert derivative == 2*v*singleton_sum


def truncation(rng, n=7, w=5):
    """Sample a decoder with common, rare, and unreachable destinations."""
    size = 1 << n
    values = []
    for _ in range(size):
        counts = [rng.randrange(60, 111), rng.randrange(60, 111),
                  10*rng.randrange(2), 3*rng.randrange(2), 0]
        values.append([F(c, sum(counts)) for c in counts])
    p = [sum(col)/size for col in zip(*values)]
    common = [i for i, a in enumerate(p) if a >= F(1, 10)]
    rare = set(range(w)) - set(common)
    assert len(common) == 2
    pc = sum(p[i] for i in common)
    sums = [0]*w
    for x in range(n):
        h = [sum(v*(1 if y >> x & 1 else -1)
                 for y, v in enumerate(col))/size for col in zip(*values)]
        for i in range(w):
            if p[i]:
                sums[i] += (h[i]/p[i])**2
        offset = sum(h[i] for i in common)/pc
        g = [0 if i in rare else h[i]-p[i]*offset for i in range(w)]
        cost = sum(h[i]**2/p[i] for i in rare if p[i])
        assert sum(g) == 0 and max(abs(g[i])/p[i] for i in common) <= F(1, 2)
        assert sum((h[i]-g[i])**2/p[i] for i in range(w) if p[i]) <= 2*cost
        for sign in (-1, 1):
            before = [a+sign*b for a, b in zip(p, h)]
            after = [a+sign*b for a, b in zip(p, g)]
            assert stochastic([before, after])
            h2 = 1-sum(sqrt(a*b) for a, b in zip(before, after))
            assert h2 <= 2*cost+1e-14
    assert all(v <= 2*log(1/a)+1e-14 for a, v in zip(p, sums) if a)


def backwards(rng, n=8, r=6):
    # Every column has a single available address. Check that backtracking
    # from the dummy column agrees with exhaustive legal-chain enumeration.
    columns = [{z: rng.randrange(n) for z in range(n)} for _ in range(r-1)]
    columns.append({None: rng.randrange(n)})
    x = [None]*(r+1)
    for i in reversed(range(r)):
        x[i] = columns[i][x[i+1]]
    legal = [a for a in product(range(n), repeat=r)
             if all(a[i] == columns[i][z] for i, z in enumerate(a[1:]+(None,)))]
    assert legal == [tuple(x[:-1])]


if __name__ == '__main__':
    rng = Random(18017)
    for _ in range(5):
        interpolation(rng)
    print("TM17 exact product derivatives checked at 25 points")
    for _ in range(20):
        truncation(rng)
    print("TM18 entropy and Hellinger bounds checked on 20 random decoders")
    backwards(rng)
    print("TM18 backwards column choice checked over all 8^6 address sequences")
