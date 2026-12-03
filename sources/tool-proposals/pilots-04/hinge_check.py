"""Exact checks for the finite-star hinge note. Run with python3."""
from fractions import Fraction
from itertools import product


def axis(n, index):
    return tuple(Fraction(i == index) for i in range(n))


def center(point):
    shift = Fraction(2 * sum(point), len(point))
    return tuple(value - shift for value in point)


def flip(point, index):
    return tuple(-value if i == index else value for i, value in enumerate(point))


def integral(point):
    return all(value.denominator == 1 for value in point)


def closure(seed, neighbors):
    seen = {seed}
    pending = [seed]
    while pending:
        for state in neighbors(pending.pop()):
            if state not in seen:
                seen.add(state)
                pending.append(state)
    return seen


def legal_neighbors(point):
    yield from (flip(point, i) for i in range(len(point)))
    reflected = center(point)
    if integral(reflected):
        yield reflected


def neighbors_with_center_residue(state):
    point, residue = state
    for i in range(len(point)):
        yield flip(point, i), residue
    reflected = center(point)
    if integral(reflected):
        shift = point[0] - reflected[0]
        yield reflected, (residue + shift) % 4


def matrix_neighbors(columns):
    yield tuple(center(column) for column in columns)
    for i in range(len(columns)):
        yield tuple(flip(column, i) for column in columns)


def apply(columns, point):
    return tuple(sum(c * value for c, value in zip(row, point)) for row in zip(*columns))


def sign_variants(point):
    return {tuple(s * v for s, v in zip(signs, point))
            for signs in product((-1, 1), repeat=len(point))}


def main():
    pitch = (0, 0, 3)
    assert closure(pitch, legal_neighbors) == sign_variants(pitch) | sign_variants((2, 2, 1))
    assert flip(center(pitch), 1) == (-2, 2, 1)

    states = closure((pitch, 0), neighbors_with_center_residue)
    assert states == (
        {(point, 0) for point in sign_variants(pitch)}
        | {(point, 2) for point in sign_variants((2, 2, 1))}
    )

    group = closure(tuple(axis(4, i) for i in range(4)), matrix_neighbors)
    assert len(group) == 192
    assert sum(integral(matrix[0]) for matrix in group) == 64
    first = axis(4, 0)
    assert center(flip(flip(center(first), 0), 1)) == axis(4, 1)
    assert closure(first, legal_neighbors) == sign_variants(first)
    perms = ((0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0))
    for point in product(range(-2, 3), repeat=4):
        endpoints = {apply(matrix, point) for matrix in group}
        lattice_endpoints = {endpoint for endpoint in endpoints if integral(endpoint)}
        legal = closure(point, legal_neighbors)
        if sum(point) % 2 == 0:
            assert legal == lattice_endpoints == endpoints
        else:
            expected = set()
            for perm in perms:
                expected.update(sign_variants(tuple(point[i] for i in perm)))
            assert lattice_endpoints == expected
            assert len({tuple(map(abs, endpoint)) for endpoint in lattice_endpoints}) == 4
            assert legal == sign_variants(point)
    for n in range(4, 33, 4):
        a = n // 4
        point = tuple(a * value for value in axis(n, 0))
        intermediate = center(point)
        assert not integral(intermediate)
        for i in range(n // 2):
            intermediate = flip(intermediate, i)
        assert center(intermediate) == (1 - a,) + (1,) * (n // 2 - 1) + (0,) * (n // 2)
        assert closure(point, legal_neighbors) == {point, flip(point, 0)}
    print("Degree 3 example, degree 4 group and 625 seeds, and eight higher-family witnesses passed.")


if __name__ == "__main__":
    main()
