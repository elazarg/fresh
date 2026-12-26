#!/usr/bin/env python3
"""Exact checks for the null-segment construction and the round sphere in STATIC.md."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt


def norm2(p):
    return sum(a*a for a in p)


def meet(p, q):
    x, y = (a-b for a, b in zip(q, p))
    d = 4/(x*x+y*y)-1
    k = F(isqrt(d.numerator), isqrt(d.denominator))
    assert k*k == d
    return [(0, (p[0]+q[0]-r*y)/2, (p[1]+q[1]+r*x)/2) for r in (k, -k)]


def plane():
    # Same incidences and extreme null coordinates as the example in the
    # text, with U adjusted to make all six circle intersections rational.
    u, v, w = (F(-270, 2329), F(-2592, 2329)), (F(-1, 5), F(3, 5)), (F(0), F(0))
    events = [(t, *p) for p in (u, v, w) for t in (-1, 1)]
    for p, q in combinations((u, v, w), 2):
        events += meet(p, q)
    return events, events.index((0, -1, 0)), 5


def space():
    events = [(0, x, y, 0) for x, y in ((1, 0), (0, 1), (0, -1), (-1, 0))]
    events += [((r+1/r)/2, 0, 0, (r-1/r)/2) for r in (F(2, 3), F(1), F(3, 2), F(2))]
    return events, 3, 7


def transform(p, g, stretch):
    # Both figures have F=(0,-1,0,...), u(G)=1 after normalization.
    t, x, *w = p
    c = g[2:]
    scale = g[0]+g[1]+1
    u = F(t+x+1, scale)
    v = scale*(t-x-1)-2*sum(a*b for a, b in zip(c, w))+norm2(c)*u
    w = [a-u*b for a, b in zip(w, c)]
    beta = F(99, 100)
    den = 1-beta*u
    assert den > 0
    u, v = (1-beta)*u/den, (v+beta*norm2(w)/den)/10**6
    return (stretch*(u+v)/2, stretch*(u-v)/2, *(stretch*a/den/10**4 for a in w))


def relation(p, q, cylinder=False):
    t, x, *w = (a-b for a, b in zip(q, p))
    if cylinder:
        x -= round(x)
    gap = t*t-x*x-norm2(w)
    if gap < 0:
        return 'miss'
    assert t != 0
    return ('reach' if gap else 'contact', 1 if t > 0 else -1)


def check(events, f, g, count):
    assert all(p[0]+p[1] < events[g][0]+events[g][1] for i, p in enumerate(events) if i != g)
    assert all(relation(p, events[g]) == ('reach', 1) for i, p in enumerate(events)
               if i != f and p[0]+p[1] <= -1)
    pairs = list(combinations(range(len(events)), 2))
    initial = {(i, j): relation(events[i], events[j]) for i, j in pairs}
    assert sum(r[0] == 'contact' for r in initial.values()) == count
    for stretch in (F(1), F(100001, 100000)):
        transformed = [transform(p, events[g], stretch) for p in events]
        assert all(relation(transformed[i], transformed[j]) == initial[i, j] for i, j in pairs)
        changes = {(i, j) for i, j in pairs
                   if relation(transformed[i], transformed[j], True) != initial[i, j]}
        assert changes == ({tuple(sorted((f, g)))} if stretch > 1 else set())
        if stretch > 1:
            assert relation(transformed[f], transformed[g], True) == ('reach', 1)
    print(f'{len(events[0])-1} spatial dimensions: exactly one of {count} contacts becomes a reach')


def sphere():
    for n in range(4, 12):
        # n times the Gram matrix of the centered coordinate vectors.
        for mask in range(1, (1 << n)-1):
            size = mask.bit_count()
            for i in range(n):
                inner = n*int(bool(mask & (1 << i)))-size
                assert inner != 0 and (inner > 0) == bool(mask & (1 << i))
    print('Sphere: every proper nonempty subset strictly separated for 4 through 11 signals')


if __name__ == '__main__':
    check(*plane(), 24)
    check(*space(), 16)
    sphere()
