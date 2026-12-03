"""Independently multiply transition and emission matrices using exact integers."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import prod

SIGNS = (-1, 1)
SKIP = (None, 0)


def multiply(left, right):
    columns = tuple(zip(*right))
    return tuple(tuple(sum(a * b for a, b in zip(row, column)) for column in columns) for row in left)


def staged_model(word):
    sensors = tuple(sorted(set(word)))
    states = tuple(product(range(len(word)), SIGNS, *([SIGNS] * len(sensors))))
    index = {symbol: i + 2 for i, symbol in enumerate(sensors)}
    transition = []
    for x in states:
        row = []
        for y in states:
            stage = x[0]
            perturbation = 0
            if y[0] == stage + 1:
                outgoing = x[index[word[stage]]] * (x[1] if stage else 1)
                incoming = y[index[word[-1]]] if y[0] == len(word) - 1 else y[1]
                perturbation = outgoing * incoming
            row.append(2 + perturbation)
        transition.append(tuple(row))
    emissions = tuple({sensor: state[index[sensor]] for sensor in sensors} for state in states)
    return tuple(transition), emissions, 2 * len(states)


def shift_model(length):
    innovations = tuple(product(SIGNS, repeat=length))
    states = tuple(product(innovations, repeat=2))
    beta = 2 * length - 1
    transition = tuple(
        tuple(1 + beta * len(innovations) * int(x[1] == y[0]) for y in states)
        for x in states
    )
    emissions = tuple(
        {0: right[0], length: left[-1], **{j: left[j - 1] * right[j] for j in range(1, length)}}
        for left, right in states
    )
    return transition, emissions, 2 * length * len(states)


def check_kernel(matrix, denominator):
    size = len(matrix)
    assert all(sum(row) == denominator and min(row) > 0 for row in matrix)
    assert all(sum(column) == denominator for column in zip(*matrix))
    assert all(entry * size == denominator**2 for row in multiply(matrix, matrix) for entry in row)
    assert matrix != tuple(zip(*matrix))


def evaluator(matrix, emissions, denominator):
    columns = tuple(zip(*matrix))
    size = len(matrix)

    @cache
    def weights(transcript):
        previous, (sensor, sign) = transcript[:-1], transcript[-1]
        if previous:
            previous_weights = weights(previous)
            prior = [sum(x * y for x, y in zip(previous_weights, column)) for column in columns]
        else:
            prior = [1] * size
        return tuple(
            weight if sensor is None or state[sensor] == sign else 0
            for weight, state in zip(prior, emissions)
        )

    def probability(transcript):
        if not transcript:
            return Fraction(1)
        return Fraction(sum(weights(tuple(transcript))), size * denominator ** (len(transcript) - 1))

    return probability


def predicted(transcript, word, contrast):
    """Sum weighted sets of intervals by excluding or including the last possible interval."""
    partition = [Fraction(1)]
    width = len(word)
    for stop in range(1, len(transcript) + 1):
        term = partition[-1]
        if stop >= width:
            trial = transcript[stop - width:stop]
            if tuple(sensor for sensor, _ in trial) == word:
                term += partition[stop - width] * contrast * prod(sign for _, sign in trial)
        partition.append(term)
    return partition[-1] / 2 ** sum(sensor is not None for sensor, _ in transcript)


def check_staged(word, max_length):
    matrix, emissions, denominator = staged_model(word)
    check_kernel(matrix, denominator)
    forward = evaluator(matrix, emissions, denominator)
    backward = evaluator(tuple(zip(*matrix)), emissions, denominator)
    contrast = Fraction(1, 2 ** (len(word) - 1) * len(word) ** len(word))
    alphabet = (SKIP, *product(sorted(set(word)), SIGNS))
    count = 0

    def compare(transcript):
        signs = tuple(transcript)
        assert forward(signs) == predicted(signs, word, contrast)
        assert backward(signs) == predicted(signs, word[::-1], contrast)

    for width in range(max_length + 1):
        for transcript in product(alphabet, repeat=width):
            compare(transcript)
            count += 1

    for schedule in (word * 2, word + (None,) + word, (0, 1) * 3, (0, 1) * 4):
        for signs in product(SIGNS, repeat=sum(symbol is not None for symbol in schedule)):
            readouts = iter(signs)
            transcript = tuple(SKIP if symbol is None else (symbol, next(readouts)) for symbol in schedule)
            compare(transcript)
            count += 1

    # This policy fixes the first read, then chooses the next sensor by its last readout.
    if word == (0, 0, 1):
        leaves = []
        for first, second, third in product(SIGNS, repeat=3):
            transcript = ((0, first), (0 if first == 1 else 1, second), (1 if second == 1 else 0, third))
            compare(transcript)
            leaves.append(transcript)
        assert sum(forward(leaf) for leaf in leaves) == 1
        assert sum(backward(leaf) for leaf in leaves) == 1
        assert any(forward(leaf) != backward(leaf) for leaf in leaves)
    return count


def check_shift(length):
    matrix, emissions, denominator = shift_model(length)
    check_kernel(matrix, denominator)
    forward = evaluator(matrix, emissions, denominator)
    backward = evaluator(tuple(zip(*matrix)), emissions, denominator)
    word = tuple(range(length + 1))
    contrast = Fraction(2 * length - 1, 2 * length) ** length
    assert contrast >= Fraction(1, 2)
    for schedule in (word, word[::-1], (0,) * len(word), *(
        word[:index] + (None,) + word[index + 1:] for index in range(len(word))
    )):
        for signs in product(SIGNS, repeat=sum(symbol is not None for symbol in schedule)):
            readouts = iter(signs)
            transcript = tuple(SKIP if symbol is None else (symbol, next(readouts)) for symbol in schedule)
            assert forward(transcript) == predicted(transcript, word, contrast)
            assert backward(transcript) == predicted(transcript, word[::-1], contrast)


if __name__ == "__main__":
    count = sum(check_staged(word, depth) for word, depth in (((0, 0, 1), 5), ((0, 1, 0, 1), 4)))
    for length in range(1, 4):
        check_shift(length)
    print(f"{count} exact staged transcripts, adaptive leaves, and three robust shift models passed.")
