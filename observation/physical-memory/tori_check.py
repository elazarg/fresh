#!/usr/bin/env python3
"""Exact examples for TORI.md. The compactness and topology arguments are on paper."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt

from static_check import norm2, plane, relation, transform


def sub(p, q):
    return tuple(x-y for x, y in zip(p, q))


def lattice(a, b, m, n):
    return m+a*n, b*n


def nearby(a, b, point, radius2):
    """All lattice points in a closed disk. Bound n first, then m given n."""
    x, y = point
    r = isqrt(int(radius2))+1
    for n in range(int((y-r)/b)-1, int((y+r)/b)+2):
        for m in range(int(x-a*n)-r-1, int(x-a*n)+r+2):
            v = lattice(a, b, m, n)
            if norm2(sub(v, point)) <= radius2:
                yield v


def radii(a, b):
    # The two congruent triangles in the fundamental parallelogram are
    # covered by the vertex disks of circumradius R. For a convex combination
    # p of the vertices the corresponding mean squared distance to them
    # is R^2 - |p-center|^2. Check that the center attains this bound.
    center = F(1, 2), (a*a+b*b-a)/(2*b)
    diameter2 = norm2(center)
    for v in [(0, 0), (1, 0), (a, b)]:
        assert norm2(sub(center, v)) == diameter2
    assert all(norm2(sub(center, v)) == diameter2 for v in nearby(a, b, center, diameter2))
    assert set(nearby(a, b, (0, 0), 1)) == {(-1, 0), (0, 0), (1, 0)}
    assert set(nearby(a, b, (F(1, 2), 0), F(1, 4))) == {(0, 0), (1, 0)}
    return F(1, 4), diameter2


def segment(a, b):
    # Replay the unspread STATIC contact figure on this lattice. No assumption
    # about which lattice translates compete is needed.
    events, f, g = plane()
    stretch = F(100001, 100000)
    placed = [transform(p, events[g], stretch) for p in events]
    start = -F(1, 1000), 0, 0
    end = F(501, 1000), F(1, 2), 0
    for p in placed:
        assert relation(start, p) == relation(p, end) == ('reach', 1)
    changes = []
    for i, j in combinations(range(len(placed)), 2):
        dt, x, y = sub(placed[j], placed[i])
        d2 = min((norm2(sub((x, y), v)) for v in nearby(a, b, (x, y), dt*dt)),
                 default=None)
        kind = 'miss' if d2 is None else 'contact' if d2 == dt*dt else 'reach'
        old = relation(events[i], events[j])
        if kind != (old if old == 'miss' else old[0]):
            assert kind == 'reach' and dt < 0 and relation(events[i], events[j])[0] == 'contact'
            changes.append((i, j))
    assert changes == [tuple(sorted((f, g)))]


def counts(source, target):
    # Unimodular maps with nonincreasing lengths on the two generators,
    # then also on their difference. No floating point or search cutoff.
    u, v = (1, 0), source
    choices = [list(nearby(*target, (0, 0), norm2(p))) for p in (u, v)]
    basis = [(p, q) for p, q in product(*choices)
             if abs(p[0]*q[1]-p[1]*q[0]) == target[1]]
    return len(basis), sum(norm2(sub(p, q)) <= norm2(sub(u, v)) for p, q in basis)


def main():
    skew, rectangle = (F(1, 3), F(4, 3)), (F(0), F(7, 6))
    for torus in (skew, rectangle):
        assert radii(*torus) == (F(1, 4), F(85, 144))
        segment(*torus)
    print('Both tori: shortest loop 1, diameter squared 85/144, exactly one changed contact')
    assert counts(skew, rectangle) == (4, 0)
    assert counts(rectangle, skew) == (0, 0)
    for torus in (skew, rectangle):
        assert counts(torus, torus)[1] > 0
    print('Skew to rectangle: 4 maps on the basis, 0 after adding its difference')
    print('Rectangle to skew: 0 maps on the basis')


if __name__ == '__main__':
    main()
