from fractions import Fraction
from itertools import product
from math import lcm
from random import Random


def witnesses(matrix, masses):
    n = len(masses)
    out = [[0] * n for _ in masses]
    for i, row in enumerate(matrix):
        for j in range(i):
            value = sum(w for x, y, w in zip(row, matrix[j], masses) if x != y)
            out[i][j] = out[j][i] = value
    return out


def gap(matrix):
    distinct = sorted({value for row in matrix for value in row})
    return distinct[-1] - distinct[-2]


def padding(total, count, forbidden):
    average = total / count
    radius = min(average, Fraction(1, 2) - average) / 2
    assert 0 < average < Fraction(1, 2)
    step = radius / count
    offsets = range(1 - count, count, 2)
    while True:
        pile = [average + offset * step for offset in offsets]
        if not forbidden.intersection(pile):
            return pile
        step /= 2


def construction(word):
    length = len(word)
    epsilon = Fraction(1, 100 * length)
    total = 4 * (length + 1)
    masses = [Fraction(3, 2), Fraction(3, 2), 1 - epsilon * word[0], Fraction(1)]
    forbidden = set(masses)
    terminal = Fraction(1)
    for index, digit in enumerate(word[1:], start=1):
        terminal += epsilon * digit
        scales = [terminal / 2**k for k in range(index + 1)]
        masses.extend(scales[1:])
        masses.append(scales[-1])
        forbidden.update(scales)
    masses.extend(padding(total - sum(masses), 2 * total, forbidden))
    denominator = lcm(epsilon.denominator, *(mass.denominator for mass in masses))
    masses = [int(mass * denominator) for mass in masses]
    assert sum(masses) == total * denominator
    matrix = [[0 if i == j else (3 if i < 2 and j < 2 else total) * denominator
               for j in range(len(masses))] for i in range(len(masses))]
    return matrix, masses, int(epsilon * denominator), (total - 3) * denominator


def check_word(word):
    matrix, masses, step, delimiter = construction(word)
    past = {}
    for t in range(2 * len(word) + 4):
        digit = word[min(t // 2, len(word) - 1)]
        expected = step * digit if t % 2 else delimiter
        assert gap(matrix) == expected, (word, t)
        if t % 2 in past:
            old = past[t % 2]
            if t % 2:
                assert all(x <= y for row, new in zip(old, matrix) for x, y in zip(row, new))
            else:
                assert all(x >= y for row, new in zip(old, matrix) for x, y in zip(row, new))
        past[t % 2] = matrix
        if t >= 2 * len(word):
            assert witnesses(witnesses(matrix, masses), masses) == matrix
        matrix = witnesses(matrix, masses)


if __name__ == "__main__":
    masses = [60, 60, 32, 40, 22, 22, 13, 13, 26]
    small = [[0 if i == j else 120 if i < 2 and j < 2 else sum(masses)
              for j in range(len(masses))] for i in range(len(masses))]
    for expected in [168, 8, 168, 4, 168, 8, 168, 8]:
        assert gap(small) == expected
        small = witnesses(small, masses)
    scripts = [word for n in range(1, 5) for word in product((1, 2), repeat=n)]
    rng = Random(67192)
    scripts.extend(tuple(rng.choice((1, 2)) for _ in range(n)) for n in range(5, 10) for _ in range(2))
    for word in scripts:
        check_word(word)
    print(f"Direct exact witness updates verified {len(scripts)} scripts, both parity monotonicities, and eventual period two.")
