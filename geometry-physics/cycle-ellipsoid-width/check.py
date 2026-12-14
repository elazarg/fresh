"""Rational permutation checks for ring ellipsoids and oscillator energies."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product


def edge_entry(i, j, n):
    """Return the sign and power of the seam phase for a unit off-diagonal edge."""
    if j == (i + 1) % n:
        return -1, int(j == 0)
    if i == (j + 1) % n:
        return -1, -int(i == 0)
    return 0, 0


def permutation_terms(sites, n, signed, colors):
    """Expand a minor or a Wick moment by diagonal degree and seam windings."""
    counts = Counter()
    for assignment in product(range(colors), repeat=len(sites)):
        channels = dict(zip(sites, assignment))
        for perm in permutations(sites):
            diagonal = 0
            sign = 1
            winding = [0] * colors
            for i, j in zip(sites, perm):
                if i == j:
                    diagonal += 1
                else:
                    edge_sign, turns = edge_entry(i, j, n)
                    if not edge_sign or channels[i] != channels[j]:
                        break
                    sign *= edge_sign
                    winding[channels[i]] += turns
            else:
                if signed:
                    inversions = sum(a > b for a, b in combinations(perm, 2))
                    sign *= (-1) ** inversions
                counts[diagonal, tuple(winding)] += sign
    return counts


def evaluate(terms, diagonal, cosines):
    """Take real parts for the actual seam phases; all imaginary parts cancel."""
    value = 0
    for (degree, winding), coefficient in terms.items():
        if not coefficient:
            continue
        assert sum(map(abs, winding)) <= 1
        phase = 1
        for turn, cosine in zip(winding, cosines):
            if turn:
                phase = cosine
        value += coefficient * diagonal**degree * phase
    return value


def main():
    r = Fraction(1001, 1000)
    diagonal = r + 1 / r
    for n in range(3, 8):
        vertices = tuple(range(n))
        terms = permutation_terms(vertices, n, signed=True, colors=1)
        cos_t = r ** -n
        determinants = [evaluate(terms, diagonal, [c]) for c in [1, -1, cos_t]]
        assert determinants[0] * determinants[1] == determinants[2] ** 2
        for c, det in zip([1, -1, cos_t], determinants):
            assert det == r**n + r**-n - 2 * c
        for size in range(1, n):
            for subset in combinations(vertices, size):
                minor = permutation_terms(subset, n, signed=True, colors=1)
                assert all(turn == (0,) for (_, turn), coeff in minor.items() if coeff)
    print("Direct determinants for rings of length 3 through 7 give equal volumes.")
    print("All proper principal minors in those rings are independent of phase.")

    delta = diagonal - 2
    s = diagonal - 600 * delta
    minors = [s, s * s - 1, s**3 - 3 * s - 2 * r**-3]
    assert all(x > 0 for x in minors)
    print("Three-site rational certificate: Gromov width ratio exceeds 600.")

    for n in range(3, 7):
        terms = permutation_terms(tuple(range(n)), n, signed=False, colors=2)
        actual = evaluate(terms, diagonal, [r**-n, r**-n]) - evaluate(terms, diagonal, [1, -1])
        assert actual == 4 * (-1) ** n * r**-n
    print("Complex Wick permutation sums give the stated energy-moment gaps for n = 3,4,5,6.")


if __name__ == "__main__":
    main()
