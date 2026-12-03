"""Exact checks for random-pivot boundary search without sorted inputs."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import accumulate, permutations, product
from math import factorial, prod


def boundary(values, threshold, priorities):
    lo, hi = 0, len(values)
    for i in priorities:
        if lo <= i < hi:
            if values[i] <= threshold:
                lo = i + 1
            else:
                hi = i
    return lo


@cache
def race(weights):
    if len(set(weights)) <= 1:
        p = Fraction(1, factorial(len(weights)))
        return [(order, p) for order in permutations(range(len(weights)))]
    result = []
    for order in permutations(range(len(weights))):
        remaining = sum(weights)
        probability = Fraction(1)
        for i in order:
            probability *= Fraction(weights[i], remaining)
            remaining -= weights[i]
        result.append((order, probability))
    return result


def check_joint(values, weights):
    symbols = sorted(set(values))
    coords = (0, *accumulate(weights))
    mean = [Fraction(0)] * len(symbols)
    second = defaultdict(Fraction)
    for order, prob in race(weights):
        prev = 0
        counts = []
        for s in symbols:
            gap = coords[boundary(values, s, order)]
            counts.append(gap - prev)
            prev = gap
        assert min(counts) >= 0 and sum(counts) == coords[-1]
        for i, x in enumerate(counts):
            mean[i] += prob * x
            for j in range(i + 1):
                second[i, j] += prob * x * counts[j]
    assert mean == [sum(w for a, w in zip(values, weights) if a == s) for s in symbols]
    target = defaultdict(int)
    for i, a in enumerate(values):
        for j in range(i + 1, len(values)):
            b = values[j]
            if a > b:
                h, l = symbols.index(a), symbols.index(b)
                mass = weights[i] * weights[j]
                target[h, l] -= mass
                target[h, h] += mass
                target[l, l] += mass
    for (i, j), moment in second.items():
        assert moment - mean[i] * mean[j] == target[i, j]


@cache
def expected_probes(bits):
    if not bits:
        return Fraction(0)
    subcosts = (expected_probes(bits[i+1:] if bit == 0 else bits[:i])
                for i, bit in enumerate(bits))
    return 1 + sum(subcosts) / len(bits)


def check_one(bits, weights):
    coords = (0, *accumulate(weights))
    before, after = (0, *bits), (*bits, 1)
    valleys = [coords[i] for i, (a, b) in enumerate(zip(before, after)) if a < b]
    peaks = [coords[i] for i, (a, b) in enumerate(zip(before, after)) if a > b]

    @cache
    def recur(lo, hi):
        if lo == hi:
            return {coords[lo]: Fraction(1)}
        distribution = defaultdict(Fraction)
        for i in range(lo, hi):
            p = Fraction(weights[i], coords[hi] - coords[lo])
            result = recur(i + 1, hi) if bits[i] == 0 else recur(lo, i)
            for value, prob in result.items():
                distribution[value] += p * prob
        return distribution

    expected = {v: Fraction(prod(v - h for h in peaks), prod(v - u for u in valleys if u != v))
                for v in valleys}
    assert recur(0, len(bits)) == expected


if __name__ == "__main__":
    margins = 0
    for n in range(10):
        for bits in product(range(2), repeat=n):
            bound = sum(Fraction(1, k) for bit in (0, 1) for k in range(1, bits.count(bit) + 1))
            cost = expected_probes(bits)
            assert cost <= bound and (cost == bound) == (bits == tuple(sorted(bits)))
            for weights in {(1,) * n, tuple(1 + i % 3 for i in range(n))}:
                check_one(bits, weights)
                margins += 1
    print(f"{margins} single-threshold distributions equal the corner formula")
    tested = 0
    for n in range(1, 5):
        for values in product(range(3), repeat=n):
            for weights in product((1, 2), repeat=n):
                check_joint(values, weights)
                tested += 1
    for values in permutations(range(5)):
        check_joint(values, (1,) * 5)
        tested += 1
    print(f"{tested} arrays and weight assignments: all histogram means and covariances exact")
