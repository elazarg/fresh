"""Checks for balanced-cells.md. All finite tests use exact arithmetic."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def balanced_paths():
    """Cell masses under all choices of endpoint-biased splits."""
    cases = 0
    for levels in range(1, 50):
        base = F(1, 2**levels)
        lo = F(1, 2)-F(1, 10*levels)
        for j in range(levels+1):
            mass = lo**j * (1-lo)**(levels-j)
            assert base/2 <= mass <= 2*base
            cases += 1
    return cases


def separation():
    """Exhaust tiny probe mixtures and verify the two thresholding steps."""
    count = 0
    d, xi = 201, F(1, 2)
    for v in (F(0), F(1, 8), F(1, 4), F(3, 8)):
        high = v + xi/2
        threshold = v + xi/4
        # Likelihood of exceeding the threshold after independent draws.
        def accept(w):
            return sum(comb(d, j)*w**j*(1-w)**(d-j)
                       for j in range(d+1) if j > d*threshold)
        assert accept(v) < F(1, 128) and accept(high) > F(127, 128)
        for responses in product([F(i, 8) for i in range(9)], repeat=4):
            if sum(responses) > 4*(v+xi):
                assert sum(w > high for w in responses) >= 4*xi/2
                count += 1
    return count


def two_covers():
    """Lift every realizable split across two (small) menus of sparse sets."""
    count = 0
    names = set(range(7))
    q = [F(x, 16) for x in (1, 2, 3, 1, 4, 3, 2)]
    masks = [set(i for i in names if x >> i & 1) for x in range(128)]
    mass = lambda a: sum(q[i] for i in a)
    for g in masks:
        if not g or mass(g) > F(3, 8):
            continue
        for r in range(1, len(g)+1):
            for chosen in combinations(g, r):
                for a in masks:
                    if set(chosen) <= a and mass(a-g) <= F(1, 5)*(1-mass(g)):
                        assert mass(a) <= mass(g) + F(1, 5)
                        count += 1
    return count


if __name__ == "__main__":
    print("Coarse path bounds", balanced_paths())
    print("Separating mixtures", separation())
    print("Two transfers of covers", two_covers())
