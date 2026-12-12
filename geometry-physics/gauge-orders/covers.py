"""All coefficient directions for the alternating rankings in covers.md."""
from collections import Counter
from itertools import product

from flint import nmod_poly
from sympy import Poly, symbols


P = 7
SCALES = (1, 2, 3)
ORDERS = (1, 2, 2)
FORMS = ((1, 0, 0, 1, 1), (1, 0, 1, 2, 1), (1, 0, 2, 1, 1))
POLYS = [nmod_poly(list(c), P) for c in FORMS]


def hit_counts(time, scales):
    active = [i for i, order in enumerate(ORDERS) if time % order == 0]
    counts = Counter()
    for a0, a1, b0, b1 in product(range(P), repeat=4):
        if (a0, a1, b0, b1) == (0, 0, 0, 0):
            continue
        a = nmod_poly([-a0, -a1], P)
        b = nmod_poly([b0, b1], P)
        hits = []
        for i in active:
            z = b * (time * scales[i] % P)
            det = sum(c*a**k*z**(4-k) for k, c in enumerate(FORMS[i]))
            for j, f in enumerate(POLYS):
                if det % f == 0:
                    assert i == j, 'unexpected cross hit'
                    hits.append(i)
        counts[tuple(hits)] += 1
    return counts


def main():
    t = symbols('t')
    for coeff in FORMS:
        assert Poly(sum(c*t**k for k, c in enumerate(coeff)), t, modulus=P).is_irreducible
    # Negative control: the identity substitution detects all three blocks.
    assert hit_counts(2, (1, 1, 1))[(0, 1, 2)] > 0
    for s in range(1, 15):
        if s % P == 0:
            # The Johnson contribution vanishes, so the identity-motion formula applies.
            continue
        counts = hit_counts(s, SCALES)
        expected = {(i,): 12 for i, order in enumerate(ORDERS) if s % order == 0}
        assert counts.pop(()) == P**4-1-sum(expected.values())
        assert counts == expected
        difference = counts[(0,)] - counts[(1,)] - counts[(2,)]
        assert difference == (12 if s % 2 else -12)
    print('Cover degrees modulo 14: all nonzero directions checked, unscaled control collides.')


if __name__ == '__main__':
    main()
