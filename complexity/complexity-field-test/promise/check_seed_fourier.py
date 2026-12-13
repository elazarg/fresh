"""Finite checks of the Fourier and path estimates in TM14."""
from itertools import product
from math import sqrt
from random import Random


def binary_decoders(n):
    """Truth tables packed into integers. Start in state 0 and accept at 1."""
    tables = {0}
    for i in range(n):
        size = 1 << i
        ones = (1 << size)-1
        extended = set()
        for table in tables:
            # Each bit value can reset, set, retain, or invert the state.
            actions = (0, ones, table, ones ^ table)
            extended.update(a | (b << size) for a, b in product(actions, repeat=2))
        tables = extended
    return tables


def check_fourier(n):
    size = 1 << n
    bits = [sum(1 << y for y in range(size) if y >> x & 1) for x in range(n)]
    decoders = binary_decoders(n)
    for table in decoders:
        mass = table.bit_count()
        h = [2*(table & mask).bit_count()-mass for mask in bits]
        # Square of the fourth-moment estimate after clearing denominators.
        assert sum(c*c for c in h)**2 <= 3*mass**3*size
        for c in h:
            assert 0 <= mass*mass-c*c
            for p in (mass, size-mass):
                if p:
                    assert p-sqrt(p*p-c*c) <= c*c/p + 1e-12
    return len(decoders)


def check_paths(w, n, r, seed):
    """Compare explicit path laws on conditioned tables to the row bound."""
    rng = Random(seed)

    def channel():
        # A stochastic row made of positive integer weights.
        counts = [rng.randrange(1, 6) for _ in range(w)]
        return [v/sum(counts) for v in counts]

    def advance(mu, matrix):
        return [sum(p*q for p, q in zip(mu, col)) for col in zip(*matrix)]

    paths = [([1., 1.], 0)]
    budget = 0
    for _ in range(r):
        x = rng.randrange(n)
        layers = [[[channel() for _ in range(w)] for _ in range(2)]
                  for _ in range(n)]
        conditioned = []
        for s in range(w):
            rows = [[0.]*w, [0.]*w]
            for y in range(1 << n):
                mu = [float(s == t) for t in range(w)]
                for i, layer in enumerate(layers):
                    mu = advance(mu, layer[y >> i & 1])
                for t, v in enumerate(mu):
                    rows[y >> x & 1][t] += v/(1 << (n-1))
            conditioned.append(rows)
            budget += sum((p-q)**2/(2*(p+q)) for p, q in zip(*rows))
        paths = [([law[b]*conditioned[s][b][t] for b in range(2)], t)
                 for law, s in paths for t in range(w)]
        for b in range(2):
            assert abs(sum(law[b] for law, _ in paths)-1) < 1e-12
        h2 = 1-sum(sqrt(p*q) for (p, q), _ in paths)
        tv = sum(abs(p-q) for (p, q), _ in paths)/2
        assert tv**2 <= 2*h2 + 1e-12 <= 2*budget + 2e-12


if __name__ == '__main__':
    print("TM14 distinct width-two decoders on five table bits", check_fourier(5))
    for seed in range(32):
        check_paths(3, 4, 5, seed)
    print("TM14 checked 32 stochastic machines over five blocks")
