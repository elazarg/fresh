"""Verify the paired-minor counterexample with exact integer arithmetic."""

from fractions import Fraction
from itertools import combinations, permutations


A = (
    (-3, 3, -3, -1),
    (-3, 1, 3, 3),
    (-1, -3, -3, 3),
    (3, 3, -1, 3),
)

SELECTED = {
    (0, 1): {(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)},
    (0, 2): {(0, 1), (1, 2), (2, 3)},
    (0, 3): {(0, 1)},
    (1, 2): {(2, 3)},
    (1, 3): {(0, 1), (0, 3), (2, 3)},
    (2, 3): {(0, 1), (0, 3), (1, 2), (1, 3), (2, 3)},
}


def pair(i, j):
    return min(i, j), max(i, j)


def main():
    norm_squared = sum(value**2 for row in A for value in row)
    assert norm_squared == 112

    row_pair_sums = [
        sum((A[i][a] * A[j][b] - A[i][b] * A[j][a]) ** 2 for a, b in columns)
        for (i, j), columns in SELECTED.items()
    ]
    assert row_pair_sums == [684, 612, 324, 324, 612, 684]
    value = Fraction(sum(row_pair_sums), norm_squared**2)
    assert value == Fraction(405, 1568) > Fraction(1, 4)

    indices = range(len(A))
    shared_rows = (2, 3, 0, 1)
    forced_pairs = ((1, 3), (1, 3), (0, 2), (0, 2))
    for rows, shared, forced in zip(
        combinations(indices, 3), shared_rows, forced_pairs, strict=True
    ):
        left, right = (row for row in rows if row != shared)
        possible_pairs = {
            pair(left_col, right_col)
            for shared_col, left_col, right_col in permutations(indices, 3)
            if pair(shared_col, left_col) in SELECTED[pair(shared, left)]
            and pair(shared_col, right_col) in SELECTED[pair(shared, right)]
        }
        assert possible_pairs == {forced}
        assert forced not in SELECTED[pair(left, right)]

    print(f"Verified value {value} and clique number 2.")


if __name__ == "__main__":
    main()
