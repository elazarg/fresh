"""Exact endpoint, class-history, and sharp threshold checks (stdlib only)."""

from collections import defaultdict
from fractions import Fraction
from itertools import product


def heisenberg(p):
    elements = list(product(range(p), repeat=3))
    index = {g: i for i, g in enumerate(elements)}
    table = [
        [index[((x + u) % p, (y + v) % p, (z + w + x * v) % p)]
         for u, v, w in elements]
        for x, y, z in elements
    ]
    classes = [index[(x, y, 0 if (x, y) != (0, 0) else z)]
               for x, y, z in elements]
    return elements, table, classes


def increment_weights(p, elements, profiles):
    """A profile (sign, shift) assigns U + sign * (delta_shift - U)/(2(p-1))."""
    weights = []
    for x, y, z in elements:
        sign, shift = profiles.get((x, y), (0, 0))
        weights.append(2 * (p - 1) + sign * (p * (z == shift) - 1))
    assert min(weights) > 0 and sum(weights) == 2 * (p - 1) * p ** 3
    return weights


def tv(first, second):
    assert sum(first.values()) == sum(second.values())
    difference = sum(abs(first.get(key, 0) - second.get(key, 0))
                     for key in first.keys() | second.keys())
    return Fraction(difference, 2 * sum(first.values()))


def check_endpoints(p):
    elements, table, classes = heisenberg(p)
    weights = increment_weights(p, elements, {(1, 0): (1, 0), (0, 1): (-1, 0)})
    state = [1] + [0] * (len(elements) - 1)
    for step in range(1, p + 2):
        updated = [0] * len(elements)
        for count, row in zip(state, table):
            if count:
                for weight, target in zip(weights, row):
                    updated[target] += count * weight
        state = updated
        ideal = sum(weights) ** step // len(elements)
        class_discrepancy = defaultdict(int)
        for label, count in zip(classes, state):
            class_discrepancy[label] += count - ideal
        assert all(value == 0 for value in class_discrepancy.values())
        assert (len(set(state)) == 1) == (step >= p)
    print(f"p={p}: all single classes match; full endpoint first uniform at {p}")


def histories(table, classes, weights, horizon):
    """Enumerate the joint law using integer path masses, retaining hidden positions."""
    paths = {(0, ()): 1}
    for _ in range(horizon):
        updated = defaultdict(int)
        for (source, history), count in paths.items():
            for target, weight in zip(table[source], weights):
                new_history = history + (classes[target],)
                updated[target, new_history] += count * weight
        paths = updated
        observed = defaultdict(int)
        for (_, history), count in paths.items():
            observed[history] += count
        yield observed


def check_histories():
    p = 3
    elements, table, classes = heisenberg(p)
    weights = increment_weights(p, elements, {(1, 0): (1, 0), (0, 1): (-1, 0)})
    uniform = increment_weights(p, elements, {})
    observed = [tv(a, b) for a, b in zip(histories(table, classes, weights, p),
                                          histories(table, classes, uniform, p))]
    assert observed == [0, 0, Fraction(1, 34992)]
    assert tv(dict(enumerate(weights)), dict(enumerate(uniform))) == Fraction(1, 27)
    print(f"p=3: class-history TV at steps 1, 2, 3 = {', '.join(map(str, observed))}")

    # A rank-two relation: e1 + e2 - (e1+e2) = 0.
    profiles = {(1, 0): (1, 0), (0, 1): (1, 0), (1, 1): (1, 0)}
    first = increment_weights(p, elements, profiles)
    profiles[(1, 1)] = (1, 1)
    second = increment_weights(p, elements, profiles)
    distances = [tv(a, b) for a, b in zip(histories(table, classes, first, 4),
                                           histories(table, classes, second, 4))]
    assert distances[:3] == [0, 0, 0] and distances[3] > 0
    print(f"p=3: nonconjugate rational laws first differ at 4, TV = {distances[3]}")


def check_relations():
    for p, n in [(3, 1), (5, 1), (7, 1), (3, 2), (5, 2), (3, 3)]:
        bound = n * p + 1
        maximum = 0
        # Scale the first nonzero coefficient to 1.
        for length in range(1, 2 * n + 2):
            for remaining in product(range(1, p), repeat=length - 1):
                coefficients = (1,) + remaining
                shortest = min(sum(c * j % p for c in coefficients)
                               for j in range(1, p))
                maximum = max(maximum, shortest)
        assert maximum == bound
        print(f"p={p}, horizontal rank={2*n}: extremal short relation = {maximum}")


if __name__ == "__main__":
    for prime in (3, 5, 7):
        check_endpoints(prime)
    check_histories()
    check_relations()
