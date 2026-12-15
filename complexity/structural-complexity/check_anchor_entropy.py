"""Exact finite checks for anchor-entropy.md. Standard library only."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb, prod
from random import Random


@lru_cache(None)
def allocations(total, slots, lower=0):
    if slots == 1:
        return ((total,),) if total >= lower else ()
    return tuple((first,) + rest for first in range(lower, total + 1)
                 for rest in allocations(total - first, slots - 1))


def anchor_stability():
    """Enumerate leaf masses with k-1 unit atoms and a divisible last unit.

    The exact product ratio tests an entropy deficit without floating point.
    One unit comprises eight ticks. For a deficit below log2(5/4)/(8k),
    every anchor is separate and at least 6/8 of the residue is together.
    """
    count = close = 0
    for k in (2, 4, 8):
        powers = [max(1, i) ** i for i in range(8 * k + 1)]
        optimum = powers[8] ** k
        for anchors in allocations(k - 1, k):
            if tuple(sorted(anchors)) != anchors:
                continue
            for residues in allocations(8, k):
                actual = prod(powers[8 * a + b] for a, b in zip(anchors, residues))
                assert actual >= optimum
                if 4 * actual < 5 * optimum:
                    close += 1
                    assert max(anchors) == 1
                    assert residues[anchors.index(0)] >= 6
                count += 1
    return count, close


def root_probability():
    """Count bad samples exactly at the largest relevant side ratio."""
    for k in (2, 4, 8, 16, 32, 64, 128):
        n = 128 * k
        side = n // 64
        bad = sum(comb(side, a) * comb(n - side, k - 1 - a)
                  for a in range(k // 2, k))
        assert (bad << (2 * k)) < comb(n, k - 1)
    return 7


def tilted_subsets():
    """Try all selected counts and all diffuse weights on four names.

    Units have denominator 16 a^2 b, where b counts the diffuse ticks.
    The last concentrated name is excluded from the tested orientation.
    """
    count = 0
    b = 12
    for a in range(1, 10):
        half = 8 * a * a * b
        for weights in allocations(b, 4):
            for mask in range(8):
                hit = sum(w for i, w in enumerate(weights) if mask >> i & 1)
                for selected in range(a + 1):
                    mass = selected * (8 * a + 1) * b + 2 * a * hit
                    if selected < a:
                        assert mass <= half - 5 * a * b
                    else:
                        assert mass == half + a * b + 2 * a * hit
                    count += 1
    return count


def pack(size, universe, random):
    """Sample left first, using covers with deliberately extraneous names."""
    paths = {}
    leaves = []
    masks = {}
    draws = []

    def build(s, prefix, excluded):
        if s == 1:
            remaining = sorted(universe - excluded)
            assert remaining
            x = random.choice(remaining)
            draws.append((x, excluded))
            paths[x] = prefix
            leaves.append(x)
            return {x}
        left = build(s // 2, prefix + (1,), excluded)
        extras = set(random.sample(sorted(universe - left), 2))
        capture = left | extras
        masks[prefix] = capture
        right = build(s // 2, prefix + (0,), excluded | capture)
        assert left <= capture and not (right & capture)
        return left | right

    anchors = build(size, (), set())
    depth = size.bit_length() - 1
    assert len(anchors) == size and len(paths) == size
    for x in universe:
        path = ()
        for _ in range(depth):
            path += (int(x in masks[path]),)
        if x in anchors:
            assert paths[x] == path
    reserved = universe - set.union(*(masks[(0,) * i] for i in range(depth)))
    assert reserved & anchors == {leaves[-1]}
    assert reserved == universe - draws[-1][1]
    for x, excluded in draws:
        assert x not in excluded
        assert len(excluded) <= size - 1 + 2 * depth
    return len(reserved)


def check_packing():
    random = Random(180)
    universe = set(range(256))
    trials = 0
    for height in range(1, 7):
        for _ in range(20):
            size = 1 << height
            assert pack(size, universe, random) >= 256 - size + 1 - 2 * height
            trials += 1
    return trials


def conditional_transfer():
    """Exhaustively test conditioning on a cell and unions inside that cell."""
    priors = list(allocations(6, 4))
    checks = 0
    for p, q in combinations(priors, 2):
        gamma = sum(max(0, a - b) for a, b in zip(p, q))
        for mask in range(1, 16):
            indexes = [i for i in range(4) if mask >> i & 1]
            u = sum(p[i] for i in indexes)
            v = sum(q[i] for i in indexes)
            if u <= gamma:
                continue
            assert v > 0
            # Positive part is the maximum difference over all subevents.
            worst = sum(max(0, v * p[i] - u * q[i]) for i in indexes)
            assert worst <= 2 * gamma * v
            checks += 1
    return checks


def miss_tail():
    """Exact union-bound arithmetic for conditional misses at rate 1/16."""
    for m in range(1, 33):
        k = 1 << (100 * m - 1).bit_length()
        assert 100 * m <= k < 200 * m
        assert 2 ** (2 * m + k // 2) < 16 ** (k // 4)
    p = Fraction(1, 16)
    for k in (4, 8, 16, 32, 64):
        prob = sum(comb(k // 2, j) * p**j * (1 - p)**(k // 2 - j)
                   for j in range(k // 4, k // 2 + 1))
        assert prob * (1 << (k // 2)) <= 1
    return 37


if __name__ == "__main__":
    print("Leaf allocations and near optima", anchor_stability())
    print("Hypergeometric bounds", root_probability())
    print("Tilted sets", tilted_subsets())
    print("Recursive packing trials", check_packing())
    print("Conditional transfers", conditional_transfer())
    print("Miss tails", miss_tail())
