#!/usr/bin/env python3
"""Finite exact checks for ANYTIME.md and SPREAD.md. No floating point clocks."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from random import Random


zero = (0, 0, 0)


def det(p, q):
    return p[0]*q[1] - p[1]*q[0]


def mul(p, q):
    return (p[0]+q[0], p[1]+q[1], p[2]+q[2]+det(p, q))


def inv(p):
    return tuple(-v for v in p)


def shift(p, k):
    return mul(p, (0, 0, k))


def midpoint(a, b):
    return tuple(F(x+y, 2) for x, y in zip(a, b))


def check_group():
    rng = Random(12)
    def mark():
        return tuple(F(rng.randint(-30, 30), rng.randint(1, 9)) for _ in range(3))
    for _ in range(500):
        p, q, t = mark(), mark(), mark()
        assert mul(p, inv(p)) == zero
        assert mul(mul(p, q), t) == mul(p, mul(q, t))
        assert (p < q) == (mul(t, p) < mul(t, q)) == (mul(p, t) < mul(q, t))
        assert mul(mul(q, inv(p)), p) == q
        a, b = F(rng.randint(1, 10), 5), rng.randint(-3, 3)
        def scale(g):
            x, y, z = g
            return (a*x, a*y+b*x, a*a*z)
        assert scale(mul(p, q)) == mul(scale(p), scale(q))
        assert (scale(p) < scale(q)) == (p < q)
    print("Clock translations, order and scaling: 500 exact triples")


def line(p, q):
    sign = (p[0] < q[0]) - (p[0] > q[0])
    return (abs(q[0]-p[0]), sign*(q[1]-p[1]), -det(p, q))


def echo(f, p, q):
    return mul(f(p, q), f(q, p))


def check_line():
    sites = [(x, x*x-2*x+3) for x in range(-4, 5)]
    for p, q, s in product(sites, repeat=3):
        assert line(p, s) <= mul(line(p, q), line(q, s))
    for p, q in permutations(sites, 2):
        # Solve for the two arrivals by equality of the two null coordinates.
        def match(sign):
            a, b = [(sign*x, sign*v, 0) for x, v in (p, q)]
            return mul(inv(a), b)
        assert max(match(1), match(-1)) == line(p, q)
        m = midpoint(p, q)
        h = echo(line, p, m)
        assert mul(h, h) == echo(line, p, q)
        assert mul(line(p, m), line(m, q)) == line(p, q)
    # Fit every ordered pair to every other pair, including reflections.
    for (p, q), (r, s) in product(permutations(sites, 2), repeat=2):
        a = F(s[0]-r[0], q[0]-p[0])
        b = F(s[1]-r[1]-a*(q[1]-p[1]), q[0]-p[0])
        c, e = r[0]-a*p[0], r[1]-a*p[1]-b*p[0]
        def fit(t):
            return a*t[0]+c, a*t[1]+b*t[0]+e
        assert fit(p) == r and fit(q) == s
        u, v, z = line(p, q)
        assert line(r, s) == (abs(a)*u, abs(a)*v+(b if a > 0 else -b)*u,
                              a*a*z-det((c, e), s)+det((c, e), r))
    print("Line: 729 relay triples, both null coordinates and 5,184 pair fits")


def squared_distance(p, q):
    return sum((x-y)**2 for x, y in zip(p, q))


# Coordinates, auxiliary vectors and lengths for the triangle of ANYTIME.md.
pos = {'A': (0, 0), 'y': (3, 0), 'x': (0, 4)}
vec = {'A': (0, 0), 'y': (0, 0), 'x': (0, -5)}
length = {frozenset('Ay'): 3, frozenset('Ax'): 4, frozenset('xy'): 5}


def leg(i, j):
    if i == j:
        return zero
    r = length[frozenset([i, j])]
    assert r*r == squared_distance(pos[i], pos[j])
    u = sum((pos[i][k]-pos[j][k])*(vec[i][k]-vec[j][k]) for k in range(2))
    return r, F(u, r), 0


def route(path):
    t = zero
    for p, q in zip(path, path[1:]):
        t = mul(t, leg(p, q))
    return t


def check_program():
    for i, j, k in product(pos, repeat=3):
        assert leg(i, k) <= mul(leg(i, j), leg(j, k))
    left, right = route("AyxA"), route("AxyA")
    assert left == (12, -9, -36) and right == (12, -9, 36)
    a, w = leg("A", "y"), mul(left, inv(leg("y", "A")))
    threads = [
        ("A", [("Wx1", zero), ("Wy1", shift(zero, 1)),
               ("Rx2", shift(left, 4)), ("Ry1", shift(left, 5))]),
        ("y", [("Ry1", shift(a, 2)), ("Wx2", shift(a, 3)), ("Wy2", shift(w, 6))]),
        ("y", [("Ry2", shift(w, 7)), ("Rx0", shift(w, 8))]),
    ]
    writes = {'x': [], 'y': []}
    for i, ops in threads:
        assert all(t < u for (_, t), (_, u) in zip(ops, ops[1:]))
        for (kind, cell, val), t in ops:
            if kind == "W":
                writes[cell].append((mul(t, leg(i, cell)), val))
    for entries in writes.values():
        assert entries[0][0] < entries[1][0]
    for i, ops in threads:
        own = {}
        for (kind, cell, val), t in ops:
            if kind == "W":
                own[cell] = (mul(t, leg(i, cell)), val)
                continue
            arrivals = [(mul(s, leg(cell, i)), v) for s, v in writes[cell]]
            assert all(s != t for s, _ in arrivals)
            seen = [v for s, v in arrivals if s < t]
            answer = seen[-1] if seen else '0'
            if cell in own and mul(own[cell][0], leg(cell, i)) > t:
                answer = own[cell][1]
            assert answer == val
    print("Nine operations: all reads and landing orders replay, loop difference 72")


def check_swapped():
    # A common start and end. One route consists of reaches and the other of misses.
    fast, slow = "AyAxA", "AxAyA"
    assert route(fast) == (14, -10, -60)
    assert route(slow) == (14, -10, 60)
    marks = set()
    for path, gap in ((fast, 15), (slow, -15)):
        t = zero
        marks.add((path[0], t))
        for i, j in zip(path, path[1:]):
            arrival = mul(t, leg(i, j))
            t = shift(arrival, gap)
            assert (arrival < t) == (gap > 0)
            marks.add((j, t))
        assert t == (14, -10, 0)
    assert len(marks) == 8
    assert all(mul(s, leg(i, j)) != t for (i, s), (j, t) in permutations(marks, 2))
    # Product on the cycle, forward over reaches then backward over misses.
    cycle = mul(route(fast), inv(route(slow)))
    assert cycle == (0, 0, -120)
    for n in (1, 2, 7, 100, 10**6):
        power = (0, 0, n*cycle[2])
        assert mul(power, route("AyA")) > zero
    print("Eight marks: strict opposite routes, their cycle cannot pay for a round trip")


def check_commuting():
    # The same 3-4-5 triangle with an alternating second coordinate.
    aux = {'A': (1, 3), 'x': (2, -1), 'y': (4, 2)}
    def delay(i, j):
        return leg(i, j)[0], det(aux[i], aux[j])
    def add(p, q):
        return p[0]+q[0], p[1]+q[1]
    for i, j, k in product(pos, repeat=3):
        assert delay(i, k) <= add(delay(i, j), delay(j, k))
        h = midpoint(aux[i], aux[j])
        assert det(aux[i], h)+det(h, aux[j]) == det(aux[i], aux[j])
        assert add(delay(i, j), delay(j, i)) == (2*leg(i, j)[0], 0)
    def around(i, j, k):
        return add(delay(i, j), add(delay(j, k), delay(k, i)))
    left, right = around('A', 'x', 'y'), around('A', 'y', 'x')
    assert left[0] == right[0] and left[1] == -right[1] != 0
    print("Commuting variant: equal first coordinates, opposite directed loop corrections")


def check_spread():
    # Directed delays with triangle inequality. Cover every round trip by shifting
    # all marks in increments of 7/29. Check both choices at the two ends.
    delay = [[0, 2, 3], [3, 0, 2], [2, 3, 0]]
    marks = [(0, 0), (0, 10), (1, 1), (1, 11), (2, 5), (2, 15)]
    step, n = F(7, 29), 21
    for (i, t), (j, u) in permutations(marks, 2):
        gap = u-t-delay[i][j]
        assert gap
        for k in range(n):
            for a, b in product((k, k+1), repeat=2):
                assert (u+b*step-t-a*step-delay[i][j])*gap > 0
    for i, t in marks:
        for j in range(3):
            assert t+delay[i][j] < t+n*step-delay[j][i]
    print("Spread: all comparisons across 21 consecutive shifts and all return windows")


def check_stages():
    # Each stage uses its own full stationary clock. Between stages every
    # earlier mark reaches every later mark, so only the stage of a send
    # can affect the sign of a comparison of immediate echoes.
    stages = [(0, 1, 2), (0, 2, 1)]
    def signs(a, b, c):
        return [abs(x[b]-x[a]) - abs(x[c]-x[a]) for x in stages]
    assert signs(0, 1, 2) == [-1, 1]
    for a, b, c in product(range(3), repeat=3):
        pair = signs(a, b, c)
        for i, j, k in product(range(2), repeat=3):
            if i <= j <= k:
                assert not (pair[i] < 0 < pair[j] and pair[k] < 0)
    print("Two stages: one echo-order switch is possible, two are impossible")


def check_crowd():
    # Two orthogonal regular simplices, using centred coordinate vectors.
    def simplex(k):
        # Multiply lengths by sqrt(2), so all coordinates are rational.
        return [tuple(int(i == j)-F(1, k) for j in range(k)) for i in range(k)]
    for d in range(1, 16):
        a = (d+2)//2
        b = d+2-a
        points = [p+(0,)*b for p in simplex(a)] + [(0,)*a+p for p in simplex(b)]
        sq = [squared_distance(p, q) for p, q in combinations(points, 2)]
        assert max(sq) == 2 and min(sq) == 2-F(1, a)-F(1, b)
        if d == 3:
            assert F(5, 4)**2 < max(sq)/min(sq) == F(12, 7) < F(4, 3)**2
    print("Crowds: exact extremal configurations in dimensions 1 to 15")


if __name__ == "__main__":
    check_group()
    check_line()
    check_program()
    check_swapped()
    check_commuting()
    check_spread()
    check_stages()
    check_crowd()
