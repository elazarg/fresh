"""Check the erasure bounds using only exact rational arithmetic."""

from fractions import Fraction
from random import Random


def resolvent(matrix, erase):
    """Return (1 - erase) times the inverse of I - erase * matrix."""
    size = len(matrix)
    rows = [
        [int(i == j) - erase * entry for j, entry in enumerate(row)]
        + [Fraction(int(i == j)) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for i, row in enumerate(rows):
        pivot = next(j for j in range(i, size) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], row
        row = [entry / rows[i][i] for entry in rows[i]]
        rows[i] = row
        for j, other in enumerate(rows):
            if j != i:
                rows[j] = [old - other[i] * new for old, new in zip(other, row)]
    return [[(1 - erase) * entry for entry in row[size:]] for row in rows]


def product(first, second):
    columns = list(zip(*second))
    return [[sum(x * y for x, y in zip(row, col)) for col in columns] for row in first]


def permute(permutation):
    return [
        [Fraction(int(destination == j)) for j in range(len(permutation))]
        for destination in permutation
    ]


def sample_matrix(size, rng):
    """Mix symmetrized permutation matrices with equal weights."""
    permutations = [rng.sample(range(size), size) for _ in range(rng.randrange(1, 5))]
    return [
        [
            Fraction(
                sum((perm[i] == j) + (perm[j] == i) for perm in permutations),
                2 * len(permutations),
            )
            for j in range(size)
        ]
        for i in range(size)
    ]


def isolate(matrix, i):
    modified = [row.copy() for row in matrix]
    for j in range(len(matrix)):
        if i != j:
            modified[i][i] += matrix[i][j]
            modified[j][j] += matrix[j][i]
            modified[i][j] = modified[j][i] = Fraction(0)
    return modified


def check_bounds(matrix, retained, erase):
    size = len(matrix)
    stopping = resolvent(matrix, erase)
    recorded = product(stopping, retained)
    bound = erase / (1 + erase / (size - 2)) if size > 2 else 0
    assert (recorded == list(map(list, zip(*recorded)))) == (
        product(matrix, retained) == product(retained, matrix)
    )
    for i in range(size):
        assert sum(stopping[i]) == sum(recorded[i]) == 1
        modified = resolvent(isolate(matrix, i), erase)
        for j in range(size):
            if i == j:
                continue
            first_entry = stopping[j][i] / stopping[i][i]
            assert 0 <= first_entry <= 1
            assert modified[j][j] - stopping[j][j] <= first_entry * (1 - stopping[i][j])
            assert first_entry * (1 - stopping[i][j]) <= 1 - stopping[i][i]
            assert stopping[i][j] <= erase / (1 + erase)
            assert abs(recorded[i][j] - recorded[j][i]) <= bound


def main():
    rng = Random(641)
    examples = 0
    samples = 0
    for size in range(2, 8):
        for erase in (Fraction(1, 9), Fraction(1, 2), Fraction(8, 9)):
            if size >= 3:
                loopless_block = [
                    [
                        Fraction(int(i == j)) if 0 in (i, j)
                        else Fraction(int(i != j), size - 2)
                        for j in range(size)
                    ]
                    for i in range(size)
                ]
                retained = permute([1, 0, *range(2, size)])
                recorded = product(resolvent(loopless_block, erase), retained)
                assert recorded[0][1] == 1
                assert 1 - recorded[1][0] == erase / (1 + erase / (size - 2))
                check_bounds(loopless_block, retained, erase)
                examples += 1
            for _ in range(10):
                check_bounds(sample_matrix(size, rng), sample_matrix(size, rng), erase)
                samples += 1
    print(f"Checked {examples} attaining examples and {samples} rational samples.")


if __name__ == "__main__":
    main()
