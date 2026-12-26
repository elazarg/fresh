"""Checks for COLLAPSE.md: thin diamonds look like plane waves, a static region is not a plane wave
unless it is conformally flat, and one coordinate cannot see a cone."""
import itertools
import numpy as np
import sympy as sp


def geometry(g, x):
    """Christoffel symbols, lowered Riemann tensor, Ricci tensor and scalar"""
    n = len(x); R = range(n); G = g.inv().applyfunc(sp.simplify)
    C = [[[sp.simplify(sum(G[a, e] * (sp.diff(g[e, b], x[c]) + sp.diff(g[e, c], x[b]) - sp.diff(g[b, c], x[e]))
                           for e in R) / 2) for c in R] for b in R] for a in R]
    up = lambda a, b, c, d: (sp.diff(C[a][b][d], x[c]) - sp.diff(C[a][b][c], x[d])
                             + sum(C[a][c][e] * C[e][b][d] - C[a][d][e] * C[e][b][c] for e in R))
    U = {i: up(*i) for i in itertools.product(R, repeat=4)}
    low = {(a, b, c, d): sp.simplify(sum(g[a, e] * U[e, b, c, d] for e in R)) for a, b, c, d in U}
    ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(U[a, b, a, d] for a in R)))
    return C, low, ric, sp.simplify(sum(G[a, b] * ric[a, b] for a in R for b in R))


def weyl(g, x):
    n = len(x); _, low, ric, s = geometry(g, x)
    P = (ric - s * g / (2 * (n - 1))) / (n - 2)
    return {i: sp.simplify(v - (g[i[0], i[2]] * P[i[1], i[3]] - g[i[0], i[3]] * P[i[1], i[2]]
                                + g[i[1], i[3]] * P[i[0], i[2]] - g[i[1], i[2]] * P[i[0], i[3]])) for i, v in low.items()}


def cotton(g, x):
    n = len(x); C, _, ric, s = geometry(g, x); R = range(n)
    P = (ric - s * g / (2 * (n - 1))) / (n - 2)
    D = lambda a, b, c: sp.diff(P[a, b], x[c]) - sum(C[e][a][c] * P[e, b] + C[e][b][c] * P[a, e] for e in R)
    return [sp.simplify(D(a, b, c) - D(a, c, b)) for a in R for b in R for c in R]


u, v, z, w = sp.symbols('u v z w', real=True)
m, N, S = sp.symbols('m N S', positive=True)

# 1. the metric around a shortest path, K(s) its curvature, in the coordinates of a thin diamond of margin m
K = sp.Function('K'); s_ = (N * v - m * u) / 2; Z = sp.sqrt(m * N) * z
dt, ds = sp.Matrix([m, N, 0]) / 2, sp.Matrix([-m, N, 0]) / 2
# geodesic coordinates across the path: the factor of ds^2 solves j'' = -K j up to third order
g = (-dt * dt.T + (1 - K(s_) * Z**2 + sp.Symbol('c') * Z**3) * ds * ds.T) / (m * N)
g[2, 2] = 1
lim = g.applyfunc(lambda e: sp.expand(sp.powdenest(sp.expand(e).subs(m, S**2), force=True)).subs(S, 0))   # smooth in the square root of m
want = sp.Matrix([[0, -sp.Rational(1, 2), 0], [-sp.Rational(1, 2), -N**2 * z**2 * K(N * v / 2) / 4, 0], [0, 0, 1]])
assert (lim - want).applyfunc(sp.simplify) == sp.zeros(3, 3), lim
print('thin diamonds tend to a plane wave')

# 2. d=2: a plane wave is conformally flat
kap = sp.Function('kap')
wave3 = sp.Matrix([[0, -sp.Rational(1, 2), 0], [-sp.Rational(1, 2), -kap(v) * z**2, 0], [0, 0, 1]])
assert all(c == 0 for c in cotton(wave3, [u, v, z]))
# a static product over a surface is conformally flat only for constant curvature
r = sp.Function('r')
C = cotton(sp.diag(-1, 1, r(z)**2), [u, z, w])
curvature = -sp.diff(r(z), z, 2) / r(z)
assert any(c != 0 for c in C)
quot = {sp.simplify(c / sp.diff(curvature, z)) for c in C if c != 0}
assert all(not q.has(sp.Derivative) for q in quot), quot
print('d=2: plane waves have no Cotton tensor, a static product has the derivative of the curvature')

# 3. d=3: the conformal curvature of a plane wave kills one null direction only
a, b, c = (sp.Function(n)(v) for n in 'abc')
wave4 = sp.Matrix([[0, -sp.Rational(1, 2), 0, 0], [-sp.Rational(1, 2), -(a * z**2 + 2 * b * z * w + c * w**2), 0, 0],
                   [0, 0, 1, 0], [0, 0, 0, 1]])
W = weyl(wave4, [u, v, z, w])
assert all(0 not in i for i, e in W.items() if e != 0)
assert {sum(j == 1 for j in i) for i, e in W.items() if e != 0} == {2}
A = sp.Matrix(2, 2, lambda i, j: W[1, 2 + i, 1, 2 + j])
assert sp.simplify(A - sp.Matrix([[(a - c) / 2, b], [b, (c - a) / 2]])) == sp.zeros(2, 2)
# a vector with v component one that is also killed forces A=0
k = [sp.Symbol('k0'), 1, sp.Symbol('k2'), sp.Symbol('k3')]
killed = [sp.expand(sum(k[i] * W[i, x, y, t] for i in range(4))) for x, y, t in itertools.product(range(4), repeat=3)]
sol = sp.solve([e.subs({a: 'A1', b: 'B1', c: 'C1'}) for e in killed if e != 0], ['A1', 'B1'], dict=True)
assert sol == [{sp.Symbol('A1'): sp.Symbol('C1'), sp.Symbol('B1'): 0}], sol
print('d=3: only one null direction is killed unless the wave is conformally flat')

# 4. sweeping: two nearby unrelated events are separated both ways by cones from a small region of apexes
rng = np.random.default_rng(3)
before = lambda p, q: q[..., 0] - p[..., 0] > np.linalg.norm(q[..., 1:] - p[..., 1:], axis=-1)
for d in (2, 3):
    top = np.array([1.0, 1.0] + [0.0] * (d - 1))                       # on the light cone of the origin
    Y = top + rng.uniform(-0.05, 0.05, size=(200000, d + 1))
    e = 0.002; step = np.zeros(d + 1); step[2] = 1                      # along the wave front
    for _ in range(20):
        p = rng.uniform(-e, e, d + 1); q = p + 10 * e * (step + rng.uniform(-.01, .01, d + 1))
        P, Q = before(p, Y), before(q, Y)
        assert (P & ~Q).any() and (Q & ~P).any()
# on a line this fails: along a wave front there is only the light ray itself
Y = np.array([1.0, 1.0]) + rng.uniform(-0.05, 0.05, size=(200000, 2))
for _ in range(20):
    x = rng.uniform(-1, 1); p, q = np.array([0, 0.0]), 0.002 * np.array([x, 1.0])
    P, Q = before(p, Y), before(q, Y)
    assert not ((P & ~Q).any() and (Q & ~P).any())
print('sweeping works in the plane and in space, not on a line')

# 5. a causal vector orthogonal to two different null vectors is zero
for d in (2, 3, 4):
    k1, k2 = (np.r_[1, x / np.linalg.norm(x)] for x in rng.normal(size=(2, d)))
    eta = np.diag([-1.0] + [1.0] * d); null = np.linalg.svd(np.array([k1, k2]) @ eta)[2][2:]
    assert np.linalg.eigvalsh(null @ eta @ null.T).min() > 0            # the orthogonal space is spacelike

# 6. Lemma 6 needs a common finite set connected in THREE different graphs.
# Each observer sorts points by their first possible arrival time. A pair
# separated both ways has opposite orders for the two nearby observers.
def connected(graph):
    seen = {0}
    pending = [0]
    while pending:
        i = pending.pop()
        for j in np.flatnonzero(graph[i]):
            if j not in seen:
                pending.append(j)
                seen.add(j)
    return len(seen) == len(graph)


def graphs(points):
    dt = np.abs(points[:, None, 0]-points[None, :, 0])
    dx = np.linalg.norm(points[:, None, 1:]-points[None, :, 1:], axis=-1)
    result = [dt > dx]
    for side in (-1, 1):
        order = []
        for tilt in (-0.03, 0.03):
            observer = np.array([side, tilt])
            times = points[:, 0]+np.linalg.norm(points[:, 1:]-observer, axis=1)
            order.append(times[:, None]-times[None, :])
        result.append(order[0]*order[1] < 0)
    return result


points = np.array(list(itertools.product(range(-60, 61), (-1, 1), (-1, 1)))) * [2e-6, 7e-7, 1e-4]
points += rng.uniform(-1e-9, 1e-9, size=points.shape)
assert all(connected(g) for g in graphs(points))
with_top = np.vstack((points, [0.001, 0, 0]))
assert [connected(g) for g in graphs(with_top)] == [True, False, False]
print('484 points connected in all three graphs, an extra last event breaks both separation graphs')
print('ok')
