"""Three binary questions for six spaces, the longest wait, and related tests. See SPACES.md.

.venv/bin/python -B observation/physical-memory/spaces_check.py      (a few seconds)

Check the combinatorics of the table and the matching argument for nine writes.
The geometric certificates for 12, 19 and 29 are in minimal_check.py and orders_check.py.
Also replay nine on a circle, 55 on a branch and 17 on three equal edges and in a cusp.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import acos, acosh, asin, asinh, cos, cosh, exp, hypot, log, pi, sin, sinh, sqrt
from random import Random

import z3

from acceleration_check import replay as replay55, shared
from minimal_check import (FOUR_POINT, FOUR_POINT_LOOPS, TRIANGLE, BRANCH, CURVATURE, ORDERED, RING, TWELVE, TWELVE_LOOPS, TWELVE_WRITES,
                           check_loops, landing_orders, numbered, pair, parse, replay, ring_distance,
                           schedule, slacks, table)
from orders_check import HYPERBOLIC, shorten

NINE = parse(['Wx1 Wy1 Wz1', 'Wy2 Wz2 Wx2', 'Wz3 Wx3 Wy3'])
FINAL = {'x': 1, 'y': 2, 'z': 3}
LOOPS = {
    'Ay Bx < Ax By': 'B1 B3 A1 A2',
    'Bz Cy < By Cz': 'C1 C3 B1 B2',
    'Az Cx < Ax Cz': 'A1 A3 C1 C2',
    'Ay Bz Cx < Ax By Cz': 'C1 C2 A1 A2 B1 B2',
    'Az Bx Cy < Ax By Cz': 'B1 B3 A1 A3 C1 C3',
}


def three_tests():
    """Given the geometric results in the notes, check the answers and operation counts."""
    spaces = ['line', 'tree', 'circle', 'Euclidean', 'sphere', 'hyperbolic']
    trees = {'line', 'tree'}
    cat0 = trees | {'Euclidean', 'hyperbolic'}
    nonnegative = {'line', 'circle', 'Euclidean', 'sphere'}
    columns = [tuple(s not in excluded for excluded in (trees | {'circle'}, cat0, nonnegative))
               for s in spaces]
    assert 2**2 < len(set(columns)) == len(spaces)
    lengths = [sum(map(len, parse(rows))) for rows in (TWELVE, RING, ORDERED)]
    n, m = sum(len(row.split()) for row in HYPERBOLIC), sum(map(len, shorten(HYPERBOLIC)[0]))
    assert lengths == [12, 19, 16] and (lengths[0]+lengths[1]+n, lengths[0]+lengths[2]+m) == (60, 51)
    print('12, 19, 29:', ' '.join(''.join(str(int(x)) for x in c) for c in columns))


def matching():
    """The five loops are the five alternative matchings. All lose on a strict four-point witness."""
    distances = {p+q: z3.Real(p+q) for p, q in combinations('PQRS', 2)}
    d = table('PRSQSR', lambda p, q: 0 if p == q else distances[pair(p, q)])
    weights = [sum(d[a+b] for a, b in zip('ABC', order)) for order in permutations('xyz')]
    symbolic = {a+b: z3.Real(a+b) for a, b in product('ABC', 'xyz')}
    diagonal = symbolic['Ax'] + symbolic['By'] + symbolic['Cz']
    alternatives = [diagonal - sum(symbolic[a+b] for a, b in zip('ABC', order))
                    for order in permutations('xyz') if order != tuple('xyz')]
    assert len(LOOPS) == len(alternatives)
    for alternative in alternatives:
        assert any(z3.is_true(z3.simplify(s == alternative)) for s in slacks(LOOPS, symbolic))
    solver = z3.SolverFor('QF_LRA')
    for p, q, r in combinations('PQRS', 3):
        a, b, c = distances[p+q], distances[p+r], distances[q+r]
        solver.add(a+b >= c, b+c >= a, c+a >= b)
    for a, b in [('PR', 'QS'), ('PS', 'QR')]:
        solver.add(distances['PQ'] + distances['RS'] > distances[a]+distances[b])
    assert solver.check() == z3.sat
    assert all(solver.check(w >= weights[0]) == z3.unsat for w in weights[1:])
    print('nine writes: a strict four-point inequality forces a unique maximum matching')


def isolated():
    """All three positive schedules and every placement for the seven-read outcome."""
    def distance(p, q):
        return 0 if p == q else 3 if pair(p, q) == 'PQ' else 2

    for threads, sites, registers in [(NINE, 'PRS', 'QSR'), (parse(BRANCH), 'SPRR', 'RQ'),
                                      (parse(TWELVE_WRITES), 'PRS', 'SRQ')]:
        d = {a+b: distance(p, q) for a, p in zip('ABCD', sites) for b, q in zip('xyz', registers)}
        orders = final_orders() if threads is NINE else [numbered(threads)]
        assert any((t := schedule(threads, o, d, F(1, 100))) and replay(threads, t, d, o) for o in orders)
    for sites in product('PQRS', repeat=6):
        assert min(slacks(TWELVE_LOOPS, table(sites, distance))) <= 0
    print('four isolated sites: 9, 11 and the twelve writes pass, all 4096 placements for the seven reads fail')


def final_orders():
    return [o for o in landing_orders(NINE) if all(o[r][-1] == v for r, v in FINAL.items())]


def nine():
    orders = final_orders()
    check_loops(NINE, LOOPS, orders)
    # On a tree a register is a branch of the tripod A, B, C and a depth s >= 0 there. Up to terms
    # that cancel in every loop, only the distance to the thread at its end changes, by -2s.
    # Each slack is linear in the three depths, so its sign for depths 0 or positive settles all.
    for arms in product('ABC', repeat=3):
        slack = []
        for text in LOOPS:
            left, right = (side.split() for side in text.split('<'))
            coefficient = [0, 0, 0]
            for side, sign in ((right, 1), (left, -1)):
                for thread, register in side:
                    k = 'xyz'.index(register)
                    coefficient[k] -= 2*sign*(arms[k] == thread)
            slack.append(coefficient)
        # A loop with no positive coefficient cannot have a positive slack.
        blocked = any(max(c) <= 0 for c in slack)
        # Otherwise a sum of loops has none.
        blocked |= any(max(map(sum, zip(a, b))) <= 0 for a in slack for b in slack)
        assert blocked, (arms, slack)
    size = 6
    d = table([0, 2, 4, 3, 5, 1], ring_distance(size))
    assert any((t := schedule(NINE, o, d, F(1, 100))) and replay(NINE, t, d, o) for o in orders)
    print('nine writes: five forced loops, impossible on every tree, replay on a circle')


def branch():
    """O on a line, B at 4-e and C at 2-e/4 on either side, A at distance 1 from O on a twig of
    length e. The three excesses are e, e/4 and e/8, and the radii are those of BEND.md with x = 3e/2."""
    for e in (F(1, 150), F(1, 1000), F(1, 10**6)):
        radii = [F(1), 4-e, 2-e/4]
        sides = [radii[1]-(1-e)+e, radii[1]+radii[2], 1+radii[2]]
        assert [sides[0]-3*radii[0], sides[1]-F(3, 2)*radii[1], sides[2]-F(3, 2)*radii[2]] == [e, e/4, e/8]
        yield 3*e/2, radii, sides


def seventeen():
    threads = parse(CURVATURE)
    orders = numbered(threads)

    def runs(points, distance, gap):
        d = table(points, distance)
        times = schedule(threads, orders, d, gap)
        return times is not None and replay(threads, times, d, orders)

    # Three edges of length 4 between two points: (edge, distance from the first point).
    def edges(p, q):
        there = p[1] + q[1]
        return abs(p[1] - q[1]) if p[0] == q[0] else min(there, 8 - there)
    h = F(1, 2)
    assert runs([(0, 3*h), (2, h), (2, 7*h), (0, 3*h), (1, 7*h), (2, 5*h)], edges, F(1, 20))
    # A shortest cycle with y at one of the two points, then moved down the third edge, fails.
    cycle = [(0, 2), (0, 4), (1, 1), (0, 2), (2, F(1, 4)), (1, 2)]
    assert not runs(cycle, edges, F(1, 10**6))

    # A cusp: the upper half plane with (s, t) and (s+w, t) the same point. The loop is not a geodesic.
    w = 0.02

    def cusp(p, q):
        return F(min(acosh(1 + ((p[0]-q[0]+k*w)**2 + (p[1]-q[1])**2)/(2*p[1]*q[1])) for k in (-1, 0, 1)))
    places = [(k*w/8, 1.0) for k in (0, 2, 5, 0, 6, 4)]
    assert not runs(places, cusp, F(1, 10**9))
    places[4] = (places[4][0], exp(-w/40))
    assert runs(places, cusp, F(1, 10**7))
    print('17 operations: replay on three equal edges and in a cusp')


def triangle_with_motion():
    """The triangle test on a line whose parts may move. In the null coordinates t+x and t-x a part
    increases in both, and a signal keeps one and does not decrease the other."""
    threads = parse(TRIANGLE)

    def possible(orders, still):
        solver = z3.Solver()
        point = lambda name: (z3.Real('u' + name), z3.Real('v' + name))
        before = lambda p, q: z3.And(p[0] < q[0], p[1] < q[1])
        local, at_cell, sight = {}, {'x': [], 'y': []}, {}
        for t, row in enumerate(threads):
            for i, (kind, cell, value) in enumerate(row):
                here, there = local[t, i], sight[t, i] = point(f'{t}{i}'), point(f'cell{t}{i}')
                if i:
                    solver.add(before(local[t, i-1], here))
                p, q = (here, there) if kind == 'W' else (there, here)
                solver.add(z3.Or(z3.And(p[0] == q[0], p[1] <= q[1]), z3.And(p[1] == q[1], p[0] <= q[0])))
                at_cell[cell].append((kind, value, there))
        for cell, events in at_cell.items():
            landed = {value: p for kind, value, p in events if kind == 'W'}
            order = orders[cell]
            solver.add(*(before(landed[a], landed[b]) for a, b in zip(order, order[1:])))
            for kind, value, p in events:
                if kind == 'R':
                    k = order.index(value) if value else -1
                    solver.add(*(before(landed[a], p) for a in order[:k+1]), *(before(p, landed[a]) for a in order[k+1:]))
                if still:
                    q = events[0][2]
                    solver.add(p[0] - p[1] == q[0] - q[1])
        # The two reads of one cell must be ordered too.
        for cell, events in at_cell.items():
            reads = [p for kind, _, p in events if kind == 'R']
            for p, q in zip(reads, reads[1:]):
                solver.add(z3.Or(before(p, q), before(q, p), z3.And(p[0] == q[0], p[1] == q[1])))
        return solver.check() == z3.sat

    orders = [o for o in landing_orders(threads) if o['x'][-1] == o['y'][-1] == 3]
    assert not any(possible(o, still=True) for o in orders)
    assert any(possible(o, still=False) for o in orders)
    print('triangle test on a line: impossible with registers at rest, possible if they move')


def longest_wait(k, size):
    """w_k(D) in SPACES.md for curvature k = -1, 0, 1."""
    if k == 0:
        return (2-sqrt(2))*size
    f, g = (sin, asin) if k > 0 else (sinh, asinh)
    return 2*size - 4*g(f(size/2)/sqrt(2))


def distance(k, p, q):
    """In polar coordinates (r, angle)."""
    (a, s), (b, t) = p, q
    if k == 0:
        return hypot(a*cos(s)-b*cos(t), a*sin(s)-b*sin(t))
    if k > 0:
        return acos(max(-1, min(1, cos(a)*cos(b) + sin(a)*sin(b)*cos(s-t))))
    return acosh(max(1, cosh(a)*cosh(b) - sinh(a)*sinh(b)*cos(s-t)))


def waits():
    """The largest wait inside the twelve operations for the four-point condition."""
    given = numbered(FOUR := parse(FOUR_POINT))
    for k, sizes in ((-1, (.3, 2, 9)), (0, (.3, 2, 9)), (1, (.3, 2, 3))):
        for size in sizes:
            # The square A, C, B, x with diagonals AB and Cx. Put y at C and z at B.
            a, c, b, x = ((size/2, n*pi/2) for n in range(4))
            d = table([a, b, c, x, c, b], lambda p, q: distance(k, p, q))
            cutoff = longest_wait(k, size)
            assert abs(min(slacks(FOUR_POINT_LOOPS, d)) - cutoff) < 1e-6
            # The direct schedule of SPACES.md, with a wait just below the cutoff.
            h, gap = .99*cutoff, 1e-4*cutoff
            m = max(d['Ax']-d['Bx'], d['Ay']-d['By'])
            r = m + h + d['Bx'] + d['Ax']
            low = max(m, r-d['Az']+d['Bz'], r-d['Ay']-d['By'])
            end = (low + d['Ax']+d['Cx']-d['By']-d['Cy'])/2
            t = dict(A1=0, A2=gap, B1=m+2*gap, B2=m+3*gap, A3=r-h+4*gap, A4=r+5*gap, B3=end-gap, B4=end,
                     C1=r+6*gap-d['Az']-d['Cz'], A5=end+d['By']+d['Ay']-gap,
                     C2=end+d['By']+d['Cy']+gap, C3=end+d['By']+d['Cy']+2*gap)
            assert t['A4']-t['A3'] > h and replay(FOUR, t, d, given)
    # No four points do better. A search from random starts comes close to the bound.
    random = Random(1)
    for k, size in ((-1, 2), (0, 2), (1, 2)):
        def gap(points):
            a, b, c, x = points
            f = lambda p, q: distance(k, p, q)
            if max(f(a, b), f(c, x)) > size:
                return -1
            return f(a, b) + f(c, x) - max(f(a, c)+f(b, x), f(b, c)+f(a, x))
        best = 0
        for _ in range(6):
            points = [(random.random()*size/2, random.random()*2*pi) for _ in range(4)]
            value = gap(points)
            for step in range(6000):
                scale = .5*.999**step
                other = [(abs(r+scale*random.gauss(0, 1)), a+scale*random.gauss(0, 1)) for r, a in points]
                if gap(other) > value:
                    points, value = other, gap(other)
            best = max(best, value)
        assert .98*longest_wait(k, size) < best < longest_wait(k, size) + 1e-9
    assert abs(longest_wait(-1, 60) - 2*log(2)) < 1e-9 and abs(longest_wait(1, pi) - pi) < 1e-9
    for k in (-1, 1):
        assert abs((longest_wait(k, .01) - longest_wait(0, .01))/.01**3 - k*sqrt(2)/48) < 1e-5
    print('longest wait: squares reach the formulas for curvature -1, 0 and 1, and no sampled points exceed them')


if __name__ == '__main__':
    waits()
    triangle_with_motion()
    three_tests()
    matching()
    isolated()
    nine()
    seventeen()
    for x, radii, sides in branch():
        rows, same, _ = shared(x, x/10**4)
        assert same == radii and len(rows) == 55
        replay55(rows, radii, sides, saved=2)
    print('55 operations: replay on a tree with an arbitrarily short twig')
