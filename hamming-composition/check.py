"""Check the finite Hamming convolution examples with exact arithmetic."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, isqrt


@lru_cache(maxsize=None)
def law(n, a, b):
    if a > n // 2:
        return {n - k: mass for k, mass in law(n, n - a, b).items()}
    if b > a:
        return law(n, b, a)
    return {
        a + b - 2 * overlap: Fraction(
            comb(a, overlap) * comb(n - a, b - overlap), comb(n, b)
        )
        for overlap in range(max(0, a + b - n), min(a, b) + 1)
    }


def contributions(n, a, b, c, k):
    return [
        mass * law(n, distance, c).get(k, 0)
        for distance, mass in law(n, a, b).items()
    ]


def threshold_product(table, first, second):
    return set().union(*(table[a, b] for a, b in product(first, second)))


def direct_law(n, a, b):
    first = (1 << a) - 1
    counts = Counter(
        (first ^ second).bit_count()
        for second in range(1 << n)
        if second.bit_count() == b
    )
    total = sum(counts.values())
    return {k: Fraction(count, total) for k, count in counts.items()}


def check_small_dimensions():
    first_peak_failure = None
    first_threshold_failure = None
    for n in range(1, 5):
        distances = range(n + 1)
        pair_laws = {(a, b): law(n, a, b) for a, b in product(distances, repeat=2)}
        assert all(row == direct_law(n, a, b) for (a, b), row in pair_laws.items())
        for a, b, c, k in product(distances, repeat=4):
            left = contributions(n, a, b, c, k)
            right = contributions(n, b, c, a, k)
            assert sum(left) == sum(right)
            if max(left) != max(right) and first_peak_failure is None:
                first_peak_failure = n, a, b, c, k

        largest_nonempty_threshold = min(max(row.values()) for row in pair_laws.values())
        thresholds = sorted({p for row in pair_laws.values() for p in row.values()})
        for threshold in thresholds:
            table = {
                pair: {k for k, p in row.items() if p >= threshold}
                for pair, row in pair_laws.items()
            }
            if threshold > largest_nonempty_threshold:
                assert any(not outputs for outputs in table.values())
                continue
            for a, b, c in product(distances, repeat=3):
                left = threshold_product(table, table[a, b], {c})
                right = threshold_product(table, {a}, table[b, c])
                if left != right and first_threshold_failure is None:
                    first_threshold_failure = n, threshold, a, b, c, left, right

    assert first_peak_failure == (4, 1, 1, 2, 2)
    assert first_threshold_failure == (4, Fraction(1, 4), 1, 1, 2, {2}, {0, 2, 4})
    assert sorted(contributions(4, 1, 1, 2, 2)) == [Fraction(1, 4), Fraction(1, 2)]
    assert contributions(4, 1, 2, 1, 2) == [Fraction(3, 8), Fraction(3, 8)]


def check_large_examples():
    for n in (256, 4096, 4097, 65536):
        m = isqrt(n) // 4
        a, b, c = m, n - m, n // 2
        k = n - c
        left = contributions(n, a, b, c, k)
        right = contributions(n, b, c, a, k)
        assert sum(left) == sum(right)
        ratio = max(left) / max(right)
        assert 4 * ratio**2 > m
        print(f"n={n:>5}  m={m:>2}  max-witness ratio={float(ratio):.6f}")


if __name__ == "__main__":
    check_small_dimensions()
    check_large_examples()
