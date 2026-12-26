"""Checks for CLOSED.md: copies of a pattern beside one event, and patterns of closed spaces."""
import itertools
import numpy as np
import tides_check as T


# --- the closed space S^2 x S^1 with time; an event is (t, longitude, latitude, angle) --------
def arc(p, q):
    a, b = (np.array([np.cos(z[2]) * np.cos(z[1]), np.cos(z[2]) * np.sin(z[1]), np.sin(z[2])]) for z in (p, q))
    return 2 * np.arcsin(min(1.0, np.linalg.norm(a - b) / 2))


def far(p, q):
    w = q[3] - p[3]
    return np.hypot(arc(p, q), w - 2 * np.pi * np.round(w / (2 * np.pi)))


def gap(p, q):
    return q[0] - p[0] - far(p, q)


def metric(p):
    return np.diag([-1, np.cos(p[2]) ** 2, 1.0, 1.0])


def figure(size, turn):
    E = {f'x{i + 1}': np.array([0, *turn @ (np.cos(a), np.sin(a), 0)]) * size for i, a in enumerate((0.3, 1.9, 3.6, 5.2))}
    E |= {f'y{j + 1}': np.array([np.cosh(e), *turn @ (0, 0, np.sinh(e))]) * size for j, e in enumerate((-0.8, -0.1, 0.5, 1.0))}
    return E


def tide_pattern(size, turn):
    """the 43 events of TIDES.md near one event of the closed space"""
    _E, out, _d = T.realize(figure(size, turn), T.WAVE, ('x4', 'y4'), gap, metric, 0.2)
    r = T.order_ok(out, T.WAVE, ('x4', 'y4'), gap, lambda n, m: False)
    return r, [x for c in out.values() for x in c.values()]


def stack(k):
    size = 1.2 / k; turn = np.linalg.qr(np.random.default_rng(1).normal(size=(3, 3)))[0]
    (n, related, least, after, _), P = tide_pattern(size, turn)
    assert (n, related, bool(after)) == (43, 144, False)
    lo, hi = min(x[0] for x in P), max(x[0] for x in P); pad = 2 * size
    P = [np.array([lo - pad, 0, 0, 0])] + P + [np.array([hi + pad, 0, 0, 0])]
    assert all(gap(P[0], x) > 0 and gap(x, P[-1]) > 0 for x in P[1:-1])
    step = hi - lo + 2 * pad + size / 100; total = k * step
    copies = [[x + np.array([j * step - total / 2 - P[0][0], 0, 0, 0]) for x in P] for j in range(k)]
    for a, b in zip(copies, copies[1:]):
        assert gap(a[-1], b[0]) > 0
    z = np.array([0, np.pi, 0, np.pi])                      # as far away as possible
    assert all(abs(x[0]) < far(x, z) for c in copies for x in c)
    return total, k * len(P) + 1, least


# --- the pattern of a closed space: an early and a late event for every cell ------------------
def cross(d):
    """cells of the cross-polytope on the d-sphere, with events (time, point)"""
    cells = [np.array(c, float) for c in itertools.product((0, 1, -1), repeat=d + 1) if any(c)]
    ang = lambda a, b: np.arccos(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1))
    wait = [0.01]
    for k in range(1, d + 1):
        wait.append(wait[-1] + np.arccos(np.sqrt(k / (k + 1))) + 0.01)
    time = [wait[int(abs(c).sum()) - 1] for c in cells]
    n = len(cells); lt = np.zeros((2 * n, 2 * n), bool); margin = 9
    ev = [(-t, c) for t, c in zip(time, cells)] + [(t, c) for t, c in zip(time, cells)]
    for i, j in itertools.permutations(range(2 * n), 2):
        g = ev[j][0] - ev[i][0] - ang(ev[i][1], ev[j][1]); lt[i, j] = g > 0
        margin = min(margin, abs(g))
    assert not (lt @ lt & ~lt).any()
    for i, a in enumerate(cells):
        assert lt[i, n + i]
        for j, b in enumerate(cells):
            if i != j and all(x == 0 or x == y for x, y in zip(a, b)):       # a is a face of b
                assert lt[j, i] and lt[n + i, n + j]
        assert not lt[i, n + next(j for j, b in enumerate(cells) if (a == -b).all())]
    return lt, margin


def fits_line(lt):
    """dimension at most two: the pairs without relation can be oriented transitively (Golumbic)"""
    n = len(lt); free = ~(lt | lt.T) & ~np.eye(n, dtype=bool); seen = {}
    for e in zip(*np.nonzero(free)):
        if e in seen:
            continue
        todo = [e]; seen[e] = e
        while todo:
            a, b = todo.pop()
            for c in range(n):
                new = [(a, c)] if free[a, c] and not free[b, c] and c != b else []
                new += [(c, b)] if free[c, b] and not free[a, c] and c != a else []
                for f in new:
                    if f not in seen:
                        seen[f] = e; todo.append(f)
        if seen.get((e[1], e[0])) == e:
            return False
    return True


def main():
    for k in (1, 3, 6):
        total, n, least = stack(k)
        print(f'S^2 x S^1: {k} copies of the tide pattern beside one event, {n} events, lasting {total:.2f}, margin {least:.0e}')
    for d in (1, 2):
        lt, margin = cross(d)
        print(f'pattern of the {d}-sphere: {len(lt)} events, margin {margin:.3f}' + (f', fits on a line: {fits_line(lt)}' if d == 1 else ''))
        assert d > 1 or not fits_line(lt)
    rng = np.random.default_rng(3)                          # the test for a line, on orders with known answer
    for _ in range(20):
        P = rng.random((16, 2)); assert fits_line((P[:, None] < P[None]).all(2))
    S3 = np.zeros((6, 6), bool); S3[:3, 3:] = ~np.eye(3, dtype=bool); assert not fits_line(S3)
    print('ok')


if __name__ == '__main__':
    main()
