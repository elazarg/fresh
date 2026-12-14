"""Exact comparisons of a Brownian star's hub moments via two independent routes."""

from fractions import Fraction as Q
from math import factorial, isqrt, prod


def solve_poisson(edges, n):
    # M_k''=-2k M_{k-1}, zero endpoints, weighted derivative sum zero at the hub.
    previous = [[Q(1)] for _ in edges]
    result = [Q(1)]
    for k in range(1, n+1):
        curves = []
        integrals = []
        for (length, weight), poly in zip(edges, previous):
            terms = [2*k*c/Q((j+1)*(j+2)) for j, c in enumerate(poly)]
            integrals.append(sum(v * length**(j+2) for j, v in enumerate(terms)))
            curves.append([-v for v in terms])
        hub = sum(w*v/Q(l) for (l,w),v in zip(edges,integrals)) / sum(w/Q(l) for l,w in edges)
        previous = [[hub,(v-hub)/l] + curve for (l,w),v,curve in zip(edges,integrals,curves)]
        result.append(hub)
    return result


def exit_moments(length_moments):
    # Divide the series cosh(x) by sinh(x)/x to get x*coth(x).
    b = []
    f = [Q(1)]
    for n, v in enumerate(length_moments):
        b.append(Q(1,factorial(2*n)) - sum(b[j]/factorial(2*(n-j)+1) for j in range(n)))
        if n:
            f.append(-2*(1-Q(1,4**n))*b[n]*v -
                     sum(f[j]*b[n-j]*length_moments[n-j] for j in range(1,n)))
    return [c * (-2)**n * factorial(n) for n,c in enumerate(f)]


def tilted_moments(edges,n):
    total = sum(w/Q(l) for l,w in edges)
    return [sum((w/Q(l))*l**(2*j) for l,w in edges)/total for j in range(n+1)]


GRID = 2**80


def down(x):
    return Q(x * GRID // 1, GRID)


def up(x):
    return -down(-x)


def exp_negative(x):
    """Rational enclosure of exp(-x) by alternating Taylor bounds and squaring."""
    t = x
    squarings = 0
    while t > 1:
        t /= 2
        squarings += 1
    term = value = Q(1)
    for i in range(1, 24):
        term *= -t / i
        value += term
    lo = down(value)
    hi = up(value - term * t / 24)
    for _ in range(squarings):
        lo, hi = down(lo * lo), up(hi * hi)
    return lo, hi


def bounded_transform(e, u):
    """Bound the positive numerator and denominator sums separately."""
    num_lo = num_hi = den_lo = den_hi = Q(0)
    for j in range(-8, 9):
        squared = 1 + Q(2)**(2*j+e)
        length_lo = Q(isqrt(squared * GRID**2 // 1), GRID)
        length_hi = length_lo + Q(1, GRID)
        q_lo = exp_negative(u * length_hi)[0]
        q_hi = exp_negative(u * length_lo)[1]
        weight = Q(2)**(-j*(j+e))
        for_length_lo = weight * length_lo / (1 - q_lo*q_lo)
        for_length_hi = weight * length_hi / (1 - q_hi*q_hi)
        num_lo += for_length_lo * 2*q_lo
        num_hi += for_length_hi * 2*q_hi
        den_lo += for_length_lo * (1 + q_lo*q_lo)
        den_hi += for_length_hi * (1 + q_hi*q_hi)
    # For |j|>=9, coth(uL)<2 and csch(uL)<2.
    # Summing the two geometric tail majorants gives 24 * 2^-72.
    tail = Q(24, 2**72)
    return num_lo / (den_hi + tail), (num_hi + tail) / den_lo


def check_crossing():
    certified = [
        (0, 1, "0.38132283", "0.38132284"),
        (1, 1, "0.38135102", "0.38135103"),
        (0, 2, "0.09590766", "0.09590767"),
        (1, 2, "0.09587869", "0.09587870"),
    ]
    for e, u, expected_lo, expected_hi in certified:
        lo, hi = bounded_transform(e, u)
        assert Q(expected_lo) < lo <= hi < Q(expected_hi)
        print(f"  {expected_lo} < F_{e}({u}) < {expected_hi}")


def check():
    examples = [[(2,7),(4,2)],[(1,7),(3,27)]]
    left,right = [solve_poisson(star,4) for star in examples]
    assert left[:3] == right[:3] and left[3] != right[3]
    print("The two pairs (mean, second moment, third moment) are")
    for row in (left,right):
        print("  " + ", ".join(str(x) for x in row[1:4]))

    for r in range(1,8):
        lengths = list(range(1,2*r+1))
        signed = [1/Q(prod(l*l-h*h for h in lengths if h!=l)) for l in lengths]
        plus = [(l,w*l) for l,w in zip(lengths,signed) if w>0]
        minus = [(l,-w*l) for l,w in zip(lengths,signed) if w<0]
        left,right = [solve_poisson(star,2*r-1) for star in (plus,minus)]
        assert left[:-1]==right[:-1] and left[-1]!=right[-1]
        for star, row in ((plus,left),(minus,right)):
            assert exit_moments(tilted_moments(star,2*r-1))==row
    print("Sharp moment thresholds verified for r = 1 through 7.")

    # The two infinite examples have squared-length atoms 1+4^j or 1+2*4^j.
    # Verify the termwise shift producing their common integer moments.
    for j in range(-8,9):
        for k in range(9):
            for parity in (0,1):
                weight = Q(2)**(-j*(j+parity))
                x = Q(2)**(2*j+parity)
                shifted = Q(2)**(-(j-k)*(j-k+parity))
                assert weight*x**k == Q(2)**(k*k) * shifted
    print("Exact lattice shift checked for both disjoint radius sets.")


if __name__ == "__main__":
    check()
    check_crossing()
