"""The shortest known tests for the shape of space, and the lower bound. See MINIMAL.md.

.venv/bin/python -B observation/physical-memory/minimal_check.py [--full]
(about half a minute, mostly compiling; --full adds size eleven and the test of the reductions,
about four minutes on three cores)

A token Wx3 writes 3 to register x and Rx3 reads 3 there. The initial value is 0. Every write to a
register has its own value. A1 is the first operation of thread A.
"""
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import acos, cos, radians, sin
from pathlib import Path

from ladder_check import simulate

# ---------------------------------------------------------------- the four tests

CURVATURE = [
    'Wy1 Wx1 Rx2 Wx3 Ry2 Wy3 Rz0',
    'Wz2 Rx1 Wx2 Rx3 Rz3 Ry0',
    'Wz1 Rx0 Wy2 Rx1 Rz2 Wz3',
]
CURVATURE_LOOPS = {
    'Ax Cx Cz Bz < Ay By': 'A1 A2 C4 C6 B5 B6',
    'Ax Ax Ax Bx Bx Bx < Ay By': 'A1 A2 B2 B3 A3 A4 B4 B6',
    'Ay Cy < Az Cz': 'A5 A7 C1 C3',
    'Ay Bz Cz Cz < Az By': 'A5 A7 C5 C6 B5 B6',
}
# Longitude and latitude in degrees on the round sphere: A, B, C, x, y, z.
SPHERE = [(18, 70), (160, 25), (61, -34), (30, 72), (-20, -25), (139, -50)]

SPHERICAL = [
    'Rz1 Wz2 Ry2 Rz3 Rx1',
    'Rz3 Rx0 Rx3 Ry0',
    'Wy1 Wx1 Wx2 Wz1',
    'Rz1 Wz3 Rx1 Wx3 Wy2',
]
SPHERICAL_LOOPS = {
    'Cz Dz < Cx Dx': 'C3 C4 D1 D3',
    'Bx Cz Dx Dz < By Cy': 'B3 B4 C1 C4 D1 D4',
    'Bx Cx Dx Dx < By Cy': 'B3 B4 C1 C2 D3 D4',
    'Ay Bz Cz Dx Dy Dz Dz < Ax Bx Cx': 'A3 A5 C3 C4 D1 D2 B1 B2 D3 D5',
    'Az Az Bz Cz Dx Dx < By Cy': 'A1 A2 B1 B2 D3 D4 B3 B4 C1 C4',
    'Bz Cz Dz Dz < Bx Cx': 'B1 B2 C2 C4 D1 D2',
    'Bz Cz Dx Dx Dz Dz < By Cy': 'B1 B2 D3 D4 B3 B4 C1 C4 D1 D2',
    'Ay Cz Dy Dz < Ax Cx': 'A3 A5 C3 C4 D1 D5',
    'Az Az Bz Cz < Bx Cx': 'A1 A2 B1 B2 C2 C4',
    'Ay Dy < Ax Dx': 'A3 A5 D4 D5',
    'Ay Bx Cx Dx Dy < Ax By Cy': 'A3 A5 B3 B4 C1 C2 D3 D5',
    'Ay Bx Cz Dx Dx Dy Dz < Ax By Cy': 'A3 A5 C3 C4 D1 D4 B3 B4 C1 C2 D3 D5',
    'Ay Bx < Ax By': 'A3 A5 B3 B4',
    'Ay Az Az Cz Dy < Ax Cx Dz': 'A1 A2 D2 D5 A3 A5 C3 C4',
    'Ay Bz Cz Dx Dx Dz Dz < Ax By Cx': 'A3 A5 C3 C4 D1 D2 B1 B2 D3 D4 B3 B4',
    'Az Az Cz < Cx Dx Dz': 'A1 A2 D2 D3 C3 C4',
    'Az Az Bx Cz Dx < By Cy Dz': 'A1 A2 D2 D4 B3 B4 C1 C4',
    'Ay Az Az Bz Cz Dx Dy < Ax Bx Cx': 'A1 A2 B1 B2 D3 D5 A3 A5 C3 C4',
    'Ay Az Az Bz Cz Dx Dy < Ax By Cy': 'A1 A2 B1 B2 D3 D5 A3 A5 B3 B4 C1 C4',
    'Az Az Az Cz < Ax Cx': 'A1 A2 A4 A5 C3 C4',
}
SPHERICAL_PRODUCTS = [
    (0, 'CDx', 1), (1, 'ADx', 3), (2, 3, 4), (2, 4, 4), (2, 'BDx', 3), (2, 'BzD', 3), (2, 'CxD', 4),
    (2, 'Czy', 2), (2, 'yDz', 2), (5, 3, 4), (5, 'AzB', 4), (5, 'ADx', 6), (5, 'CDy', 2), (5, 'CzD', 7),
    (6, 'BAy', 4), (6, 'CDx', 2), (7, 8, 1), (9, 10, 1), (9, 'BAy', 4), (9, 'ADx', 2), (11, 3, 3),
    (10, 'AzB', 4), (10, 'CDy', 2), (10, 'CzD', 3), (12, 'CzD', 2), (3, 13, 7), (3, 'AyD', 7),
    (14, 'CDx', 2), (15, 'BDx', 3), (15, 'BzD', 3), (15, 'CDy', 2), (15, 'CzD', 3), (16, 'ADx', 1),
    (17, 'ADx', 5), (17, 'CDx', 1), (17, 'CDy', 2), (17, 'CzD', 5), (18, 'CDx', 3), (19, 'AyD', 4),
    ('BAx', 'ADx', 2), ('AxB', 'ADx', 2), ('ADz', 'Bzy', 4), ('DAz', 'Czy', 4),
]
SPHERICAL_PTOLEMY = [('AyDz', 8)]  # Ay.Dz + yD.zA - AD.yz
# Longitude and latitude in degrees: A, B, C, D, x, y, z. B and C sit together.
SPHERICAL_POINTS = [(-16, 89), (90, 21), (90, 21), (60, -71), (164, -89), (318, -20), (87, 9)]

RING = [
    'Wx1 Wz5 Wy1 Ry2 Wx2 Rx3 Ry2',
    'Rz1 Wz3 Ry2 Rx0 Rz4 Rz5',
    'Wy2 Wy3 Wz1 Rx1 Wz2 Wx3 Wz4',
]
RING_LOOPS = {
    'Ay By Cx Cz < Az Bx': 'A2 A3 B3 B4 C4 C5',
    'Ax Ax Ay Bz Cx Cz Cz < Az Bx Cy': 'A2 A3 A4 A5 A6 A7 C2 C3 B1 B4 C4 C5',
    'Ax Bz Cx Cx Cz Cz < Az Bx Cy Cy': 'A2 A3 C1 C3 B1 B4 C4 C6 A6 A7 C2 C5',
    'Ax Bz Bz Cx Cz < Az Cy Cy': 'A2 A3 C1 C6 A6 A7 C2 C3 B1 B2',
    'Ax By Bz Bz Cx Cx Cz < Az Bx Cy': 'A2 A3 B3 B4 C4 C6 A6 A7 C2 C3 B1 B2',
    'Ax Bz Cx Cx Cz < Ay Bx Cy': 'A6 A7 C2 C3 B1 B4 C4 C6',
    'Ax Ax Ay Bz Bz Cz < Az Cy': 'A2 A3 A4 A5 A6 A7 C2 C3 B1 B2',
    'Ax Ay Bz Cz < Bx Cy': 'A1 A3 A4 A5 A6 A7 C2 C3 B1 B4',
}
# Products (i, j, c) of two slacks and quadrilaterals (abcd, c). A number is a loop above: its right
# side minus its left side. 'AyB' is Ay + yB - AB. A quadrilateral is Lemma 1 for a, b, c, d.
RING_PRODUCTS = [
    (0, 1, 1), (0, 'AyB', 1), (0, 'ABz', 1), (0, 'Bxz', 1), (2, 'xCz', 1), (3, 'Bzx', 1), (4, 'xAz', 1),
    (5, 6, 1), (5, 'AyB', 1), (5, 'ABz', 1), (5, 'Axz', 1), (7, 'AxC', 1), (7, 'ACz', 1),
]
RING_QUADRILATERALS = [('AyBx', 1), ('AxzB', 1), ('ByxC', 1), ('BxCz', 1)]
EIGHT_RING = [0, 3, 5, 7, 1, 4]  # corners of a ring with eight unit edges

ORDERED = [  # the values number the landings
    'Wy3 Wz1 Rz2 Wz4 Wx4',
    'Wx2 Wx5 Wy1 Rz1 Wz3',
    'Wz2 Wx1 Rx2 Wx3 Ry1 Wy2',
]
ORDERED_LOOPS = {
    'Ax By Bz Bz Cy Cy < Ay Bx': 'A1 A2 B4 B5 A4 A5 B2 B3 C5 C6',
    'Az By Cx Cx Cx Cy Cy < Ay Bx Cz': 'A1 A2 C1 C2 C3 C4 B2 B3 C5 C6',
    'Ax Az Az By Cy Cy < Ay Bx': 'A1 A2 A3 A5 B2 B3 C5 C6',
    'Az Cx Cx Cy < Ay Cz': 'A1 A2 C1 C2 C3 C6',
    'Ax Az Az By Cx Cy Cy < Ay Bx Bx Bz Cz': 'A1 A2 A3 A5 B2 B4 C1 C2 B1 B3 C5 C6',
    'Ax Bz < Az Bx': 'A4 A5 B2 B5',
    'Ax Az < Bx Bz': 'A3 A5 B2 B4',
}
ORDERED_PRODUCTS = [
    (0, 0, 1), (0, 1, 1), (0, 'ABz', 1), (0, 'AzB', 1), (0, 'AyC', 1), (0, 'ACz', 1), (0, 'Cyz', 1),
    (1, 2, 2), (1, 'ABy', 2), (3, 'xAz', 2), (3, 'Bzx', 2), (3, 'xCy', 3), (3, 'Cyx', 3), (4, 'AzB', 1),
    (2, 'Axy', 1), (2, 'Byx', 2), (2, 'yBz', 1), (2, 'xCy', 3), (5, 'Axy', 1), (5, 'yBz', 1),
    (5, 'xCy', 2), (6, 'Axy', 1), (6, 'xCy', 2), (6, 'Cyz', 1), ('BAx', 'xCy', 2), ('BAy', 'ByC', 1),
    ('BAy', 'CBz', 1), ('AzB', 'xAy', 1), ('AzB', 'Cyx', 1),
]
ORDERED_QUADRILATERALS = [('ABCx', 1), ('AByx', 1), ('AxyC', 1), ('BxCy', 1)]
ORDERED_RING = [0, 4, 7, 10, 6, 2]  # corners of a ring with twelve unit edges

# ---------------------------------------------------------------- programs, landing orders, loops

def parse(rows):
    return [[(op[0], op[1], int(op[2:])) for op in row.split()] for row in rows]


def operations(threads):
    return {f'{"ABCDE"[i]}{k + 1}': (i, k, *op) for i, ops in enumerate(threads) for k, op in enumerate(ops)}


def landing_orders(threads):
    """Every order of the writes to each register that agrees with the returned values."""
    result = []
    for reg in 'xyz':
        writes = [v for ops in threads for kind, r, v in ops if kind == 'W' and r == reg]
        assert len(set(writes)) == len(writes)
        good = []
        for order in permutations(writes):
            rank = {0: 0, **{v: i + 1 for i, v in enumerate(order)}}
            # In one thread the register only moves forward, and a write moves it.
            good += [order] if all(
                rank[a[2]] < rank[b[2]] or (b[0] == 'R' and rank[a[2]] == rank[b[2]])
                for ops in threads for a, b in combinations([op for op in ops if op[1] == reg], 2)) else []
        result.append(good)
    return [dict(zip('xyz', orders)) for orders in product(*result)]


def register_edges(threads, orders):
    """Pairs (a, b) at one register with b's effective time after a's: landings, reads of another
    thread's write, and reads that miss a write. Closed under composition."""
    ops = operations(threads)
    rank = {(reg, v): i for reg, order in orders.items() for i, v in enumerate((0, *order))}
    edges = {(a, b) for a, (i, _, ka, r, v) in ops.items() for b, (j, _, kb, s, w) in ops.items() if r == s and (
        (kb == 'W' and rank[r, v] < rank[r, w]) or (ka == 'W' and kb == 'R' and v == w and i != j))}
    for c in ops:
        edges |= {(a, b) for a, x in edges if x == c for y, b in edges if y == c}
    return edges


def loop_sum(threads, loop):
    """The loop enters threads at its even entries and leaves them at the odd ones. Its sum is the
    least extra waiting: entering costs minus the shift of the operation, leaving costs plus."""
    ops, total = operations(threads), Counter()
    for n, a in enumerate(loop):
        i, _, kind, reg, _ = ops[a]
        total['ABCDE'[i] + reg] += (1 if kind == 'W' else -1)*(1 if n % 2 else -1)
    return +total, -total


def check_loops(threads, loops, all_orders):
    ops = operations(threads)
    edges = set.intersection(*(register_edges(threads, orders) for orders in all_orders))
    for text, loop in loops.items():
        loop = loop.split()
        for a, b in zip(loop[::2], loop[1::2]):
            assert ops[a][0] == ops[b][0] and ops[a][1] < ops[b][1]
        assert all((a, b) in edges for a, b in zip(loop[1::2], loop[2::2] + loop[:1]))
        left, right = (Counter(side.split()) for side in text.split('<'))
        assert loop_sum(threads, loop) == (left, right), (text, loop_sum(threads, loop))

# ---------------------------------------------------------------- schedules and replays

def schedule(threads, orders, d, gap, zero=0):
    """Least issue times for the table d['Ax'], or None. Any ordered group will do."""
    ops = operations(threads)
    shift = {a: d['ABCDE'[i] + r] if kind == 'W' else minus(d['ABCDE'[i] + r]) for a, (i, _, kind, r, _) in ops.items()}
    waits = [(a, b, gap) for a in ops for b in ops if ops[a][0] == ops[b][0] and ops[a][1] + 1 == ops[b][1]]
    waits += [(a, b, plus(plus(shift[a], minus(shift[b])), gap)) for a, b in register_edges(threads, orders)]
    t = dict.fromkeys(ops, zero)
    for _ in range(len(ops) + 1):
        change = False
        for a, b, w in waits:
            if plus(t[a], w) > t[b]:
                t[b], change = plus(t[a], w), True
        if not change:
            return t
    return None


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b)) if isinstance(a, tuple) else a + b


def minus(a):
    return tuple(-x for x in a) if isinstance(a, tuple) else -a


def replay(threads, t, d, orders=None):
    """Simulate the registers with these issue times. Do all reads return their values?"""
    ops = operations(threads)
    names = list(ops)
    ev = [(ops[a][0], ops[a][2], ops[a][3]) for a in names]
    land = [t[a] + (1 if kind == 'W' else -1)*d['ABCDE'[i] + r] for a, (i, kind, r) in zip(names, ev)]
    result = simulate(ev, [t[a] for a in names], land)
    assert result is not None
    seen, order = result
    ok = all((0 if w is None else ops[names[w]][4]) == ops[names[r]][4] for r, w in seen.items())
    if orders is not None:
        ok = ok and all(tuple(ops[names[w]][4] for w in order[r]) == tuple(orders[r]) for r in orders)
    return ok


def table(points, distance):
    return {a + b: distance(p, q) for a, p in zip('ABCDE', points[:-3]) for b, q in zip('xyz', points[-3:])}


def ring_distance(size):
    return lambda p, q: F(min((p - q) % size, (q - p) % size))


def sphere_distance(p, q):
    (a, b), (c, e) = (map(radians, p), map(radians, q))
    return acos(max(-1, min(1, sin(b)*sin(e) + cos(b)*cos(e)*cos(a - c))))

# ---------------------------------------------------------------- polynomials in the distances

def pair(a, b):
    return min(a, b) + max(a, b)


def linear(loops, s):
    """The slack named s, as a linear form in the distances."""
    form = Counter()
    if isinstance(s, int):
        left, right = list(loops)[s].split('<')
        for side, sign in ((left, -1), (right, 1)):
            for e in side.split():
                form[e] += sign
    else:
        a, m, b = s
        for e, sign in ((pair(a, m), 1), (pair(m, b), 1), (pair(a, b), -1)):
            form[e] += sign
    return form


def times(f, g, c=1):
    out = Counter()
    for a, x in f.items():
        for b, y in g.items():
            out[pair(a, b)] += c*x*y
    return out


def quadrilateral(a, b, c, e):
    """ac^2 + be^2 <= ae^2 + bc^2 + 2 ab.ce, as right minus left."""
    out = Counter()
    for x, y, k in ((pair(a, e),)*2 + (1,), (pair(b, c),)*2 + (1,), (pair(a, b), pair(c, e), 2),
                    (pair(a, c),)*2 + (-1,), (pair(b, e),)*2 + (-1,)):
        out[pair(x, y)] += k
    return out


def ptolemy(a, b, c, e):
    """ac.be <= ab.ce + bc.ea, as right minus left, for the four sides ab, bc, ce, ea."""
    return Counter({pair(pair(a, b), pair(c, e)): 1, pair(pair(b, c), pair(e, a)): 1,
                    pair(pair(a, c), pair(b, e)): -1})


def identity(loops, products, quadrilaterals, ptolemaic=()):
    """Positive combination of products of slacks and known inequalities. It must vanish identically."""
    total = Counter()
    for i, j, c in products:
        assert c > 0
        total.update(times(linear(loops, i), linear(loops, j), c))
    known = [(quadrilateral(*q), c) for q, c in quadrilaterals] + [(ptolemy(*q), c) for q, c in ptolemaic]
    for form, c in known:
        assert c > 0
        for e, k in form.items():
            total[e] += c*k
    assert any(isinstance(i, int) for i, *_ in products)
    return not any(total.values())

# ---------------------------------------------------------------- the 19-operation proof

def short_proof():
    """3[q(2a+q) + p(2b+p)] - 2(a+b+p)(p+2q) = (p-q)(4b+p-2a-3q)."""
    a, b, p, q = ({v: 1} for v in 'abpq')
    def add(*forms):
        out = Counter()
        for c, f in forms:
            for e, x in f.items():
                out[e] += c*x
        return out
    left = add((3, times(q, add((2, a), (1, q)))), (3, times(p, add((2, b), (1, p)))),
               (-2, times(add((1, a), (1, b), (1, p)), add((1, p), (2, q)))))
    right = times(add((1, p), (-1, q)), add((4, b), (1, p), (-2, a), (-3, q)))
    return not any(add((1, left), (-1, right)).values())


def small_patch():
    """The limit figure of Theorem 1. A length is (value on the geodesic, coefficient of the squared
    height, coefficient of squared height times curvature). They are compared in this order."""
    along = {  # position on the geodesic, in the same three orders
        'y': (0, 0, 0), 'A': (1, F(1, 8), 0), 'x': (F(3, 2), 0, 0), 'B': (2, F(5, 8), F(5, 12)),
        'C': (2, F(-1, 4), F(-1, 6)), 'z': (3, 0, 0)}
    height = dict(y=0, A=1, x=1, B=1, C=0, z=0)
    d = {}
    for a, b in product('ABC', 'xyz'):
        s = plus(along[b], minus(along[a]))
        s = s if s[0] > 0 else minus(s)
        h, k, length = height[a], height[b], F(s[0])
        d[a + b] = plus(plus(s, (0, 0, 0)), (0, F((h - k)**2)/(2*length), -length*(h*h + h*k + k*k)/6))
    threads = parse(CURVATURE)
    orders, = landing_orders(threads)
    d = {e: (*map(F, v), F(0)) for e, v in d.items()}
    flat = {e: (v[0], v[1], F(0), F(0)) for e, v in d.items()}
    gap, zero = (F(0),)*3 + (F(1),), (F(0),)*4
    assert schedule(threads, orders, flat, gap, zero) is None
    return schedule(threads, orders, d, gap, zero) is not None

# ---------------------------------------------------------------- the lower bound

def search(jobs, workers=3):
    source = Path(__file__).with_name('minimal_search.cpp')
    with tempfile.TemporaryDirectory() as folder:
        binary = Path(folder)/'minimal_search'
        subprocess.run(['g++', '-O3', '-march=native', '-std=c++20', str(source), '-o', str(binary)], check=True)
        with ThreadPoolExecutor(workers) as pool:
            out = list(pool.map(lambda args: subprocess.run(
                [str(binary), *map(str, args)], check=True, capture_output=True, text=True).stdout.splitlines(), jobs))
    result = []
    for args, lines in zip(jobs, out):
        words = lines[-1].split()
        assert lines[-1].startswith(f'n {args[0]} part')
        number = {w: int(v) for w, v in zip(words, words[1:]) if v.isdigit()}
        failed = sorted(line.split(' ', 2)[2] for line in lines if line.startswith('FAIL'))
        assert number['uncertified'] == 0 and number['failures'] == len(failed)
        result.append((args, number['layouts'], number['cases'], failed))
    return result


def main():
    full = '--full' in sys.argv[1:]
    # Theorem 1: nineteen operations.
    threads = parse(CURVATURE)
    orders = landing_orders(threads)
    assert sum(map(len, threads)) == 19 and len(orders) == 1
    check_loops(threads, CURVATURE_LOOPS, orders)
    assert short_proof() and small_patch()
    d = table(SPHERE, sphere_distance)
    t = schedule(threads, orders[0], d, .05)
    assert replay(threads, t, d) and min(d.values()) > .05
    print('19 operations: loops forced by the values, proof, sphere and small patch: ok')
    # Theorem 2: eighteen operations on the sphere.
    threads = parse(SPHERICAL)
    orders = landing_orders(threads)
    assert sum(map(len, threads)) == 18
    check_loops(threads, SPHERICAL_LOOPS, orders)
    assert identity(SPHERICAL_LOOPS, SPHERICAL_PRODUCTS, (), SPHERICAL_PTOLEMY)
    d = table(SPHERICAL_POINTS, sphere_distance)
    times_ = [t for t in (schedule(threads, o, d, .01) for o in orders) if t]
    assert min(d.values()) > .05 and times_ and all(replay(threads, t, d) for t in times_)
    print(f'18 operations: identity for each of {len(orders)} landing orders and replay on the sphere: ok')
    # Theorem 3: twenty operations.
    threads = parse(RING)
    orders = landing_orders(threads)
    assert sum(map(len, threads)) == 20 and len(orders) == 2
    check_loops(threads, RING_LOOPS, orders)
    assert identity(RING_LOOPS, RING_PRODUCTS, RING_QUADRILATERALS)
    d = table(EIGHT_RING, ring_distance(8))
    times_ = [t for t in (schedule(threads, o, d, F(1, 20)) for o in orders) if t]
    assert min(d.values()) >= 1 and times_ and all(replay(threads, t, d) for t in times_)
    print('20 operations: identity with coefficients 1 and replay on a ring of eight: ok')
    # Theorem 4: sixteen operations with the landing orders.
    threads = parse(ORDERED)
    given = {r: tuple(range(1, 1 + sum(op[:2] == ('W', r) for ops in threads for op in ops))) for r in 'xyz'}
    assert sum(map(len, threads)) == 16 and given in landing_orders(threads)
    check_loops(threads, ORDERED_LOOPS, [given])
    assert identity(ORDERED_LOOPS, ORDERED_PRODUCTS, ORDERED_QUADRILATERALS)
    d = table(ORDERED_RING, ring_distance(12))
    assert min(d.values()) >= 1 and replay(threads, schedule(threads, given, d, F(1, 20)), d, given)
    print('16 operations with landing orders: identity and replay on a ring of twelve: ok')
    # Theorem 6: the lower bound.
    jobs = [(n,) for n in range(8, 11)] + [(n, '--line') for n in range(4, 10)]
    if full:
        jobs += [(11, p, 6) for p in range(6)] + [(9, p, 3, '--line', '--unpruned') for p in range(3)]
    results = search(jobs)
    line, unpruned = [], []
    for args, layouts, cases, failed in results:
        if '--line' not in args:
            assert not failed
        elif '--unpruned' in args:
            unpruned += failed
        else:
            assert bool(failed) == (args[0] == 9)
            line += failed
    totals = {}
    for args, layouts, cases, _ in results:
        if '--line' not in args:
            a, b = totals.get(args[0], (0, 0))
            totals[args[0]] = a + layouts, b + cases
    print('every execution that a metric space allows fits the plane:',
          ', '.join(f'n={n} ({a} layouts, {b} cases)' for n, (a, b) in totals.items()))
    print(f'the same search finds the first obstructions of the line at nine operations: {len(line)}')
    if full:
        assert sorted(unpruned) == sorted(line)
        print('and the same ones without the reductions: ok')


if __name__ == '__main__':
    main()
