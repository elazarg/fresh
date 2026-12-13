"""ER41–43. Finite numerical generator checks and exact correction counts."""
from fractions import Fraction as F
from itertools import product
from math import atan, ceil, erfc, exp, floor, log, pi, sqrt

from check_envelope import inverse_rate, rate


def tail(x):
    return sqrt(pi/2)*erfc(x/sqrt(2))


def lower(x, b):
    if x < 0:
        return lower(0, b) + (5/2)*(2-exp(-b*b/4))*(atan(.5)-atan((1+x)/2))
    extra = 0.
    if x < b:
        extra = tail(x)-tail(b)-exp(-b*b/4)*sqrt(2)*(tail(x/sqrt(2))-tail(b/sqrt(2)))
    return exp(.5)*tail(x+1)+extra


def generator(x, b):
    if x < 0:
        den = 4+(1+x)**2
        return 5*(2-exp(-b*b/4))/den*(-x+2*(1+x)/den)
    return exp(-x*x/2-x)+(x/2*exp(-(b*b+x*x)/4) if x < b else 0.)


def upper(x):
    return tail(x) if x >= 0 else tail(0)*exp(-x/tail(0))


def lower_steps():
    steps = 0
    for b in (3.5, 4., 5.):
        for i in range(-1000, 601):
            x = i/100
            charge = b*exp(-b*b/2)*max(0., b*(b-x)-1)
            g = generator(x, b)
            assert g >= .001*charge and g >= 0
        for x, p in product((-8., -2., -.5, .25, .5, 1., 2., b-.5, b-.25),
                            (.1, .25, .4)):
            t = 2**24
            inc = 0.
            for prob, error in ((p, 1), (1-p, 0)):
                noise = (p-error)/sqrt(p*(1-p))
                arg = (x*sqrt(t)+noise)/sqrt(t-1)
                inc += prob*(lower(arg, b)-lower(x, b))
            assert .98 < 2*t*inc/generator(x, b) < 1.02
            steps += 1
    print(f"ER41: {steps} reverse moves and 4803 generator comparisons")


def upper_steps():
    count = 0
    for p, x, sign in product((.1, .25, .4), (-4., -1., 0., .25, 1., 2., 3., 4.), (-1, 1)):
        t = 2**26
        v = p*(1-p)*log((1-p)/p)**2
        u = -sign*12*(1+max(0., -x))/sqrt(t) if x <= 2 else 0.
        q = inverse_rate(rate(p)+u)
        change = 0.
        for prob in (q, 1-q):
            jump = log(2*prob)-rate(p)
            y = (x*sqrt(t)-sign*jump/sqrt(v))/sqrt(t-1)
            change += prob*(upper(y)-upper(x))
        if x <= 2:
            assert change*t < -.1*(1+max(0., -x))**2
        else:
            # The second-order terms cancel in the Gaussian region.
            assert abs(change)*t**1.5 < 1
        count += 1
    print(f"ER42: {count} numerical steering and Gaussian cancellation cases")


def offsets():
    count = 0
    for probabilities in product((F(0), F(1, 7), F(1, 3), F(3, 5), F(1)), repeat=5):
        ends = [F(0)]
        for p in probabilities:
            ends.append(ends[-1]+p)
        cuts = sorted({v % 1 for v in ends} | {F(1)})
        actual = [F(0)]*len(probabilities)
        for left, right in zip(cuts, cuts[1:]):
            # Check the left endpoint as well as the interior.
            for x in (left, (left+right)/2):
                selected = [ceil(b-x)-ceil(a-x) for a, b in zip(ends, ends[1:])]
                assert set(selected) <= {0, 1}
                assert floor(ends[-1]) <= sum(selected) <= ceil(ends[-1])
                if x == left:
                    for i, yes in enumerate(selected):
                        actual[i] += (right-left)*yes
        assert tuple(actual) == probabilities
        count += 1
    print(f"ER43: {count} exact correction schedules, with marginal and peak checks")


if __name__ == "__main__":
    lower_steps()
    upper_steps()
    offsets()
