"""Minimize fold count for rational marks with exact linear-real SMT."""

from argparse import ArgumentParser
from fractions import Fraction

import z3


def collapse(points, folds):
    """Return a normalized rational crease list, or None if infeasible."""
    if len(points) == 1:
        return ()
    if folds == 0:
        return None
    origin = points[0]
    diameter = points[-1] - origin
    previous = [z3.RealVal(str(x - origin)) for x in points]
    solver = z3.SolverFor("QF_LRA")
    creases = [z3.Real(f"crease_{i}") for i in range(folds)]
    for i, crease in enumerate(creases):
        solver.add(crease >= 0, crease <= diameter)
        current = [z3.Real(f"position_{i}_{j}") for j in range(len(points))]
        for p, q in zip(previous, current):
            solver.add(q >= 0, q <= diameter,
                       z3.Or(q == p - crease, q == crease - p))
        previous = current
    for endpoint in previous[1:]:
        solver.add(endpoint == previous[0])

    result = solver.check()
    if result == z3.unsat:
        return None
    if result != z3.sat:
        raise RuntimeError(f"solver returned {result}: {solver.reason_unknown()}")
    assignment = solver.model()
    values = [assignment.eval(c, model_completion=True).as_fraction() for c in creases]
    values[0] += origin
    positions = set(points)
    for crease in values:
        positions = {abs(x - crease) for x in positions}
    assert len(positions) == 1
    return tuple(values)


def minimum_fold_sequence(points):
    points = tuple(sorted(set(points)))
    if not points:
        raise ValueError("supply at least one mark")
    minimum_possible = (len(points) - 1).bit_length()
    for count in range(minimum_possible, len(points)):
        sequence = collapse(points, count)
        if sequence is not None:
            return sequence
    raise AssertionError("pairwise midpoint folds give an upper bound")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("marks", nargs="+", type=Fraction)
    args = parser.parse_args()
    sequence = minimum_fold_sequence(args.marks)
    print(f'{len(sequence)} folds')
    print(' '.join(map(str, sequence)))


if __name__ == "__main__":
    main()
