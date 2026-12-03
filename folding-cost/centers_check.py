"""Exact finite checks for the six-mark folding example."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd


MARKS = (0, 8, 10, 29, 34, 67)


def image(points, crease):
    return tuple(sorted({abs(x - crease) for x in points}))


def normalize(positions):
    first = positions[0]
    divisor = gcd(*(x - first for x in positions))
    return tuple((x - first) // divisor for x in positions)


@cache
def merge_cost(points):
    if len(points) == 1:
        return 0
    next_sets = {
        tuple(sorted({abs(2*x - a - b) for x in points}))
        for a, b in combinations(points, 2)
    }
    return 1 + min(
        merge_cost(normalize(next_set)) if len(next_set) > 1 else 0
        for next_set in next_sets
    )


@cache
def marked_or_merging(points, remaining):
    """Can all current trajectories finish within their remaining charge budgets?"""
    if len(points) == 1:
        return True
    if remaining.count(0) > 1:
        return False
    doubled_creases = {2*x for x in points}
    doubled_creases.update(a+b for a, b in combinations(points, 2))
    for crease in doubled_creases:
        budgets = {}
        for point, budget in zip(points, remaining):
            landing = abs(2*point - crease)
            budget -= int(landing != 0)
            if budget < 0:
                break
            budgets[landing] = min(budget, budgets.get(landing, budget))
        else:
            if len(budgets) == 1:
                return True
            positions = sorted(budgets)
            if marked_or_merging(normalize(positions), tuple(budgets[v] for v in positions)):
                return True
    return False


def first_crease_candidates(points):
    """First creases allowing an initial nonmerge and at least two next mergers."""
    candidates = set(points)
    indices = set(range(len(points)))
    for left, right in zip(points, points[1:]):
        rates = [1 if p <= left else -1 for p in points]
        for first in combinations(indices, 2):
            for second in combinations(indices.difference(first), 2):
                rate = sum(rates[j] for j in first) - sum(rates[j] for j in second)
                constant = sum(rates[j] * points[j] for j in first) - sum(
                    rates[j] * points[j] for j in second
                )
                if not rate:
                    # An identically equal pair of sums would require an interval search.
                    assert constant != 0
                    continue
                root = Fraction(constant, rate)
                if left <= root <= right:
                    candidates.add(root)
    return candidates


def normalized_rational(points):
    denominator = 1
    for p in points:
        denominator = denominator * p.denominator // gcd(denominator, p.denominator)
    return normalize(tuple(int(p * denominator) for p in points))


def main():
    pair_sums = Counter(a+b for a, b in combinations(MARKS, 2))
    assert max(pair_sums.values()) == 1
    assert not set(pair_sums) & {2*p for p in MARKS}
    assert merge_cost(MARKS) == 5
    points = MARKS
    sizes = []
    for crease in (Fraction(65, 2), 18, Fraction(21, 2), 5):
        points = image(points, crease)
        sizes.append(len(points))
    assert sizes == [6, 4, 2, 1]

    candidates = first_crease_candidates(MARKS)
    feasible = []
    for crease in sorted(candidates):
        points = image(MARKS, crease)
        if len(points) == 6 and merge_cost(normalized_rational(points)) <= 3:
            feasible.append(crease)
    assert feasible == [Fraction(65, 2)]
    assert not marked_or_merging(MARKS, (4,) * len(MARKS))
    print(f'F=4 and merge-only cost=5, with unique optimal first crease {feasible[0]}.')
    print(f'{len(candidates)} first-crease candidates and '
          f'{marked_or_merging.cache_info().currsize} charge states checked.')


if __name__ == '__main__':
    main()
