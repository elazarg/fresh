"""A register program that no space of nonpositive curvature can run.  See POSITIVE.md.

Four threads sit at the corners 0, 1, 2, 3 of a quadrilateral.  A block (s, m, e, p, q) forces
q * d(s, e) > p * d(s, m): p exchanges of messages between s and m take at least 2 p d(s, m),
and 2 q links between s and e span the same stretch of time in less than 2 q d(s, e).
The four blocks of RECT force

    d(0,1)^2 + d(1,2)^2 < d(0,2)^2   and   d(2,3)^2 + d(3,0)^2 < d(1,3)^2,

which contradicts the quadrilateral inequality of CAT(0) spaces.

Checked here:
  * the program is one fixed program (164 operations, 68 reads) for all small enough defects
    of the flat 3-4-5 rectangle, and every read returns 1 (exact replay);
  * it runs on a sphere at several scales and on a circle; it does not run on the flat
    rectangle, nor in 400 random flat and hyperbolic placements (support for the proof);
  * a 96-operation variant runs on a circle.

Run:  .venv/bin/python -B observation/physical-memory/positive_check.py [--show]
"""
import math
import random
import sys
from fractions import Fraction as F

from ladder_check import simulate

# (s, m, e, p, q): the block forces q * d(s, e) > p * d(s, m)
RECT = [(0, 1, 2, 5, 3), (2, 1, 0, 5, 4), (3, 2, 1, 5, 3), (3, 0, 1, 5, 4)]
CIRC = [(0, 1, 2, 3, 2), (2, 1, 0, 3, 2), (3, 2, 1, 3, 2), (3, 0, 1, 3, 2)]


def build(blocks, D):
    """A schedule for distances D with q d(s,e) >= p d(s,m) in each block.  Rows are
    (thread, time, kind, register, value); `home` places each register at its first writer."""
    rows, home, start = [], {}, F(0)
    for b, (s, m, end, p, q) in enumerate(blocks):
        d, long = D[s][m], D[s][end]
        delta = long - F(p, q) * d
        assert delta >= 0
        e = delta / 16
        period = 2 * d + 4 * e
        start += 1000
        for k in range(p):                                  # s -> m -> s, on fresh registers
            x, y = f'p{b}.{k}', f'r{b}.{k}'
            home[x], home[y] = s, m
            v = start + k * period
            rows += [(s, v, 'W', x, 1), (m, v + d + e, 'R', x, 1),
                     (m, v + d + 2 * e, 'W', y, 1), (s, v + 2 * d + 3 * e, 'R', y, 1)]
        for h in range(2 * q):                              # links, later ones earlier in time
            a, t = (s, end) if h % 2 == 0 else (end, s)
            x = f'l{b}.{h % 2}'
            home[x] = a
            u = start + p * period - h * (long - 4 * e)
            w = u - long + 2 * e
            rows += [(a, u, 'W', x, 0), (t, w, 'W', x, 1), (a, u + 3 * e, 'R', x, 1)]
    return rows, home


def replay(rows, home, D):
    """Run the ladder's simulator on the schedule; True if every read returns 1."""
    assert len({(r[0], r[1]) for r in rows}) == len(rows)
    ev = [(i, kind, x) for i, _, kind, x, _ in rows]
    times = [r[1] for r in rows]
    seen = [r[1] + (1 if r[2] == 'W' else -1) * D[r[0]][home[r[3]]] for r in rows]
    rf, mo = simulate(ev, times, seen)
    return all(w is not None and rows[w][4] == 1 for w in rf.values()), rf, mo


def program(rows):
    return [[r[2:] for r in sorted(rows, key=lambda r: r[1]) if r[0] == i] for i in range(4)]


def feasible(rows, rf, mo, dist):
    """Does the execution (program order of `rows`, sources rf, landing order mo) have a
    schedule when thread i is at distance dist(i, x) from register x?  Difference constraints
    on landing and view times, with a small margin on every comparison."""
    n, edges = len(rows), []
    shift = [(1 if r[2] == 'W' else -1) * dist(r[0], r[3]) for r in rows]
    for i in range(4):
        mine = sorted([k for k in range(n) if rows[k][0] == i], key=lambda k: rows[k][1])
        edges += [(a, b, shift[b] - shift[a]) for a, b in zip(mine, mine[1:])]
    for x, writes in mo.items():
        edges += [(a, b, 0) for a, b in zip(writes, writes[1:])]
        for r, w in rf.items():
            if rows[r][3] != x:
                continue
            if rows[w][0] != rows[r][0]:
                edges.append((w, r, 0))
            later = writes.index(w) + 1
            if later < len(writes):
                edges.append((r, writes[later], 0))
    low = [0.0] * n
    for _ in range(n + 1):
        changed = False
        for a, b, c in edges:
            if low[a] + c + 1e-7 > low[b] + 1e-12:
                low[b], changed = low[a] + c + 1e-7, True
        if not changed:
            return True
    return False


def matrix(f):
    return [[f(i, j) for j in range(4)] for i in range(4)]


def rectangle(sides, diagonals=(5, 5)):
    """Distances of a quadrilateral with sides 01, 12, 23, 30 and diagonals 02, 13."""
    table = {(0, 1): sides[0], (1, 2): sides[1], (2, 3): sides[2], (0, 3): sides[3],
             (0, 2): diagonals[0], (1, 3): diagonals[1]}
    return matrix(lambda i, j: F(0) if i == j else F(table[min(i, j), max(i, j)]))


def reference():
    """The fixed program, from the schedule at the largest defect."""
    D = rectangle((F(3) - F(1, 100), F(4) - F(1, 100)) * 2)
    rows, home = build(RECT, D)
    ok, rf, mo = replay(rows, home, D)
    assert ok
    return rows, home, rf, mo


def runs(D):
    """Exact replay of the fixed program on distances D near the flat rectangle."""
    rows, home = build(RECT, D)
    ref = reference()
    assert program(rows) == program(ref[0])
    ok, rf, mo = replay(rows, home, D)
    assert ok and rf == ref[2] and mo == ref[3]
    return len(rows), len(rf)


if __name__ == '__main__':
    for name, blocks in (('3-4-5 rectangle', RECT), ('circle', CIRC)):
        print(name, 'program:', sum(4 * p + 6 * q for *_, p, q in blocks), 'operations')
    # the two pairs of blocks: (q/p)^2 sums to one for each diagonal, and the flat rectangle is tight
    assert F(3, 5)**2 + F(4, 5)**2 == 1 and 3 * 5 == 5 * 3 and 4 * 5 == 5 * 4
    assert 3**2 + 4**2 + 3**2 + 4**2 == 5**2 + 5**2

    rows, home, rf, mo = reference()
    assert len(rows) == 164 and len(rf) == 68 and len(set(home)) == 48
    small = [F(1, 100), F(1, 300), F(1, 10**4), F(1, 10**7)]
    for a in small:                                         # each block depends on one side only
        for b in small:
            assert runs(rectangle((3 - a, 4 - b, 3 - b / 2, 4 - a / 3))) == (164, 68)
    flat, _ = build(RECT, rectangle((3, 4, 3, 4)))          # the excluded endpoint: ties, no reversal
    for i in range(4):
        mine = [k for k in sorted(range(len(rows)), key=lambda k: rows[k][1]) if rows[k][0] == i]
        assert all(flat[a][1] <= flat[b][1] for a, b in zip(mine, mine[1:]))
    print('one fixed program for all small defects of the flat rectangle: 164 operations, 48 bits, 68 reads, all 1')
    if '--show' in sys.argv:
        for i, ops in enumerate(program(rows)):
            print('ABCD'[i], ' '.join(f'{kind}{x}={v}' for kind, x, v in ops))

    angle = 2 * math.asin(3 / 5)                            # between the half diagonals
    corners = (0, angle, math.pi, math.pi + angle)
    on_sphere = lambda t: [(math.sin(2.5 * t) * math.cos(a), math.sin(2.5 * t) * math.sin(a), math.cos(2.5 * t))
                           for a in corners]
    arc = lambda p, q: math.acos(max(-1, min(1, sum(a * b for a, b in zip(p, q)))))
    for t in (0.3, 0.1, 0.05, 0.02):
        P = on_sphere(t)
        assert feasible(rows, rf, mo, lambda i, x: arc(P[i], P[home[x]]) / t)
    P = on_sphere(0.02)
    exact = matrix(lambda i, j: F(arc(P[i], P[j]) / 0.02).limit_denominator(10**12))
    assert runs(exact) == (164, 68)
    print('sphere: the program runs at four scales (exact replay at the smallest)')

    square = [(0, 0), (3, 0), (3, 4), (0, 4)]
    assert not feasible(rows, rf, mo, lambda i, x: math.dist(square[i], square[home[x]]))
    rng = random.Random(1)
    on_hyperboloid = lambda r, a: (math.sinh(r) * math.cos(a), math.sinh(r) * math.sin(a), math.cosh(r))
    gap = lambda p, q: math.acosh(max(1, p[2] * q[2] - p[0] * q[0] - p[1] * q[1]))
    found = 0
    for trial in range(400):
        if trial % 2:
            pts = [(p[0] + rng.gauss(0, .05), p[1] + rng.gauss(0, .05)) for p in square]
            reg = {x: (pts[i][0] + rng.gauss(0, .05), pts[i][1] + rng.gauss(0, .05)) for x, i in home.items()}
            found += feasible(rows, rf, mo, lambda i, x: math.dist(pts[i], reg[x]))
        else:
            t = rng.choice([.05, .2, .5])
            pts = [on_hyperboloid(2.5 * t * rng.uniform(.97, 1.03), a + rng.gauss(0, .03)) for a in corners]
            found += feasible(rows, rf, mo, lambda i, x: gap(pts[i], pts[home[x]]) / t)
    assert found == 0
    print('flat rectangle and 400 random flat or hyperbolic placements: the program does not run')

    around = matrix(lambda i, j: F(min((i - j) % 4, (j - i) % 4)))   # four points on a circle of length 4
    assert feasible(rows, rf, mo, lambda i, x: float(around[i][home[x]]))
    crows, chome = build(CIRC, around)
    assert len(crows) == 96 and replay(crows, chome, around)[0]
    print('circle (closed geodesic of a flat torus, great circle of a sphere): both programs run')
    print('all checks passed')
