"""Recover ordered hidden capacities from exact observational statistics.

Run with the workspace's .venv/bin/python, which includes SymPy.
"""
from fractions import Fraction
from collections import Counter
from itertools import permutations, product
from math import prod

import sympy as sp

from partitions import partition_law


def survive(q, j):
    """Probability that j distinct inputs keep distinct labels at one stage."""
    if j > q:
        return Fraction(0)
    return Fraction(prod(range(q - j + 1, q + 1)), q**j)


def synthetic_readouts(hidden, visible):
    """Generate the two sufficient statistics by forward partition transitions."""
    stages = (*hidden, visible)
    m = len(hidden)
    distinct = {j: prod(survive(q, j) for q in stages) for j in range(1, m + 2)}
    excess = {}
    for k in range(4, 2*m + 1):
        # Each probability refers to a particular labelled partition.
        discrete, one_pair, triple_minus_two_pairs = 1, 0, 0
        for q in stages:
            triple_minus_two_pairs = survive(q, k-2) * (triple_minus_two_pairs + Fraction(one_pair, q))
            one_pair = survive(q, k-1) * (one_pair + Fraction(discrete, q))
            discrete *= survive(q, k)
        excess[k] = triple_minus_two_pairs
    return distinct, excess


Z = sp.Symbol("z")


def elementary_polynomials(q):
    return (q - Z) / q**2, (q - Z) * (q - Z - 1) / q**2


def signature(widths):
    value = 0
    for q in reversed(widths):
        offset, multiplier = elementary_polynomials(q)
        value = sp.expand(offset + multiplier * value)
    return value


def recover(m, visible, distinct, excess):
    """Input laws refer to the complete pipeline including the final visible map."""
    if m < 1 or visible < 2*m:
        raise ValueError("needs a known positive stage count and at least 2m visible states")
    samples = [(0, 1)]
    for h in range(1, m + 1):
        value = distinct[h + 1] / distinct[h] * Fraction(visible, visible - h)
        samples.append((h, value))
    capacity_polynomial = sp.interpolate(samples, Z)
    roots = sp.ground_roots(capacity_polynomial, Z)
    if sum(roots.values()) != m or any(not q.is_Integer or q < max(1, 2*m-2) for q in roots):
        raise ValueError("readouts do not satisfy the width hypotheses")
    widths = sorted(int(q) for q, multiplicity in roots.items() for _ in range(multiplicity))
    if m == 1:
        return tuple(widths)

    reference = signature(widths)
    residual_values = []
    for k, measured in sorted(excess.items()):
        z = k - 2
        all_widths = widths + [visible]
        b_z = prod(survive(q, z) for q in all_widths)
        x = prod(Fraction(q-z, q) for q in all_widths)
        v = prod(Fraction(q-z-1, q) for q in all_widths)
        t_all = z * measured / b_z + x*(1-v)/(z+1)
        prefix_factor = prod(Fraction((q-z)*(q-z-1), q*q) for q in widths)
        t_hidden = t_all - prefix_factor * Fraction(visible-z, visible**2)
        residual_values.append((z, (t_hidden - reference.subs(Z, z)) / z**2))
    current = sp.expand(reference + Z**2 * sp.interpolate(residual_values, Z))
    reversed_order = []
    while len(widths) > 1:
        h = len(widths)
        scaled = sp.Poly(current * prod(q*q for q in widths), Z)
        last = 2*sum(widths) - (h-1) - scaled.nth(2*h-2)
        if last not in widths:
            raise ValueError("collision statistics are inconsistent with any candidate order")
        last = int(last)
        widths.remove(last)
        reversed_order.append(last)
        prefix_factor = prod(elementary_polynomials(q)[1] for q in widths)
        current = sp.expand(current - prefix_factor * elementary_polynomials(last)[0])
    return (widths[0], *reversed(reversed_order))


def decode_from_orbits():
    """Run two actual trajectories on every labelled six-state return map."""
    s, m = 6, 3
    kernel = partition_law(s, (7, 4, 10, s))
    def assignments(r):
        return prod(range(s - r + 1, s + 1))

    targets = {}
    for d in range(2, 2*m + 1):
        fresh = tuple(range(2, d))
        targets[d] = {fresh + (0, 1)}
        if d >= 4:
            targets[d].update((fresh + (2, 2), fresh + (2, 3)))
    observed = Counter()
    for mapping in product(range(s), repeat=s):
        labels = {}
        partition = tuple(labels.setdefault(v, len(labels)) for v in mapping)
        mass = kernel[partition] / assignments(len(labels))
        a, b = 0, 1
        transcript = ()
        for _ in range(m):
            a, b = mapping[a], mapping[b]
            transcript += (a, b)
        for d, prefixes in targets.items():
            if transcript[:d] in prefixes:
                observed[transcript[:d]] += mass
    distinct = {1: Fraction(1)}
    excess = {}
    for d in targets:
        fresh = tuple(range(2, d))
        if d <= m + 1:
            distinct[d] = assignments(d) * observed[fresh + (0, 1)]
        if d >= 4:
            excess[d] = assignments(d-2) * (observed[fresh + (2, 2)] - observed[fresh + (2, 3)])
    assert recover(m, s, distinct, excess) == (7, 4, 10)
    print("Recovered (7, 4, 10) from two-seed trajectories over all 46,656 visible maps.")


def main():
    # Compare the two-state recurrence to an independent enumeration of set partitions.
    hidden = (7, 4, 10)
    distinct, excess = synthetic_readouts(hidden, 6)
    for k in (4, 5, 6):
        probabilities = partition_law(k, (*hidden, 6))
        triple = (0, 0, 0, *range(1, k-2))
        two_pairs = (0, 0, 1, 1, *range(2, k-2))
        assert excess[k] == probabilities[triple] - probabilities[two_pairs]
        if k in distinct:
            assert distinct[k] == probabilities[tuple(range(k))]
    cases = [((7,), 2), ((2, 2), 4), ((2, 7), 4),
             ((14, 8, 9, 8, 11), 10), ((17, 13, 10, 10, 15, 11), 12)]
    for values in ((4, 7, 10), (6, 8, 11, 6)):
        cases.extend((order, 2*len(order)) for order in sorted(set(permutations(values))))
    for hidden, s in cases:
        answer = recover(len(hidden), s, *synthetic_readouts(hidden, s))
        assert answer == hidden
    print(f"Recovered {len(cases)} ordered pipelines, including repeated widths and boundary widths.")
    print("Six-stage example:", recover(6, 12, *synthetic_readouts((17, 13, 10, 10, 15, 11), 12)))
    decode_from_orbits()


if __name__ == "__main__":
    main()
