"""Certify the 64-verifier example in verifier_coalitions.md."""

from functools import reduce
from itertools import combinations
from math import comb
from operator import xor
from random import Random


def reduce_by_basis(vector, basis):
    """Eliminate the pivot coordinate of each basis vector in order."""
    for existing in basis:
        vector = min(vector, vector ^ existing)
    return vector


def main():
    checks = 64
    witness_bits = 32
    coalition_size = 4
    public_bits = 2
    minimum_disagreements = 5
    random = Random(153)
    rows = [random.getrandbits(witness_bits) for _ in range(checks)]
    rhs = random.getrandbits(checks)

    # Deleting any two columns leaves every four-row coalition independent.
    for size in range(1, coalition_size + 1):
        for selection in combinations(rows, size):
            assert reduce(xor, selection).bit_count() > public_bits

    # Reduction by a column basis tests coset membership.
    basis = []
    for coordinate in range(witness_bits):
        column = sum(((row >> coordinate) & 1) << i for i, row in enumerate(rows))
        remainder = reduce_by_basis(column, basis)
        if remainder:
            basis.append(remainder)
    residues = [reduce_by_basis(1 << i, basis) for i in range(checks)]
    target = reduce_by_basis(rhs, basis)
    assert target
    for size in range(1, minimum_disagreements):
        for selection in combinations(residues, size):
            assert reduce(xor, selection) != target

    row_patterns = sum(comb(checks, i) for i in range(coalition_size + 1))
    public_patterns = sum(comb(witness_bits, i) for i in range(public_bits + 1))
    numerator = (row_patterns - 1) * public_patterns + row_patterns
    assert numerator == 359_933_601 < 2**witness_bits
    print("64 checks, any 4 verifiers and 2 public bits, at least 5 disagreements")


if __name__ == "__main__":
    main()
