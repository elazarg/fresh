"""Exact finite checks for switching.md. Run with Python 3."""

from fractions import Fraction
from math import factorial


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def multiply(left, right):
    columns = list(zip(*right))
    return [[sum(x * y for x, y in zip(row, col)) for col in columns] for row in left]


def check_three_phase_chain():
    common = Fraction(1, 3)
    phases = []
    # Spectral projections onto constants, the contrast plane, and the weak-edge contrast.
    for weak_pair in [(0, 1), (1, 2), (2, 0)]:
        v = [int(i == weak_pair[0]) - int(i == weak_pair[1]) for i in range(3)]
        matrix = []
        for i in range(3):
            row = []
            for j in range(3):
                plane = int(i == j) - common
                weak = Fraction(v[i] * v[j], 2)
                row.append(common + weak / 4 + (plane - weak) / 16)
            matrix.append(row)
        assert all(sum(row) == 1 and min(row) > 0 for row in matrix)
        assert matrix == [list(col) for col in zip(*matrix)]
        phases.append(matrix)

    cycle = multiply(multiply(phases[0], phases[1]), phases[2])
    power = identity(3)
    observed = []
    for m in range(25):
        observed.append(power[0][2] - power[1][2])
        power = multiply(power, cycle)
    assert observed[1] == Fraction(9, 4096)
    assert all(value > 0 for value in observed[1:7]) and observed[7] < 0
    half_trace, damping = Fraction(115, 128), Fraction(1, 512)
    for m in range(23):
        assert observed[m + 2] == 2 * half_trace * damping * observed[m + 1] - damping**2 * observed[m]
    print("Three positive symmetric phases, first contrary ranking at period 7, recurrence exact through 24")


def commutator(left, right):
    def inverse(word):
        return [(name, -sign) for name, sign in reversed(word)]
    return left + right + inverse(left) + inverse(right)


def balanced_word(order, direction):
    if order == 1:
        return [(direction, 1)]
    half = order // 2
    odd = half if half % 2 else half - 1
    if order % 2 == 0:
        return commutator(balanced_word(odd, "A"), balanced_word(order - odd, "B"))
    even = half if half % 2 == 0 else half + 1
    if direction == "A":
        return commutator(balanced_word(even, "K"), balanced_word(order - even, "B"))
    return commutator(balanced_word(order - even, "A"), balanced_word(even, "K"))


def check_coefficient(word, r):
    size = 2
    ident = identity(size)
    zero = [[0, 0], [0, 0]]
    a = [[1, 0], [0, -1]]
    b = [[0, 1], [1, 0]]
    skew = [[0, 1], [-1, 0]]
    total = [ident] + [zero] * r
    for name, sign in word:
        h = a if name == "A" else b
        updated = [[[0, 0], [0, 0]] for _ in range(r + 1)]
        for j in range(r + 1):
            factor = Fraction(sign**j, factorial(j))
            stage_power = h if j % 2 else ident
            for k in range(r + 1 - j):
                term = multiply(total[k], stage_power)
                for i in range(size):
                    for col in range(size):
                        updated[k + j][i][col] += factor * term[i][col]
        total = updated
    assert total[0] == ident and all(matrix == zero for matrix in total[1:r])
    assert total[r] == [[2**(r - 1) * x for x in row] for row in skew]


def check_words():
    word = [("B", 1)]
    for r in range(1, 9):
        if r % 2 == 0:
            shorter = balanced_word(r, "K")
            check_coefficient(word, r)
            check_coefficient(shorter, r)
            assert len(word) == 3 * 2**(r - 1) - 2
            assert 2*r - 1 <= len(shorter) <= 2*(r*r - 2)
            print(f"Order {r}, plain and balanced lengths {len(word)} and {len(shorter)}, coefficient {2**(r-1)} K")
        word = commutator([("A", 1)], word)


if __name__ == "__main__":
    check_three_phase_chain()
    check_words()
