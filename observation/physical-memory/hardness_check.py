"""Checks for HARDNESS.md: points and half-spaces turned into a finite order of flat spacetime."""
import argparse, itertools
import numpy as np


def after(p, q):
    """positive when the later event q is inside the light cone of p"""
    return (q[0] - p[0]) ** 2 - ((q[1:] - p[1:]) ** 2).sum()


def vec(p):
    return np.array([1, (p[1:] ** 2).sum() - p[0] ** 2, *p])


def product(P, Q):
    return -(P[0] * Q[1] + P[1] * Q[0]) / 2 - P[2] * Q[2] + P[3:] @ Q[3:]


def arrangement(rng, m, points, planes):
    """points in R^m, half-spaces n.w > k, scaled so that the unit ball is far from the points"""
    w = rng.normal(size=(points, m)); n = rng.normal(size=(planes, m)); n /= np.linalg.norm(n, axis=1)[:, None]
    k = np.array([rng.uniform(-1, 1) * 0.8 for _ in range(planes)])
    out = rng.normal(size=m); out /= np.linalg.norm(out); big = 40.0; centre = out * (big + 4 + abs(w @ out).max())
    # a large ball on one side, not inside any half-space; it becomes the unit ball
    ok = all(a @ centre - big < b for a, b in zip(n, k)) and all(np.linalg.norm(x - centre) > big for x in w)
    if not ok or abs(w @ n.T - k).min() < 0.02:
        return None
    return (w - centre) / big, n, (k - n @ centre) / big


def order(rng, w, n, k, small=1e-7):
    """events of flat spacetime with one space dimension more than the arrangement"""
    m = w.shape[1]; early, late = {}, {}
    early['a'] = np.array([0, 1.0] + [0] * m); early['b'] = np.array([0, -1.0] + [0] * m)
    pole = np.array([1.0, 0] + [0] * m)

    def four(q):
        """four events near q, one for each choice of sides of the cones of a and b"""
        u = rng.normal(size=m); u /= np.linalg.norm(u); y = q[2:]; t = q[0]
        # boost that takes the time axis to q: s is spacelike and changes both conditions equally
        s = np.concatenate([[1.0, 0], 2 * u]) if not y.any() else np.concatenate([[0.0, 0], -y / (y @ y)])
        e = np.zeros(m + 2); e[1] = 1
        return {(+1, +1): q + small * s, (-1, -1): q - small * s, (+1, -1): q + small * e, (-1, +1): q - small * e}
    for s, x in four(pole).items():
        late['c', s] = x
    for j, p in enumerate(w):
        r = p @ p; sigma = np.concatenate([[(r - 1) / (r + 1)], 2 * p / (r + 1)])       # stereographic, pole = infinity
        q = np.concatenate([[1 / sigma[0], 0], sigma[1:] / sigma[0]])
        for s, x in four(q).items():
            late[j, s] = x
    for i, (a, b) in enumerate(zip(n, k)):
        z = a / (1 + b); x = np.concatenate([[1 - 1 / (1 + b), 0], z])
        d = np.zeros(m + 2); d[2:] = -a                                               # towards or away from the pole
        early[i, 1], early[i, -1] = x + 40 * small * d, x - 40 * small * d
    return early, late


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    rng = np.random.default_rng(4); made = 0; least = np.inf; sizes = set()
    while made < 60:
        m = 2 + made % 3; A = arrangement(rng, m, 6, 5)
        if A is None:
            continue
        w, n, k = A; sign = (w @ n.T > k); early, late = order(rng, w, n, k)
        for p, q in itertools.chain(itertools.combinations(early.values(), 2), itertools.combinations(late.values(), 2)):
            assert after(p, q) < 0                                                    # two unrelated layers
        for (i, x), (j, y) in itertools.product(early.items(), late.items()):
            j, s = j; g = after(x, y); assert y[0] > x[0] or g < 0
            want = s['ab'.index(i)] > 0 if i in ('a', 'b') else (i[1] > 0 if j == 'c' else sign[j, i[0]])
            assert (g > 0) == want, (i, j, s, g); least = min(least, abs(g))
        # back: positive combinations remove a, b and the pole and leave the signs of the arrangement
        A_, B_ = vec(early['a']), vec(early['b'])

        def halve(j):
            v = {s: vec(late[j, s]) for s in itertools.product((1, -1), repeat=2)}
            one = {s: v[s, 1] * -product(v[s, -1], B_) + v[s, -1] * product(v[s, 1], B_) for s in (1, -1)}
            r = one[1] * -product(one[-1], A_) + one[-1] * product(one[1], A_); return r / np.linalg.norm(r)
        C = halve('c'); Q = [halve(j) for j in range(len(w))]; X = []
        for i in range(len(n)):
            u, v = vec(early[i, 1]), vec(early[i, -1]); x = u * -product(v, C) + v * product(u, C); X.append(x / np.linalg.norm(x))
        P = np.array([[product(x, q) for x in X] for q in Q]); assert ((P > 0) == sign).all()
        basis = np.array(Q + [C, A_, B_]); assert np.linalg.matrix_rank(np.array(Q + [C]), 1e-6) <= m + 2
        made += 1; sizes.add((m + 1, len(early) + len(late)))
    print(f'{made} arrangements of 6 points and 5 half-spaces became orders (space dimension, events): {sorted(sizes)}')
    print(f'least margin {least:.0e}; the signs come back from every order')


if __name__ == '__main__':
    main()
