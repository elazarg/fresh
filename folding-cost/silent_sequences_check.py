"""Verify the six-mark seed and construct integer amplified examples."""

from fractions import Fraction
from itertools import combinations
from math import factorial
from pathlib import Path
from runpy import run_path

import z3


SEED = (0, 8, 10, 29, 34, 67)
FIRST = Fraction(65, 2)
SLOPES = (1, -1, 1, -1, -1, 1)
CANONICAL = (FIRST, 18, Fraction(21, 2), 5)


def fold(points, center):
    return tuple(sorted({abs(x-center) for x in points}))


def merging_suffixes(points, budget):
    if not budget:
        if len(points) == 1:
            yield ()
        return
    if len(points) > 2**budget:
        return
    centers = {Fraction(a+b, 2) for a, b in combinations(points, 2)}
    for center in centers:
        for tail in merging_suffixes(fold(points, center), budget-1):
            yield (center,) + tail


def check_optimal_paths():
    base = run_path(str(Path(__file__).with_name("centers_check.py")))
    base["main"]()
    courses = {
        (FIRST,) + suffix
        for suffix in merging_suffixes(fold(SEED, FIRST), 3)
    }
    assert courses == {
        (FIRST, 13, Fraction(31, 2), 5),
        CANONICAL,
        (FIRST, Fraction(57, 2), Fraction(31, 2), Fraction(21, 2)),
    }
    for course in courses:
        for start, expected in zip(SEED, SLOPES):
            point, slope = start, 1
            for center in course:
                assert point != center
                slope *= 1 if point > center else -1
                point = abs(point-center)
            assert slope == expected
    print('Three optimal coarse courses, all with the same strict slopes.')


def exact_capped_query(length):
    solver = z3.SolverFor("QF_LRA")
    positions = [list(SEED)]
    for step in range(length):
        center = z3.Real(f'center_{step}')
        solver.add(0 <= center, center <= 67)
        landing = [z3.Real(f'position_{step}_{j}') for j in range(len(SEED))]
        for before, after in zip(positions[-1], landing):
            solver.add(0 <= after, after <= 67,
                       z3.Or(after == before-center, after == center-before))
        positions.append(landing)
    solver.add(*(v == positions[-1][0] for v in positions[-1][1:]))
    solver.add(z3.Or(*(v != positions[-2][0] for v in positions[-2][1:])))
    for trajectory in zip(*positions[1:]):
        for five in combinations(trajectory, 5):
            solver.add(z3.Or(*(point == 0 for point in five)))
    return solver.check()


def make_amplified_examples():
    points = SEED
    schedule = CANONICAL
    for stage in range(2, 4):
        radius = max(1, max(map(abs, points)))
        dim = 4*stage + 2
        scale = 1 + (2*dim+2) * factorial(dim) * 2**dim * radius
        points = tuple(sorted({scale*a + sign*b
                               for a, sign in zip(SEED, SLOPES) for b in points}))
        schedule = tuple(scale*c for c in CANONICAL) + (scale+schedule[0],) + schedule[1:]
        assert len(points) == 6**stage
        state = points
        silent = []
        for i, center in enumerate(schedule, start=1):
            next_state = fold(state, center)
            if len(next_state) == len(state):
                silent.append(i)
            state = next_state
        assert len(state) == 1
        assert silent == list(range(1, 4*stage, 4))
        print(f'{len(points)} integer marks, exhibited silent folds {silent}.')


def main():
    check_optimal_paths()
    assert exact_capped_query(4) == z3.sat
    for length in range(5, 9):
        assert exact_capped_query(length) == z3.unsat
        print(f'No first collapse at {length} under charge cap four.')
    make_amplified_examples()


if __name__ == '__main__':
    main()
