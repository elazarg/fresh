#!/usr/bin/env python3
"""Checks for STILL.md: bodies flying apart in flat space as a hyperbolic space at rest, and roads that fork."""
import bisect, math, random
from fractions import Fraction as F
from itertools import combinations, permutations

from acceleration_check import experiment
from ladder_check import simulate

dot = lambda X, Y: sum(a * b for a, b in zip(X[1:], Y[1:])) - X[0] * Y[0]
def body(rapidity, direction):
    n = math.hypot(*direction); return (math.cosh(rapidity),) + tuple(math.sinh(rapidity) * c / n for c in direction)
def arrival(X, u, sign=1):
    """The parameter s = log(proper time) at which the light cone of X meets the body with unit velocity u, later or earlier."""
    b = -dot(X, u); return math.log(b + sign * math.sqrt(max(0, b * b + dot(X, X))))
at = lambda u, s: tuple(math.exp(s) * c for c in u)

def orders():
    rnd, n = random.Random(2), 0
    for d in (1, 2, 3):
        for _ in range(4000):
            u, v = (body(rnd.uniform(0, 2), [rnd.gauss(0, 1) for _ in range(d)]) for _ in 'uv'); s, t = rnd.uniform(-2, 2), rnd.uniform(-2, 2)
            rho = math.acosh(max(1, -dot(u, v))); X, Y = at(u, s), at(v, t); Z = tuple(b - a for a, b in zip(X, Y))
            if abs(abs(t - s) - rho) < 1e-6: continue
            assert (t - s > rho) == (dot(Z, Z) < 0 and Z[0] > 0); assert abs(arrival(X, v) - s - rho) < 1e-6; n += 1
    print(f'  {n} pairs of events in 1, 2, 3 dimensions: the same order at rest in hyperbolic space and in free flight'); n = 0
    for d in (1, 2, 3):                                                     # steady acceleration: label (r, y), clock s
        for _ in range(4000):
            (r, y, s), (q, z, t) = ((math.exp(rnd.uniform(-1, 1)), [rnd.gauss(0, 1) for _ in range(d - 1)], rnd.uniform(-2, 2)) for _ in 'XY')
            D = math.acosh((r * r + q * q + sum((a - b) ** 2 for a, b in zip(y, z))) / (2 * r * q))
            if abs(abs(t - s) - D) < 1e-6: continue
            X, Y = (r * math.sinh(s), r * math.cosh(s), *y), (q * math.sinh(t), q * math.cosh(t), *z); Z = tuple(b - a for a, b in zip(X, Y))
            assert (t - s > D) == (dot(Z, Z) < 0 and Z[0] > 0); n += 1
    print(f'  {n} more for people with steady acceleration')

def program():
    """The 45 operations that need negative curvature when all is at rest, run by four floating bodies in a flat plane."""
    ratios, radii = ((2, 1), (2, 1), (3, 2)), (F(3), F(7, 2), F(4))
    B = [body(float(r), (math.cos(2 * math.pi * k / 3), math.sin(2 * math.pi * k / 3))) for k, r in enumerate(radii)] + [body(0, (1, 0))]
    side = [math.acosh(-dot(B[i], B[(i + 1) % 3])) for i in range(3)]
    slack = [F(s).limit_denominator(10 ** 9) - F(p, q) * r for s, r, (p, q) in zip(side, radii, ratios)]
    assert all(x > 0 for x in slack)
    for i, (p, q) in enumerate(ratios): assert q * side[i] > p * radii[i]
    rows, sides = experiment(radii, ratios, slack); assert len(rows) == 45
    cell = lambda x: B[3] if x == 'O' else B['ABC'.index(x[0])]       # a pair's cell floats with its first thread
    ev = [(i, o[0], o[1:-1]) for i, _, o in rows]; times = [float(t) for _, t, _ in rows]
    m = [arrival(at(B[i], t), cell(x), 1 if k == 'W' else -1) if B[i] != cell(x) else t for (i, k, x), t in zip(ev, times)]
    rf, _ = simulate(ev, times, m)
    assert len(rf) * 3 == 45 and all(w is not None and rows[w][2][-1] == '1' for w in rf.values())
    speed = [math.tanh(float(r)) for r in radii]
    print(f'  45 operations, {len(rf)} reads, all return 1: floating bodies with speeds {", ".join(f"{v:.4f}" for v in speed)} and 0 from one event')

# ---------------------------------------------------------------- roads that fork
class Edge:
    """A stretch of road. On its own clocks it is a static strip of length 1; u, v turn the clocks of its two ends into these."""
    def __init__(s, rnd):
        def f():
            a, b, c, w, p = rnd.uniform(.6, 1.6), rnd.uniform(-.4, .4), rnd.uniform(0, .5), rnd.uniform(.5, 2), rnd.uniform(0, 6)
            return lambda t: a * t + b + c * a / w * math.sin(w * t + p)
        s.f = (f(), f())
    def to(s, end, t): return s.f[end](t)
    def back(s, end, x):
        lo, hi = -400., 400.
        for _ in range(60):
            m = (lo + hi) / 2
            if s.f[end](m) < x: lo = m
            else: hi = m
        return (lo + hi) / 2

class Tree:
    def __init__(s, n, rnd):
        s.n, s.par, s.e = n, [None], [None]
        for i in range(1, n): s.par.append(rnd.randrange(i)); s.e.append(Edge(rnd))
    def path(s, i, j):
        a, b = [i], [j]
        while a[-1]: a.append(s.par[a[-1]])
        while b[-1]: b.append(s.par[b[-1]])
        while len(a) > 1 and len(b) > 1 and a[-2] == b[-2]: a.pop(); b.pop()
        return a + b[-2::-1]
    def step(s, i, j, t, sign=1, part=1):
        """News of time t at i, gone the given part of the way to its neighbour j. In strip time if part < 1."""
        k, end = (i, 0) if s.par[i] == j else (j, 1); x = s.e[k].to(end, t) + sign * part
        return s.e[k].back(1 - end, x) if part == 1 else x
    def news(s, i, j, t, sign=1):
        p = s.path(i, j)
        for a, b in zip(p, p[1:]): t = s.step(a, b, t, sign)
        return t

def forks():
    rnd, pairs, seen = random.Random(3), 0, 0
    for _ in range(1500):
        T = Tree(9, rnd); sig = [(rnd.randrange(9), rnd.uniform(-3, 3)) for _ in range(3)]
        first = [[T.news(i, z, t) for i, t in sig] for z in range(9)]
        ok = [any(max(r[a], r[b]) < r[c] for r in first) for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1))]
        assert not all(ok); pairs += sum(ok); seen += sum(ok) == 2
    print(f'  1500 road networks with moving forks: {pairs} pairs heard alone, {seen} times two of the three, never all three')
    T = Tree(4, rnd); T.par = [None, 0, 0, 0]                               # a centre b with three roads, listeners half way
    class Plain(Edge):
        def __init__(s): s.f = (lambda t: t, lambda t: t)
    T.e = [None] + [Plain() for _ in range(3)]
    for k in (1, 2, 3):                                                     # at the half way point, strip time 3/4
        heard = [T.step(0, k, 0, part=.5), T.step(k, 0, 0, part=.5)] + [T.step(0, k, T.news(j, 0, 0), part=.5) for j in (1, 2, 3) if j != k]
        assert [x < .75 for x in heard] == [True, True, False, False]
    print('  a fork with three roads passes the branch test')

def between():
    """The first half of In between: e < e' < f and f0 < f, e does not reach f0. Find g with f0, e before g, g before f, e' not before g."""
    rnd, n = random.Random(4), 0
    while n < 400:
        T = Tree(7, rnd); (E, e), (G, g), (Z, z), (Y, y) = [(rnd.randrange(7), rnd.uniform(-9, 9)) for _ in range(4)]
        lt = lambda A, a, B, b: T.news(A, B, a) < b
        if not (lt(E, e, G, g) and lt(G, g, Y, y) and lt(Z, z, Y, y) and not lt(E, e, Z, z)): continue
        def room(X, conv):
            """Free interval at a place: conv(line, time, sign) is the first arrival there, or the last departure."""
            return max(conv(Z, z, 1), conv(E, e, 1)), min(conv(G, g, 1), conv(Y, y, -1))
        p = T.path(Z, Y); found = any(a < b for X in p for a, b in [room(X, lambda A, t, s: T.news(A, X, t, s))])
        for i, j in zip(p, p[1:]):
            if found: break
            for k in range(1, 200):
                w = k / 200
                def conv(A, t, s):                                          # through the nearer end of the stretch i-j
                    q = T.path(A, i); h = (j, i, 1 - w) if j in q else (i, j, w)
                    return T.step(h[0], h[1], T.news(A, h[0], t, s), s, h[2])
                a, b = room(None, conv)
                if a < b: found = True; break
        assert found; n += 1
    print(f'  {n} cases of In between on such networks: a place that has heard the first half was found in each')

if __name__ == '__main__':
    print('flying apart'); orders(); program(); print('roads that fork'); forks(); between(); print('ok')
