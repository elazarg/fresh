"""Check the fixed signed-matrix realization by exact cylinder multiplication."""

from fractions import Fraction
from itertools import product
from math import prod

from check import SIGNS, SKIP, check_kernel, evaluator


def model(initial, matrices, terminal):
    sensors = ("s", *matrices, "e")
    stage_count = len(initial) + 2
    start, end = 0, stage_count - 1
    states = tuple(product(range(stage_count), SIGNS, *([SIGNS] * len(sensors))))
    readouts = tuple(dict(zip(sensors, x[2:])) for x in states)
    transition = []

    def perturbation(x, signs_x, y, signs_y):
        source, left_hidden, *_ = x
        target, right_hidden, *_ = y
        if source == end or target == start:
            return 0
        if source == start:
            if target == end:
                return signs_x["s"] * sum(a * b for a, b in zip(initial, terminal)) * signs_y["e"]
            return signs_x["s"] * initial[target - 1] * right_hidden
        row = source - 1
        if target == end:
            return left_hidden * signs_y["e"] * sum(
                signs_x[letter] * sum(a * b for a, b in zip(matrix[row], terminal))
                for letter, matrix in matrices.items()
            )
        return left_hidden * right_hidden * sum(
            signs_x[letter] * matrix[row][target - 1] for letter, matrix in matrices.items()
        )

    for x, signs_x in zip(states, readouts):
        transition.append(tuple(
            perturbation(x, signs_x, y, signs_y) for y, signs_y in zip(states, readouts)
        ))
    multiplier = 2 * max(1, max(abs(value) for row in transition for value in row))
    return (
        tuple(tuple(multiplier + value for value in row) for row in transition),
        readouts,
        multiplier * len(states),
        stage_count,
        Fraction(1, multiplier),
    )


def parity_moment(matrix, emissions, denominator, schedule):
    columns = tuple(zip(*matrix))
    weights = [state[schedule[0]] for state in emissions]
    for sensor in schedule[1:]:
        weights = [
            state[sensor] * sum(weight * entry for weight, entry in zip(weights, column))
            for state, column in zip(emissions, columns)
        ]
    return Fraction(sum(weights), len(emissions) * denominator ** (len(schedule) - 1))


def check_examples(initial, matrices, terminal, cases, full_through):
    matrix, emissions, denominator, stages, scale = model(initial, matrices, terminal)
    check_kernel(matrix, denominator)
    reversed_matrix = tuple(zip(*matrix))
    forward = evaluator(matrix, emissions, denominator)
    backward = evaluator(reversed_matrix, emissions, denominator)
    full_cylinders = 0
    tested_schedules = 0
    for interior, amplitude in cases:
        schedule = ("s", *interior, "e")
        contrast = amplitude * scale ** (len(schedule) - 1) / stages ** len(schedule)
        assert parity_moment(matrix, emissions, denominator, schedule) == contrast
        assert parity_moment(reversed_matrix, emissions, denominator, schedule) == 0
        tested_schedules += 1
        if len(schedule) <= full_through:
            baseline = Fraction(1, 2 ** len(schedule))
            for signs in product(SIGNS, repeat=len(schedule)):
                transcript = tuple(zip(schedule, signs))
                assert forward(transcript) == baseline * (1 + contrast * prod(signs))
                assert backward(transcript) == baseline
                for index in range(len(schedule)):
                    skipped = transcript[:index] + (SKIP,) + transcript[index + 1:]
                    assert forward(skipped) == 2 * baseline
                    assert backward(skipped) == 2 * baseline
                full_cylinders += 1
    return tested_schedules, full_cylinders


def check_tensor_identity():
    matrix = ((1, 2, 3), (3, 1, 2), (2, 3, 1))
    reverse = tuple(zip(*matrix))
    sensors = ("s", "a", "e")
    emissions = tuple({c: 1 if i == j else -1 for j, c in enumerate(sensors)} for i in range(3))
    forward = evaluator(matrix, emissions, 6)
    backward = evaluator(reverse, emissions, 6)
    pairs = tuple(product(range(6), repeat=2))

    def entry(i, j, sensor, sign):
        if i // 3 != j // 3 or emissions[i % 3][sensor] != sign:
            return 0
        return (matrix if i < 3 else reverse)[i % 3][j % 3]

    tensors = {
        sensor: tuple(
            tuple(sum(entry(i, p, sensor, s) * entry(j, q, sensor, s) for s in SIGNS) for p, q in pairs)
            for i, j in pairs
        )
        for sensor in sensors
    }
    for length in range(5):
        schedule = ("s", *("a",) * length, "e")
        expected = 0
        for signs in product(SIGNS, repeat=len(schedule)):
            transcript = tuple(zip(schedule, signs))
            expected += (forward(transcript) - backward(transcript)) ** 2
        weights = [1 if i // 3 == j // 3 else -1 for i, j in pairs]
        for sensor in schedule:
            weights = [sum(x * y for x, y in zip(weights, col)) for col in zip(*tensors[sensor])]
        assert Fraction(sum(weights), 9 * 6 ** (2 * len(schedule))) == expected


def main():
    balanced = check_examples(
        (1, 0),
        {"a": ((1, 1), (0, 1)), "b": ((1, -1), (0, 1))},
        (0, 1),
        ((("a",) * m + ("b",) * n, m - n) for m in range(8) for n in range(8)),
        full_through=5,
    )
    # Companion form of u_(k+2) = 2u_(k+1) - u_k, with u_0=-2 and u_1=-1.
    unary = check_examples(
        (1, 0),
        {"a": ((0, 1), (-1, 2))},
        (-2, -1),
        ((("a",) * k, k - 2) for k in range(11)),
        full_through=6,
    )
    check_tensor_identity()
    print(
        f"{balanced[0] + unary[0]} exact forward/reverse parity checks and "
        f"{balanced[1] + unary[1]} full cylinders with single-read deletions, plus five tensor checks passed."
    )


if __name__ == "__main__":
    main()
