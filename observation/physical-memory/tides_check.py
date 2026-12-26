"""Checks for TIDES.md: finite orders that no flat spacetime contains, inside explicit curved ones."""
import argparse, itertools
import numpy as np

WEIGHT = np.array([0.5, 1.0, 0.75])      # avoids ties between copies when k = 3 in the plane
SIGNS = {k: list(itertools.product((1, -1), repeat=k)) for k in range(5)}


# --- three space dimensions: an exact plane gravitational wave -----------------------------
# ds^2 = -du dv + dx^2 + dy^2 + e (x^2-y^2) du^2 is a vacuum spacetime.  q is after p exactly
# when v_q - v_p exceeds the least action of x'^2 + y'^2 + e(x^2-y^2) over the time u_q - u_p.
def gap_wave(p, q, e):
    """positive exactly when a signal sent at p has arrived before q (p earlier in u)"""
    w = q[0] - p[0]
    if w <= 0:
        return -1.0 - abs(w)
    if e == 0:
        s = ((q[2] - p[2]) ** 2 + (q[3] - p[3]) ** 2) / w
    else:
        k = np.sqrt(e); a = k * w
        s = k * ((p[2] ** 2 + q[2] ** 2) * np.cosh(a) - 2 * p[2] * q[2]) / np.sinh(a)
        s += k * ((p[3] ** 2 + q[3] ** 2) * np.cos(a) - 2 * p[3] * q[3]) / np.sin(a)
    return q[1] - p[1] - s


# --- two space dimensions: ds^2 = -du dv + dx^2 + e x^3 du^2 --------------------------------
def cheb(n):
    t = (1 - np.cos(np.pi * np.arange(n + 1) / n)) / 2
    x = 1 - 2 * t; c = np.ones(n + 1); c[0] = c[n] = 2; c *= (-1.0) ** np.arange(n + 1)
    X = np.tile(x, (n + 1, 1)).T; d = X - X.T
    D = np.outer(c, 1 / c) / (d + np.eye(n + 1)); D -= np.diag(D.sum(1))
    w = np.zeros(n + 1); th = np.pi * np.arange(n + 1) / n; v = np.ones(n - 1)
    w[0] = w[n] = 1 / (n * n - 1)
    for k in range(1, n // 2):
        v -= 2 * np.cos(2 * k * th[1:n]) / (4 * k * k - 1)
    v -= np.cos(n * th[1:n]) / (n * n - 1); w[1:n] = 2 * v / n
    D = -2 * D
    return t, D, D @ D, w / 2                 # nodes, derivative, quadrature on [0,1]


GRID = {n: cheb(n) for n in (28, 36)}


def gap_cubic(p, q, e, n=28):
    _t, DT, D2, WT = GRID[n]
    w = q[0] - p[0]
    if w <= 0:
        return -1.0 - abs(w)
    x = p[2] + (q[2] - p[2]) * _t
    if e:
        for _ in range(12):                   # Newton for x'' = (3e/2) w^2 x^2, fixed ends
            r = D2 @ x - 1.5 * e * w * w * x * x; J = D2 - np.diag(3 * e * w * w * x)
            r[0] = r[-1] = 0; J[0] = 0; J[-1] = 0; J[0, 0] = J[-1, -1] = 1
            step = np.linalg.solve(J, r); x = x - step
            if abs(step).max() < 1e-13:
                break
    dx = DT @ x
    return q[1] - p[1] - WT @ (dx * dx / w + e * w * x ** 3)


# --- building a configuration ---------------------------------------------------------------
def solve(point, partners, gap):
    """move point (minimum change) until it is exactly on the light cones of its partners"""
    x = np.array(point, float)
    for _ in range(40):
        f = lambda z: np.array([gap(*((z, c) if z[0] < c[0] else (c, z))) for c in partners])
        r = f(x); h = 1e-6
        J = np.array([(f(x + h * v) - f(x - h * v)) / (2 * h) for v in np.eye(len(x))]).T
        step = np.linalg.lstsq(J, -r, rcond=None)[0]; x = x + step
        if abs(step).max() < 1e-14:
            break
    return x, J


def copies(x, J, size, metric):
    """2^k points near x, one for each choice of sides of its k light cones, mutually unrelated"""
    k = len(J); n = len(x); best = None
    if k == n:                                # no such plane: some copies are then after others
        return {s: x + size * np.linalg.solve(J, WEIGHT * np.array(s, float)) for s in SIGNS[k]}
    rng = np.random.default_rng(5)
    for _ in range(400):                      # a spacelike plane on which the k conditions stay independent
        u = rng.normal(size=n); u /= np.linalg.norm(u)
        if u @ metric @ u > -0.3 * np.linalg.norm(metric @ u):
            continue
        P = np.linalg.svd((metric @ u)[None])[2][1:].T      # basis of the plane orthogonal to u
        s = np.linalg.svd(J @ P)[1][-1]
        if best is None or s > best[0]:
            best = (s, P)
    P = best[1]
    return {s: x + size * P @ np.linalg.pinv(J @ P) @ np.array(s, float) for s in SIGNS[k]}


def realize(flat, steps, last, gap, metric, spread, pretend=None):
    """steps: (name, partners); returns the copies of every element and the sign of the last pair"""
    E, near = dict(flat), {}
    for name, partners in steps:
        if partners:
            E[name], J = solve(E[name], [E[p] for p in partners], gap)
            near[name] = (J, partners)
    p, q = last
    p, q = (p, q) if E[p][0] < E[q][0] else (q, p)
    defect = pretend or gap(E[p], E[q])
    pair = lambda a, b: gap(a, b) if a[0] < b[0] else gap(b, a)
    size, out = {}, {n: {(): E[n]} for n, ps in steps if not ps}
    for name, partners in reversed(steps):    # the last elements first: they may spread the most
        if not partners:
            continue
        x, unit = E[name], copies(E[name], near[name][0], 1.0, metric(E[name]))
        bounds = [0.004]
        for m in [m for m, ps in steps if name in ps] + ([q if name == p else p] if name in (p, q) else []):
            h = 1e-6
            effect = max(abs(pair(x + h * (c - x), E[m]) - pair(x - h * (c - x), E[m])) / (2 * h) for c in unit.values())
            bounds.append(spread * (abs(defect) if m in (p, q) and name in (p, q) else size[m]) / effect)
        size[name] = min(bounds)
        out[name] = {c: x + size[name] * (z - x) for c, z in unit.items()}
    return E, out, defect


def order_ok(out, steps, last, gap, flat_order, inner=None, free=False):
    """every pair of copies has the relation asked for; returns the least margin"""
    items = [(n, s, x) for n, c in out.items() for s, x in c.items()]
    part = dict(steps); least = np.inf; related = 0; within = {}; sign_last = set()
    for (n, s, x), (m, t, y) in itertools.combinations(items, 2):
        if x[0] > y[0]:
            n, s, x, m, t, y = m, t, y, n, s, x
        g = gap(x, y)
        if x[0] == y[0]:
            g = -1.0
        if {n, m} == set(last):
            sign_last.add(g > 0); want = g > 0
        elif m in part[n]:
            want = s[part[n].index(m)] > 0
        elif n in part[m]:
            want = t[part[m].index(n)] > 0
        elif n == m:
            want = g > 0 if inner is None else inner[n, s, t]
            within[n, s, t] = g > 0; within[n, t, s] = False
        else:
            want = flat_order(n, m)
        # in the solver a positive side means "arrived"
        if (g > 0) != want:
            return None, (n, s, m, t, g)
        least = min(least, abs(g)); related += want
    assert free or len(sign_last) == 1
    return len(items), related, least, sign_last.pop(), within


def vec(p):
    """an event (u, v, x, ...) as a vector; vec(p).G.vec(q) > 0 exactly when one is after the other"""
    return np.array([1, (p[2:] ** 2).sum() - p[0] * p[1], *p])


def form(n):
    G = np.eye(n + 2); G[:4, :4] = 0; G[0, 1] = G[1, 0] = -0.5; G[2, 3] = G[3, 2] = -0.5
    return G


def halve(c, against, G):
    """positive combination of the 2^k copies that is exactly on all k light cones"""
    c = {s: vec(x) for s, x in c.items()}
    for w in reversed(against):
        up = {s[:-1]: v for s, v in c.items() if s[-1] > 0}; down = {s[:-1]: v for s, v in c.items() if s[-1] < 0}
        c = {s: up[s] * -(down[s] @ G @ w) + down[s] * (up[s] @ G @ w) for s in up}
    return c[()] / np.linalg.norm(c[()])


WAVE = [('y1', ()), ('y2', ()), ('y3', ()), *((f'x{i}', ('y1', 'y2', 'y3')) for i in (1, 2, 3)),
        ('y4', ('x1', 'x2', 'x3')), ('x4', ('y1', 'y2', 'y3'))]
PLANE = [('a', ()), ('b', ()), *((k, ('a', 'b')) for k in '1234'), ('c', ('1', '2')), ('d', ('1', '2')),
         ('5', ('c', 'd')), ('e', ('3', '4', '5')), ('6', ('c', 'd', 'e')), ('f', ('3', '4', '5'))]


def wave_events():
    E = {}
    for i in range(4):
        th = i * np.pi / 2 + 0.05; E[f'x{i + 1}'] = np.array([0, 0, np.cos(th), np.sin(th)])
    for j, h in enumerate((-0.9, -0.3, 0.35, 0.9)):
        E[f'y{j + 1}'] = np.array([np.exp(-h), np.exp(h), 0, 0])
    return E


def plane_events(phi=0.7, eta=0.4, turn=0.0, places=((0, 0), (1, 0), (0.5, np.sqrt(3)/2))):
    """three places flash at -1 and +1; the two events on all four light cones of each pair"""
    def meet(P, Q):
        m = (P + Q) / 2; d = Q - P; r = np.linalg.norm(d)
        return m + np.array([-d[1], d[0]]) / r * np.sqrt(1 - r * r / 4), m - np.array([-d[1], d[0]]) / r * np.sqrt(1 - r * r / 4)
    U, V, W = map(np.array, places); E = {}
    for (k, l), P in zip(('12', '34', '56'), (U, V, W)):
        E[k] = (-1, *P); E[l] = (1, *P)
    for (k, l), (P, Q) in zip(('ab', 'cd', 'ef'), ((U, V), (U, W), (V, W))):
        m, n = meet(P, Q); E[k] = (0, *m); E[l] = (0, *n)
    rot = lambda a: np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    C, S = np.cosh(eta), np.sinh(eta)
    L = rot(phi) @ np.array([[C, S, 0], [S, C, 0], [0, 0, 1]]) @ rot(turn)
    out = {}
    for k, p in E.items():
        t, x, y = L @ np.array(p, float); out[k] = np.array([t - y, t + y, x])
    return out


def response(E, pairs, h):
    """first-order defect of the last pair when du^2 gets the coefficient h(x, y)"""
    names = list(E); n = len(E['1' if '1' in E else 'x1']) + 2; A = np.zeros((n * len(names), len(pairs) + len(names)))
    for j, (p, q) in enumerate(pairs):
        a, b = names.index(p), names.index(q); A[n * a:n * a + n, j] += vec(E[q]); A[n * b:n * b + n, j] += vec(E[p])
    for i, p in enumerate(names):
        A[n * i:n * i + n, len(pairs) + i] = vec(E[p])
    s, vt = np.linalg.svd(A)[1:]
    assert s[-1] < 1e-10 < 1e-3 < s[-2]                      # exactly one stress
    c = vt[-1][:len(pairs)]; g, w = np.polynomial.legendre.leggauss(6); total = 0
    for j, (p, q) in enumerate(pairs):
        P, Q = E[p], E[q]
        total += c[j] * (Q[0] - P[0]) ** 2 * sum(b * h(P[2:] + (1 + a) / 2 * (Q[2:] - P[2:])) for a, b in zip(g, w)) / 2
    return total / c[-1]


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    # the halving lemma on flat events: the last product is zero although no copy is on a cone
    for steps, flat, last in ((WAVE, wave_events(), ('x4', 'y4')), (PLANE, plane_events(), ('f', '6'))):
        n = len(next(iter(flat.values()))); G = form(n); metric = lambda p: np.diag([0.0] * 2 + [1.0] * (n - 2)) + np.array(
            [[-0.5 if {i, j} == {0, 1} else 0 for j in range(n)] for i in range(n)])
        gap = (lambda p, q: gap_wave(p, q, 0)) if n == 4 else (lambda p, q: gap_cubic(p, q, 0))
        out = realize(flat, steps, last, gap, metric, 0.1, 0.05)[1]; H = {}
        for name, ps in steps:
            H[name] = halve(out[name], [H[p] for p in ps], G)
        size = min(abs(vec(x) @ G @ vec(y)) for x in out[last[0]].values() for y in out[last[1]].values())
        print(f'halving, {n - 1} space dimensions: last product {abs(H[last[0]] @ G @ H[last[1]]):.0e}, single copies at least {size:.0e}')
        assert abs(H[last[0]] @ G @ H[last[1]]) < 1e-11
    # 43 events in an exact vacuum gravitational wave
    for e in (0.1, 0.02):
        metric = lambda p: np.array([[e * (p[2] ** 2 - p[3] ** 2), -.5, 0, 0], [-.5, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.]])
        gap = lambda p, q: gap_wave(p, q, e)
        E, out, D = realize(wave_events(), WAVE, ('x4', 'y4'), gap, metric, 0.1)
        n, related, least, after, _ = order_ok(out, WAVE, ('x4', 'y4'), gap, lambda n, m: False)
        print(f'gravitational wave of strength {e}: {n} events, {related} related pairs, last pair {"" if after else "not "}related, margin {least:.0e}')
    # 54 events in a curved spacetime of two space dimensions
    inner = None
    for e in (0.05, -0.05, 0.02):
        metric = lambda p: np.array([[e * p[2] ** 3, -.5, 0], [-.5, 0, 0], [0, 0, 1.]])
        gap = lambda p, q: gap_cubic(p, q, e)
        seen = set()
        for orientation in (1, -1):
            flat = plane_events()
            for point in flat.values():
                point[2] *= orientation
            rel = lambda n, m: gap_cubic(flat[n], flat[m], 0) > 0
            E, out, D = realize(flat, PLANE, ('f', '6'), gap, metric, 0.2)
            r = order_ok(out, PLANE, ('f', '6'), gap, rel, inner)
            assert r[0] == 54, r
            inner = inner or r[4]
            fine = order_ok(out, PLANE, ('f', '6'), lambda p, q: gap_cubic(p, q, e, 36), rel, inner)
            assert r[:2] == fine[:2] and r[3] == fine[3]
            assert r[4] == fine[4] == inner
            seen.add(bool(r[3]))
            print(f'plane, strength {e}, orientation {orientation}: {r[0]} events, {r[1]} related pairs, last pair {"" if r[3] else "not "}related, margin {r[2]:.0e}')
        assert seen == {True, False}
    # the first-order response: zero for conformally flat changes, not zero for the others
    pairs = [(f'x{i}', f'y{j}') for i in range(1, 5) for j in range(1, 5)]; E = wave_events()
    print('response, space: x^2-y^2', round(response(E, pairs, lambda x: x[0] ** 2 - x[1] ** 2), 3),
          ' x^2+y^2', round(abs(response(E, pairs, lambda x: x[0] ** 2 + x[1] ** 2)), 12))
    pairs = [(n, m) for n, ps in PLANE for m in ps] + [('f', '6')]; rng = np.random.default_rng(3)
    for _ in range(3):
        E = plane_events(rng.uniform(0, 6), rng.uniform(0, 1), rng.uniform(0, 6))
        print('response, plane: x^3', round(response(E, pairs, lambda x: x[0] ** 3), 3),
              ' x^2', round(abs(response(E, pairs, lambda x: x[0] ** 2)), 9))


if __name__ == '__main__':
    main()
