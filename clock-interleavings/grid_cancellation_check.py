"""Independent path counts and a numerical cancellation witness. Python standard library."""

import cmath
import math
from collections import Counter
from fractions import Fraction
from itertools import combinations


def central_patch(n, half_time, half_height):
    return {(i, j) for i in range(n) for j in range(n)
            if abs(i + j + 1 - n) <= half_time and abs(j - i) <= half_height}


def column_prefixes(n, cells):
    table = []
    for i in range(n):
        column = [0]
        for j in range(n):
            column.append(column[-1] + int((i, j) in cells))
        table.append(column)
    return table


def explicit_histogram(n, cells):
    counts = Counter()
    for east_slots in combinations(range(2 * n), n):
        heights = [slot - i for i, slot in enumerate(east_slots)]
        counts[sum(j < heights[i] for i, j in cells)] += 1
    return counts


def dynamic_histogram(n, cells):
    prefix = column_prefixes(n, cells)
    counts = [Counter({0: 1}) for _ in range(n + 1)]
    for i in range(n):
        for j in range(n + 1):
            shift = prefix[i][j]
            new = Counter({v + shift: count for v, count in counts[j].items()})
            if j:
                new.update(counts[j - 1])
            counts[j] = new
    return counts[-1]


def centered_mean(n, prefix, support_size, angle):
    factors = [cmath.exp(1j * angle * h) for h in range(n + 1)]
    values = [1.0 + 0j] * (n + 1)
    for i, column in enumerate(prefix, 1):
        for j in range(1, n + 1):
            # A uniform path ending here has final step east with probability i/(i+j).
            values[j] = (i * values[j] * factors[column[j]] + j * values[j - 1]) / (i + j)
    return values[-1] * cmath.exp(-0.5j * angle * support_size)


def bracketed_root(f, lower, upper):
    assert f(lower) > 0 > f(upper)
    for _ in range(48):
        middle = (lower + upper) / 2
        if f(middle) > 0:
            lower = middle
        else:
            upper = middle
    return (lower + upper) / 2


def certified_cosine_sign(histogram, support_size, angle):
    """Enclose the mean cosine by a rational Taylor expansion and a uniform remainder."""
    assert support_size % 2 == 0
    total = sum(histogram.values())
    center = support_size // 2
    approximation = Fraction()
    for j in range(10):
        moment = sum(c * (k - center) ** (2 * j) for k, c in histogram.items())
        approximation += (-1) ** j * angle ** (2 * j) * moment / (math.factorial(2 * j) * total)
    error = (angle * center) ** 20 / math.factorial(20)
    return approximation - error, approximation + error


def verify():
    for n in range(1, 8):
        full = {(i, j) for i in range(n) for j in range(n)}
        patch = central_patch(n, max(1, n // 4), 1)
        asymmetric = {(i, j) for i, j in full if (i * i + 3 * j) % 5 < 2}
        for cells in (full, patch, asymmetric):
            histogram = dynamic_histogram(n, cells)
            assert histogram == explicit_histogram(n, cells)
            assert sum(histogram.values()) == math.comb(2 * n, n)
            exact_mean = sum(count * cmath.exp(0.3j * (k - len(cells) / 2))
                             for k, count in histogram.items()) / math.comb(2 * n, n)
            dp_mean = centered_mean(n, column_prefixes(n, cells), len(cells), 0.3)
            assert abs(dp_mean - exact_mean) < 1e-12
            if cells == {(j, i) for i, j in cells}:
                assert all(histogram[k] == histogram[len(cells) - k] for k in histogram)
        assert abs(centered_mean(n, column_prefixes(n, full), n * n, math.pi / n)) < 1e-12
    print("Exact histograms agree with explicit shuffles for n = 1,...,7.")
    n = 128
    patch = central_patch(n, 32, 5)
    histogram = dynamic_histogram(n, patch)
    assert sum(histogram.values()) == math.comb(2 * n, n)
    assert all(histogram[k] == histogram[len(patch) - k] for k in histogram)
    assert certified_cosine_sign(histogram, len(patch), Fraction(131, 10000))[0] > 0
    assert certified_cosine_sign(histogram, len(patch), Fraction(132, 10000))[1] < 0
    print("Exact rational bounds certify a zero between 0.0131 and 0.0132 for n=128.")


if __name__ == "__main__":
    verify()
    for n in (64, 128, 256):
        cells = central_patch(n, n // 4, math.isqrt(n) // 2)
        size = len(cells)
        prefix = column_prefixes(n, cells)

        def mean(angle):
            value = centered_mean(n, prefix, size, angle)
            assert abs(value.imag) < 1e-11
            return value.real

        test_angle = 2 * math.pi / size
        root = bracketed_root(mean, 0, test_angle)
        print(f"n={n:3d}  cells={size:4d}  mean at 2pi/cells={mean(test_angle):+.6f}"
              f"  root={root:.9f}  uniform first zero={math.pi/n:.9f}")
