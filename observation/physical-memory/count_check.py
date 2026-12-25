#!/usr/bin/env python3
"""Exact finite extensions and the reconstruction in COUNT.md.

Each extra block lies in a tiny box in the two null coordinates of a
spatial line. We only need its size and relations to the named marks.
No block is expanded, even when its size is in the billions.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt

from sympy import Matrix, Rational


def rounded_count(n, dim):
    """Nearest integer to n^(2/dim) using integer comparisons."""
    target = n*n << dim
    a, b = 0, 1
    while (2*b+1)**dim < target:
        b *= 2
    while a < b:
        m = (a+b)//2
        if (2*m+1)**dim < target:
            a = m+1
        else:
            b = m
    return a


def grid_example():
    """Expand the two-dimensional example in COUNT.md, including all fillers."""
    u, v, x, y = (0, 0), (1, 1), (2, 30), (7, 7)
    corners = (u, v, x, y)
    # Extend the bounding box so every southeast replacement is inside.
    cells = list(product(range(8), range(-1, 30)))
    southeast = {(a, b-1): (a, b) for a, b in corners}
    marks = []
    for i, (a, b) in enumerate(cells, 1):
        offset = F(i, len(cells)+1)
        marks.append(southeast.get((a, b), (a+offset, b+offset)))
    assert set(corners) <= set(marks)
    assert all(len(set(axis)) == len(marks) for axis in zip(*marks))

    def count(p, r):
        return sum(p[0] < a < r[0] and p[1] < b < r[1] for a, b in marks)

    assert [count(p, r) for p, r in product((u, v), (x, y))] == [60, 49, 29, 36]
    for p, r in combinations(corners, 2):
        assert count(p, r) == max(0, (r[0]-p[0])*(r[1]-p[1]))
    print(f'Line example: {len(marks)} marks, crossing counts 60/49 and 29/36')


def squared(x, y):
    return (x[0]-y[0])**2 - sum((a-b)**2 for a, b in zip(x[1:], y[1:]))


def before(x, y):
    return x[0] < y[0] and squared(x, y) > 0


def middle(x, y):
    return tuple(F(a+b, 2) for a, b in zip(x, y))


def frame(d):
    """A full-dimensional timelike chain with all first midpoints timelike ordered."""
    origin = (0,)*d
    points = [origin]
    for i in range(d):
        t = 8 * 3**i
        points.append((t,) + tuple(t//4 if j == i else 0 for j in range(d-1)))
    return points


def design(d, depth):
    # For depth zero also test an unrelated pair after a chain.
    b = frame(d)
    earlier = [(x[0]-b[-1][0]-32,) + x[1:] for x in b]
    earlier += [(-16, -1)+(0,)*(d-2), (-8, 1)+(0,)*(d-2)]
    leaves = [(b[-1][0]+8, u)+(0,)*(d-2) for u in (-1, 1)] if not depth else []
    chain = list(b)
    if depth:
        chain += [middle(x, y) for x, y in combinations(b, 2)]
        chain.sort()
    points = earlier + chain + leaves
    named = list(range(len(points)))
    B = [points.index(x) for x in b]
    A = named[:len(earlier)]
    S = named[len(earlier):]
    levels = [B, S] if depth else [S]
    less = {(i, j) for i in named for j in named if before(points[i], points[j])}
    end = len(points)-len(leaves)-1
    assert less == {(i, j) for i, j in combinations(named, 2) if i <= end}
    return points, less, end, A, B, levels


def blocks_for(points, less, end, d):
    """Construct an actual finite order with selected interval counts.

    For a chain with optional unrelated leaves, invert interval sums by
    finite differences. Each block sits between one pair (i,j). It adds
    to exactly the intervals containing the closed segment [i,j].
    """
    wanted = {}
    for i, j in less:
        q = int(squared(points[i], points[j]))
        assert q == squared(points[i], points[j]) > 0
        count = isqrt(q**d)
        assert rounded_count(count, d) == q
        # Subtract existing named marks strictly inside the interval.
        wanted[i, j] = count - sum((i, x) in less and (x, j) in less for x in range(len(points)))
    def w(i, j):
        return wanted.get((i, j), 0)
    blocks = {}
    for i, j in less:
        pred = min(j-1, end)
        n = w(i, j)-w(i+1, j)-w(i, pred)+w(i+1, pred)
        assert n >= 0
        if n:
            blocks[i, j] = n
    return blocks


def line_order(n, end, blocks, less):
    """Give an independent line realization of the compressed order.

    The named chain lies on the diagonal, followed by up to two leaves.
    All block centres are off the grid in each coordinate. Generic
    perturbations of less than 1/4 around the centres give any number of
    distinct events while preserving all comparisons with named marks.
    """
    marks = [(4*i, 4*i) for i in range(end+1)]
    hi = 4*end
    if n > len(marks):
        marks += [(hi+4, hi+8), (hi+8, hi+4)]
    assert len(marks) == n

    def precedes(x, y):
        return x[0] < y[0] and x[1] < y[1]

    order = {(i, j) for i, x in enumerate(marks) for j, y in enumerate(marks)
             if precedes(x, y)}
    assert order == less
    boxes = []
    for (i, j), size in blocks.items():
        if j <= end:
            centre = (4*i+1, 4*j-1)
        elif j == end+1:
            centre = (4*i+1, hi+6)
        else:
            centre = (hi+6, 4*i+1)
        assert all(x != centre[0] and y != centre[1] for x, y in marks)
        below = {k for k, x in enumerate(marks) if precedes(x, centre)}
        above = {k for k, x in enumerate(marks) if precedes(centre, x)}
        assert below == {k for k in range(n) if k == i or (k, i) in order}
        assert above == {k for k in range(n) if k == j or (j, k) in order}
        boxes.append((below, above, size))
    return order, boxes


def census(n, less, boxes, d):
    """Read only the line order, without the input distances or target counts."""
    q = {(i, i): 0 for i in range(n)}
    for i, j in less:
        count = sum((i, x) in less and (x, j) in less for x in range(n))
        count += sum(w for below, above, w in boxes if i in below and j in above)
        q[i, j] = q[j, i] = rounded_count(count, d)
    return q


def gram(q, chain):
    o, *ids = chain
    return Matrix([[Rational(q[o, i]+q[o, j]-q[i, j], 2) for j in ids] for i in ids])


def reconstruct(d, q, less, earlier, b, levels):
    """Verify the smaller equivalent set of matrix tests in step 3."""
    tested = earlier + levels[-1]
    assert all(q[i, j] > 0 for i, j in less)
    assert all((i, j) in less for i, j in combinations(earlier, 2))
    assert all((earlier[-1], j) in less for j in levels[-1])
    assert set(b) <= set(levels[0]) and all((i, j) in less for i, j in combinations(b, 2))
    assert abs(gram(q, b).det()) * d**(4*d) >= q[b[0], b[-1]]**d
    for s, larger in zip(levels, levels[1:]):
        assert set(s) <= set(larger)
        for i, j in less:
            if i in s and j in s:
                assert any((i, m) in less and (m, j) in less and
                           4*q[i, m] == 4*q[m, j] == q[i, j] for m in larger)
    for i, j in combinations(levels[-1], 2):
        if (i, j) not in less and (j, i) not in less:
            diffs = [q[u, i]-q[u, j] for u in earlier]
            assert min(diffs) < 0 < max(diffs)
    basis = earlier[:d+1]
    a = gram(q, basis)
    # Leading minors alternate in sign, giving one positive and d-1
    # negative pivots by symmetric elimination.
    assert all((-1)**(k-1)*a[:k, :k].det() > 0 for k in range(1, d+1))
    o = basis[0]
    inv = a.inv()
    cols = {x: Matrix([Rational(q[o, i]+q[o, x]-q[i, x], 2) for i in basis[1:]])
            for x in tested}
    # Vanishing residuals on singles and comparable pairs are precisely
    # the anchor extension rank tests. Predict every blank entry as well.
    inner = {(x, y): (cols[x].T * inv * cols[y])[0] for x in tested for y in tested}
    assert all(inner[x, x] == q[o, x] for x in tested)
    out = {}
    for x, y in combinations(tested, 2):
        z = q[o, x]+q[o, y]-2*inner[x, y]
        if (x, y) in q:
            assert z == q[x, y], "continuation"
        else:
            assert z < 0
        out[x, y] = z
    return out


def check_counts():
    for d in (2, 3, 4):
        for depth in (0, 1):
            points, less, end, a, b, levels = design(d, depth)
            blocks = blocks_for(points, less, end, d)
            order, boxes = line_order(len(points), end, blocks, less)
            q = census(len(points), order, boxes, d)
            inferred = reconstruct(d, q, less, a, b, levels)
            assert all(z == squared(points[i], points[j]) for (i, j), z in inferred.items())
            # Change an interval outside the basis and the subdivision.
            # Only the check of continuations by two marks should fail.
            i, j = a[-2], b[-1]
            bad = q.copy()
            bad[i, j] = bad[j, i] = q[i, j]+1
            try:
                reconstruct(d, bad, less, a, b, levels)
            except AssertionError as error:
                assert str(error) == "continuation"
            else:
                raise AssertionError("corrupted measurement accepted")
            print(f"D={d}, k={depth}: {len(points)} tested marks, {len(blocks)} blocks, "
                  f"{len(points)+sum(blocks.values())} marks in all, {len(inferred)} pairs recovered")


if __name__ == '__main__':
    grid_example()
    check_counts()
