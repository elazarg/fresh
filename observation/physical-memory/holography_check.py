"""Checks for HOLOGRAPHY.md: which echoes and flashes can come out of a hidden interior.

.venv/bin/python -B observation/physical-memory/holography_check.py        (about 20 s)

Units: the edge is a unit circle or sphere and signals along it have speed one.
"""
import heapq
import random
from bisect import bisect_right
from math import acos, asin, cos, cosh, exp, hypot, log, pi, sin, sinh, sqrt, tanh

import numpy as np
import sympy as sp

rng = random.Random(7)
NODES, WEIGHTS = np.polynomial.legendre.leggauss(20)


# --- 1. the two energy conditions, for ds2 = -q^2 G dt2 + dr2/G + r2 dOmega_{d-1} ---

def energy_conditions():
    t, r = sp.symbols('t r', positive=True)
    q, G = sp.Function('q')(r), sp.Function('G')(r)
    for d in (2, 3, 4):
        angles = sp.symbols(f'a1:{d}', positive=True)
        x = [t, r, *angles]
        n = len(x)
        g = sp.diag(-q**2 * G, 1 / G, *[r**2 * sp.prod([sp.sin(a)**2 for a in angles[:i]]) for i in range(d - 1)])
        inv = g.inv()
        gam = [[[inv[i, i] * (sp.diff(g[i, j], x[k]) + sp.diff(g[i, k], x[j]) - sp.diff(g[j, k], x[i])) / 2
                 for k in range(n)] for j in range(n)] for i in range(n)]

        def ricci(j):
            return sum(sp.diff(gam[i][j][j], x[i]) - sp.diff(gam[i][j][i], x[j])
                       + sum(gam[i][i][l] * gam[l][j][j] - gam[i][j][l] * gam[l][j][i] for l in range(n)) for i in range(n))
        tt = ricci(0) / (q**2 * G)
        S = q * G - r * q.diff(r) * G - r * q * G.diff(r) / 2
        W = q**2 * G / r**2
        assert sp.simplify(tt + ricci(1) * G - (d - 1) * G * q.diff(r) / (r * q)) == 0
        assert sp.simplify(tt + ricci(2) / r**2 - ((d - 2) * (q - S) / r - S.diff(r)) / (r * q)) == 0
        assert sp.simplify(W.diff(r) / (-2 / r**3) - q * S) == 0
    print('energy conditions: both formulas hold for d = 2, 3, 4')


# --- 2. echoes in round interiors built from layers ---

class Round:
    """Layers from the edge inwards. In a layer h = c and S = sqrt(c) - A z^((d-2)/2), z = 1/r^2."""

    def __init__(self, d, z, c, A):
        self.d, self.z, self.c, self.A, self.W = d, z, c, A, [1.0]
        for i in range(len(z) - 1):
            self.W.append(self.W[i] + self.rise(i, z[i], z[i + 1]))

    def rise(self, i, z1, z2):
        return self.c[i] * (z2 - z1) - sqrt(self.c[i]) * self.A[i] * 2 / self.d * (z2**(self.d / 2) - z1**(self.d / 2))

    def at(self, z):
        i = bisect_right(self.z, z) - 1
        return self.W[i] + self.rise(i, self.z[i], z)

    def slope(self, z):
        i = bisect_right(self.z, z) - 1
        return self.c[i] - sqrt(self.c[i]) * self.A[i] * z**(self.d / 2 - 1)

    def ray(self, z0):
        """(b, angle, time) of the ray that turns at z0, or None if it does not get there from the edge."""
        W0, y0 = self.at(z0), sqrt(z0)
        cuts, a = [0.0], z0 * 1e-4
        while a < z0 * .999:
            cuts.append(a)
            a *= 1.7
        cuts = sorted(set(cuts + [z for z in self.z if z < z0] + [z0]))
        if W0 <= 1 or self.slope(z0) <= 0 or any(self.at(z) >= W0 for z in cuts[:-1]):
            return None
        angle = time = 0.0
        for z1, z2 in zip(cuts, cuts[1:]):
            i = bisect_right(self.z, (z1 + z2) / 2) - 1
            s1, s2 = asin(sqrt(z1) / y0), asin(min(1, sqrt(z2) / y0))
            s, w = (s1 + s2) / 2 + (s2 - s1) / 2 * NODES, (s2 - s1) / 2 * WEIGHTS
            z = z0 * np.sin(s)**2
            W = self.W[i] + self.c[i] * (z - self.z[i]) - sqrt(self.c[i]) * self.A[i] * 2 / self.d * (z**(self.d / 2) - self.z[i]**(self.d / 2))
            gap = W0 - W
            if gap.min() <= 0 or W.min() <= 0:  # turned earlier, or a horizon is in the way
                return None
            f = w * sqrt(self.c[i]) * y0 * np.cos(s) / np.sqrt(gap)
            angle += 2 * f.sum()
            time += 2 * (f * sqrt(W0) / W).sum()
        return 1 / sqrt(W0), angle, time


def random_round(d, hole):
    """Obeys the null energy condition: going outwards h rises to 1, and S never jumps up."""
    n = rng.randint(0, 4)
    r = sorted(exp(rng.uniform(-2.5, 2)) for _ in range(n))
    h = sorted(rng.random()**rng.choice([.1, 1, 3]) for _ in range(n)) + [1.0]
    if rng.random() < .3:
        h = [1.0] * (n + 1)
    A = [rng.expovariate(3) + (1 if d == 2 else 0) if hole else 0.0]
    for i in range(n):
        A.append(A[-1] + r[i]**(d - 2) * (sqrt(h[i + 1]) - sqrt(h[i]) + rng.choice([0, rng.expovariate(4)])))
    return Round(d, [0.0] + [1 / x**2 for x in reversed(r)], h[::-1], A[::-1])


def round_interiors():
    for d in (2, 3, 4, 5):
        for hole in (False, True):
            least, count = [9.0] * 3, 0
            for _ in range(500):
                M = random_round(d, hole)
                for _ in range(6):
                    ray = M.ray(exp(rng.uniform(-4, 6)))
                    if ray:
                        b, angle, time = ray
                        count += 1
                        least = [min(p, q) for p, q in zip(least, (angle / pi, time / pi, (time - angle) / pi))]
            if d == 2 and hole:
                assert count == 0
                print('d = 2 with a horizon: no ray comes back')
                continue
            assert count > 300 and least[0] > 1 - 1e-6 and least[1] > 1 - 1e-6
            if d == 2:
                assert least[2] > -1e-6
            print(f'd = {d}{" with a horizon" if hole else "":15} {count} echoes, least angle {least[0]:.5f} and time {least[1]:.5f} half turns'
                  + (f', least time minus angle {least[2]:.5f}' if d == 2 else ''))
    # a black hole: the echo comes before the edge signal that goes the long way round
    b, angle, time = Round(3, [0.0], [1.0], [.05 * 1.5]).ray(36)
    assert pi < time < angle
    print(f'black hole of mass .05, d = 3: an echo lands {angle / pi:.3f} half turns round at time {time / pi:.3f}')
    # without the energy condition the echo falls in the forbidden window
    b, angle, time = Round(3, [0.0], [1.0], [-.05 * 1.5]).ray(9)
    assert angle < time < pi
    print(f'negative mass -.05, d = 3: angle {angle / pi:.3f}, time {time / pi:.3f}, inside the window')


# --- 3. weak lumps: displacement of the echo to first order ---

def weak_lumps():
    def delay(rho):  # Green function on the hyperbolic plane, d = 3, with its derivative
        c = cosh(rho)
        return c / 2 * log((c + 1) / (c - 1)) - 1, sinh(rho) * (log((c + 1) / (c - 1)) / 2 - c / (c * c - 1))
    m, ratios = 1e-5, []
    for rho in (.5, 1, 1.5, 2):
        z0 = sinh(rho)**-2
        for _ in range(50):
            z0 -= (1 + z0 - m * z0**1.5 - tanh(rho)**-2) / (1 - 1.5 * m * sqrt(z0))
        b, angle, time = Round(3, [0.0], [1.0], [1.5 * m]).ray(z0)
        f, g = delay(rho)
        ratios += [(time - pi) / m / (f * cosh(rho) - g * sinh(rho)), (angle - pi) / m / (f * sinh(rho) - g * cosh(rho))]
    assert max(ratios) - min(ratios) < 1e-3
    f, g = delay(1)
    time, shift = f * cosh(1) + g * sinh(1), f * sinh(1) + g * cosh(1)
    assert time < 0 and time > -abs(shift)
    print(f'weak lumps, d = 3: formula agrees with exact rays; an off-centre lump gives time {time:.3f}, shift {abs(shift):.3f} (times its strength)')


# --- 4. two hidden flashes seen from a ring ---

def arrivals(graph, source, start, slot):
    """Earliest arrivals with waiting allowed. A link's delay depends on the time slot in which it is entered."""
    best, heap = {source: start}, [(start, source)]
    while heap:
        t, u = heapq.heappop(heap)
        if t > best[u]:
            continue
        for v, delays in graph[u]:
            k, a = int(t // slot), float('inf')
            for j in range(k, k + len(delays)):
                go = max(t, j * slot)
                if go >= a:
                    break
                a = min(a, go + delays[j % len(delays)])
            if a < best.get(v, float('inf')):
                best[v] = a
                heapq.heappush(heap, (a, v))
    return best


def lead_changes(a, b):
    s = [x < y for x, y in zip(a, b) if abs(x - y) > 1e-9]  # stations with a tie do not count
    return sum(s[i] != s[i - 1] for i in range(len(s)))


def ring_flashes():
    spokes, depth, seen, crossed = 12, 4, {}, {}
    for trial in range(1500):
        graph = {(i, j): [] for i in range(depth) for j in range(spokes)}

        def link(u, v, scale=1.0):
            for x, y in ((u, v), (v, u)):
                graph[x].append((y, [scale * exp(rng.uniform(-1.5, 1.5)) for _ in range(5)]))
        for i in range(depth):
            for j in range(spokes):
                link((i, j), (i, (j + 1) % spokes))
                if i:
                    link((i, j), (i - 1, j))
                    link((i, j), (i - 1, (j + 1) % spokes))
        if trial % 3 == 0:  # leave the plane: links that jump over the others
            for _ in range(6):
                link((rng.randrange(depth - 1), rng.randrange(spokes)), (depth - 1, rng.randrange(spokes)), .1)
        p, q = rng.sample([(i, j) for i in range(depth - 1) for j in range(spokes)], 2)
        slot = rng.uniform(.3, 2)
        a = arrivals(graph, p, 5.0, slot)
        for start in (4.0, 4.6, 5.0, 5.4, 6.0):
            b = arrivals(graph, q, start, slot)
            n = lead_changes([a[depth - 1, j] for j in range(spokes)], [b[depth - 1, j] for j in range(spokes)])
            table = crossed if trial % 3 == 0 else seen
            table[n] = table.get(n, 0) + 1
    assert max(seen) == 2 and max(crossed) >= 4
    print('two flashes on changing planar networks, lead changes round the ring:', dict(sorted(seen.items())))
    print('the same with links that cross:', dict(sorted(crossed.items())))


# --- 5. empty interior over a ring: the delay map is half a sphere ---

def edge(a, b):
    d = abs(a - b) % (2 * pi)
    return min(d, 2 * pi - d)


def inside(x, a):
    return acos(max(-1, min(1, x[0] * cos(a) + x[1] * sin(a))))


def meeting():
    writers, readers = (0, pi), (pi / 2, -pi / 2)
    slack = [pi - max(edge(c, w) for w in writers) - max(edge(c, r) for r in readers) for c in np.linspace(0, 2 * pi, 721)]
    centre = pi - max(inside((0, 0), w) for w in writers) - max(inside((0, 0), r) for r in readers)
    assert max(slack) < -pi / 2 + 1e-9 and abs(centre) < 1e-9
    print(f'a cell that serves both writers and both readers in half a turn: centre in time, best place on the ring late by {-max(slack) / pi:.2f} half turns')


def logs_replace_cells():
    checked = hidden = 0
    for _ in range(3000):
        cells = [(r * cos(a), r * sin(a)) for r, a in ((sqrt(rng.random()), rng.uniform(0, 2 * pi)) for _ in range(2))]
        threads = [rng.uniform(0, 2 * pi) for _ in range(3)]
        ops = [(rng.uniform(0, 8), i, rng.randrange(2), rng.random() < .5) for i in range(3) for _ in range(5)]
        for t, i, c, write in ops:
            if write:
                continue

            def value(known):
                own = max((o for o in known if o[1] == i), default=None)
                seen = [o for o in known if o[0] + inside(cells[c], threads[o[1]]) + inside(cells[c], threads[i]) <= t or o == own]
                return max(seen, key=lambda o: o[0] + inside(cells[c], threads[o[1]]), default=None)
            writes = [o for o in ops if o[3] and o[2] == c and (o[1] != i or o[0] < t)]
            log = [o for o in writes if o[0] + edge(threads[o[1]], threads[i]) <= t]
            assert value(writes) == value(log)
            checked += 1
            hidden += len(log) < len(writes)
    print(f'{checked} reads of cells inside answered from logs sent along the edge ({hidden} with some write not yet logged)')


if __name__ == '__main__':
    energy_conditions()
    round_interiors()
    weak_lumps()
    ring_flashes()
    meeting()
    logs_replace_cells()
