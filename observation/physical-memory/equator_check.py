"""Check strict orders after a double boost and an upper bound on all perturbed distances."""
from itertools import combinations
from mpmath import mp
import numpy as np

mp.dps = 85


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def lift(t, x, r):
    t = mp.mpf(t)
    length = mp.sqrt(sum(mp.mpf(v)**2 for v in x))
    x = tuple(mp.mpf(v)/length for v in x)
    u = mp.cos(t), mp.sin(t)
    c, s = mp.cosh(r), mp.sinh(r)
    time = [c*u[i]+s*x[i] for i in range(2)]
    scale = mp.sqrt(dot(time, time))
    delta = mp.atan2(u[0]*time[1]-u[1]*time[0], dot(u, time))
    space = tuple(v/scale for v in (s*u[0]+c*x[0], s*u[1]+c*x[1], *x[2:]))
    assert abs(dot(space, space)-1) < mp.mpf('1e-80')
    return t, x, t+delta, space, scale, mp.sqrt(dot(space[2:], space[2:]))


def experiment(t, x, factor=3):
    # Smaller margins than binary64 can resolve occur routinely here.
    events = [lift(a, p, 40) for a, p in zip(t, x)]
    worst = mp.mpf(0)
    for first, second in combinations(events, 2):
        a, p, u, y, d, q = first
        b, w, v, z, e, j = second
        old = dot(p, w)-mp.cos(a-b)
        new = dot(y, z)-mp.cos(u-v)
        lower = abs(old)/(d*e)
        assert lower > mp.mpf('1e-65') and abs(new-old/(d*e)) < mp.mpf('1e-78')
        original = mp.acos(min(1, max(-1, dot(p, w))))
        dist = mp.acos(dot(y, z))
        # The sum of the two short-arc coefficients is at most sec(dist/2).
        transverse = max(q, j)/mp.cos(dist/2)
        extra = factor*dist*transverse**4
        assert transverse < mp.mpf('0.01') and extra < lower
        assert abs(abs(u-v)-dist) >= lower-mp.mpf('1e-65')
        assert (a-b > original) == (u-v > dist+extra)
        assert (b-a > original) == (v-u > dist+extra)
        if abs(a-b) < original:
            assert abs(u-v) < dist
        worst = max(worst, extra/lower)
    return len(t)*(len(t)-1)//2, worst


def main():
    rng = np.random.default_rng(88101)
    for d in (2, 3, 4):
        counts = []
        # Replay the sphere construction from STATIC with its simultaneous
        # simplex and early and late probes. Rotate and perturb for genericity.
        b = np.linalg.qr(np.eye(d+2)[:, :-1]-np.eye(d+2)[:, -1:])[0]
        simplex = unit(b)
        sites = np.array([unit(simplex[list(subset)].sum(axis=0))
                          for k in range(1, d+2) for subset in combinations(range(d+2), k)])
        t = np.r_[np.zeros(len(simplex)), np.full(len(sites), -np.pi/2-0.002),
                  np.full(len(sites), np.pi/2+0.002)]
        x = np.vstack((simplex, sites, sites)) @ np.linalg.qr(rng.normal(size=(d+1, d+1)))[0]
        # Unspecified comparisons may be contacts. The subset signs stay fixed.
        counts.append(experiment(t+rng.uniform(-1e-4, 1e-4, size=len(t)), x))
        for _ in range(4):
            counts.append(experiment(rng.uniform(-8*np.pi, 8*np.pi, 35),
                                     unit(rng.normal(size=(35, d+1)))))
        print(f'd={d}: {sum(n for n, _ in counts)} pairs in 5 experiments, '
              f'max error bound / margin bound = {float(max(r for _, r in counts)):.2g}')


if __name__ == '__main__':
    main()
