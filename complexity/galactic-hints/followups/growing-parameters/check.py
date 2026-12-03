#!/usr/bin/env python3
"""Exact finite checks supporting the proofs in README.md; standard library only."""
from fractions import Fraction
import itertools
import math


def check_products():
    p1 = p2 = Fraction(1)
    for j in range(1, 201):
        p1 *= Fraction(j, j + 1)
        p2 *= 1 - Fraction(1, (j + 1) ** 2)
        assert p1 == Fraction(1, j + 1)
        assert p2 == Fraction(j + 2, 2 * (j + 1))


def check_limits():
    a = 4.0
    q1 = q2 = 1.0
    e1 = e2 = 1.0
    for j in range(1, 10001):
        q1 *= j / (j + 1)
        q2 *= 1 - 1 / (j + 1) ** 2
        # These are sums divided by a^j, so no enormous sizes are constructed.
        e1 = e1 / a + q1
        e2 = e2 / a + q2
    assert abs(e2 - a / (2 * (a - 1))) < 0.0001
    assert abs(e1 * 10000 - a / (a - 1)) < 0.001


def check_constraint_encoding():
    cases = 0
    for r in range(4):
        assignments = list(itertools.product((0, 1), repeat=r))
        for truth_table in itertools.product((0, 1), repeat=2**r):
            forbidden = [a for a, allowed in zip(assignments, truth_table) if not allowed]
            for x, allowed in zip(assignments, truth_table):
                cnf_value = all(any(xi != ai for xi, ai in zip(x, a)) for a in forbidden)
                assert cnf_value == bool(allowed)
                cases += 1
    return cases


if __name__ == '__main__':
    check_products()
    check_limits()
    cases = check_constraint_encoding()
    print(f'PASS: 400 rational product identities; two asymptotic limit checks; {cases} predicate/assignment cases.')
