"""Independent integer search and exact two-wave checks for the sine-Euler threshold."""

from fractions import Fraction
from itertools import combinations, product
from math import isqrt


def norm_sq(vector):
    return sum(value**2 for value in vector)


def determinant(left, right):
    return left[0] * right[1] - left[1] * right[0]


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def constructive_pair(order):
    root = isqrt(order)
    if root * root == order:
        return (root, 0), (1, root)
    radius = root + 1
    difference = radius**2 - order
    displacement = isqrt(difference)
    remainder = difference - displacement**2
    return (radius + displacement, 1), (remainder, radius - displacement)


def search_pairs(order, cap_sq):
    half = min(isqrt(cap_sq), (order - 1) // 2)
    vectors = [
        (x, y)
        for x, y in product(range(-half, half+1), repeat=2)
        if (x > 0 or (x == 0 and y > 0)) and x*x+y*y <= cap_sq
    ]
    best, witness = cap_sq + 1, None
    for left, right in combinations(vectors, 2):
        lengths = norm_sq(left), norm_sq(right)
        if lengths[0] == lengths[1] or max(lengths) >= best:
            continue
        area = determinant(left, right)
        if area and area % order == 0:
            best, witness = max(lengths), (left, right)
    return best, witness


def check_two_wave(order, left, right):
    modes = left, (-left[0], -left[1]), right, (-right[0], -right[1])
    coefficients = {}
    for k, l in combinations(modes, 2):
        output = tuple(a + b for a, b in zip(k, l))
        area = determinant(k, l)
        difference = Fraction(1, norm_sq(k)) - Fraction(1, norm_sq(l))
        assert area % order == 0 or difference == 0
        # Each cosine has Fourier coefficient 1/2. Use the unordered convention.
        coefficients[output] = coefficients.get(output, 0) + area * difference / 4
    target = tuple(a + b for a, b in zip(left, right))
    assert coefficients[target] != 0
    return coefficients[target]


def check_small_supports():
    vectors = [
        vector for vector in product(range(-2, 3), repeat=2)
        if 0 < norm_sq(vector) <= 4 and (vector[0] > 0 or (vector[0] == 0 and vector[1] > 0))
    ]
    checked = 0
    for enabled in product((False, True), repeat=len(vectors)):
        positive = tuple(vector for vector, include in zip(vectors, enabled) if include)
        support = set(positive) | {(-x, -y) for x, y in positive}
        outputs = {}
        for k, l in combinations(support, 2):
            area = determinant(k, l)
            if area and norm_sq(k) != norm_sq(l):
                output = (k[0] + l[0], k[1] + l[1])
                outputs[output] = outputs.get(output, 0) + 1
        if outputs:
            assert any(count == 1 and output not in support for output, count in outputs.items())
            assert len({(x % 17, y % 17) for x, y in outputs}) == len(outputs)
        checked += 1
    return checked


def main():
    tested = 0
    samples = {}
    for order in range(25, 202, 2):
        proposed = constructive_pair(order)
        assert determinant(*proposed) == order
        cap_sq = max(map(norm_sq, proposed))
        check_two_wave(order, *proposed)
        best, witness = search_pairs(order, cap_sq)
        assert witness is not None and best >= order + 1
        square = isqrt(order) ** 2 == order
        assert (best == order + 1) == square
        assert determinant(*witness) ** 2 + dot(*witness) ** 2 == (
            norm_sq(witness[0]) * norm_sq(witness[1])
        )
        if order >= 65:
            assert 16 * cap_sq < order**2
        if order in (25, 27, 49, 101):
            samples[order] = best
        tested += 1

    for m in (7, 9, 25, 101):
        order = m*m
        left, right = (m, 0), (m, m)
        assert check_two_wave(order, left, right) == Fraction(1, 8)
        assert 16 * norm_sq(right) < order**2

    print(f"{tested} odd sizes, {check_small_supports()} small symmetric supports, and four fixed-amplitude examples passed.")
    print(f"Minimum squared pair radii at selected sizes: {samples}")


if __name__ == "__main__":
    main()
