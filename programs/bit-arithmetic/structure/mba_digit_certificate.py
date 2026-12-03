"""Certify a proposed carry-free interpolation set by closing it under binary digits.

From the repository root run
  .venv/bin/python -B programs/bit-arithmetic/structure/mba_digit_certificate.py 3 4
  .venv/bin/python -B programs/bit-arithmetic/structure/mba_digit_certificate.py 2 16 --table

universal_points supplies candidate tuples. Its stopping criterion is not used
as evidence. The closure calculation uses exact integer matrices via python-flint.
"""
import argparse
import sys
from itertools import combinations_with_replacement
from math import comb, prod
from pathlib import Path

from flint import fmpz_mat

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from universal import universal_points


def certify(points, r, degree):
    if len(points) != comb(r + degree, degree) or (0,) * r not in points:
        raise ValueError("The candidate must have the required size and contain zero")
    for point in points:
        support = 0
        if len(point) != r:
            raise ValueError("Wrong number of coordinates")
        for x in point:
            if x < 0 or support & x:
                raise ValueError("Candidate has negative or overlapping coordinates")
            support |= x

    exponents = [
        tuple(slots.count(i) for i in range(r))
        for k in range(degree + 1)
        for slots in combinations_with_replacement(range(r), k)
    ]

    def row(point):
        return [prod(comb(x, j) for x, j in zip(point, powers)) for powers in exponents]

    basis = fmpz_mat([row(point) for point in points])
    numerator, denominator = basis.inv().numer_denom()
    denominator = abs(int(denominator))
    two_part = denominator & -denominator
    for colour in range(-1, r):
        children = [tuple(2*x + int(i == colour) for i, x in enumerate(p)) for p in points]
        coordinates = fmpz_mat([row(child) for child in children]) * numerator
        if any(x % two_part for x in coordinates.entries()):
            raise ValueError(f"The proposed lattice fails closure at colour {colour}")

    determinant = abs(int(basis.det()))
    return (determinant & -determinant).bit_length() - 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r", type=int, help="number of free minterms")
    parser.add_argument("degree", type=int)
    parser.add_argument("--table", action="store_true", help="verify every degree through the bound")
    args = parser.parse_args()
    if args.r < 1 or args.degree < 0:
        parser.error("r must be positive and the degree nonnegative")
    degrees = range(args.degree + 1) if args.table else [args.degree]
    previous = 0
    for d in degrees:
        points, _, _ = universal_points(args.r, d)
        index = certify(points, args.r, d)
        result = f"degree {d}, {len(points)} points, index exponent {index}"
        if args.table:
            result += f", increment {index - previous}"
        print(result, flush=True)
        previous = index
