"""TM58–60. Test the common laws, affine slices and sampling identities."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, log2
from random import Random


def law_check(group, mul, identity, p, q):
    inverse = {x: next(y for y in group if mul(x, y) == identity) for x in group}
    assert mul(p, q) != mul(q, p)
    yes = None
    for a, b in product(range(2), repeat=2):
        u = p if a else identity
        v = q if b else identity
        comm = mul(mul(u, v), mul(inverse[u], inverse[v]))
        conjugates = {mul(mul(s, comm), inverse[s]) for s in group}
        counts = Counter()
        for r, s, t in product(group, repeat=3):
            x = mul(mul(r, u), inverse[s])
            y = mul(mul(mul(s, v), inverse[u]), inverse[t])
            z = mul(mul(t, inverse[v]), inverse[r])
            counts[x, y, z] += 1
        assert all(counts[y, z, x] == w for (x, y, z), w in counts.items())
        assert len(set(counts.values())) == 1
        assert set(counts) == {(x, y, z) for x, y, z in product(group, repeat=3)
                               if mul(mul(x, y), z) in conjugates}
        if not a*b:
            if yes is None:
                yes = counts
            assert yes == counts
        else:
            assert not (counts.keys() & yes.keys())
    return len(conjugates)


def eight():
    group = list(product(range(2), repeat=3))
    p, q = (0, 1, 0), (1, 0, 0)

    def mul(x, y):
        u, v, w = x
        a, b, c = y
        return u ^ a, v ^ b, w ^ c ^ (v & a)

    assert law_check(group, mul, group[0], p, q) == 1
    for s, t in product(group, repeat=2):
        matrix = {(a, b): mul(mul(s, (b, a, 0)), t)
                  for a, b in product(range(2), repeat=2)}
        for i in range(3):
            assert sum(z[i] for z in matrix.values()) % 2 == 0


def symmetric():
    group = list(permutations(range(3)))

    def mul(x, y):
        return tuple(x[i] for i in y)

    assert law_check(group, mul, group[0], (1, 0, 2), (0, 2, 1)) == 2


def sampling():
    # Compare conditioning via partitions with enumeration of all set pairs.
    for m in (1, 2, 3):
        points = frozenset(range(4*m-1))
        subsets = list(map(frozenset, combinations(sorted(points), m)))
        counts = Counter()
        for w in combinations(sorted(points), 2*m):
            for i in w:
                for j in (0, 1):
                    u, v = set(w)-{i}, points-set(w)
                    special = {i} if j else set()
                    for a, b in product(combinations(u, m-j), combinations(v, m-j)):
                        counts[frozenset(a) | special, frozenset(b) | special] += 1
        for j in (0, 1):
            weights = {counts[x, y] for x, y in product(subsets, repeat=2) if len(x & y) == j}
            assert len(weights) == 1 and 0 not in weights
        assert all(len(x & y) <= 1 for x, y in counts)
    # Test the density and entropy steps on all families for m=2 and a sample for m=5.
    rng = Random(58)
    for m in (2, 5):
        subsets = list(map(set, combinations(range(2*m), m)))
        masks = range(1, 64) if m == 2 else [rng.getrandbits(len(subsets)) for _ in range(100)]
        for mask in masks:
            family = [s for j, s in enumerate(subsets) if mask >> j & 1]
            alpha = F(len(family), comb(2*m, m))
            total, entropy = 0, 0
            for i in range(2*m):
                p = F(sum(i in s for s in family), len(family))
                a0, a1 = 2*alpha*(1-p), 2*alpha*p
                assert (10*a1 < 9*a0) == (19*p < 9)
                total += a0
                entropy -= sum(x*log2(x) for x in (p, 1-p) if x)
            assert total == 2*m*alpha and entropy+1e-9 >= log2(len(family))


if __name__ == "__main__":
    symmetric()
    eight()
    sampling()
    print("Split-factor rotations in S3 and D8, affine slices and set sampling passed")
