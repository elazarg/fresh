"""Verify the relation counts directly in F₂(t) and check the witness geometry."""

from fractions import Fraction
from itertools import combinations, product
from math import comb


def witness_counts(radius):
    # Multiplying all monomials by t^R(1+t)^R clears the Laurent exponents.
    origin = (0, 0)
    positions = tuple(
        point for point in product(range(-radius, radius + 1), repeat=2) if point != origin
    )
    powers = [sum((comb(j, k) % 2) << k for k in range(j + 1)) for j in range(2 * radius + 1)]
    forms = {powers[j + radius] << (i + radius): (i, j) for i, j in positions}
    assert len(forms) == len(positions)
    target = powers[radius] << radius
    pairs = {
        frozenset((forms[a], forms[b])) for a in forms if (b := a ^ target) in forms
    }
    triples = {
        frozenset((forms[a], forms[b], forms[c]))
        for a, b in combinations(forms, 2)
        if (c := a ^ b ^ target) in forms
    }
    expected_pairs = set()
    for exponent in range(radius.bit_length()):
        step = 2**exponent
        expected_pairs.update(map(frozenset, (
            ((step, 0), (0, step)),
            ((-step, 0), (-step, step)),
            ((0, -step), (step, -step)),
        )))
    assert pairs == expected_pairs
    assert sum(len(pair) for pair in pairs) == len(set().union(*pairs))
    assert all(len(triple) == 3 for triple in triples)
    return triples


def translated_shapes(radius):
    # The ten families from the classification, then independently place each at the origin.
    shapes = {((0, 0), (0, 3), (3, 0), (1, 1))}
    for exponent in range((2 * radius).bit_length() + 1):
        step = 2**exponent
        shapes.update((
            ((0, 0), (0, step + 1), (step, 0), (1, step)),
            ((0, 0), (0, step), (step + 1, 0), (step, 1)),
            ((0, 0), (0, step), (step - 1, 0), (step - 1, 1)),
            ((0, 0), (0, step - 1), (step, 0), (1, step - 1)),
            ((0, 0), (0, step + 1), (1, 0), (step, 1)),
            ((0, 0), (0, 1), (step + 1, 0), (1, step)),
            ((0, 1), (0, step), (1, 0), (step, 0)),
            ((0, step + 1), (0, step), (1, 0), (step + 1, 0)),
            ((step + 1, 0), (step, 0), (0, 1), (0, step + 1)),
        ))
    result = set()
    for shape in shapes:
        if len(set(shape)) != 4:
            continue
        for exponent in range((2 * radius).bit_length()):
            scale = 2**exponent
            for a, b in shape:
                triple = frozenset(
                    ((i - a) * scale, (j - b) * scale) for i, j in shape if (i, j) != (a, b)
                )
                if all(max(abs(i), abs(j)) <= radius for i, j in triple):
                    result.add(triple)
    return result


def check_hierarchy():
    # Enumerate all masks in a two-by-two split construction.
    first = ((0, 1), (0, 2))
    pairs = tuple(tuple(((a + b, 0), (a, b)) for b in (4, 8)) for a in (1, 2))
    sites = first + tuple(site for branch in pairs for pair in branch for site in pair)
    assert len(set(sites)) == len(sites)
    successes = 0
    for mask in product((False, True), repeat=len(sites)):
        visible = {site for site, enabled in zip(sites, mask) if enabled}
        successes += any(
            stem in visible and any(set(pair) <= visible for pair in branch)
            for stem, branch in zip(first, pairs)
        )
    p = Fraction(1, 2)
    assert Fraction(successes, 2 ** len(sites)) == 1 - (1 - p * (1 - (1 - p*p)**2))**2

    # Check the three-level geometry and the local parity identity on one independent field row.
    row = 0b101101001010100011010010001100100110100001
    rows = [row]
    for _ in range(33):
        rows.append(rows[-1] ^ (rows[-1] >> 1))
    labels = {}
    for choices in product((0, 1), (2, 3), (4, 5)):
        total = 0
        parity = 0
        for length, exponent in enumerate(choices, 1):
            point = (total, 2**exponent)
            assert labels.setdefault(point, choices[:length]) == choices[:length]
            parity ^= (rows[point[1]] >> point[0]) & 1
            total += 2**exponent
        assert labels.setdefault((total, 0), choices) == choices
        parity ^= (rows[0] >> total) & 1
        assert parity == row & 1


def check_periodic():
    for exponent in range(2, 10):
        period = 2**exponent - 1
        row = 3
        initial = row
        ones = 0
        for _ in range(period):
            ones += row.bit_count()
            row ^= (row >> 1) | ((row & 1) << (period - 1))
        assert row == initial
        assert ones == 3**exponent - 3


def main():
    for radius in range(1, 11):
        assert witness_counts(radius) == translated_shapes(radius)
    assert frozenset(((0, 1), (3, 0), (1, 2))) in witness_counts(3)
    check_hierarchy()
    check_periodic()
    print("Exact two- and three-read shapes for radii 1–10, split masks, and 8 periodic arrays passed.")


if __name__ == "__main__":
    main()
