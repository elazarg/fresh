"""Exact checks for DT193–194 on small relations. No third-party packages."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb


def optimize(relation, prior, n, xor, discount, cap):
    """Optimize directly over all adaptive bit queries, including interleavings.

    Work with unnormalized prior weights at a node. Return the best score
    and (as a tie-breaker) the least mean cost attaining that score.
    """
    names = list(product(range(4), repeat=n))
    answers = list(product(range(2), repeat=1 if xor else n))
    support = {}
    for word in names:
        p, bits = 1, 0
        for x in word:
            p *= prior[x]
            bits = 4*bits+x
        if p:
            allowed = [y for y in answers if (
                y[0] == sum(relation[x][0] for x in word) % 2 if xor else
                all(y[i] in relation[x] for i, x in enumerate(word)))]
            support[bits] = p, allowed

    @lru_cache(None)
    def search(cell, remaining):
        mass = sum(support[x][0] for x in cell)
        m = max(sum(support[x][0] for x in cell if a in support[x][1])
                for a in answers)
        best, least = (2*m-mass if xor else m), 0
        if remaining and best < mass:
            for j in range(2*n):
                left = tuple(x for x in cell if not (x >> j & 1))
                right = tuple(x for x in cell if x >> j & 1)
                if not left or not right:
                    continue
                a, u = search(left, remaining-1)
                b, v = search(right, remaining-1)
                value = discount*(a+b)
                work = mass+u+v
                if (value, -work) > (best, -least):
                    best, least = value, work
        return best, least

    total = sum(p for p, _ in support.values())
    best, cost = search(tuple(support), cap)
    return F(best, total), F(cost, total)


def products():
    checks = 0
    for relation in product([(0,), (1,), (0, 1)], repeat=4):
        for xor in [False, True]:
            if xor and (0, 1) in relation:
                continue
            for prior in [(1, 1, 1, 1), (2, 1, 0, 3)]:
                zero = optimize(relation, prior, 1, xor, 1, 2)
                assert zero[0] == 1
                assert optimize(relation, prior, 2, xor, 1, 4) == (1, 2*zero[1])
                caps = [optimize(relation, prior, 2, xor, 1, b)[0]
                        for b in range(5)]
                for z in (F(1, 3), F(4, 5), F(99, 100)):
                    single = optimize(relation, prior, 1, xor, z, 2)[0]
                    joint = optimize(relation, prior, 2, xor, z, 4)[0]
                    assert single**2 == joint
                    for b, score in enumerate(caps):
                        assert z**b * score <= joint
                        checks += 1
    return checks


def histograms():
    """Check the rounded event and the type bound in the undoing of the tilt."""
    checked = 0
    for n in range(2, 30):
        for a in range(1, 14):
            for b in range(14-a):
                q = [F(x, 13) for x in (a, b, 13-a-b)]
                m1, m2 = [int(n*p) for p in q[1:]]
                counts = n-m1-m2, m1, m2
                assert 0 <= n*(q[1]+2*q[2])-m1-2*m2 < 3
                prob, ratio = F(comb(n, m1)*comb(n-m1, m2)), F(1)
                for m, p in zip(counts, q):
                    prob *= p**m
                    if m:
                        ratio *= (p*n/m)**m
                assert prob*(n+1)**3 >= ratio
                assert ratio >= (q[0]*n/counts[0])**counts[0] if counts[0] else ratio >= 1
                checked += 1
    return checked


if __name__ == "__main__":
    print("Discounted product and cap comparisons", products())
    print("Rounded cost histograms", histograms())
