"""Exact certificates for deterministic binary observations. See NOTES.md."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm
from sympy import factorint


def transition(rows):
    p = tuple(tuple(map(F, row)) for row in rows)
    n = len(p)
    if n < 2 or any(len(row) != n or min(row) <= 0 or sum(row) != 1 for row in p):
        raise ValueError("expected a strictly positive stochastic matrix")
    return p


def valuations(x):
    return {**factorint(abs(x.numerator)),
            **{p: -e for p, e in factorint(x.denominator).items()}}


def independent(x, y):
    a, b = valuations(x), valuations(y)
    return any(a.get(i, 0)*b.get(j, 0) != a.get(j, 0)*b.get(i, 0)
               for i, j in combinations(a.keys() | b.keys(), 2))


def classify(rows, *, persistent=False):
    """Return (minimum, reason) for a rational symmetric three-state chain.

    Set persistent=True to require nonzero memory. Otherwise the minimum
    can be 'open' for some singular chains. 'infinite' excludes every power.
    """
    p = transition(rows)
    if len(p) != 3 or p != tuple(zip(*p)):
        raise ValueError("expected a symmetric three-state matrix")
    for i in range(3):
        b = p[i][i-1]
        if b == p[i][i-2] and (not persistent or b != F(1, 3)):
            return 1, 'singleton'
    diag = [p[i][i] for i in range(3)]
    trace = sum(diag)
    # Sum and product of the two centered eigenvalues.
    t = trace - 1
    det = (t*t + 1 - sum(x*x for row in p for x in row))/2
    if not det and persistent:
        return 'infinite', 'low rank'
    if not t:
        return 2, 'equality'
    if not det:
        # Cross two independent rows and primitive-normalize the kernel.
        a, b = p[:2]
        v = [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]
        # Proportional stochastic rows would give a singleton.
        scale = lcm(*(x.denominator for x in v))
        z = [int(x * scale) for x in v]
        if sorted(abs(c) // gcd(*z) for c in z) == [1, 4, 5]:
            return 7, 'kernel 145'
        if any((c // gcd(*z)) % 3 == 0 for c in z):
            return 'infinite', 'kernel denominator'
        return 'open', 'kernel'
    if trace/3 in diag:
        return 2, 'transposition'
    if persistent:
        return 'infinite', 'centered lines'
    disc = t*t - 4*det
    root = F(isqrt(disc.numerator), isqrt(disc.denominator))
    if root*root != disc:
        return 'infinite', 'quadratic'
    if independent((t+root)/2, (t-root)/2):
        return 'infinite', 'independent'
    return 'infinite', 'reflection'


def memory_bound(rows, floor, error=0):
    """Return (degree cap, copy cap) or None if the contrast test is silent."""
    p = transition(rows)
    n = len(p)
    floor, error = F(floor), F(error)
    if not 0 < floor <= 1 or error < 0:
        raise ValueError("require a memory floor in (0,1] and nonnegative error")
    q = max(sum(abs(x-y) for x, y in zip(a, b))/2 for a, b in combinations(p, 2))
    degree, power, loss = 0, q, 2*error
    while loss < floor:
        if power + loss < floor:
            if degree <= 1:
                return degree, degree
            return degree, degree * n**(degree+1) // (4*(n-1))
        degree += 1
        power *= q
        loss *= 2
    return None


def kernel_modulus(m):
    """Forced divisor of the class size opposite the constant word, |v_i|=m."""
    if m < 1 or m % 3 == 0:
        raise ValueError("need a positive kernel magnitude coprime to three")
    return m ** ((m-1).bit_length())
