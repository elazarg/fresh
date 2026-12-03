from fractions import Fraction
from itertools import product
from math import erf, pi, prod, sqrt


def update(points, weights, distance):
    return {
        (x, y): sum(
            weights[z] for z in points if distance(x, z) != distance(y, z)
        )
        for x in points
        for y in points
    }


def check_weighted_prefix():
    alphabet = range(3)
    masses = [Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]
    quotient = [
        {(i, j): Fraction(0) if i == j else Fraction(3 + i + j, 7)
         for i in alphabet for j in alphabet}
    ]
    for _ in range(4):
        current = quotient[-1]
        quotient.append(update(alphabet, masses, lambda i, j: current[i, j]))

    def distance(time, x, y):
        prefix_mass = Fraction(1)
        for index, (i, j) in enumerate(zip(x, y)):
            if i != j:
                return prefix_mass * quotient[time + index][i, j]
            prefix_mass *= masses[i]
        return Fraction(0)

    points = list(product(alphabet, repeat=3))
    weights = {x: prod(masses[i] for i in x) for x in points}
    for time in range(2):
        actual = update(points, weights, lambda x, y: distance(time, x, y))
        assert all(actual[x, y] == distance(time + 1, x, y)
                   for x in points for y in points)


def check_rescaled_guessing():
    sigma = 0.15
    depth = 10

    def series(scale, noise, tail_terms):
        return sum(
            2.0 ** -ell * erf(scale * (1 - 2.0 ** -ell) / (sqrt(8) * noise))
            for ell in range(1, tail_terms + 1)
        )

    lo, hi = 0.1, 1.0
    assert series(lo, sigma, 40) > lo and series(hi, sigma, 40) < hi
    for _ in range(40):
        mid = (lo + hi) / 2
        if series(mid, sigma, 40) > mid:
            lo = mid
        else:
            hi = mid
    scale = (lo + hi) / 2
    points = list(product(range(2), repeat=depth))

    def distance(x, y):
        return next(
            (scale * 2.0 ** -j for j, (a, b) in enumerate(zip(x, y)) if a != b),
            0,
        )

    for index in range(5):
        x = (0,) * depth
        y = x[:index] + (1,) + x[index + 1:]
        mass = 2.0 ** -index
        average = sum(erf(abs(distance(x, z) - distance(y, z)) /
                          (sqrt(8) * sigma * mass)) for z in points) / len(points)
        assert abs(average / mass - scale) <= 2.0 ** (index - depth) + 1e-10
    assert 2 / (3 * sqrt(2 * pi)) > sigma
    return scale


def check_binary_tie():
    points = list(product(range(2), repeat=3))
    weights = dict.fromkeys(points, Fraction(1, len(points)))
    quotient = [Fraction(1, 4), Fraction(3, 4), Fraction(1)]

    def distance(time, x, y):
        for depth, (a, b) in enumerate(zip(x, y)):
            if a != b:
                return quotient[min(time + depth, 2)] / 2**depth
        return Fraction(0)

    for x, y, z in product(points, repeat=3):
        assert distance(0, x, y) <= distance(0, x, z) + distance(0, z, y)
    updated = update(points, weights, lambda x, y: distance(0, x, y))
    assert all(updated[x, y] == Fraction(3, 4)
               for x in points for y in points if x[0] != y[0])


if __name__ == "__main__":
    check_weighted_prefix()
    check_binary_tie()
    print(f"Weighted exact prefix and binary tie checks passed. Gaussian fixed scale "
          f"at sigma=0.15 is approximately {check_rescaled_guessing():.6f}.")
