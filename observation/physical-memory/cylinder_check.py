#!/usr/bin/env python3
"""The exact TIDES.md order on a flat spatial cylinder. All coordinates are rational."""
from fractions import Fraction as F
from itertools import combinations, product


def events():
    # Coordinates (t,x,y,z). Identify points displaced by spatial (2,0,-2).
    signs = list(product((-1, 1), repeat=3))
    targets = {('y', j): (1 if j == 1 else F(5, 4), 0, 0, (j-1)*F(3, 4))
               for j in range(3)}
    # Approximate sqrt(13/8) by a rational before checking any inequalities.
    for r, s, t in signs:
        dz = F(r-s, 2)
        a, b = 2*(r+s), 4*(t+dz)
        dx, dy = -(3*a+b)/8, (a+3*b)/8
        assert (-3*dx-dy)/4+dz == r and (-3*dx-dy)/4-dz == s
        assert (dx+3*dy)/4-dz == t
        targets['z', (r, s, t)] = (F('1.274754878398'), F(-1, 4)+dx/1000,
                                     F(1, 4)+dy/1000, 1+dz/1000)
    sources = {}
    delta = F(1, 10**6)
    for i, (x, y) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))):
        for left, mid, right in signs:
            u = 4*mid-2*(left+right)
            a, b = -u-mid, F(2*(right-left), 3)
            sources[i, (left, mid, right)] = (
                delta*u, x+delta*(a*x-3*u*y), y+delta*(a*y+3*u*x), delta*b)
    return sources, targets


def separation(p, q, periodic):
    dt, x, y, z = (b-a for a, b in zip(p, q))
    # Minimize (x-2k)^2+y^2+(z+2k)^2 over integral k.
    lo = (x-z)//4
    k = round(F(x-z, 4)) if periodic else 0
    assert not periodic or k in (lo, lo+1)
    return dt*dt-(x-2*k)**2-y*y-(z+2*k)**2, k


def main():
    sources, targets = events()
    points = sources | targets
    assert len(points) == 43
    hits, changes, total, margin = 0, 0, 0, 1
    for a, b in combinations(points, 2):
        p, q = points[a], points[b]
        wanted = False
        if a in sources and b in targets:
            i, signs = a
            kind, j = b
            wanted = signs[j] > 0 if kind == 'y' else (i < 3 and j[i] > 0)
        gap, k = separation(p, q, True)
        assert gap != 0 and (gap > 0) == wanted and (not wanted or p[0] < q[0])
        regular, _ = separation(p, q, False)
        if (regular > 0) != wanted:
            assert a[0] == 0 and b[0] == 'z' and wanted and abs(k) == 1
            changes += 1
        margin = min(margin, abs(gap))
        hits += wanted
        total += 1
    assert (total, hits, changes) == (903, 144, 32)
    print(f'Flat cylinder: {total} strict pairs, {hits} reaches, {changes} require wrapping')
    print(f'Minimum absolute squared interval {float(margin):.3g} (comparisons exact)')


if __name__ == '__main__':
    main()
