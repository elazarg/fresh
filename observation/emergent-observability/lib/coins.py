"""Rational examples and probability tests from fixed-size.md."""
from fractions import Fraction as F
from math import gcd


def chains(p):
    """Yield the four-state matrix and reversible five-state matrix with its law."""
    p = F(p)
    if not 0 < p < 1:
        raise ValueError("need a parameter strictly between zero and one")
    q = 1-p
    four = tuple(((1-t)/2, (1-t)/2, t*p, t*q)
                 for t in (F(1, 4), F(1, 2), F(5, 12), F(5, 12)))
    w = (F(1, 2), 0, F(1, 2), 0, 0)
    z = (-p*q, p*q, 0, p, q)
    pi = tuple(F(3*a+b, 4) for a, b in zip(w, z))
    u = tuple((b-a)/s for a, b, s in zip(w, z, pi))
    d = sum(s*x*x for s, x in zip(pi, u))
    five = tuple(tuple(s*(1+x*y/(24*d)) for s, y in zip(pi, u)) for x in u)
    return four, five, pi


def attainable(poly, target=None):
    """Input the primitive minimal polynomial in ascending order, irreducible over Q.

    Without a target test existence. Otherwise test the specified output probability.
    The caller supplies a polynomial for a root in (0,1).
    """
    if len(poly) < 2 or gcd(*poly) != 1 or not poly[-1] or not poly[0] or not sum(poly):
        raise ValueError("need primitive coefficients with nonzero endpoint values")
    if any(c % 2 for c in poly[1:]):
        return False
    if target is None:
        return True
    h, d = F(target).as_integer_ratio()
    return (0 < h < d and d & (d-1) == 0
            and all(h % m in (0, d % m) for m in (abs(poly[0]), abs(sum(poly)))))


def dyadic_readout(word, p, reversible=False):
    """Letters are zero-based. Use the first biased letter or fair binary expansion."""
    h, d = F(p).as_integer_ratio()
    if d & (d-1) or not 0 < h < d or len(word) != d.bit_length()-1:
        raise ValueError("expected a dyadic parameter and its minimal word length")
    value = 0
    for i in word:
        if not 0 <= i < 4 + int(reversible):
            raise ValueError("invalid letter")
        x = max(i-1, 0) if reversible else i
        if x >= 2:
            return int(x == 2)
        value = 2*value + x
    return int(value < h)
