#!/usr/bin/env python3
"""Checks for LAWS.md: which sets of finite histories come from a world.

1. The laws, on every history of at most four events and one of six, for seven worlds and six sets that are none.
2. Rings on a line, cut networks in the plane and in space.
3. A world where every moment looks alike although nothing is at rest.
"""
import itertools as it, math
from multiprocessing import Pool
from fractions import Fraction as F

# A history: sizes of the chains, and the set of pairs (e, f) with e before f. Events are (chain, place).
class H:
    def __init__(s, sizes, less):
        s.n, s.less = tuple(sizes), frozenset(less)
        s.key = (s.n, s.less)
    def events(s): return [(c, i) for c, k in enumerate(s.n) for i in range(k)]
    def lt(s, e, f): return (e, f) in s.less

def chain_pairs(sizes): return {((c, i), (c, j)) for c, k in enumerate(sizes) for i in range(k) for j in range(i + 1, k)}

def histories(sizes):
    ev = [(c, i) for c, k in enumerate(sizes) for i in range(k)]
    cross = [(e, f) for e, f in it.combinations(ev, 2) if e[0] != f[0]]
    for r in it.product((0, 1, 2), repeat=len(cross)):
        yield H(sizes, chain_pairs(sizes) | {(e, f) if x == 1 else (f, e) for (e, f), x in zip(cross, r) if x})

def is_order(h):
    ev = h.events()
    return all(not h.lt(f, e) for e, f in h.less) and all(h.lt(e, g) for e, f in h.less for g in ev if h.lt(f, g))

def drop(h, gone):
    keep, new, sizes = [e for e in h.events() if e not in gone], {}, []
    for c in range(len(h.n)):
        k = [e for e in keep if e[0] == c]
        if k:
            for i, e in enumerate(k): new[e] = (len(sizes), i)
            sizes.append(len(k))
    return H(sizes, {(new[e], new[f]) for e, f in h.less if e in new and f in new})

def insert(h, c, pos, before, after):
    """A new event on chain c in front of its place pos, after the events `before` and before the events `after`."""
    sh = lambda e: (c, e[1] + 1) if e[0] == c and e[1] >= pos else e
    sizes = list(h.n); sizes[c] += 1; g = (c, pos)
    return H(sizes, {(sh(e), sh(f)) for e, f in h.less} | chain_pairs(sizes) | {(sh(e), g) for e in before} | {(g, sh(e)) for e in after}), g, sh

def twin(h, e):
    c, i = e
    return insert(h, c, i + 1, [f for f in h.events() if h.lt(f, e)], [f for f in h.events() if h.lt(e, f)])[0]

def companion(h, c):
    new = len(h.n); L = set(h.less); k = h.n[c]
    for i in range(k):
        for f in h.events():
            if f[0] == c: L.add((f, (new, i)) if f[1] <= i else ((new, i), f))
            elif h.lt((c, i), f): L.add(((new, i), f))
            elif h.lt(f, (c, i)): L.add((f, (new, i)))
    return H(h.n + (k,), L | chain_pairs(h.n + (k,)))

def extensions(h, c):
    other = [e for e in h.events() if e[0] != c]
    for pos in range(h.n[c] + 1):
        for r in it.product((0, 1, 2), repeat=len(other)):
            yield insert(h, c, pos, [e for e, x in zip(other, r) if x == 1], [e for e, x in zip(other, r) if x == 2])

# ---------------------------------------------------------------- sets of histories
def solve(nodes, bounds):
    """Times with t[b] - t[a] >= w for (a, b, w), strictly if s, or None. Weights are pairs (number, strict count)."""
    t = {v: (0, 0) for v in nodes}
    for _ in range(len(nodes) + 1):
        more = False
        for a, b, w, s in bounds:
            x = (t[a][0] + w, t[a][1] + s)
            if x > t[b]: t[b] = x; more = True
        if not more: return t
    return None

class Rest:
    """Lines at rest with directed delays d (None: no signal ever arrives), possibly watched only for a time T."""
    def __init__(s, d, T=None, tick=False): s.d, s.T, s.tick, s.memo = d, T, tick, {}
    def place(s, h):
        if h.key in s.memo: return s.memo[h.key]
        out = None
        for a in it.product(range(len(s.d)), repeat=len(h.n)):
            b, ok = [], True
            for e, f in it.permutations(h.events(), 2):
                if e[0] == f[0]:
                    if h.lt(e, f): b.append((e, f, 1 if s.tick else 0, 0 if s.tick else 1))
                    continue
                p, q = a[e[0]], a[f[0]]; d = s.d[p][q]
                if h.lt(e, f):
                    if d is None: ok = False; break
                    b.append((e, f, d + (1 if s.tick and p == q else 0), 0 if s.tick else 1))
                elif d is not None: b.append((f, e, -d + (1 if s.tick else 0), 0 if s.tick else 1))
            if not ok: continue
            nodes = h.events()
            if s.T is not None:
                nodes = nodes + ['start', 'end']
                b += [('start', e, 0, 1) for e in h.events()] + [(e, 'end', 0, 1) for e in h.events()] + [('end', 'start', -s.T, 0)]
            t = solve(nodes, b)
            if t: out = (a, t); break
        s.memo[h.key] = out
        return out
    def __contains__(s, h): return s.place(h) is not None

class Endless:
    """Line 0 has an endless life. Lines 1 and 2 see all of it by their time 0 and have no contact before.
    From then on they are at rest one delay apart. They never reach line 0. An event is late if its time is
    positive. An early event is given by the number 0 < w < 1 at which its signal, if any, gets to the other line."""
    def __init__(s): s.memo = {}
    def place(s, h):
        if h.key not in s.memo: s.memo[h.key] = s.find(h)
        return s.memo[h.key]
    def __contains__(s, h): return s.place(h) is not None
    def bound(s, p, l, q, m):
        """What `an event of p reaches one of q` asks of u - t: never, always, or u - t > the number."""
        if p == q: return 0 if l == m else 'always' if m else 'never'
        if p == 0: return 'always' if m else 0
        if q == 0 or not m: return 'never'
        return 1 if l else 0
    def reaches(s, p, x, q, y):
        b = s.bound(p, x[0], q, y[0]); return b == 'always' or b != 'never' and y[1] - x[1] > b
    def find(s, h):
        ev = h.events()
        for a in it.product(range(3), repeat=len(h.n)):
            for cut in it.product(*[range(k + 1) if a[c] else (k,) for c, k in enumerate(h.n)]):
                late = {e for e in ev if e[1] >= cut[e[0]]}; b, ok = [], True
                for e, f in it.permutations(ev, 2):
                    d = s.bound(a[e[0]], e in late, a[f[0]], f in late)
                    if d in ('always', 'never'): ok &= h.lt(e, f) == (d == 'always')
                    else: b.append((e, f, d, 1) if h.lt(e, f) else (f, e, -d, 1))
                if not ok: continue
                b += [('zero', e, 0, 1) for e in ev] + [(e, 'zero', -1, 1) for e in ev if e not in late]
                t = solve(ev + ['zero'], b)
                if t: return a, {e: (e in late, F(t[e][0] - t['zero'][0]) + F(t[e][1] - t['zero'][1], 1000)) for e in ev}
        return None

class Either:
    def __init__(s, *worlds): s.worlds = worlds
    def __contains__(s, h): return any(h in W for W in s.worlds)

class Test:
    def __init__(s, f): s.f = f
    def __contains__(s, h): return s.f(h)

def n_free(h):
    ev = h.events(); un = lambda x, y: not h.lt(x, y) and not h.lt(y, x)
    return not any(h.lt(a, c) and h.lt(b, c) and h.lt(b, d) and un(a, d) and un(a, b) and un(c, d) for a, b, c, d in it.permutations(ev, 4))

def together(S, P, Q):
    """One history of S that holds P and Q on separate chains."""
    if isinstance(S, Endless):
        (a, s), (b, t) = S.place(P), S.place(Q); k = len(P.n); a = a + b
        t = s | {(e[0] + k, e[1]): (u[0], u[1] + F(1, 3000)) for e, u in t.items()}
        R = H(P.n + Q.n, {(e, f) for e, f in it.permutations(t, 2) if S.reaches(a[e[0]], t[e], a[f[0]], t[f])})
        return R if R in S else None
    if isinstance(S, Either):  # a history that holds both lies in one of the two worlds
        return next((R for W in S.worlds if P in W and Q in W for R in [together(W, P, Q)] if R), None)
    if isinstance(S, Rest):
        (a, s), (b, t) = S.place(P), S.place(Q); k = len(P.n); a = a + b
        eps = F(1, 1000)
        num = lambda x, j: x if S.tick else x[0] + eps * x[1]
        for shift in ([i * F(1, 7919) + j for j in range(-3, 4) for i in range(1, 40)] if not S.tick else [100]):
            tm = {e: (F(s[e][0]) + eps * s[e][1] if not S.tick else s[e][0]) for e in P.events()}
            tm |= {(e[0] + k, e[1]): (F(t[e][0]) + eps * t[e][1] if not S.tick else t[e][0]) + shift for e in Q.events()}
            sizes = P.n + Q.n; ev = list(tm); L = chain_pairs(sizes); tie = False
            for e, f in it.permutations(ev, 2):
                if e[0] == f[0]: continue
                d = S.d[a[e[0]]][a[f[0]]]
                if d is None: continue
                if S.tick: hit = tm[f] - tm[e] >= d + (a[e[0]] == a[f[0]])
                else: hit = tm[f] - tm[e] > d; tie |= tm[f] - tm[e] == d
                if hit: L.add((e, f))
            R = H(sizes, L)
            if not tie and R in S: return R
        return None
    k = len(P.n); up = lambda e: (e[0] + k, e[1]); own = {(up(e), up(f)) for e, f in Q.less}
    R = H(P.n + Q.n, set(P.less) | own)                                        # side by side
    if R in S: return R
    R = H(P.n + Q.n, set(P.less) | own | {(e, up(f)) for e in P.events() for f in Q.events()})  # one after the other
    if R in S: return R
    cross = [(e, up(f)) for e in P.events() for f in Q.events()]
    if len(cross) > 9: return None
    for r in it.product((0, 1, 2), repeat=len(cross)):
        R = H(P.n + Q.n, set(P.less) | own | {(e, f) if x == 1 else (f, e) for (e, f), x in zip(cross, r) if x})
        if R in S: return R
    return None

def canonical(h):
    best = None
    for p in it.permutations(range(len(h.n))):
        if any(h.n[p[i]] < h.n[p[i + 1]] for i in range(len(p) - 1)): continue
        to = {c: i for i, c in enumerate(p)}
        k = tuple(sorted(((to[e[0]], e[1]), (to[f[0]], f[1])) for e, f in h.less if e[0] != f[0]))
        if best is None or k < best: best = k
    return best

SHAPES = [(1,), (2,), (1, 1), (3,), (2, 1), (1, 1, 1), (2, 2), (3, 1), (2, 1, 1), (1, 1, 1, 1)]  # largest: four events
# Threads a, b, c. a0 reaches b0 and c0, which miss each other and miss a1. Then b0 reaches c1 and c1
# reaches b1. a1 reaches c1 too: by then the whole of a's life is over.
_L = {((0, 0), (1, 0)), ((0, 0), (2, 0)), ((1, 0), (2, 1)), ((2, 1), (1, 1)), ((0, 1), (2, 1))} | chain_pairs((2, 2, 2))
while True:
    _more = {(e, g) for e, f in _L for f2, g in _L if f == f2} - _L
    if not _more: break
    _L |= _more
PINNED = H((2, 2, 2), _L)  # the smallest we know on which an endless life seen whole shows

def laws(S):
    """For each law the number of histories tested, or the first that breaks it."""
    fam, seen = [], set()
    for z in SHAPES:
        for h in histories(z):
            if getattr(S, 'ordered', True) and not is_order(h): continue
            k = (h.n, canonical(h))
            if k not in seen and h in S: fam.append(h)
            seen.add(k)
    if PINNED in S: fam.append(PINNED)
    bad = {}; count = 0
    orders = getattr(S, 'ordered', True)
    def fail(k, h): bad.setdefault(k, h)
    for h in fam:
        ev = h.events()
        if not is_order(h): fail(1, h)
        for e in ev:
            if len(ev) > 1 and drop(h, {e}) not in S: fail(2, h)
            if twin(h, e) not in S: fail(4, h)
        for c in range(len(h.n)):
            if sum(h.n) <= 3 and companion(h, c) not in S: fail(4, h)
        ext = {c: list(extensions(h, c)) for c in range(len(h.n))} if len(h.n) > 1 else {}
        def some(c, good): return any(good(*x) and (not orders or is_order(x[0])) and x[0] in S for x in ext[c])
        for p, q in it.permutations(range(len(h.n)), 2):
            for i in range(h.n[p]):
                e = (p, i)
                if not some(q, lambda x, g, sh: not x.lt(sh(e), g)): fail('6, reversed', h)
                if not some(q, lambda x, g, sh: not x.lt(g, sh(e))): fail(6, h)
                for j in range(i + 1, h.n[p]):
                    e2 = (p, j)
                    for k in range(h.n[q]):
                        f = (q, k)
                        if h.lt(e, f) and not some(q, lambda x, g, sh: x.lt(sh(e), g) and not x.lt(sh(e2), g)): fail(5, h)
                        for l in range(k + 1, h.n[q]):
                            f2 = (q, l)
                            if h.lt(e, f) and not h.lt(e2, f2) and not some(p, lambda x, g, sh: not x.lt(g, sh(f)) and x.lt(g, sh(f2))): fail(5, h)
        count += 1
    small = [h for h in fam if sum(h.n) <= 3 or h.n == (2, 2)]
    for P, Q in it.combinations_with_replacement(small, 2):
        if together(S, P, Q) is None: fail(3, (P, Q))
    return count, bad

def show(h):
    if isinstance(h, tuple): return ' with '.join(map(show, h))
    nm = lambda e: 'abcd'[e[0]] + str(e[1])
    return f"chains {h.n}, " + (', '.join(sorted(f'{nm(e)}<{nm(f)}' for e, f in h.less if e[0] != f[0])) or 'no signals')

def sets():
    N = None
    apart = Rest([[0, N, N], [N, 0, N], [N, N, 0]]); pair = Rest([[0, 1], [1, 0]])
    good = {
        'one point': Rest([[0]]),
        'two points at rest': pair,
        'three points in a row': Rest([[0, 1, 3], [1, 0, 2], [3, 2, 0]]),
        'a triangle, faster one way': Rest([[0, 1, 2], [2, 0, 1], [1, 2, 0]]),
        'two points, watched for 5/2 delays': Rest([[0, 1], [1, 0]], F(5, 2)),
        'three parts out of contact': apart,
        'every partial order': Test(is_order),
    }
    broken = {
        1: ('signals that take detours', Rest([[0, 1, 5], [1, 0, 1], [5, 1, 0]])),
        2: ('only histories with two threads or more', Test(lambda h: len(h.n) > 1 and h in pair)),
        3: ('one of two worlds, not known which', Either(pair, apart)),
        4: ('clocks that tick', Rest([[0, 1], [1, 0]], tick=True)),
        5: ('fork and join', Test(lambda h: is_order(h) and n_free(h))),
        6: ('an endless life seen whole by two who only then begin to talk', Endless()),
    }
    broken[1][1].ordered = False
    return good, broken, pair, apart

def run(kind, k):
    good, broken, *_ = sets()
    return laws(good[k] if kind == 'good' else broken[k][1])

def check_laws():
    good, broken, pair, apart = sets()
    with Pool(5) as pool: found = pool.starmap(run, [('good', name) for name in good] + [('broken', k) for k in broken], chunksize=1)
    for name, S in good.items():
        n, bad = found.pop(0); print(f'  {name}: {n} histories, laws broken: {sorted(bad) or "none"}'); assert not bad, {k: show(v) for k, v in bad.items()}
    for k, (name, S) in broken.items():
        n, bad = found.pop(0)
        print(f'  {name}: {n} histories, laws broken: {sorted(bad)}   e.g. {show(bad[k]) if k in bad else "?"}')
        assert set(bad) == {k}, {j: show(v) for j, v in bad.items()}

# ---------------------------------------------------------------- no finite list
def dim2(n, less):
    """Two linear orders whose intersection is the order, found edge by edge; None if there are none. Tiny orders only."""
    un = [(a, b) for a, b in it.combinations(range(n), 2) if (a, b) not in less and (b, a) not in less]
    def acyclic(E):
        E = set(E); left = set(range(n))
        while left:
            m = [v for v in left if not any(b == v and a in left for a, b in E)]
            if not m: return False
            left -= set(m)
        return True
    def go(i, A, B):
        if not acyclic(A) or not acyclic(B): return False
        if i == len(un): return True
        a, b = un[i]
        return go(i + 1, A | {(a, b)}, B | {(b, a)}) or go(i + 1, A | {(b, a)}, B | {(a, b)})
    return go(0, set(less), set(less))

def faces_of(vertices, edges, cone):
    f = [frozenset([v]) for v in vertices] + [frozenset(e) for e in edges]
    return f + [s | {'c'} for s in f] + [frozenset('c')] if cone else f

def check_lists():
    for n in range(3, 6):
        ring = {(i, n + i) for i in range(n)} | {((i + 1) % n, n + i) for i in range(n)}
        assert not dim2(2 * n, ring)
        for x in range(2 * n):
            nm = {v: k for k, v in enumerate(v for v in range(2 * n) if v != x)}
            assert dim2(2 * n - 1, {(nm[a], nm[b]) for a, b in ring if x not in (a, b)})
    print('  rings of 3, 4, 5 on a line: impossible, and possible without any one event')
    for arm in (1, 2, 5, 12):  # K5 with every path cut: five stars with four arms
        P, V, E = {}, [], []
        for s in range(5):
            o = (40 * s, 0); V.append((s,)); P[(s,)] = o
            for k, (dx, dy) in enumerate([(1, 0), (0, 1), (-1, 0), (0, -1)]):
                last = (s,)
                for i in range(1, arm + 1):
                    v = (s, k, i); V.append(v); P[v] = (o[0] + dx * i, o[1] + dy * i); E.append((last, v)); last = v
        eps = 1e-3; Z = 1e9
        def at(f):
            c = 'c' in f; r = [P[v] for v in f if v != 'c']
            if not r: return None
            x = tuple(sum(q) / len(r) for q in zip(*r))
            return x, ([0, .5 + 3 * eps][c] if len(r) == 1 else [.5 + eps, 1 + 4 * eps][c])
        for cone in (False, True):
            F_ = faces_of(V, E, cone); ev = [(f, at(f)) for f in F_ if at(f)]
            for f, (x, t) in ev:
                for g, (y, s) in ev:
                    if f is not g: assert (s - t > math.dist(x, y) + eps / 9) == (f < g) and abs(s - t - math.dist(x, y)) > eps / 9, (f, g)
                if cone:  # the apex, straight above at height Z, sent so that its news reaches the plane at 1/2 + 2 eps
                    late = (x[0] ** 2 + x[1] ** 2) / (2 * Z)
                    assert (t > .5 + 2 * eps + late) == ('c' in f) and late < eps / 2
        print(f'  stars with arms of {arm}: {len(V) + len(E)} events in the plane, {2 * (len(V) + len(E)) + 1} in space')

# ---------------------------------------------------------------- the same at every moment, but not at rest
def check_moments():
    P = lambda z: (z[0] + 1, z[1]); Pi = lambda z: (z[0] - 1, z[1])
    Q = lambda z: (z[0], z[1] + F(2) ** z[0]); Qi = lambda z: (z[0], z[1] - F(2) ** z[0])
    big = lambda z: (z[0] + 1, 2 * z[1]); small = lambda z: (z[0], z[1] + F(3, 7))
    pts = [(k, F(a, 3)) for k in range(-4, 5) for a in range(-7, 8)]
    for g in (big, small):
        for f in (P, Q): assert all(f(g(z)) == g(f(z)) for z in pts)
    words = 0
    for n in range(1, 8):
        for w in it.product((P, Q, Pi, Qi), repeat=n):
            sg = set()
            for z in pts[::11]:
                y = z
                for f in w: y = f(y)
                sg.add((y > z) - (y < z))
            assert len(sg) == 1; words += 1
    assert all(Q(P(z)) > P(Q(z)) for z in pts)
    print(f'  {words} routes compare the same way at every moment, yet the order of two trips matters')

if __name__ == '__main__':
    print('laws'); check_laws(); print('no finite list'); check_lists(); print('moments'); check_moments(); print('ok')
