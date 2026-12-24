"""What do bodies show that fly apart from one event?  (FRAGMENTS.md)

A fragment is a body in free flight that leaves the event of the explosion.  The rapidity
between two fragments is the hyperbolic distance of their velocities.  Checked here:

  * the law of arrival: a signal sent by one fragment when its clock shows tau arrives at
    another when that one's clock shows tau times the exponential of their rapidity, in
    one, two and three dimensions of space, so on the clocks log tau the fragments are
    parts at rest whose delays are the rapidities;
  * a speed threshold: two fragments leave a third at right angles with equal speeds.  One
    program of 24 operations is possible exactly above 0.72486 of the signal speed, and one
    of 26 operations exactly below, at 10 speeds (exact decisions over all landing orders
    and all positions of the bits, on rational tables within 1e-12 of the rapidities);
  * three fragments show no speed: their rapidities times any factor are again the
    rapidities of three fragments;
  * twins: four fragments in a plane whose rapidities are exactly twice those of four
    other fragments in a plane, and the factors between 1 and 2 need three dimensions;
  * how many factors: for random fragments, the factors by which all rapidities can be
    multiplied to give fragments in the same number of dimensions.

Run:  .venv/bin/python -B observation/physical-memory/fragment_check.py [--show]
"""
import math
import random
import sys
from fractions import Fraction as F

import mpmath as mp

from complete_check import comparison, possible, run, show, size, triangle

mp.mp.dps = 80


# ---- fragments and their rapidities

def gamma(v):
    return 1 / math.sqrt(1 - sum(x * x for x in v))


def rapidity(v, w):
    """cosh of it is the Lorentz factor of one fragment as seen by the other."""
    return math.acosh(max(1.0, gamma(v) * gamma(w) * (1 - sum(a * b for a, b in zip(v, w)))))


def arrival(v, w, tau):
    """Proper time of w at which it receives the signal that v sends at proper time tau.
    Both leave the origin at time 0.  Solve |s w - t v| = s - t for s > t."""
    t = tau * gamma(v)
    a = 1 - sum(x * x for x in w)
    b = -2 * t * (1 - sum(x * y for x, y in zip(v, w)))
    c = t * t * (1 - sum(x * x for x in v))
    s = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    assert s >= t
    return s / gamma(w)


def velocity(rng, dim, top):
    while True:
        v = [rng.uniform(-top, top) for _ in range(dim)]
        if sum(x * x for x in v) < top * top:
            return v


def law_of_arrival(rng):
    count = 0
    for dim in (1, 2, 3):
        for top in (0.1, 0.9, 0.999):
            for _ in range(200):
                v, w = velocity(rng, dim, top), velocity(rng, dim, top)
                for tau in (0.01, 1.0, 37.5):
                    got = arrival(v, w, tau)
                    want = tau * math.exp(rapidity(v, w))
                    assert abs(got - want) <= 1e-7 * want, (v, w, tau, got, want)
                    count += 1
    print(f'law of arrival: the clock of the receiver shows tau times exp(rapidity), in 1, 2 and 3 '
          f'dimensions of space, at speeds up to 0.999 ({count} signals)')


# ---- a speed threshold

def right_angle(v):
    """Thread 0 and thread 2 leave thread 1 at right angles, each with speed v."""
    r = rapidity([v, 0.0], [0.0, 0.0])
    across = rapidity([v, 0.0], [0.0, v])
    assert abs(math.cosh(across) - math.cosh(r) ** 2) < 1e-9
    close = lambda x: F(x).limit_denominator(10 ** 12)
    return triangle(close(r), close(r), close(across)), across / r


def threshold():
    """2 (gamma + 1) (gamma - 1)^2 = 1 is where the rapidity across is 3/2 of the rapidity
    to the middle fragment."""
    lo, hi = 1.0, 2.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 2 * (mid + 1) * (mid - 1) ** 2 < 1 else (lo, mid)
    return math.sqrt(1 - 1 / lo ** 2)


def speed_test(show_it):
    edge = threshold()
    assert abs(edge - 0.72486) < 1e-5
    fast = comparison(0, 1, 0, 2, 3, 2)      # 2 (round trip 0-2) > 3 (round trip 0-1)
    slow = comparison(0, 2, 0, 1, 2, 3)      # 3 (round trip 0-1) > 2 (round trip 0-2)
    above = run([fast], right_angle(0.9)[0])
    below = run([slow], right_angle(0.3)[0])
    assert (size(above), size(below)) == (24, 26)
    speeds = (0.01, 0.3, 0.6, 0.72, 0.7248, 0.7249, 0.73, 0.8, 0.95, 0.999)
    for v in speeds:
        table, ratio = right_angle(v)
        assert (ratio > 1.5) == (v > edge)
        assert possible(above, table) == (v > edge), v
        assert possible(below, table) == (v < edge), v
        if v > edge:
            assert run([fast], table) == above
        else:
            assert run([slow], table) == below
    assert all(right_angle(v)[1] > math.sqrt(2) for v in speeds) and right_angle(0.01)[1] < 1.4143
    print(f'speed threshold: two fragments leave a third at right angles with equal speeds; a program of '
          f'{size(above)} operations is possible exactly above {edge:.5f} of the signal speed and one of '
          f'{size(below)} operations exactly below ({len(speeds)} speeds, exact decisions)')
    if show_it:
        show('possible exactly when the fragments are faster than 0.72486:', above)
        show('possible exactly when they are slower:', below)


# ---- which factors keep a table a table of fragments

def gram(table, factor):
    n = len(table)
    return mp.matrix([[mp.cosh(factor * table[i][j]) for j in range(n)] for i in range(n)])


def signature(table, factor, tol=mp.mpf(10) ** -40):
    """(positive, negative, zero) eigenvalues of the matrix of cosh(factor * rapidity).  The
    table is one of fragments in d dimensions exactly when this is (1, k, rest) with k <= d."""
    values = mp.eigsy(gram(table, factor), eigvals_only=True)
    top = max(abs(x) for x in values)
    plus = sum(1 for x in values if x > tol * top)
    minus = sum(1 for x in values if x < -tol * top)
    return plus, minus, len(values) - plus - minus


def fits(table, factor, dim):
    plus, minus, _ = signature(table, factor)
    return plus == 1 and minus <= dim


def table_of(points):
    """Points of the hyperboloid t^2 - x^2 = 1, as high-precision vectors."""
    def distance(x, y):
        inner = x[0] * y[0] - sum(a * b for a, b in zip(x[1:], y[1:]))
        return mp.acosh(max(mp.mpf(1), inner))
    return [[mp.mpf(0) if i == j else distance(x, y) for j, y in enumerate(points)]
            for i, x in enumerate(points)]


def point(rng, dim, spread):
    x = [mp.mpf(rng.gauss(0, spread)) for _ in range(dim)]
    return [mp.sqrt(1 + sum(a * a for a in x))] + x


def minors(table, size_):
    from itertools import combinations
    return [[[table[i][j] for j in rows] for i in rows] for rows in combinations(range(len(table)), size_)]


def other_factors(table, dim, grid=120, top=12):
    """Factors other than 1 at which every minor of order dim + 2 of the cosh matrix
    vanishes and the signature is that of fragments in dim dimensions.  A scan of the
    determinant of the first minor for changes of sign, then bisection."""
    first = minors(table, dim + 2)[0]
    det = lambda f: mp.det(gram(first, f))
    largest = max(max(row) for row in table)
    marks = [mp.exp(mp.log(mp.mpf('0.05')) + k * (mp.log(top / largest) - mp.log(mp.mpf('0.05'))) / grid)
             for k in range(grid + 1)]
    marks = [m for m in marks if abs(m - 1) > mp.mpf('1e-6')]
    values = [det(m) for m in marks]
    found = []
    for a, b, fa, fb in zip(marks, marks[1:], values, values[1:]):
        if a < 1 < b:
            # the factor 1 is a zero; look on both sides of it
            pieces = [(a, 1 - mp.mpf('1e-6')), (1 + mp.mpf('1e-6'), b)]
        else:
            pieces = [(a, b)]
        for lo, hi in pieces:
            flo, fhi = det(lo), det(hi)
            if flo == 0 or fhi == 0 or (flo > 0) == (fhi > 0):
                continue
            for _ in range(220):
                mid = (lo + hi) / 2
                fm = det(mid)
                if (fm > 0) == (flo > 0):
                    lo, flo = mid, fm
                else:
                    hi = mid
            root = (lo + hi) / 2
            if fits(table, root, dim):
                found.append(root)
    return found


def three_show_no_speed(rng):
    count = 0
    for _ in range(40):
        table = table_of([point(rng, 2, 1.0) for _ in range(3)])
        largest = max(max(row) for row in table)
        for longest in ('0.001', '0.03', '0.5', '2', '7', '30'):
            assert signature(table, mp.mpf(longest) / largest) == (1, 2, 0)
            count += 1
    print(f'three fragments: their rapidities times any factor are the rapidities of three fragments in a '
          f'plane ({count} cases, largest rapidity from 0.001 to 30)')


def on_axis(height, along, side):
    """A point of the hyperbolic plane at distance `along` on the axis and `side` off it."""
    return [mp.cosh(along) * mp.cosh(side), mp.sinh(along) * mp.cosh(side), mp.sinh(side)]


def twins():
    """A dart: R and R' at distance h on either side of an axis, P and Q on the axis on one
    side at distances p > q.  Doubling every distance gives a kite with P and Q on
    opposite sides, when q is chosen right."""
    h, p = mp.mpf('0.5'), mp.mpf(1)

    def leg(hyp, side):
        return mp.acosh(mp.cosh(hyp) / mp.cosh(side))

    def gap(q):
        a, b = mp.acosh(mp.cosh(h) * mp.cosh(p)), mp.acosh(mp.cosh(h) * mp.cosh(q))
        return leg(2 * a, 2 * h) + leg(2 * b, 2 * h) - 2 * (p - q)

    q = mp.findroot(gap, (mp.mpf('0.1'), mp.mpf('0.9')), solver='anderson')
    assert 0 < q < p and abs(gap(q)) < mp.mpf(10) ** -45
    a, b = mp.acosh(mp.cosh(h) * mp.cosh(p)), mp.acosh(mp.cosh(h) * mp.cosh(q))
    dart = [on_axis(0, 0, h), on_axis(0, 0, -h), on_axis(0, p, 0), on_axis(0, q, 0)]
    kite = [on_axis(0, 0, 2 * h), on_axis(0, 0, -2 * h), on_axis(0, leg(2 * a, 2 * h), 0),
            on_axis(0, -leg(2 * b, 2 * h), 0)]
    small, large = table_of(dart), table_of(kite)
    worst = max(abs(large[i][j] - 2 * small[i][j]) for i in range(4) for j in range(4))
    assert worst < mp.mpf(10) ** -40
    assert signature(small, 1)[:2] == (1, 2) and signature(small, 2)[:2] == (1, 2)
    for between in ('1.01', '1.3', '1.5', '1.7', '1.99'):         # in between it needs space
        assert signature(small, mp.mpf(between)) == (1, 3, 0)
    for outside in ('0.5', '0.99', '2.01', '3'):                 # and beyond it fits nowhere
        assert signature(small, mp.mpf(outside))[0] == 2
    grid = [mp.mpf(k) / 250 for k in range(5, 2001)]             # factors 0.02 to 8
    signs = [mp.det(gram(small, f)) > 0 for f in grid if f not in (1, 2)]
    marks = [f for f in grid if f not in (1, 2)]
    changes = [(a, b) for a, b, x, y in zip(marks, marks[1:], signs, signs[1:]) if x != y]
    assert len(changes) == 2 and changes[0][0] < 1 < changes[0][1] and changes[1][0] < 2 < changes[1][1]
    speeds = lambda t: sorted(float(mp.tanh(t[i][j])) for i in range(4) for j in range(i))
    print(f'twins: four fragments in a plane with relative speeds '
          f'{", ".join(f"{x:.3f}" for x in speeds(small))} and four others with '
          f'{", ".join(f"{x:.3f}" for x in speeds(large))}; every rapidity of the second is twice that of '
          f'the first, to 40 digits; the factors between need space, and the minor changes sign only at 1 '
          f'and 2 for factors from 0.02 to 8 (q = {mp.nstr(q, 6)})')


def how_many(rng):
    report = []
    for dim, extra, rounds in ((2, 0, 40), (3, 0, 30), (2, 1, 25), (3, 1, 15)):
        n = dim + 2 + extra
        counts = {}
        for _ in range(rounds):
            table = table_of([point(rng, dim, rng.choice((0.3, 1.0, 2.0))) for _ in range(n)])
            assert fits(table, 1, dim)
            k = len(other_factors(table, dim))
            counts[k] = counts.get(k, 0) + 1
        report.append((n, dim, counts))
        if (dim, extra) == (2, 0):
            assert max(counts) <= 1 and counts.get(1, 0) > 0    # Wald: at most two curvatures
        if extra:
            assert set(counts) == {0}
    text = '; '.join(f'{n} fragments in {"a plane" if dim == 2 else "space"}: '
                     + ', '.join(f'{c} with {k} other factor{"s" * (k != 1)}' for k, c in sorted(counts.items()))
                     for n, dim, counts in report)
    print(f'how many factors (found by a scan, random fragments): {text}')


def main():
    rng = random.Random(41)
    law_of_arrival(rng)
    speed_test('--show' in sys.argv)
    three_show_no_speed(rng)
    twins()
    how_many(rng)
    print('all checks passed')


if __name__ == '__main__':
    main()
