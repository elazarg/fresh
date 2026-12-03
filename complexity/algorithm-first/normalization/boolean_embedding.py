"""Exact finite-alphabet realization of two-input Boolean networks at ranks (3,1)."""

from itertools import product
from random import Random

from check import polish
from interior_periods import binary_clauses, build_from_terms, encode, levels_for_ranks


def compile_network(gates, marked_bit=None):
    """Gate (a,b,mask) reads input bits a,b at truth-table index x[a]+2*x[b]."""
    d = len(gates)
    if d < 2:
        raise ValueError("Use at least two bit positions")
    if marked_bit is not None and not 0 <= marked_bit < d:
        raise ValueError("Marked bit outside network")
    outputs = []
    for i, (a, b, mask) in enumerate(gates):
        if not (0 <= a < d and 0 <= b < d and 0 <= mask < 16):
            raise ValueError("Invalid source or truth table")
        for value in (0, 1):
            clauses = [tuple(((a, b)[source], sign) for source, sign in term)
                       for term in binary_clauses(mask, value)]
            outputs.append((i, value, clauses))
    slots, original = build_from_terms(outputs, 2)
    core = levels_for_ranks(original, (3, 1))
    probes = [(i, 1) for i in range(d)]
    if marked_bit is not None:
        probes.append((marked_bit, 0))
    size = len(core) + len(probes)
    levels = [tuple(a // 3 - 1 for a in row) + (3,) * len(probes) for row in core]
    for i, literal in enumerate(probes):
        row = [3] * size
        reader = slots.index(literal)
        row[len(core) + i] = 0
        row[(reader + 1) % len(core)] = 1
        row[reader] = 2
        levels.append(tuple(row))
    return slots, tuple(levels)


def matrix_logs(layout, word):
    """Logarithms of the canonical encoded matrix. Exponentiate base two for entries."""
    slots, levels = layout
    offsets = encode(slots, word) + (0,) * (len(levels) - len(slots))
    raw = [tuple(a + v for a, v in zip(row, offsets)) for row in levels]
    return polish(raw, 3, 1)


def network_step(gates, word):
    output = 0
    for i, (a, b, mask) in enumerate(gates):
        index = ((word >> a) & 1) + 2 * ((word >> b) & 1)
        output |= ((mask >> index) & 1) << i
    return output


def check_network(gates, marked_bit=None):
    slots, levels = layout = compile_network(gates, marked_bit)
    d = len(gates)
    assert len(levels) <= 9 * d + int(marked_bit is not None)
    states = [matrix_logs(layout, x) for x in range(1 << d)]
    for x, state in enumerate(states):
        assert all(0 <= a <= 4 for row in state for a in row)
        offsets = [a - b for a, b in zip(state[0], levels[0])]
        common = min(offsets[:len(slots)])
        recovered = sum((v - common) << i for i, v in enumerate(offsets[len(slots):len(slots)+d]))
        assert recovered == x
        if marked_bit is not None:
            assert (state[0][len(slots) + marked_bit] > state[0][-1]) == bool(x & (1 << marked_bit))
        assert polish(state, 3, 1) == states[network_step(gates, x)]
    assert len(set(states)) == 1 << d


if __name__ == "__main__":
    for left, right in product(range(16), repeat=2):
        check_network([(0, 1, left), (0, 1, right)])
    print("Verified exact matrix equality for 1,024 transitions of all 256 two-bit maps.")
    rng = Random(314159)
    for d in (2, 3, 4, 5):
        for _ in range(8):
            gates = [(rng.randrange(d), rng.randrange(d), rng.randrange(16)) for _ in range(d)]
            check_network(gates, rng.randrange(d))
    print("All states and marked comparisons passed on 32 further seeded networks.")
