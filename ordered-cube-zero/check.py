"""Check exact pencil discriminants and lexicographic products."""

from itertools import product
from math import inf


def determinant(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def add(left, right):
    return tuple(tuple(a + b for a, b in zip(row, other)) for row, other in zip(left, right))


def multiply(left, right):
    return tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in zip(*right)) for row in left)


def discriminant(q1, q2):
    a = determinant(q1)
    c = determinant(q2)
    b = determinant(add(q1, q2)) - a - c
    return b * b - 4 * a * c


def check_pencils():
    q1 = ((1, 0), (0, 0))
    for epsilon in range(-4, 5):
        q2 = ((0, 1), (1, epsilon))
        assert discriminant(q1, q2) == epsilon ** 2
        for a, b, c, d in product(range(-2, 3), repeat=4):
            basis = ((a, b), (c, d))
            if determinant(basis) == 0:
                continue
            transpose = tuple(zip(*basis))
            congruent = [multiply(multiply(transpose, q), basis) for q in (q1, q2)]
            assert discriminant(*congruent) == determinant(basis) ** 4 * epsilon ** 2
    assert discriminant(q1, ((0, 0), (0, 1))) == 1
    assert discriminant(((1, 0), (0, -1)), ((0, 1), (1, 0))) == -4


def first_nonzero(vector):
    return next((i for i, value in enumerate(vector) if value), inf)


def basis_test(table):
    n = len(table)
    for i, j in product(range(n), repeat=2):
        level = first_nonzero(table[i][j])
        if level < inf and table[i][j][level] < 0:
            return False
        for a, b in product(range(i, n), range(j, n)):
            later = first_nonzero(table[a][b])
            if (a, b) != (i, j) and later < inf and not level < later:
                return False
    return True


def matrix_rank(matrix):
    from fractions import Fraction

    rows = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(rank + 1, len(rows)):
            multiple = rows[i][col] / rows[rank][col]
            rows[i] = [a - multiple * b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def check_extremal():
    zero = (0, 0, 0)
    e1, e2, e3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for a in (0, 1):
        table = ((e1, e2, e3), (e2, (0, 0, a), zero), (e3, zero, zero))
        assert basis_test(table)
        vectors = list(product(range(-2, 3), repeat=3))
        ranks = set()
        for vector in vectors:
            columns = [
                tuple(sum(vector[i] * table[i][j][k] for i in range(3)) for k in range(3))
                for j in range(3)
            ]
            rank = matrix_rank(tuple(zip(*columns)))
            ranks.add(rank)
            if vector[0]:
                assert rank == 3
            if vector <= zero:
                continue
            for other in vectors:
                if other > zero:
                    result = tuple(sum(other[j] * columns[j][k] for j in range(3)) for k in range(3))
                    assert result >= zero
        assert ranks == ({0, 1, 3} if a == 0 else {0, 1, 2, 3})
    assert not basis_test((((1, 0), (0, 0)), ((0, 0), (0, 1))))


def check_nonassociative_auxiliary():
    n = 5
    zero = (0,) * n
    basis = tuple(tuple(int(i == j) for i in range(n)) for j in range(n))
    table = [[zero for _ in range(n)] for _ in range(n)]
    for i, vector in enumerate(basis):
        table[0][i] = table[i][0] = vector
    table[1][1] = basis[2]
    table[1][2] = table[2][1] = basis[3]
    table[2][2] = basis[4]
    assert basis_test(table)

    def auxiliary(left, right):
        return tuple(
            sum(left[i] * right[j] * table[i][j][k] for i, j in product(range(n), repeat=2))
            for k in range(n)
        )

    x, y = basis[1:3]
    assert auxiliary(auxiliary(x, x), y) == basis[4]
    assert auxiliary(x, auxiliary(x, y)) == zero


if __name__ == "__main__":
    check_pencils()
    check_extremal()
    check_nonassociative_auxiliary()
    print("Verified exact pencil discriminants, flag multiplication, and distinct rank strata.")
