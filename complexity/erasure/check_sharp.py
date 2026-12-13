"""Numerical one-step comparisons for ER38 and exact binomial examples for ER40."""
from fractions import Fraction as F
from math import comb, exp, expm1, log, sqrt
from itertools import product

from check_envelope import inverse_rate, rate


def log_f(y, w):
    return -y*y/(2*w) if y > 1 else (.5-y)/w


def gain(y, w, shifts):
    # E[f(y')]/f(y) - 1. Keep the small difference out of the sum of weights.
    return sum(weight*expm1(log_f(x, w)-log_f(y, w)) for weight, x in shifts)


def bit_steps():
    checked = 0
    for p, t, factor in product((.1, .25, .36), (2**26, 2**30, 2**34), (1.02, 1.3)):
        c = rate(p)
        v = p*(1-p)*log((1-p)/p)**2
        w = factor*v
        # Steering, the tangent join, the switch and the central Gaussian.
        for y, sign in product((-7, -2, 0, .99, 1, 1.01, 1.8, 2, 2.001, 3, 5), (-1, 1)):
            drift = -sign*12*(1+max(0, -y))/sqrt(t) if y <= 2 else 0
            q = inverse_rate(c+drift)
            assert abs(rate(q)-c-drift) < 2.e-15
            outcomes = [(r, (y*sqrt(t)-sign*(log(2*r)-c))/sqrt(t-1))
                        for r in (q, 1-q)]
            relative = gain(y, w, outcomes)
            assert relative < -.1/t
            if y > 2:
                predicted = (-v/w-(1-v/w)*y*y/w)/2
                # Third-order Taylor remainder after multiplication by t.
                assert abs(relative*t-predicted) < 600/sqrt(t)+1.e-12*t
            checked += 1
    print(f"ER38: {checked} numerical bit comparisons across both joins")


def trit_steps():
    z = 2+sqrt(7)
    mu = log((2*z+1)/(2+z))
    drift = log(z)*(z/(2+z)-.75)+mu/4
    checked = 0
    for sign, x, t in product((-1, 1), (-4., 0., 1., 1.99, 3.), (2**30, 2**34)):
        k = 1 if sign < 0 else 2
        prob = k*z/(3-k+k*z)
        jumps = [(r, log(z)*(hit-.75)-mu*(k-1.25))
                 for hit, r in ((1, prob), (0, 1-prob))]
        expected = sum(r*g for r, g in jumps)
        assert abs(expected - (drift if k == 1 else -3*drift)) < 1.e-14
        a = .95*drift
        assert -a-sign*expected > 0
        assert gain(x, .25, [(r, x+(-a-sign*g)/sqrt(t)) for r, g in jumps]) < 0
        checked += 1
    print(f"ER38: {checked} numerical trit comparisons for both drift directions")


def endpoint():
    # A finite version of the starting-score charge. Under Q the number
    # of mistakes has binomial weights comb(n,k)*3**(n-k) at quarter error.
    # For thresholds spaced one standard-scale unit apart, certify a
    # positive affine minorant by exact summation, including negative starts.
    cases = 0
    for step in (4, 8, 16, 32):
        n = 4*step**2
        cut = n//4+3*step
        mass = 1
        tails = [0]*(n+2)
        for k in range(n, -1, -1):
            tails[k] = tails[k+1]+mass
            mass, rest = divmod(mass*3*k, n-k+1)
            assert rest == 0
        assert tails[0] == 4**n
        assert tails[cut]-tails[cut+1] == comb(n, cut)*3**(n-cut)
        # x measured in eighths. Charge at least (1-x) times a common price.
        price = F(tails[cut+1], 10*4**n)
        for i in range(-8*step, 9):
            k = cut+i*step//8+1
            assert F(tails[k], 4**n) >= (1-F(i, 8))*price
            cases += 1
    print(f"ER40: {cases} exact starting-score and tail comparisons")


if __name__ == "__main__":
    bit_steps()
    trit_steps()
    endpoint()
