#!/usr/bin/env python3
"""Check the line reduction in HARDNESS.md without assuming simultaneous writes."""
from itertools import permutations

from z3 import And, Bool, Implies, Not, Or, Real, Solver, sat, unsat


def reads(a, b, c):
    return ((a, 1), (b, 0), (b, 1), (c, 0))


def moving(solver, landings, triple, name):
    """Actual read events on monotone timelike paths, expressed in null coordinates."""
    enabled = Bool(name)
    for i, row in enumerate((triple, triple[::-1])):
        previous = None
        for j, (bit, value) in enumerate(reads(*row)):
            u, v = (Real(f'{name}_{i}_{j}_{coord}') for coord in 'uv')
            if previous is not None:
                solver.add(Implies(enabled, And(previous[0] < u, previous[1] < v)))
            p, q = landings[bit]
            visible = And(p <= u, q <= v)
            solver.add(Implies(enabled, visible if value else Not(visible)))
            previous = (u, v)
    return enabled


def local():
    # Negate each conclusion of the decoding argument. Keep equality on a hit.
    points = [(Real(f'u{i}'), Real(f'v{i}')) for i in range(3)]
    solver = Solver()
    solver.add(moving(solver, points, (0, 1, 2), 'test'))
    assert solver.check() == sat
    x, y, z = [v-u for u, v in points]       # twice physical position
    assert solver.check(Not(Or(And(x < y, y < z), And(z < y, y < x)))) == unsat
    for (u, v), (r, s) in permutations(points, 2):
        assert solver.check(And(u <= r, v <= s)) == unsat
    print('One triple: every moving realization forces a spacelike triple with b in the middle')


def stationary(order, triple):
    """Replay the two read sequences with cells at their writers and one write each."""
    x = {bit: 4*i for i, bit in enumerate(order)}
    for row in (triple, triple[::-1]):
        a, b, _ = row
        # Listener stays at a. All writes land at time zero.
        d = abs(x[a]-x[b])
        for (bit, value), time in zip(reads(*row), (1, 2, d+1, d+2)):
            if (time >= abs(x[a]-x[bit])) != value:
                return False
    return True


def exhaustive():
    labels = range(4)
    triples = [(a, b, c) for a, b, c in permutations(labels, 3) if a < c]
    orders = list(permutations(labels))
    masks = set()
    for order in orders:
        mask = 0
        for i, triple in enumerate(triples):
            a, b, c = map(order.index, triple)
            between = a < b < c or c < b < a
            assert stationary(order, triple) == between
            mask |= between << i
        masks.add(mask)
    solver = Solver()
    landings = [(Real(f'u{i}'), Real(f'v{i}')) for i in labels]
    flags = [moving(solver, landings, t, f't{i}') for i, t in enumerate(triples)]
    possible = 0
    for bits in range(1 << len(triples)):
        expected = any(bits & mask == bits for mask in masks)
        active = [flag for i, flag in enumerate(flags) if bits & (1 << i)]
        assert solver.check(*active) == (sat if expected else unsat), bits
        possible += expected
    print(f'Four labels: all {1 << len(triples)} systems agree, {possible} possible')


if __name__ == '__main__':
    local()
    exhaustive()
