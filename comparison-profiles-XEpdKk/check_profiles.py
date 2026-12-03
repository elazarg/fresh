"""Check the ordered-gap profile law by exact arithmetic and direct decision trees."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement
from math import prod


def leaf_counts(gaps):
    if gaps < 1:
        raise ValueError("A list must have at least one feasible gap")
    if gaps == 1:
        return {0: 1}
    depth = (gaps - 1).bit_length()
    short = (1 << depth) - gaps
    return {level: count for level, count in [(depth - 1, short), (depth, gaps - short)] if count}


def depth_histogram(task):
    histogram = {0: 1}
    for gaps in task:
        merged = Counter()
        for left, a in histogram.items():
            for right, b in leaf_counts(gaps).items():
                merged[left + right] += a * b
        histogram = merged
    return histogram


def normal_form(task):
    odd = []
    binary_levels = 0
    for count in task:
        if count < 1:
            raise ValueError("A list must have at least one feasible gap")
        exponent = (count & -count).bit_length() - 1
        binary_levels += exponent
        odd_part = count >> exponent
        if odd_part > 1:
            odd.append(odd_part)
    return binary_levels, tuple(sorted(odd))


def direct_sum_of_moments(z):
    @cache
    def solve(task):
        if not any(n > 1 for n in task):
            return 1
        candidates = []
        for i, gaps in enumerate(task):
            for split in range(1, gaps):
                left = task[:i] + (split,) + task[i+1:]
                right = task[:i] + (gaps-split,) + task[i+1:]
                candidates.append(z * (solve(left) + solve(right)))
        return min(candidates)
    return solve


def check_independent_decisions():
    cases = 0
    for z in (Fraction(3, 2), 2, 3):
        solve = direct_sum_of_moments(z)
        for dims in range(1, 5):
            for task in combinations_with_replacement(range(1, 7), dims):
                expected = sum(n * z**d for d, n in depth_histogram(task).items())
                assert solve(task) == expected
                cases += 1
        # Check the individual factors of the separating example by all thresholds.
        for n in (5, 9, 27, 3, 135):
            assert solve((n,)) == sum(c * z**d for d, c in leaf_counts(n).items())
    return cases


def check_classification():
    by_shape, by_polynomial = {}, {}
    for dims in range(1, 5):
        for task in combinations_with_replacement(range(1, 15), dims):
            shape = normal_form(task)
            p = tuple(sorted((d, Fraction(n, prod(task))) for d, n in depth_histogram(task).items()))
            assert by_shape.setdefault(shape, p) == p
            assert by_polynomial.setdefault(p, shape) == shape
    return len(by_shape)


def separation(task):
    histogram = depth_histogram(task)
    size = prod(task)
    return (size, max(histogram), Fraction(sum(d*n for d, n in histogram.items()), size),
            Fraction(sum(2**d*n for d, n in histogram.items()), size))


if __name__ == "__main__":
    print(f"{check_independent_decisions()} adaptive decision-tree minima verified.")
    print(f"{check_classification()} distinct shapes matched their exact profiles.")
    for task, numerator in [((5, 9, 27), 1931776), ((3, 3, 135), 1907200)]:
        data = separation(task)
        assert data == (1215, 12, Fraction(1409, 135), Fraction(numerator, 1215))
        print(task, data)
