"""Exact positive fair settings of three small weighted C5-label cubes.

A direction is (label, rational coefficient); the two lists indicate whether
the coefficient multiplies 1 or x. Pairs (u,v) encode u+v*c with
c = z+z^-1 = (sqrt(5)-1)/2 for z = exp(2*pi*i/5). No numerical root tests.
"""

from fractions import Fraction
from itertools import combinations


def subset_counts(directions, character):
    """Coefficient lists of all nonempty subsets, indexed by the phase."""
    partial = [(0, 0, 0, 0, 0)]
    for label, weight in directions:
        extra = []
        for coefficients in partial:
            new = list(coefficients)
            new[character * label % 5] += weight
            extra.append(tuple(new))
        partial.extend(extra)
    return partial[1:]


def basis(coefficients):
    """Reduce modulo 1+z+z^2+z^3+z^4, in increasing powers of z."""
    return tuple(entry - coefficients[4] for entry in coefficients[:4])


def positive(u, v):
    """Test 2*(u+v*c) = 2u-v + v*sqrt(5) exactly."""
    a = 2 * u - v
    if not v:
        return a > 0
    if v > 0:
        return a >= 0 or 5 * v * v > a * a
    return a > 0 and a * a > 5 * v * v


def character_settings(fixed, variable, character):
    """Solve A + (u+v*c)*B = 0 over Q, four coordinates at a time."""
    fixed_sums = [basis(counts) for counts in subset_counts(fixed, character)]
    variable_sums = subset_counts(variable, character)

    # The fixtures have no pure subset vanishing for all x; confirm that here.
    assert all(any(a) for a in fixed_sums)
    assert all(any(basis(counts)) for counts in variable_sums)
    settings = set()
    for counts in variable_sums:
        b = basis(counts)
        cb = basis([counts[(i - 1) % 5] + counts[(i + 1) % 5] for i in range(5)])
        for i, j in combinations(range(4), 2):
            det = b[i] * cb[j] - b[j] * cb[i]
            if det:
                break
        else:
            raise AssertionError("B and cB must be Q-independent for B nonzero")
        for a in fixed_sums:
            u = Fraction(cb[i] * a[j] - cb[j] * a[i], det)
            v = Fraction(b[j] * a[i] - b[i] * a[j], det)
            if positive(u, v) and all(x + u*y + v*z == 0 for x, y, z in zip(a, b, cb)):
                settings.add((u, v))
    return settings


def fair_settings(fixed, variable):
    # The other two characters are complex conjugates.
    return character_settings(fixed, variable, 1) & character_settings(fixed, variable, 2)


def main():
    unit = (1, 0)
    phi = (1, 1)
    smaller = (1, -1)  # (3-sqrt(5))/2
    larger = (2, 1)    # (3+sqrt(5))/2

    fixed = [(i, 1) for i in (1, 2, 3, 4)]
    assert fair_settings(fixed, [(0, 1)]) == {unit, phi}
    print("Five directions: fair exactly at 1 and the golden ratio.")

    fixed = [(i, 1) for i in (0, 2, 3)]
    variable = [(i, 1) for i in (1, 3, 4)]
    assert fair_settings(fixed, variable) == {unit, smaller, larger}
    print("Six directions: fair exactly at 1 and both roots of x^2-3x+1.")

    fixed = [(2, 1), (3, 1), (1, 2), (4, 2)]
    variable = [(1, 1), (4, 1), (2, 2), (3, 2)]
    assert fair_settings(fixed, variable) == {smaller, larger}
    print("Eight directions: fair exactly at the two roots of x^2-3x+1.")


if __name__ == "__main__":
    main()
