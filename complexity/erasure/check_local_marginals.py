"""ER74–76. Exact parity, potential and schedule checks using integer scales."""
from collections import Counter
from itertools import combinations, product
from math import prod
from random import Random


def parities(w):
    return [(prod(x),) + tuple(prod(x)*y for y in x)
            for x in product((-1, 1), repeat=w)]


def classify(w):
    cube = list(product((-1, 1), repeat=w))
    rows = parities(w)
    directions = {tuple(s*f[i] for f in rows) for s in (-1, 1) for i in range(w+1)}
    found = set()
    for half in combinations(range(2**w), 2**(w-1)):
        for coords in combinations(range(w), w-2):
            marginal = Counter(tuple(cube[a][i] for i in coords) for a in half)
            if set(marginal.values()) != {2}:
                break
        else:
            found.add(tuple(1 if a in half else -1 for a in range(2**w)))
    assert found == directions
    for size in range(1, w+2):
        for indices in combinations(range(w+1), size):
            dependent = all(prod(f[i] for i in indices) == 1 for f in rows)
            assert dependent == (indices == tuple(range(w % 2, w+1)))


def v(z, limit):
    return sum(max(limit-i, 0)*x for i, x in enumerate(sorted(map(abs, z), reverse=True)))


def twice_bias_scaled(rows, a, b):
    diff = [x-y for x, y in zip(a, b)]
    return sum(abs(sum(d*f for d, f in zip(diff, row))) for row in rows)


def check_step(rows, a, b, limit):
    # Coordinates are integers. The vectors ab and all potentials on it
    # have twice the scale of the midpoint to avoid rounding half integers.
    ab = [x+y for x, y in zip(a, b)]
    score = twice_bias_scaled(rows, a, b)
    d = len(a)
    if (d-1) % 2 == 0 or not all(a):
        assert score <= len(rows)*(2*v(a, d-1)-v(ab, d-1))
    if (d-1) % 2 == 1 and all(a):
        def block(z):
            return abs(z[0])+v(z[1:], d-2)
        assert block(a) <= v(a, d-1)
        assert score <= len(rows)*(2*block(a)-block(ab))
    threshold = max(1, (sum(map(abs, a))+limit-1)//limit)

    def clip(u):
        return max(-threshold, min(threshold, u))

    def excess(z, scale):
        return [x-max(-threshold*scale, min(threshold*scale, x)) for x in z]

    def energy(z, scale):
        return sum(x*x-y*y for x, y in zip(z, excess(z, scale)))

    aa, bb = excess(a, 1), excess(b, 1)
    high = twice_bias_scaled(rows, aa, bb)
    assert high <= len(rows)*(2*v(aa, limit)-v(excess(ab, 2), limit))
    low = sum((clip(x)-clip(y))**2 for x, y in zip(a, b))
    assert low <= 4*energy(a, 1)-energy(ab, 2)
    assert max(0, score-high)**2 <= len(rows)**2 * low


def check_potentials():
    count = 0
    rng = Random(75)
    for w in range(2, 8):
        rows = parities(w)
        d = w+1
        for sample in range(500):
            a = [rng.randint(-5, 5) for _ in range(d)]
            if sample % 3 == 0:
                a[0] = 0
            b = a.copy()
            rng.shuffle(b)
            if all(a) and w % 2:
                i = b.index(a[0])
                b[i], b[0] = b[0], b[i]
            signs = [rng.choice((-1, 1)) for _ in range(d)]
            if all(a):
                signs[-1] = prod(signs[w % 2:-1])
            b = [x*s for x, s in zip(b, signs)]
            check_step(rows, a, b, rng.randint(1, d))
            count += 1
        if w <= 4:
            # Exhaust the level-vector inequality at each support size.
            for k in range(d+1):
                a = [1]*k+[0]*(d-k)
                for support in combinations(range(d), k):
                    for signs in product((-1, 1), repeat=k):
                        if k == d and prod(signs[w % 2:]) != 1:
                            continue
                        b = [0]*d
                        for i, s in zip(support, signs):
                            b[i] = s
                        check_step(rows, a, b, max(1, k))
                        count += 1
    return count


def schedule(w, positions):
    # In the independent parity basis the last operation negates the last
    # direction and every other operation swaps adjacent directions.
    basis = [row[:-1] for row in parities(w)]
    assert len(set(basis)) == len(basis)
    p = [1]+[0]*(w-1)
    total = 1
    for i in positions:
        q = p.copy()
        if i+1 < w:
            q[i], q[i+1] = p[i+1], p[i]
        else:
            q[i] = -p[i]
        ab = [x+y for x, y in zip(p, q)]
        gain = 2*v(p, w)-v(ab, w)
        assert gain == p[i]-q[i]
        assert len(basis)*gain == twice_bias_scaled(basis, p, q)
        assert all(x >= y for x, y in zip(ab, ab[1:]+[0]))
        assert sum(ab) <= 2*total
        p, total = ab, 2*total


def local_updates(w):
    for x in product((-1, 1), repeat=w):
        def omissions(y):
            return [prod(y)*z for z in y[:-1]]
        for i in range(w-1):
            y = list(x)
            expected = omissions(x)
            if i+1 < w-1:
                y[i], y[i+1] = y[i+1], y[i]
                expected[i], expected[i+1] = expected[i+1], expected[i]
            else:
                y[i] *= -1
                y[-1] *= -1
                expected[i] *= -1
            assert omissions(y) == expected


def schedule_drift(w):
    weights = list(range(w, 0, -1))
    u = [sum(weights)]
    for i in range(w-1, 0, -1):
        u.insert(0, u[0]+2*sum(weights[:i]))
    assert u[0] <= 2*w**3
    # The drift equation is linear, so test each vertex of the ordered cone.
    for k in range(1, w+1):
        p = [1]*k+[0]*(w-k)
        drop = sum((x-y)*(a-b) for x, y, a, b in zip(u, u[1:], p, p[1:]))
        drop += 2*u[-1]*p[-1]
        assert drop == 2*v(p, w)


if __name__ == "__main__":
    for w in range(2, 5):
        classify(w)
    print("ER74: classified all half-cube supports at widths 2 through 4")
    print("ER75:", check_potentials(), "signed updates with rank and clipping bounds")
    for w in range(1, 51):
        schedule_drift(w)
    for w in range(2, 10):
        local_updates(w)
    count = 0
    for w in range(2, 6):
        for seq in product(range(w), repeat=4):
            schedule(w, seq)
            count += 1
    print("ER76:", count, "schedules, two-bit updates through width 9, drift through 50")
