"""Check the repeated-letter operator bound and a binary two-key example."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isclose, prod, sqrt


def coefficients_of_cycle(witness):
    """Build the sharp abstract transfer operators as weighted arcs."""
    counts = Counter(witness)
    operators = {key: {} for key in counts}
    for source, key in enumerate(reversed(witness)):
        operators[key][source] = ((source + 1) % len(witness), 1 / sqrt(counts[key]))
    for arcs in operators.values():
        assert isclose(sum(weight ** 2 for _, weight in arcs.values()), 1)

    def coefficient(schedule):
        position = 0
        coefficient = 1.0
        for key in reversed(schedule):
            if position not in operators[key]:
                return 0.0
            position, weight = operators[key][position]
            coefficient *= weight
        return coefficient if position == 0 else 0.0

    return coefficient


def check_abstract_sharpness():
    for witness in ("ab", "aab", "aaaaab", "aaababbb"):
        coefficient = coefficients_of_cycle(witness)
        for length in range(1, len(witness)):
            assert all(coefficient(word) == 0 for word in product("ab", repeat=length))
        expected = prod(count ** (-count / 2) for count in Counter(witness).values())
        assert isclose(coefficient(witness), expected)
        assert isclose(abs(coefficient(witness)) / 2, expected / 2)


def sensor(key, left, right):
    x, y, coin = left
    u, v, _ = right
    if key == "b":
        return v
    # Conditional mean (x + y*u)/2. A private fair sign handles the zero case.
    value = x + y * u
    return value // 2 if value else coin


def binary_parity(word):
    states = tuple(product((-1, 1), repeat=3))
    total = 0
    for path in product(states, repeat=len(word) + 1):
        total += prod(sensor(key, left, right) for key, left, right in zip(word, path, path[1:]))
    return Fraction(total, len(states) ** (len(word) + 1))


def check_binary_example():
    for length in (1, 2):
        assert all(binary_parity(word) == 0 for word in product("ab", repeat=length))
    assert binary_parity("baa") == Fraction(1, 4)
    assert binary_parity("aab") == 0
    assert abs(binary_parity("baa")) <= Fraction(1, 2)


if __name__ == "__main__":
    check_abstract_sharpness()
    check_binary_example()
    print("Verified abstract two-key sharpness and a length-three binary two-block witness.")
