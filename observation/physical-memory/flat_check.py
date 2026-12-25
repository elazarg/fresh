#!/usr/bin/env python3
"""Exact finite examples for LAWS.md and FLAT.md. No search for the missing sign pattern."""
from fractions import Fraction as F
from itertools import combinations, permutations, product

from laws_check import H, Rest, chain_pairs, drop, solve


def reverse(h):
    def flip(e):
        c, i = e
        return c, h.n[c] - 1 - i
    return H(h.n, {(flip(f), flip(e)) for e, f in h.less})


def check_reverse():
    world = Rest([[0, 1, 1], [None, 0, None], [None, None, 0]])
    sizes = (1, 2, 2)
    h = H(sizes, chain_pairs(sizes) | {((0, 0), (1, 1)), ((0, 0), (2, 1))})
    assert h in world and reverse(h) not in world
    print("Time reversal: three clocks, five marks distinguish the two directions")


def placements(h, separate=False):
    """All chain assignments for the system in LAWS, allowing arbitrary retiming.

    Split at zero on Q. At a positive receiver mark on Q, max(0,t) < s iff t < s.
    At a negative mark every send misses. All times can be perturbed off zero.
    """
    P, Q, R = range(3)
    zero, extra = "zero", (1, 2)
    req = [(a, b, h.lt(a, b)) for a, b in permutations(h.events(), 2)]
    marks = h.events()
    if separate:
        # The new q mark has no prescribed slot or other comparisons.
        req += [((0, 0), extra, True), ((0, 1), extra, False)]
        marks.append(extra)
    for lines in product(range(3), repeat=3):
        line = {e: lines[e[0]] for e in marks}
        qs = [e for e in marks if line[e] == Q]
        for signs in product((False, True), repeat=len(qs)):
            positive = dict(zip(qs, signs))
            before = [(e, zero) for e in marks if line[e] == R]
            before += [(zero, e) if positive[e] else (e, zero) for e in qs]
            for a, b, reaches in req:
                p, q = line[a], line[b]
                if p == q or (p == P and (q == R or (q == Q and positive[b]))):
                    before.append((a, b) if reaches else (b, a))
                elif reaches:
                    break
            else:
                if solve(marks + [zero], [(a, b, 0, 1) for a, b in before]):
                    yield lines
                    break


def check_between():
    sizes = (2, 2, 2)
    h = H(sizes, chain_pairs(sizes) | {
        ((0, 0), (1, 1)), ((0, 1), (1, 1)),
        ((0, 0), (2, 0)), ((0, 0), (2, 1)), ((0, 1), (2, 1)),
    })
    assert list(placements(h)) == [(0, 1, 2)]
    assert not list(placements(h, separate=True))
    # With the distinguishing r mark removed the new q mark is possible.
    assert list(placements(drop(h, {(2, 0)}), separate=True))
    rev = reverse(h)
    assert rev.lt((1, 0), (0, 0)) and not rev.lt((1, 1), (0, 1))
    # A 5b witness in rev reverses to exactly the two constraints on extra.
    assert reverse(rev).key == h.key
    print("In between: unique placement, no 5a extension, hence no reversed 5b extension")


def disks(edges):
    """Tangent disk construction for subgraphs of K_3,3. Return None for cycles.

    Four cardinal directions suffice here. Scale by 16^6 to keep centres integral.
    """
    adj = [[] for _ in range(6)]
    for v, w in edges:
        adj[v].append(w)
        adj[w].append(v)
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    placed = {}
    for root in range(6):
        if root in placed:
            continue
        placed[root] = (10 * root * 16**6, 0, 16**6)
        work = [(root, None, None)]
        while work:
            v, parent, back = work.pop()
            x, y, r = placed[v]
            outward = (d for d in directions if d != back)
            for w in adj[v]:
                if w == parent:
                    continue
                if w in placed:
                    return None
                dx, dy = next(outward)
                step = r + r // 16
                placed[w] = (x + dx * step, y + dy * step, r // 16)
                work.append((w, v, (-dx, -dy)))
    return placed


def check_forests():
    possible = list(product(range(3), range(3, 6)))
    count = 0
    for mask in range(1 << len(possible)):
        edges = {e for i, e in enumerate(possible) if mask & (1 << i)}
        circles = disks(edges)
        if circles is None:
            continue
        count += 1
        for v, w in combinations(range(6), 2):
            x, y, r = circles[v]
            u, z, s = circles[w]
            gap = (x-u)**2 + (y-z)**2 - (r+s)**2
            assert gap >= 0 and (gap == 0) == ((v, w) in edges)
        # Three marks per clock, in alternating order across each tangency.
        # Compare all directions, including nonedges and within-clock pairs.
        scale = 1000 * 16**6
        marks = []
        for v, (x, y, r) in circles.items():
            for s in (v - 10, v, v + 10):
                t = (-r if v < 3 else r) * scale + s
                marks.append((v, s, t, x * scale, y * scale))
        for (v, a, t, x, y), (w, b, u, p, q) in permutations(marks, 2):
            gap = (u-t)**2 - (x-p)**2 - (y-q)**2
            assert gap != 0
            assert (u > t and gap > 0) == (a < b and (v == w or (v, w) in edges))
    assert count == 328, count
    print(f"Forest transfer: {count} labelled forests on 3 + 3 vertices, 18 marks each")


def check_digits():
    # A finite prefix of the stationary construction with n = 3, on a line.
    # Each alphabet occurs at the levels with a given 2-adic valuation.
    def alphabet(j):
        k = (j & -j).bit_length() - 1
        return (0, F(1, k+2), 1)
    steps = [F(1)]
    for j in range(1, 32):
        a, b, c = alphabet(j)
        steps.append(steps[-1] * min(b-a, c-b) / 300)
    for offset in (2, 4, 8, 16):
        for j in range(1, offset):
            assert alphabet(offset+j) == alphabet(j)
            assert steps[offset+j-1] == steps[offset] * steps[j-1]
    points = sorted(sum(w*f for w, f in zip(steps, digits))
                    for digits in product(*(alphabet(j) for j in range(1, 4))))
    count = 0
    for a, b, c, d in combinations(points, 4):
        assert d-a > 6 * min(b-a, c-b, d-c)
        count += 1
    print(f"Zoom at rest: repeated prefixes, {count} four-point configurations exclude a row")


def halve_walks(k, ab, ac, bc):
    """Check the two tight walks and their required subdivisions as strict bounds.

    A reach gives a lower bound on the next time. A miss gives an upper bound.
    Only the designated trips are subdivided, testing the necessary inequality
    in the proof rather than all the extra comparisons of a completed history.
    """
    bounds = []
    for side, distance in enumerate((ac, bc)):
        start = (side, 0)
        for i in range(k):
            middle = (side, i, "B")
            end = (side, i+1)
            bounds += [(start, middle, ab, 1), (middle, end, ab, 1)]
            via = [start, (side, i, "C1"), (side, i, "A"), (side, i, "C2"), end]
            bounds.extend((a, b, distance, 1) for a, b in zip(via, via[1:]))
            start = end
        misses = [(side, 0)] + [(side, i, "miss") for i in range(2*k+1)] + [end]
        bounds.extend((b, a, -ab, 1) for a, b in zip(misses, misses[1:]))
    nodes = {v for a, b, _, _ in bounds for v in (a, b)}
    return solve(nodes, bounds) is not None


def check_halve():
    count = 0
    for k in (1, 2, 3, 5, 8):
        ab = 2*k
        for ac, bc in product(range(ab+1), repeat=2):
            if ac + bc < ab:
                continue
            possible = halve_walks(k, ab, ac, bc)
            assert possible == (4*k * max(ac, bc) < 2*(k+1)*ab)
            assert possible == (ac == bc == k)
            count += 1
    print(f"Halve: {count} integral triangles, exactly the midpoint survives on these grids")


def check_averages():
    """Compare midpoint recursion and the quadratic form for all four-leaf averages."""
    from itertools import combinations_with_replacement
    points = [(0, 0, 0), (3, 4, 0), (1, 2, 5), (0, -2, 1)]
    leaves = range(len(points))
    def squared(a, b):
        return sum((x-y)**2 for x, y in zip(a, b))
    dist = {(i, j): F(squared(points[i], points[j])) for i, j in product(leaves, repeat=2)}
    def midpoint(i, j):
        k = len(points)
        for v in range(k):
            dist[k, v] = dist[v, k] = (dist[i, v] + dist[j, v])/2 - dist[i, j]/4
        dist[k, k] = F(0)
        points.append(tuple(F(x+y)/2 for x, y in zip(points[i], points[j])))
        return k
    means = {}
    for a in combinations_with_replacement(leaves, 4):
        means[a] = midpoint(midpoint(*a[:2]), midpoint(*a[2:]))
    for a, b in product(means, repeat=2):
        z = [a.count(i)-b.count(i) for i in leaves]
        form = -sum(z[i]*dist[i, j]*z[j] for i, j in product(leaves, repeat=2))/32
        u, v = means[a], means[b]
        assert form == dist[u, v] == squared(points[u], points[v])
    print(f"Four chains: {len(means)**2} pairs of dyadic averages agree exactly")


def check_echoes():
    # Work in quarter units of time and length.
    marks = []
    for i in range(32):
        t = 40*i
        c = 4 if i % 2 == 0 else 12
        if i:
            assert 3 * abs(c - prev) == 40 - 16
        prev = c
        fast, slow = sorted([8, c])
        e, f = (t, 0), (t + fast + slow, 0)
        b, z = (t + fast + 1, fast), (t + slow - 1, slow)
        assert t < b[0] < z[0] < t + 16
        assert (c == fast) == (i % 2 == 0)
        def reaches(a, b):
            return b[0] - a[0] > abs(b[1] - a[1])
        assert reaches(e, b) and reaches(b, f)
        assert not reaches(e, z) and not reaches(z, f)
        marks.extend([e, b, z, f])
    assert all(abs(t-u) != abs(x-y) for (t, x), (u, y) in combinations(marks, 2))
    print(f"Zoom in motion: 32 alternating flashes, {len(marks)} marks, no ties")


if __name__ == "__main__":
    check_reverse()
    check_between()
    check_forests()
    check_digits()
    check_halve()
    check_averages()
    check_echoes()
