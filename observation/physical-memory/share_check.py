#!/usr/bin/env python3
"""Checks for SHARE.md: comparing distances by walks, sharing two places, directions, sharing two events."""
import itertools as it, random
from fractions import Fraction as F

# ---------------------------------------------------------------- nearly equidistant places
def feasible(nodes, less):
    """Is there t with t[b] - t[a] > w for all (a, b, w)?  No cycle of total weight >= 0 (longest paths, exact)."""
    t = {v: (F(0), 0) for v in nodes}
    for _ in range(len(nodes) + 1):
        more = False
        for a, b, w in less:
            x = (t[a][0] + w, t[a][1] + 1)
            if x > t[b]: t[b] = x; more = True
        if not more: return True
    return False

def compare(D, ij, kl, p, q):
    """q round trips i-j made of reaches, p round trips k-l made of misses, both between two marks on i."""
    (i, j), (k, l) = ij, kl
    fast = [i] + [j, i] * q + ([k, i] if k != i else [])
    slow = [i] + ([k] if k != i else []) + [l, k] * p + ([i] if k != i else [])
    less, nodes = [], ['s', 'e']
    for tag, walk in (('f', fast), ('m', slow)):
        name = ['s'] + [(tag, n) for n in range(1, len(walk) - 1)] + ['e']; nodes += name[1:-1]
        for n in range(len(walk) - 1):
            d = D[walk[n]][walk[n + 1]]
            less.append((name[n], name[n + 1], d) if tag == 'f' else (name[n + 1], name[n], -d))
    return feasible(nodes, less)

def crowd():
    for N in (3, 4, 5):
        pairs = list(it.combinations(range(N), 2)); tests = [(a, b) for a in pairs for b in pairs if a != b]
        table = lambda x: [[F(0) if a == b else (x if {a, b} == {0, 1} else F(1)) for b in range(N)] for a in range(N)]
        for p, q in ((5, 4), (4, 3)):
            c = F(p, q)
            near = (1+c) / 2
            def good(D):
                return all(compare(D, a, b, p, q) for a, b in tests)
            assert good(table(F(1))) and good(table(near)) and good(table(1/near))
            assert not good(table(c)) and not good(table(1/c)) and not good(table(F(3, 2)))
            if c == F(4, 3):
                assert good(table(F(13, 10))) and good(table(F(10, 13)))
            print(f'  {N} places: {len(tests)} comparisons, possible for {near}, impossible at {c}')


# ---------------------------------------------------------------- two experiments share two places
mul = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def divide(a, b): n = b[0] ** 2 + b[1] ** 2; return mul(a, (b[0] / n, -b[1] / n))
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (4, 3, 5), (12, 5, 13)]

def places():
    rnd, done = random.Random(1), 0
    reach = lambda e, f: f[1] > e[1] and (f[1] - e[1]) ** 2 > (f[0][0] - e[0][0]) ** 2 + (f[0][1] - e[0][1]) ** 2
    tie = lambda e, f: (f[1] - e[1]) ** 2 == (f[0][0] - e[0][0]) ** 2 + (f[0][1] - e[0][1]) ** 2
    r = lambda n: F(rnd.randint(-n, n), rnd.randint(1, 9))
    while done < 300:
        ex = []
        for _ in range(2):  # five places, the first two at a rational distance; three events each
            a, b, h = rnd.choice(TRIPLES); s = F(rnd.randint(1, 9), rnd.randint(1, 9))
            X = [(r(20), r(20))]; X.append((X[0][0] + s * a, X[0][1] + s * b)); X += [(r(20), r(20)) for _ in range(3)]
            ex.append((X, s * h, [[r(60) for _ in range(3)] for _ in X]))
        (X, u, S), (Y, v, T) = ex
        turn = divide((X[1][0] - X[0][0], X[1][1] - X[0][1]), (Y[1][0] - Y[0][0], Y[1][1] - Y[0][1])); k = u / v
        move = lambda y: tuple(p + q for p, q in zip(X[0], mul(turn, (y[0] - Y[0][0], y[1] - Y[0][1]))))
        Z = [move(y) for y in Y]; assert Z[:2] == X[:2]
        old = [(Y[i], t) for i in range(5) for t in T[i]]; new = [(Z[i], k * t + F(1, 7919)) for i in range(5) for t in T[i]]
        if any(tie(e, f) for e, f in it.combinations(old, 2)): continue
        assert all(reach(old[a], old[b]) == reach(new[a], new[b]) for a, b in it.permutations(range(15), 2)); done += 1
    print(f'  {done} pairs of experiments in the plane share two places, all relations kept')

# ---------------------------------------------------------------- no direction
def rank(rows):
    rows, r = [list(map(F, x)) for x in rows], 0
    for c in range(len(rows[0]) if rows else 0):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None: continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(r + 1, len(rows)):
            if rows[i][c]:
                m = rows[i][c] / rows[r][c]; rows[i] = [a - m * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r

def directions():
    def free(n, group):
        """Dimension of the alternating beta(i,j,k) that vanish around every tetrahedron and are kept by the group."""
        T = {t: i for i, t in enumerate(it.combinations(range(n), 3))}
        def row(terms):
            v = [0] * len(T)
            for s, t in terms:
                p = sum(t[a] > t[b] for a, b in ((0, 1), (0, 2), (1, 2))); v[T[tuple(sorted(t))]] += s * (-1) ** p
            return v
        rows = [row([(1, (j, k, l)), (-1, (i, k, l)), (1, (i, j, l)), (-1, (i, j, k))]) for i, j, k, l in it.combinations(range(n), 4)]
        rows += [row([(1, tuple(g[x] for x in t)), (-1, t)]) for g in group for t in T]
        return len(T) - rank(rows)
    affine5 = [[(a * x + b) % 5 for x in range(5)] for a in range(1, 5) for b in range(5)]
    even4 = [g for g in it.permutations(range(4)) if sum(g[a] > g[b] for a, b in it.combinations(range(4), 2)) % 2 == 0]
    for n, G in ((5, affine5), (4, even4)):
        assert {(g[0], g[1]) for g in G} == set(it.permutations(range(n), 2)) and free(n, G) == 0
    turn5 = [[(x + b) % 5 for x in range(5)] for b in range(5)]; left = free(5, turn5); assert left > 0
    print(f'  4 and 5 places with all pairs alike: no direction. 5 places on a turning ring: {left} independent ones')

# ---------------------------------------------------------------- two experiments share two events
def events():
    k = 3; less = {(i, k + j) for i in range(k) for j in range(k) if i != j}
    lin = [p for p in it.permutations(range(2 * k)) if all(p.index(a) < p.index(b) for a, b in less)]
    pos = [{x: i for i, x in enumerate(p)} for p in lin]; found = 0
    above = [{(a, b) for a, b in it.permutations(range(2 * k), 2) if q[a] < q[b]} for q in pos]
    for A, B, C in it.combinations_with_replacement(range(len(lin)), 3):
        if above[A] & above[B] & above[C] == less:
            found += 1; assert sum((k, 0) in above[x] for x in (A, B, C)) == 1
    print(f'  {len(lin)} linear orders, {found} triples give the order, each with a1 above b1 exactly once'); assert found
    # Orders of dimension at most two on four events, as pairs of linear orders. The shared events are 0 and 1.
    R = {}
    for p in it.permutations(range(4)):
        for q in it.permutations(range(4)):
            o = frozenset((a, b) for a, b in it.permutations(range(4), 2) if p.index(a) < p.index(b) and q.index(a) < q.index(b))
            R.setdefault(o, (p, q))
    def merge(p, q):
        """One linear order on p and q with 0 and 1 common; the other events of q are renamed 4, 5."""
        q = [x if x < 2 else x + 2 for x in q]; out = []
        a, b = sorted((0, 1), key=p.index)
        if q.index(a) > q.index(b): return None
        for s, e in ((None, a), (a, b), (b, None)):
            for r in (list(p), q): out += r[(r.index(s) + 1 if s is not None else 0):(r.index(e) if e is not None else len(r))]
            if e is not None: out.append(e)
        return out
    rel = lambda o: 1 if (0, 1) in o else -1 if (1, 0) in o else 0
    n = 0
    for o, (p, q) in R.items():
        for o2, (p2, q2) in R.items():
            if rel(o) != rel(o2): continue
            m = next(((x, y) for u, v in ((p2, q2), (q2, p2)) for x, y in [(merge(p, u), merge(q, v))] if x and y), None); assert m
            x, y = m; both = {(a, b) for a, b in it.permutations(range(6), 2) if x.index(a) < x.index(b) and y.index(a) < y.index(b)}
            nm = lambda a: a if a < 2 else a + 2
            assert {(a, b) for a, b in both if a < 4 and b < 4} == o and {(a, b) for a, b in both if not {a, b} & {2, 3}} == {(nm(a), nm(b)) for a, b in o2}
            n += 1
    print(f'  {len(R)} orders of dimension at most two on four events, all {n} matching pairs share two events')

if __name__ == '__main__':
    print('nearly equidistant places'); crowd(); print('sharing two places'); places()
    print('directions'); directions(); print('sharing two events'); events(); print('ok')
