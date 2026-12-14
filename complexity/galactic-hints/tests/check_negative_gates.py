"""RU20–22. Check gate conversions, support prices and grouped output maps."""
from fractions import Fraction as F
from itertools import product
from math import log2
from random import Random
from check_expectations import means


def conversions():
    rng = Random(731)
    for _ in range(80):
        signals = [(F(rng.randrange(8), 8), F(0)) for _ in range(5)]
        raw = [a for a, _ in signals]
        for _ in range(40):
            i, j = rng.choices(range(len(signals)), k=2)
            a, b = rng.choices(range(-5, 6), k=2)
            raw.append(a*raw[i]+b*raw[j])
            signals.append(tuple(abs(a)*signals[i][t ^ (a < 0)] +
                                 abs(b)*signals[j][t ^ (b < 0)] for t in range(2)))
        prefix = [F(0)]
        suffix = [F(0)]
        for (_, q), (_, r) in zip(signals, reversed(signals)):
            prefix.append(prefix[-1]+q)
            suffix.append(suffix[-1]+r)
        shared = -prefix[-1]
        for i, (p, q) in enumerate(signals):
            assert min(p, q) >= 0
            assert raw[i] == p+prefix[i]+suffix[len(signals)-1-i]+shared


def support_prices():
    n = 4
    size = 2**n
    masks = range(1, size)
    halves = [sum(1 << x for x in range(size) if (x & a).bit_count() % 2 == b)
              for a, b in product(masks, range(2))]
    for support in range(1, 1 << size):
        count = sum(support & half == support for half in halves)
        span = size//(count+1)
        assert span & (span-1) == 0 and span >= support.bit_count()
        assert (2*count+1)*support.bit_count() <= 2*size
    # Test the refined probability and entropy bounds on nonuniform sources.
    for d in range(n+1):
        span = 2**d
        weights = [F(i+1, span*(span+1)//2) for i in range(span)]
        r = 1/(span*max(weights))
        assert sum(min(x, F(1, span)) for x in weights) >= r
        assert -sum(float(x)*log2(x) for x in weights) <= d+1e-9


def multiply(a, b, field):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        if a >= 1 << (field.bit_length()-1):
            a ^= field
        b >>= 1
    return out


def groups():
    # Irreducible binary polynomials of degrees 1 through 5.
    for r, poly in enumerate((0b11, 0b111, 0b1011, 0b10011, 0b100101), 1):
        for d in range(1, r+1):
            size = 2**(r+d)
            q = 2**d
            seen = set()
            for c in range(2**r):
                group = [u << r | multiply(c, u, poly) for u in range(q)]
                assert all(group[u ^ v] == group[u] ^ group[v] for u, v in product(range(q), repeat=2))
                assert seen.isdisjoint(group[1:])
                seen.update(group[1:])
                # For each possible label of a point input, reconstruct the
                # conditional means and parity halves by the two-stage circuit.
                for label in range(q):
                    hats = [(-1)**((u & label).bit_count() % 2) for u in range(q)]
                    joint = [F(sum(hats[u]*(-1)**((y & u).bit_count() % 2)
                                   for u in range(q)), size) for y in range(q)]
                    assert joint[label] == F(q, size) and sum(abs(x) for x in joint) == F(q, size)
                    table = means(joint)
                    for u in range(1, q):
                        assert table[u, 0] == F(1+hats[u], size)
                        assert table[u, 1] == F(1-hats[u], size)
            assert set(range(1, size))-seen == set(range(1, 2**r))


if __name__ == "__main__":
    conversions()
    support_prices()
    groups()
    print("One shared subtraction, 65535 support sets and partial spreads up to 10 bits passed.")
