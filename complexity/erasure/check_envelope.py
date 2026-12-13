"""ER34, ER36, ER37, ER39. Exact permutation and scheduling checks plus a numerical bias test."""
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, log, log1p, sqrt

from check_tape import group, log_bounds


def permutations():
    # Piecewise tilt, unequal masses, an incomplete group and a frozen slot.
    cases = 0
    for m, k, tilt in ((2, 1, F(13, 5)), (2, 1, F(7, 2)),
                       (3, 1, F(23, 5)), (3, 2, F(23, 5))):
        for spread in (0, 1, 5, 11):
            weights = [1000 + (m-i)*spread for i in range(m)] + [12, 10]
            target = tuple(F(w, sum(weights)) for w in weights)
            src, miss, false, partial = group(target[:m], k, tilt, 0)
            # group enumerates each letter and each permutation interval.
            assert sum(src+target[m:]) == 1
            assert partial == bool(spread)
            common = m*target[m-1]
            hit = F(k*tilt, m-k+k*tilt)
            rest = sum(target[:m])-common
            assert miss == common*(1-hit)+rest*F(m-k, m)
            assert false == common*(k-hit)/(m-1)+rest*F(k, m)
            cases += 1
    print(f"ER34: {cases} exact bit/trit permutation mixtures, including partial swaps")


def rate(q):
    return log(2)+q*log(q)+(1-q)*log1p(-q)


def inverse_rate(x):
    lo, hi = 0., .5
    for _ in range(56):
        mid = (lo+hi)/2
        if rate(mid) > x:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def scaled_cosh(slope, z, b):
    # Both scaled terms stay finite even when cosh(slope*z) would overflow.
    return (exp(slope*(z-b))+exp(slope*(-z-b)))/2


def bias():
    # Use synthetic active distributions at several cuts, including a tail
    # at which the change of exponential slope would increase the potential.
    count = 0
    h, xi = .0005, .000001
    m = 2**42
    for p, length, fraction, tail in product(
            (.1, .25, .35), (2, 8, 32), (.25, .5, 1.), (-1, 1)):
        T = m*length
        L = int(fraction*(T-m))+m
        alpha = xi*m/sqrt(T*L)
        beta = xi*m/sqrt(T*(L-1))
        # Avoid subtracting two nearly equal thresholds.
        b = h*m/2-h*m/8*sqrt(L/T)
        change = h*m/8/(sqrt(T)*(sqrt(L)+sqrt(L-1)))
        assert change >= (h/8)*beta/(3*xi)
        overshoot = min(h*L/5/4, 4/alpha)
        z = tail*(b+overshoot)
        w = 1.e-5
        slots = [(w, z), (1-w, -w*z/(1-w))]
        assert abs(slots[1][1]) < b
        u = -tail*8*overshoot/L
        drifts = [u, -u*w/(1-w)]
        assert abs(fsum(a*d for (a, _), d in zip(slots, drifts))) < 1.e-22
        before = after = cost = energy = 0.
        for (a, x), drift in zip(slots, drifts):
            q = inverse_rate(rate(p)+drift)
            assert abs(rate(q)-rate(p)-drift) < 5.e-16
            cost += a*(q-p)
            energy += a*drift**2
            before += a*scaled_cosh(alpha, x, b)
            for prob in (q, 1-q):
                inc = log(2*prob)-rate(p)
                after += a*prob*scaled_cosh(beta, x+inc, b+change)
        assert -1.e-15 < cost <= 50*energy+1.e-15
        assert energy <= 256*before/(alpha*L)**2
        assert 0 < after < before
        count += 1
    print(f"ER36: {count} numerical drift, energy and moving moment comparisons")


def allocate(initial, lengths, last):
    # Use small illustrative thresholds to exercise splits, including the
    # prefix filling rule. Identifiers below are one-based trit positions.
    base = 4
    sizes = [base << j for j in range(len(lengths))]
    ends = []
    t = initial
    for bits in lengths:
        t += bits
        ends.append(t)
    ns = sizes[-1]+last-1
    own = [range(m, min(m+m//4, ns+1)) for m in sizes]
    previous = [range(1, 2)] + [range(m+m//4, m+3*m//4) for m in sizes[:-1]]
    used = set()
    def take(ids):
        assert all(1 <= x <= ns for x in ids)
        assert used.isdisjoint(ids)
        used.update(ids)

    sparse = [t > m*m//4 for t, m in zip(ends, sizes)]
    index, filled, splits, paid = 0, 0, 0, 0
    while index < len(sizes):
        start = index
        m = sizes[start]
        reserve = previous[start]
        assert len(reserve) == m//4 and max(reserve) < m
        if sparse[start]:
            while index < len(sizes) and sparse[index]:
                index += 1
            if start:
                take(reserve)
            else:
                paid += initial
            paid += sum(lengths[start:index])
            if index < len(sizes):
                assert ends[index-1] <= sizes[index]**2//4
            continue

        # Fill all smaller epochs from disjoint, already available trits.
        pos = 0
        for j in range(start):
            quota = sizes[j]//4
            take(reserve[pos:pos+quota])
            pos += quota
        assert pos == (m-base)//4
        filled += pos
        charge = 0.
        while index < len(sizes) and not sparse[index]:
            a = sizes[index]
            x = exp(-.5*a*a/(a+len(own[index])+lengths[index]))
            if charge+x > .84:
                assert charge > .42 and index > start
                splits += 1
                break
            assert x <= .42
            charge += x
            take(own[index])
            assert len(own[index]) == a//4 or index == len(sizes)-1
            paid += lengths[index]
            index += 1
    if not sparse[0]:
        paid += initial
        assert initial <= base**2//4
    assert paid == t
    return filled, splits


def schedules():
    count = filled = splits = 0
    options = [(0, 2, 11, 64, 1024, v) for v in (4, 12, 48, 192, 768)]
    for initial in (0, 12):
        for lengths in product(*options):
            for last in (1, 64):
                f, s = allocate(initial, lengths, last)
                filled += f
                splits += s
                count += 1
    assert filled and splits
    print(f"ER37: {count} schedules, {splits} budget splits, {filled} prefix trits")


def coefficient():
    # Rational enclosures for z, sqrt(3/8) and the logarithms from ER39.
    z0, z1 = F("4.64575131106459"), F("4.64575131106460")
    r0, r1 = F("0.61237243569579"), F("0.61237243569580")
    assert (z0-2)**2 < 7 < (z1-2)**2 and r0**2 < F(3, 8) < r1**2
    # The factor multiplying log(z) is negative and increasing.
    def drift(z, log_z, side):
        assert z/(z+2) < F(3, 4)
        return ((z/(z+2)-F(3, 4))*log_z +
                log_bounds((2*z+1)/(z+2), 64)[side]/4)
    d0 = drift(z0, log_bounds(z1, 64)[1], 0)
    d1 = drift(z1, log_bounds(z0, 64)[0], 1)
    assert 0 < d0 < d1
    lo, hi = log_bounds(F(3), 64)
    assert F("21.640936365") < r0*lo/d1 < r1*hi/d0 < F("21.640936366")
    print("ER39: rational bounds 21.640936365 < sqrt(2v)/a_+ < 21.640936366")


if __name__ == "__main__":
    permutations()
    bias()
    schedules()
    coefficient()
