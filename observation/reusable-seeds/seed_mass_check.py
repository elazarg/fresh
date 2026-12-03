"""Verify the residue-mass bounds in seed_mass.md with Python 3."""

from fractions import Fraction
from math import comb


def residue_mass(q, residue, zeros, ones, twos):
    """Sum the least nonnegative residues over all q-cells."""
    mass = 0
    for j in range(min(ones, q) + 1):
        for ell in range(min(twos, q - j) + 1):
            i = q - j - ell
            if i <= zeros:
                cell_count = comb(zeros, i) * comb(ones, j) * comb(twos, ell)
                mass += (residue + j + 2 * ell) % 3 * cell_count
    return mass


def minimum_mass(q, residue):
    return min(
        residue_mass(q, residue, zeros, ones, twos)
        for zeros in range(3 * q + 1)
        for ones in range(3 * q - zeros + 1)
        for twos in (3 * q - zeros - ones,)
        if (ones + 2 * twos) % 3 == 0
    )


if __name__ == "__main__":
    expected = {
        3: (57, 60, Fraction(448, 9)),
        6: (13_650, 15_015, Fraction(99_008, 9)),
        9: (3_518_724, 3_922_512, Fraction(24_996_400, 9)),
    }
    for q, (expected_one, expected_two, expected_mean) in expected.items():
        cells = comb(3 * q, q)
        mean = Fraction(16 * cells, 27)
        one = minimum_mass(q, 1)
        two = minimum_mass(q, 2)
        assert (one, two, mean) == (expected_one, expected_two, expected_mean)
        assert mean < min(one, two)
        mean_four = Fraction(64 * cells, 81)
        assert one < mean_four
        assert (mean_four < two) == (q in (6, 9))
        print(f"q={q}: minima {one}, {two}, three-round mean {mean}")
