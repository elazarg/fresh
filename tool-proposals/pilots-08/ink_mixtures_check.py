"""Verify the two-site convention and cubic example with exact rationals."""
from fractions import Fraction
from itertools import permutations
from math import prod


def surviving_red(c, transported):
    return sum(c * r / (c + r) for r in transported)


def transport(kernel, mixture):
    return [sum(a * b for a, b in zip(row, mixture)) for row in kernel]


def cubic_kernel(roots, epsilon):
    return [
        [Fraction(1, 3) + epsilon * a * b for b in (1, -1, 0)]
        for a in roots
    ]


def check_cubic():
    plus = (-7, 0, 7)
    minus = (-8, 3, 5)
    assert [[sum(a**k for a in roots) for k in range(1, 4)]
            for roots in (plus, minus)] == [[0, 98, 0], [0, 98, -360]]
    cases = 0
    for divisor in (48, 96, 192, 384):
        epsilon = Fraction(1, divisor)
        k_plus, k_minus = (cubic_kernel(roots, epsilon) for roots in (plus, minus))
        for kernel in (k_plus, k_minus):
            assert all(sum(row) == 1 and min(row) > 0 for row in kernel)
            assert all(sum(column) == 1 for column in zip(*kernel))
        distance = min(
            max(abs(a - b) for row, other in zip(k_plus, permuted)
                for a, b in zip(row, other))
            for permuted in permutations(k_minus)
        )
        assert distance == 3 * epsilon
        for c in (Fraction(1, 5), Fraction(1, 2), Fraction(2)):
            a = c + Fraction(1, 3)
            for i in range(11):
                for j in range(11 - i):
                    mixture = [Fraction(x, 10) for x in (i, j, 10 - i - j)]
                    t = epsilon * (mixture[0] - mixture[1])
                    p = transport(k_plus, mixture)
                    q = transport(k_minus, mixture)
                    measured = surviving_red(c, p) - surviving_red(c, q)
                    denominator = prod(c + r for r in p + q)
                    formula = 120 * c**2 * (3 * a**2 - 49 * t**2) * t**3
                    assert measured * denominator == formula
                    cases += 1
    print(f"Verified {cases} exact cubic comparisons and row-matching distances.")


def check_two_sites():
    c = Fraction(1, 2)
    assert surviving_red(c, (1, 0)) == Fraction(1, 3)
    assert surviving_red(c, (Fraction(3, 4), Fraction(1, 4))) == Fraction(7, 15)
    for k in (Fraction(0), Fraction(2, 3), Fraction(1, 2), Fraction(1)):
        kernel = ((k, 1 - k), (1 - k, k))
        t = Fraction(1, 4)
        mixture = ((1 + t) / 2, (1 - t) / 2)
        measured = surviving_red(c, transport(kernel, mixture))
        a = c + Fraction(1, 2)
        reciprocal_sum = 2 * a / (a**2 - t**2 * (k - Fraction(1, 2))**2)
        assert measured == 2 * c - c**2 * reciprocal_sum
    print("Verified both original two-site examples and the projection formula.")


if __name__ == "__main__":
    check_two_sites()
    check_cubic()
