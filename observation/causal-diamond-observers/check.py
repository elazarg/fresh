"""Exact checks for the boosted symmetry and tetrahedral distance fibers."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product


def combine(*terms):
    result = defaultdict(Q)
    for factor, polynomial in terms:
        for exponent, coefficient in polynomial.items():
            result[exponent] += factor * coefficient
    return {exponent: coefficient for exponent, coefficient in result.items() if coefficient}


def act(matrix, polynomial):
    result = defaultdict(Q)
    for exponent, coefficient in polynomial.items():
        for i, row in enumerate(matrix):
            if exponent[i]:
                for j, scale in enumerate(row):
                    moved = list(exponent)
                    moved[i] -= 1
                    moved[j] += 1
                    result[tuple(moved)] += coefficient * exponent[i] * scale
    return {exponent: coefficient for exponent, coefficient in result.items() if coefficient}


def check_boost():
    for velocity in (Q(1, 3), Q(1, 2), Q(-3, 5)):
        x_matrix = ((0, 0, 0), (0, 0, -1), (0, 1, 0))
        y_matrix = ((0, 0, -velocity), (0, 0, -1), (-velocity, 1, 0))
        for matrix, axis in ((x_matrix, (1, 0, 0)), (y_matrix, (1, velocity, 0))):
            signature = (-1, 1, 1)
            for i, j in product(range(3), repeat=2):
                assert signature[i] * matrix[i][j] + signature[j] * matrix[j][i] == 0
            assert tuple(sum(a*b for a, b in zip(row, axis)) for row in matrix) == (0, 0, 0)

        nonzero = False
        for exponent in product(range(6), repeat=3):
            if sum(exponent) > 5:
                continue
            monomial = {exponent: Q(1)}
            xy = act(x_matrix, act(y_matrix, monomial))
            yx = act(y_matrix, act(x_matrix, monomial))
            bracket = combine((1, xy), (-1, yx))
            left = act(x_matrix, combine((1, act(y_matrix, act(y_matrix, monomial))),
                                         (1-velocity**2, monomial)))
            right = act(y_matrix, combine((1, xy), (1, bracket), (1, monomial)))
            assert left == right
            nonzero |= bool(left)
        assert nonzero


def check_tetrahedron():
    centers = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))

    def distances(point, stations):
        return tuple(sum((x-y)**2 for x, y in zip(point, station)) for station in stations)

    def reflect(point, normal, constant):
        offset = sum(a*x for a, x in zip(normal, point)) - constant
        scale = Q(2*offset, sum(a*a for a in normal))
        return tuple(x-scale*a for a, x in zip(normal, point))

    normals = ((1, 1, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1))
    constants = (1, 0, 0, 0)
    for point in product(range(-2, 3), repeat=3):
        for index, (normal, constant) in enumerate(zip(normals, constants)):
            stations = tuple(c for i, c in enumerate(centers) if i != index)
            reflected = reflect(point, normal, constant)
            assert distances(point, stations) == distances(reflected, stations)
            assert reflect(reflected, normal, constant) == point
            if reflected != point:
                assert distances(point, centers) != distances(reflected, centers)
        # Coordinate-face reflections generate central inversion; it conjugates the fourth
        # face to its parallel counterpart sum(x)=-1. The pair translates by (4/3,)*3.
        translated = reflect(reflect(point, normals[0], -1), normals[0], 1)
        assert translated == tuple(x + Q(4, 3) for x in point)


def main():
    check_boost()
    check_tetrahedron()
    print("Boosted common operator and exact tetrahedral reflection geometry passed.")


if __name__ == "__main__":
    main()
