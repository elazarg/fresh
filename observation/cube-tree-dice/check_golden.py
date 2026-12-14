"""Keep both residue and dial degree in the cube's integer tree enumerator."""
from itertools import combinations, product
from math import comb, prod

from sympy import Poly, Symbol, gcd


X = Symbol("x")


def five_histograms():
    # (Direction label mod 5, power of x in its conductance)
    directions = [(0, 0), (2, 0), (3, 0), (0, 1), (1, 1)]
    counts = [[1], [0], [0], [0], [0]]
    # The common power-of-two tree factor cancels in the comparison.
    for size in range(1, 6):
        for block in combinations(directions, size):
            updated = [[0] * (len(counts[0]) + 1) for _ in range(5)]
            for label, power in block:
                for residue, mass in enumerate(counts):
                    row = updated[(residue + label) % 5]
                    for degree, count in enumerate(mass):
                        row[degree + power] += count
            counts = updated
    return [Poly.from_list(row[::-1], X) for row in counts]


def cancels_at_golden(labels, k, character):
    """At x=phi, replace x by -z^2-z^3 for a primitive fifth root z."""
    zero = (0,) * 4
    sums = {zero}
    for j, label in enumerate(labels):
        phase = character * label
        terms = [0] * 5
        if j < k:
            for shift in (2, 3):
                terms[(phase + shift) % 5] -= 1
        else:
            terms[phase % 5] += 1
        # Eliminate z^4 using 1+z+...+z^4=0.
        vector = [c - terms[4] for c in terms[:4]]
        new = {tuple(c + v for c, v in zip(old, vector)) for old in sums}
        if zero in new:
            return True
        sums.update(new)
    return False


def check_smaller_cubes():
    for labels in product(range(5), repeat=3):
        translated = (0,) + labels
        for k in range(5):
            assert not all(cancels_at_golden(translated, k, character)
                           for character in (1, 2))


if __name__ == "__main__":
    polys = five_histograms()
    count_at_one = sum(p.eval(1) for p in polys)
    assert count_at_one == prod(size**comb(5, size) for size in range(1, 6))
    g = polys[1] - polys[0]
    for p in polys[2:]:
        g = gcd(g, p - polys[0])
    expected = X**3 * (X+1) * (X**2-X-1) * (X**4-X**3+X**2-X+1)
    assert g.monic().as_expr() == expected.expand()
    print("GCD of the residue mass differences:", g.monic().as_expr().factor())
    check_smaller_cubes()
    print("All 625 translated four-direction assignments fail at the golden ratio.")
