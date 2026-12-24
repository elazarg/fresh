"""The shortest known tests for the shape of space, and the lower bound. See MINIMAL.md.

.venv/bin/python -B observation/physical-memory/minimal_check.py [--full]
(about half a minute, mostly compiling; --full adds size eleven and the test of the reductions,
about five minutes on three cores)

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
from math import acos, cos, isqrt, radians, sin
from pathlib import Path

import z3

from ladder_check import simulate

# ---------------------------------------------------------------- the tests

CURVATURE = [
    'Wy1 Wx1 Rx2 Wx3 Ry2 Rz0',
    'Wz2 Rx1 Wx2 Rx3 Rz3 Ry0',
    'Wz1 Wy2 Rx1 Rz2 Wz3',
]
CURVATURE_LOOPS = {
    'Ax Cx Cz Bz < Ay By': 'A1 A2 C3 C5 B5 B6',
    'Ax Ax Ax Bx Bx Bx < Ay By': 'A1 A2 B2 B3 A3 A4 B4 B6',
    'Ay Cy < Az Cz': 'A5 A6 C1 C2',
    'Ay Bz Cz Cz < Az By': 'A5 A6 C4 C5 B5 B6',
}
# Longitude and latitude in degrees on the round sphere: A, B, C, x, y, z.
SPHERE = [(18, 70), (160, 25), (61, -34), (30, 72), (-20, -25), (139, -50)]

RING = [
    'Wx1 Wz4 Wy1 Ry2 Wx2 Rx3 Ry2',
    'Rz1 Wz2 Ry2 Rx0 Rz3 Rz4',
    'Wy2 Wy3 Wz1 Rx1 Wx3 Wz3',
]
RING_LOOPS = {
    'Ay By < Ax Bx': 'A1 A3 B3 B4',
    'Ax Ay Ay Cz < Az Cx': 'A2 A3 A4 A5 C5 C6',
    'Ay By Cx Cz < Az Bx': 'A2 A3 B3 B4 C4 C6',
    'Ax Cx < Ay Cy': 'A6 A7 C2 C5',
    'Bz Cx Cz < Bx Cy Cy': 'A1 A3 C1 C5 A6 A7 C2 C3 B1 B4',
    'Ax Bz Bz Cx Cz < Az Cy Cy': 'A2 A3 C1 C5 A6 A7 C2 C3 B1 B2',
    'Ax By Bz Bz Cx Cx Cz < Az Bx Cy': 'A2 A3 B3 B4 C4 C5 A6 A7 C2 C3 B1 B2',
    'Ax Ay Bz Cz < Bx Cy': 'A1 A3 A4 A5 A6 A7 C2 C3 B1 B4',
    'Ax Bz Cx Cx Cz < Ay Bx Cy': 'A6 A7 C2 C3 B1 B4 C4 C5',
}
# Products (i, j, c) of two slacks and quadrilaterals (abcd, c). A number is a loop above: its right
# side minus its left side. 'AyB' is Ay + yB - AB. A quadrilateral is Lemma 1 for a, b, c, d.
RING_PRODUCTS = [
    (0, 1, 1), (0, 'Axz', 1), (2, 3, 1), (2, 'AxC', 1), (2, 'CAy', 1), (2, 'yBz', 1), (2, 'Czy', 1),
    (4, 'xCz', 1), (5, 'Bzx', 1), (6, 3, 1), (6, 7, 1), (6, 'xAz', 1), (1, 3, 1), (3, 'AyB', 1),
    (3, 'ABz', 1), (3, 'AxC', 1), (3, 'ACz', 1), (8, 'Axz', 1),
]
RING_QUADRILATERALS = [('AxCy', 1), ('AyzC', 1), ('ByxC', 1), ('BzCy', 1)]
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

BRANCH = [
    'Rx1 Wx4 Ry0 Wy2',
    'Wy3 Rx0 Wx2',
    'Wy1 Wx1',
    'Ry1 Wx3',
]
BRANCH_LOOPS = {
    'Dx Dy < Ax Ay': 'A2 A3 D1 D2',
    'Ax Ay < Bx By': 'A1 A4 B1 B2',
    'Ay Bx < Ax By': 'A2 A4 B1 B3',
    'Ax Cx < Ay Cy': 'A1 A3 C1 C2',
}

TRIANGLE = [  # with the final values x = y = 3, or with the reads Ry3 in A and Rx3 in B
    'Rx1 Wx3 Ry0 Wy2',
    'Ry1 Wy3 Wx2',
    'Wy1 Wx1',
]
TRIANGLE_LOOPS = {
    'Bx By < Ax Ay': 'A2 A3 B1 B3',
    'Ay Bx < Ax By': 'A2 A4 B2 B3',
    'Ax Cx < Ay Cy': 'A1 A3 C1 C2',
}

OFF_LINE = [  # final x = 3
    'Wx1 Wy1 Wx3 Wz1',
    'Rx1 Rz1 Ry0',
    'Ry1 Rx0 Wx2',
]
OFF_LINE_LOOPS = {
    'Ay Cy < Ax Cx': 'A1 A2 C1 C2',
    'Az Bz Cx Cy < Ax By': 'A3 A4 B2 B3 C1 C3',
    'Bx Cy < By Cx': 'B1 B3 C1 C2',
}
BINARY_LINE = ['Rx1 Ry0 Ry1 Rz0', 'Rz1 Ry0 Ry1 Rx0', 'Wy1 Wx1 Wz1']

FOUR_POINT = [
    'Wx1 Wy1 Rx2 Rz0 Ry2',
    'Wy2 Wx2 Rz1 Wy3',
    'Wz1 Ry3 Rx0',
]
FOUR_POINT_LOOPS = {
    'Ax By Bz Cy < Az Cx': 'A3 A4 B3 B4 C2 C3',
    'Ay Bx Bz Cy < Az Cx': 'A1 A2 B1 B2 A3 A4 B3 B4 C2 C3',
}

THIRD = [  # one writer, two readers
    'Rx2 Ry1 Rz0',
    'Rz2 Ry1 Rx0',
    'Wx1 Wz1 Wy1 Wy2 Wx2 Wz2',
]
THIRD_LOOPS = {
    'Ax Cx < Ay Cy': 'A1 A2 C4 C5',
    'Ay Cy < Az Cz': 'A2 A3 C2 C3',
    'Bz Cz < By Cy': 'B1 B2 C4 C6',
    'By Cy < Bx Cx': 'B2 B3 C1 C3',
}

TWELVE = [
    'Rx1 Ry0 Ry2 Rz1',
    'Rx1 Ry0 Rz1 Wy2',
    'Wy1 Wz1 Wz2 Wx1',
]
TWELVE_LOOPS = {
    'Ax By Bz Cx < Az Cy': 'A1 A2 C1 C2 B3 B4 A3 A4 C3 C4',
    'Ay Bx By Cx < Az Cz': 'A3 A4 C3 C4 B1 B4',
    'Ay Bx Bz Cx < Az Cy': 'A3 A4 C3 C4 B1 B2 C1 C2 B3 B4',
}

TWELVE_WRITES = [
    'Wx2 Wy2 Wz1 Wz4 Wx3 Wy3',
    'Wx4 Wz2 Wy1',
    'Wy4 Wz3 Wx1',
]
WRITE_LOOPS = {
    'Ax Bz < Az Bx': 'A4 A5 B1 B2',
    'Az By < Ay Bz': 'A2 A3 B2 B3',
    'Az Cx < Ax Cz': 'A1 A3 C2 C3',
    'Ay Cz < Az Cy': 'A4 A6 C1 C2',
}

FIFTEEN = [
    'Wx4 Wy1 Rz1 Wz2',
    'Wy3 Wx1 Wz1',
    'Rx1 Wx3 Ry1 Wz3',
    'Wz4 Wx2 Ry1 Wy2',
]
FIFTEEN_LOOPS = {
    'Ay Cy Cz Dx < Ax Dz': 'A1 A2 C3 C4 D1 D2',
    'Ay Bx Cx Cx Dy Dy < Ax By': 'A1 A2 D3 D4 B1 B2 C1 C2',
    'Ay Az Az Bz Dx Dy Dy < Ax By Dz': 'A1 A2 D3 D4 B1 B3 A3 A4 D1 D2',
}

# ---------------------------------------------------------------- programs, landing orders, loops

def parse(rows):
    return [[(op[0], op[1], int(op[2:])) for op in row.split()] for row in rows]


def operations(threads):
    return {f'{chr(65+i)}{k + 1}': (i, k, *op) for i, ops in enumerate(threads) for k, op in enumerate(ops)}


def registers(threads):
    return sorted({r for row in threads for _, r, _ in row})


def numbered(threads):
    return {r: tuple(sorted(v for row in threads for k, s, v in row if k == 'W' and s == r))
            for r in registers(threads)}


def landing_orders(threads):
    """Every order of the writes to each register that agrees with the returned values."""
    result = []
    for reg in registers(threads):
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
    return [dict(zip(registers(threads), orders)) for orders in product(*result)]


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
        total[chr(65+i) + reg] += (1 if kind == 'W' else -1)*(1 if n % 2 else -1)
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
    shift = {a: d[chr(65+i) + r] if kind == 'W' else minus(d[chr(65+i) + r]) for a, (i, _, kind, r, _) in ops.items()}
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
    land = [t[a] + (1 if kind == 'W' else -1)*d[chr(65+i) + r] for a, (i, kind, r) in zip(names, ev)]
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


def slacks(loops, d):
    return [sum(d[e]*k for e, k in linear(loops, i).items()) for i in range(len(loops))]


def planar_pairs():
    """Integer lower and upper bounds on each slack, in thousandths."""
    examples = ['11 01 00 10 00 10 01', '00 00 00 20 20 10 00', '02 20 11 01 20 02 21']
    for omitted, text in enumerate(examples):
        points = [tuple(map(int, p)) for p in text.split()]
        d = table(points, lambda p, q: isqrt(10**6 * sum((x-y)**2 for x, y in zip(p, q))))
        for i, s in enumerate(slacks(FIFTEEN_LOOPS, d)):
            error = sum(abs(k) for k in linear(FIFTEEN_LOOPS, i).values())
            assert (-s if i == omitted else s) > error


def ring_bound(loops, sums, bound=0):
    """For each order of points and antipodes, one sum of slacks is at most
    (number of terms) * bound on the unit circle. A gap contributes its length times
    the cut it induces. Its antipodal gap gives the complementary cut."""
    parts = sorted(set(''.join(e for i in range(len(loops)) for e in linear(loops, i))))
    n = len(parts)
    good = []
    for mask in range(1 << n):
        side = {a: mask >> i & 1 for i, a in enumerate(parts)}
        d = {a+b: side[a] ^ side[b] for a, b in combinations(parts, 2)}
        v = slacks(loops, d)
        # The gaps in half the circle have total length 1/2.
        good.append(sum(1 << i for i, terms in enumerate(sums)
                        if sum(v[j] for j in terms) <= 2*len(terms)*bound))
    count = 0
    for order in permutations(range(1, n)):
        if order[0] > order[-1]:  # reflection
            continue
        for mask in range(0, 1 << n, 2):  # fix the first part at zero
            common = good[mask]
            for i in order:
                mask ^= 1 << i
                common &= good[mask]
            assert common
            count += 1
    return count


def grid_excluded(loops, size):
    """No placement, even with coincidences, at vertices of the regular size-gon."""
    solver = z3.SolverFor('QF_LIA')
    p = {a: z3.Int(a) for a in 'ABCDxyz'}
    for x in p.values():
        solver.add(x >= 0, x < size)
    solver.add(p['y'] == 0, 2*p['z'] <= size)
    d = {}
    for a, b in combinations(p, 2):
        delta = z3.Abs(p[a] - p[b])
        d[a + b] = z3.If(2*delta <= size, delta, size - delta)
    solver.add(*(s > 0 for s in slacks(loops, d)))
    return solver.check() == z3.unsat


def loop_costs(threads, orders):
    """Distinct sums on simple alternating cycles. The first entry is the least entry to a thread."""
    ops = operations(threads)
    po = [(a, b) for a, (i, k, *_) in ops.items() for b, (j, l, *_) in ops.items() if i == j and k < l]
    reg = register_edges(threads, orders)

    def cycles(path):
        if path and (path[-1], path[0]) in reg:
            yield loop_sum(threads, path)
        for a, b in po:
            if a in path or b in path or (path and (a < path[0] or (path[-1], a) not in reg)):
                continue
            yield from cycles(path + [a, b])

    return {(tuple(sorted(left.elements())), tuple(sorted(right.elements())))
            for left, right in cycles([])}


def nothing_wasted(threads, orders, loops):
    """Without any one operation the landing orders no longer force all the loops. A read of a
    deleted write reads the version before it."""
    def forced(threads, orders):
        costs = loop_costs(threads, orders)
        return all(tuple(tuple(sorted(side.split())) for side in text.split('<')) in costs for text in loops)

    assert forced(threads, orders)
    for i, row in enumerate(threads):
        for k, (kind, reg, value) in enumerate(row):
            rest, left = [list(r) for r in threads], dict(orders)
            del rest[i][k]
            if kind == 'W':
                before = (0, *orders[reg])[orders[reg].index(value)]
                rest = [[(a, r, before if (a, r, v) == ('R', reg, value) else v) for a, r, v in t] for t in rest]
                left[reg] = tuple(v for v in orders[reg] if v != value)
            if forced(rest, left):
                return False
    return True


def off_ring(program, points, reg, count):
    """Move one register slightly farther from every thread. All tight loops gain."""
    threads = parse(program)
    orders = numbered(threads)
    assert orders in landing_orders(threads)
    costs = loop_costs(threads, orders)
    d = table(points, ring_distance(8))
    tight = 0
    for left, right in costs:
        gap = sum(d[e] for e in right) - sum(d[e] for e in left)
        assert gap >= 0
        if not gap:
            tight += 1
            assert not any(e[1] == reg for e in left) and any(e[1] == reg for e in right)
    assert (len(costs), tight) == count
    # A concrete branch of length 1/4. The zero-length endpoint has a weak schedule.
    assert schedule(threads, orders, d, 0) is not None
    d = {e: v + F(e[1] == reg, 4) for e, v in d.items()}
    assert replay(threads, schedule(threads, orders, d, F(1, 40)), d, orders)


def sufficient(threads, orders, loops, wait_after=None):
    """Show all loop slacks exceed the budget. For a timed test the selected
    loops must traverse the chosen gap, and a simple cycle can charge it at most once."""
    budget = 0
    if wait_after is not None:
        ops = operations(threads)
        i, k = ops[wait_after][:2]
        for text in loops.values():
            path = text.split()
            assert any(ops[a][0] == i and ops[a][1] <= k < ops[b][1]
                       for a, b in zip(path[::2], path[1::2])), text
        budget = z3.Real('budget')
    costs = loop_costs(threads, orders)
    parts = 'ABCDE'[:len(threads)] + ''.join(registers(threads))
    d = {a+b: z3.Real(a+b) for a, b in combinations(parts, 2)}
    solver = z3.SolverFor('QF_LRA')
    for a, b in combinations(parts, 2):
        solver.add(d[a+b] >= 0)
        for m in set(parts) - {a, b}:
            solver.add(d[a+b] <= d[pair(a, m)] + d[pair(m, b)])
    solver.add(budget >= 0, *(s > budget for s in slacks(loops, d)))
    solver.add(z3.Or([sum(d[e] for e in l) + budget >= sum(d[e] for e in r) for l, r in costs]))
    return len(costs), solver.check() == z3.unsat


def branch_test():
    """The same four inequalities follow from the two final values or three extra reads."""
    for extra in (False, True):
        tails = [' Ry3', ' Rx4', '', ' Rx4'] if extra else ['']*4
        threads = parse([row + tail for row, tail in zip(BRANCH, tails)])
        orders = [o for o in landing_orders(threads)
                  if extra or (o['x'][-1] == 4 and o['y'][-1] == 3)]
        assert len(orders) == (18 if extra else 12)
        check_loops(threads, BRANCH_LOOPS, orders)
        given = numbered(threads)
        assert given in orders
        if not extra:
            assert sufficient(threads, given, BRANCH_LOOPS) == (12, True)
        # Tripod with x, y and A one unit from the centre. B two units past x.
        d = dict(Ax=2, Ay=2, Bx=2, By=4, Cx=0, Cy=2, Dx=0, Dy=2)
        assert replay(threads, schedule(threads, given, d, F(1, 10)), d, given)


def triangle_test():
    """SPACES.md. Nine operations run exactly if A, x, y can form a triangle with strict inequalities."""
    for tails in ['', '', ''], [' Ry3', ' Rx3', '']:
        threads = parse([row + tail for row, tail in zip(TRIANGLE, tails)])
        orders = [o for o in landing_orders(threads) if any(tails) or o['x'][-1] == o['y'][-1] == 3]
        given = numbered(threads)
        assert len(orders) == 4 and given in orders
        check_loops(threads, TRIANGLE_LOOPS, orders)
        assert sufficient(threads, given, TRIANGLE_LOOPS, wait_after='A2') == (6, True)
        for xy, ax, ay in product(range(1, 6), repeat=3):  # B and C sit at x
            d = dict(Ax=ax, Ay=ay, Bx=0, By=xy, Cx=0, Cy=xy)
            strict = [ax+ay-xy, ax+xy-ay, ay+xy-ax]
            assert slacks(TRIANGLE_LOOPS, d) == strict
            t = schedule(threads, given, d, F(1, 20))
            assert (t is not None) == (min(strict) > 0)
            assert t is None or replay(threads, t, d, given)
    # Whatever the places, the three inequalities make A, x, y such a triangle.
    d = {a+b: z3.Real(a+b) for a, b in combinations('ABCxy', 2)}
    solver = z3.SolverFor('QF_LRA')
    for a, b, c in combinations('ABCxy', 3):
        u, v, w = d[a+b], d[a+c], d[b+c]
        solver.add(u+v >= w, u+w >= v, v+w >= u)
    solver.add(*(s > 0 for s in slacks(TRIANGLE_LOOPS, d)))
    assert solver.check() == z3.sat
    for u, v, w in permutations((d['Ax'], d['Ay'], d['xy'])):
        assert solver.check(u + v <= w) == z3.unsat


def writes_fail_on_trees(threads):
    """Three threads that only write. A tree gives a tripod of threads. As in SPACES.md, a register on
    the leg of a thread is nearer to it by twice its depth, and the rest cancels in every loop."""
    assert len(threads) == 3 and all(k == 'W' for row in threads for k, _, _ in row)
    costs = loop_costs(threads, numbered(threads))
    names = registers(threads)
    assert all(Counter(e[i] for e in left) == Counter(e[i] for e in right) for left, right in costs for i in (0, 1))
    for legs in product('ABC', repeat=len(names)):
        depth = {r: z3.Real(r) for r in names}
        solver = z3.SolverFor('QF_LRA')
        solver.add(*(s >= 0 for s in depth.values()))
        saved = {t + r: depth[r] if t == leg else 0 for t in 'ABC' for r, leg in zip(names, legs)}
        solver.add(*(sum(saved[e] for e in left) > sum(saved[e] for e in right) for left, right in costs))
        if solver.check() != z3.unsat:
            return False
    return True


def exact_distance(p, q):
    square = sum((x-y)**2 for x, y in zip(p, q))
    assert isqrt(square)**2 == square
    return isqrt(square)


def four_point_test():
    """SPACES.md. With just read values, test the tree four-point condition."""
    threads = parse(FOUR_POINT)
    assert Counter(k for row in threads for k, _, _ in row) == {'R': 6, 'W': 6}
    given = numbered(threads)
    assert landing_orders(threads) == [given]
    check_loops(threads, FOUR_POINT_LOOPS, [given])
    assert sufficient(threads, given, FOUR_POINT_LOOPS, wait_after='A3') == (11, True)

    # The two slacks are bounded by the four-point gaps on A,B,C,x.
    # Both bounds are attained simultaneously at y=C and z=B.
    d = {a+b: z3.Real(a+b) for a, b in combinations('ABCxyz', 2)}
    gaps = [d['AB'] + d['Cx'] - d[u] - d[v] for u, v in [('Ax', 'BC'), ('AC', 'Bx')]]
    moved = {**d, 'Ay': d['AC'], 'By': d['BC'], 'Cy': 0, 'Az': d['AB'], 'Bz': 0, 'Cz': d['BC']}
    via_z = d['AB'] + d['Bz'] - d['Az']
    for i, (a, b) in enumerate(('BC', 'AC')):
        loss = via_z + d[a+'y'] + d[b+'y'] - d[a+b]
        assert z3.is_true(z3.simplify(slacks(FOUR_POINT_LOOPS, d)[i] + loss == gaps[i]))
        assert z3.is_true(z3.simplify(slacks(FOUR_POINT_LOOPS, moved)[i] == gaps[i]))
    # Replay on a circle at quarter turns. Each pair of opposite points contributes two.
    d = table([0, 2, 1, 3, 1, 2], ring_distance(4))
    assert slacks(FOUR_POINT_LOOPS, d) == [2, 2]
    assert replay(threads, schedule(threads, given, d, F(1, 6)), d, given)

    # The four-point cutoff is approached on a circle of circumference four.
    # Use the construction in SPACES.md with m=r-2=0 and T halfway in the interval.
    for h in (F(1), F(1999, 1000)):
        gap = (2-h)/20
        end = (h+2)/2
        times = dict(A1=0, A2=gap, A3=2+4*gap, A4=2+h+5*gap, A5=end+2-gap,
                     B1=2*gap, B2=3*gap, B3=end-gap, B4=end,
                     C1=h-1+6*gap, C2=end+1+gap, C3=end+1+2*gap)
        assert times['A4'] - times['A3'] > h and replay(threads, times, d, given)


def third_test():
    """RING.md. Read values alone, impossible exactly on intervals and circles."""
    threads = parse(THIRD)
    assert Counter(k for row in threads for k, _, _ in row) == {'R': 6, 'W': 6}
    given = numbered(threads)
    assert landing_orders(threads) == [given]
    check_loops(threads, THIRD_LOOPS, [given])
    assert sufficient(threads, given, THIRD_LOOPS) == (11, True)
    assert not ring_replay(threads, given) and not line_replay(threads, [given])
    # A tripod with C at the centre, x at A and z at B two units out, y one unit out.
    # Then the plane, with the four places at integer distances.
    plane = [(0, 12), (0, -12), (0, 0), (0, 12), (5, 0), (0, -12)]
    places = [(0, 2), (1, 2), (0, 0), (0, 2), (2, 1), (1, 2)]
    tripod = lambda p, q: F(abs(p[1]-q[1]) if p[0] == q[0] else p[1]+q[1])
    for d in (table(places, tripod), table(plane, lambda p, q: F(exact_distance(p, q)))):
        assert min(slacks(THIRD_LOOPS, d)) > 0
        assert replay(threads, schedule(threads, given, d, F(1, 40)), d, given)


def twelve_test():
    """RING.md. Prove the three strict inequalities and check both witnesses."""
    threads = parse(TWELVE)
    given, orders = numbered(threads), landing_orders(threads)
    assert Counter(k for row in threads for k, _, _ in row) == {'R': 7, 'W': 5}
    assert len(orders) == 2 and given in orders
    check_loops(threads, TWELVE_LOOPS, orders)
    assert sufficient(threads, given, TWELVE_LOOPS) == (8, True)
    assert all(not ring_replay(threads, o) for o in orders)

    # Move x to C and check the geometric consequences of the three inequalities.
    d = {a+b: z3.Real(a+b) for a, b in combinations('ABCxyz', 2)}
    solver = z3.SolverFor('QF_LRA')
    for a, b, c in combinations('ABCxyz', 3):
        u, v, w = d[a+b], d[a+c], d[b+c]
        solver.add(u+v >= w, u+w >= v, v+w >= u)
    solver.add(*(s > 0 for s in slacks(TWELVE_LOOPS, d)))
    moved = {**d, 'Ax': d['AC'], 'Bx': d['BC'], 'Cx': 0}
    assert solver.check() == z3.sat
    for s in slacks(TWELVE_LOOPS, moved):
        assert solver.check(s <= 0) == z3.unsat
    for p, q, r in [('y', 'z', 'C'), ('C', 'y', 'z'), ('C', 'z', 'y')]:
        assert solver.check(d['B'+p] + d['B'+q] >= d[pair(r, p)] + d[pair(r, q)]) == z3.unsat
    for other in (d['AC']+d['yz'], d['Ay']+d['Cz']):
        assert solver.check(d['Az']+d['Cy'] <= other) == z3.unsat

    plane = [(0, 12), (13, 0), (0, 84), (0, 84), (0, 0), (35, 0)]
    d = table(plane, exact_distance)
    assert slacks(TWELVE_LOOPS, d) == [14, 18, 2]
    assert replay(threads, schedule(threads, given, d, F(1, 8)), d, given)
    base = table([2, 0, 3, 3, 1, 0], ring_distance(4))
    for h in (0, 1, F(1, 10000)):
        d = {e: v + (h if e[1] == 'z' else 0) for e, v in base.items()}
        assert slacks(TWELVE_LOOPS, d) == [2, 2*h, 2]
        if h:
            assert replay(threads, schedule(threads, given, d, F(h, 16)), d, given)


def twelve_writes():
    """The second test in RING.md, observing every landing order."""
    threads = parse(TWELVE_WRITES)
    assert Counter(k for row in threads for k, _, _ in row) == {'W': 12}
    given = numbered(threads)
    check_loops(threads, WRITE_LOOPS, [given])
    assert sufficient(threads, given, WRITE_LOOPS) == (12, True)
    assert not ring_replay(threads, given)

    def verify(d, gap):
        ab, ac, az = d['Ay'], d['Ax'], d['Az']  # y=B and x=C
        bc, bz, cz = d['Bx'], d['Bz'], d['Cz']
        assert slacks(WRITE_LOOPS, d) == [az+bc-ac-bz, ab+bz-az, ac+cz-az, az+bc-ab-cz]
        assert replay(threads, schedule(threads, given, d, gap), d, given)

    # Distances in a 3,4,5 triangle and its reflection.
    verify(table([(4, 0), (0, 0), (8, 0), (8, 0), (0, 0), (4, 3)],
                 exact_distance), F(1, 20))
    base = table([1, 0, 4, 4, 0, 7], ring_distance(8))
    for h in (F(1, 10000), 1, 4):
        d = {e: v + (h if (e[0] == 'B') != (e[1] == 'y') else 0) for e, v in base.items()}
        verify(d, min(1, h)*F(1, 20))


def ring_replay(threads, order):
    """Exact fallback for a miss of the placement search on the circle."""
    solver = z3.SolverFor('QF_LRA')
    labels = [chr(65+i) for i in range(len(threads))]
    p = {a: z3.Real(a) for a in labels + registers(threads)}
    for x in p.values():
        solver.add(x >= 0, x < 2)
    solver.add(p['A'] == 0, p['B'] <= 1)
    d = {}
    for a, b in product(labels, registers(threads)):
        delta = z3.Abs(p[a] - p[b])
        d[a+b] = z3.If(delta <= 1, delta, 2 - delta)
    gap = z3.Real('gap')
    solver.add(gap > 0)
    size = sum(map(len, threads))
    for left, right in loop_costs(threads, order):
        solver.add(sum(d[e] for e in left) + size*gap <= sum(d[e] for e in right))
    result = solver.check()
    assert result != z3.unknown
    if result == z3.unsat:
        return False
    model = solver.model()
    d = {e: model.eval(v).as_fraction() for e, v in d.items()}
    t = schedule(threads, order, d, model.eval(gap).as_fraction())
    assert t is not None and replay(threads, t, d, order)
    return True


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


def identity(loops, products, quadrilaterals):
    """Positive combination of products of slacks and quadrilaterals. It must vanish identically."""
    total = Counter()
    for i, j, c in products:
        assert c > 0
        total.update(times(linear(loops, i), linear(loops, j), c))
    for q, c in quadrilaterals:
        assert c > 0
        for e, k in quadrilateral(*q).items():
            total[e] += c*k
    assert any(isinstance(i, int) and isinstance(j, int) for i, j, _ in products)
    return not any(total.values())

# ---------------------------------------------------------------- the proof for seventeen operations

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

def line_replay(threads, orders):
    """Try the given landing orders with stationary positions on a line."""
    parts = [chr(65+i) for i in range(len(threads))] + registers(threads)
    solver = z3.SolverFor('QF_LRA')
    p = {a: z3.Real(a) for a in parts}
    solver.add(p['A'] == 0, p['B'] >= 0)
    d = {a+b: z3.Abs(p[a]-p[b]) for a, b in product(parts[:len(threads)], registers(threads))}
    issue, at = {}, {}
    for name, (i, k, kind, r, _) in operations(threads).items():
        issue[name] = z3.Real(name)
        if k:
            solver.add(issue[parts[i]+str(k)] < issue[name])
        at[name] = issue[name] + (1 if kind == 'W' else -1)*d[parts[i]+r]
    for order in orders:
        edges = register_edges(threads, order)
        result = solver.check(*(at[a] < at[b] for a, b in edges))
        assert result != z3.unknown
        if result == z3.sat:
            model = solver.model()
            def evaluate(expr):
                return {k: model.eval(v, model_completion=True).as_fraction() for k, v in expr.items()}
            assert replay(threads, evaluate(issue), evaluate(d), order)
            return True
    return False


def shape_replay(threads, rectangle=False):
    """Find a single placement for all strict triangles or all four-point rectangles.

    The metric is a positive combination of cuts. For sorted triangle legs the
    independent parameters are the shortest leg and the two successive increases.
    Every loop must have nonnegative slack in each generator and positive total.
    """
    letters = [chr(65+i) for i in range(len(threads))]
    names = letters + registers(threads)
    if rectangle:
        # The two edge lengths are arbitrary. Reflections let us fix A at corner 0.
        generators = [[(i >> bit) & 1 for i in range(4)] for bit in range(2)]
        placements = ((0, *q) for q in product(range(4), repeat=len(names)-1))
    else:
        # The cuts of the three legs, summed over each suffix of the sorted list.
        generators = [[int(i == k) for i in range(3)] for k in range(3)]
        placements = product(range(3), repeat=len(names))
    edges = [a+b for a, b in product(letters, registers(threads))]
    order = numbered(threads)
    costs = loop_costs(threads, order)
    for sites in placements:
        if len(set(sites)) != len(generators[0]):
            continue
        p = dict(zip(names, sites))
        cuts = [{e: abs(g[p[e[0]]] - g[p[e[1]]]) for e in edges} for g in generators]
        if not rectangle:
            cuts = [{e: sum(d[e] for d in cuts[i:]) for e in edges} for i in range(3)]
        for left, right in costs:
            slack = [sum(d[e] for e in right) - sum(d[e] for e in left) for d in cuts]
            # For a triangle only the first parameter is guaranteed positive.
            if min(slack) < 0 or (sum(slack) if rectangle else slack[0]) == 0:
                break
        else:
            d = {e: sum(cut[e] for cut in cuts) for e in edges}
            assert replay(threads, schedule(threads, order, d, F(1, 20)), d, order)
            return True
    return False


def off_line_test():
    """The two tests that also detect an isolated four-point rectangle."""
    for rows in (OFF_LINE, BINARY_LINE):
        threads = parse(rows)
        orders = [o for o in landing_orders(threads) if rows == BINARY_LINE or o['x'][-1] == 3]
        assert numbered(threads) in orders and not line_replay(threads, orders)
        if rows == OFF_LINE:
            assert len(orders) == 2 and sum(map(len, threads)) == 10
            check_loops(threads, OFF_LINE_LOOPS, orders)
            assert sufficient(threads, numbered(threads), OFF_LINE_LOOPS) == (5, True)
        else:
            assert len(orders) == 1 and sum(map(len, threads)) == 11
        assert shape_replay(threads) and shape_replay(threads, rectangle=True)


def read_obstructions(failed, n):
    """Classify all candidates that fail even after changing the landing orders."""
    counts = Counter()
    for case in failed:
        threads = parse(case.split('|'))
        if line_replay(threads, landing_orders(threads)):
            continue
        assert n == 11 and shape_replay(threads), case
        if len(registers(threads)) == 2:
            counts['triangle'] += 1
        else:
            assert shape_replay(threads, rectangle=True), case
            counts['off_line'] += 1
    return counts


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
    # Theorem 1: seventeen operations.
    threads = parse(CURVATURE)
    orders = landing_orders(threads)
    assert sum(map(len, threads)) == 17 and len(orders) == 1
    check_loops(threads, CURVATURE_LOOPS, orders)
    assert short_proof() and small_patch() and nothing_wasted(threads, orders[0], CURVATURE_LOOPS)
    assert ring_bound(CURVATURE_LOOPS, [(0,), (2,), (3,), (0, 2), (1, 2), (1, 2, 3)]) == 1920
    off_ring(CURVATURE, [0, 2, 5, 0, 6, 4], 'y', (75, 3))
    d = table(SPHERE, sphere_distance)
    t = schedule(threads, orders[0], d, .05)
    assert replay(threads, t, d) and min(d.values()) > .05
    print('17 operations: loops, proof, sphere, small patch and a branch but no bare ring: ok')
    # Theorem 2: nineteen operations.
    threads = parse(RING)
    orders = landing_orders(threads)
    assert sum(map(len, threads)) == 19 and len(orders) == 1
    check_loops(threads, RING_LOOPS, orders)
    assert identity(RING_LOOPS, RING_PRODUCTS, RING_QUADRILATERALS)
    d = table(EIGHT_RING, ring_distance(8))
    times_ = [t for t in (schedule(threads, o, d, F(1, 20)) for o in orders) if t]
    assert min(d.values()) >= 1 and times_ and all(replay(threads, t, d) for t in times_)
    print('19 operations: identity with coefficients 1 and replay on a ring of eight: ok')
    # Theorem 3: sixteen operations with the landing orders.
    threads = parse(ORDERED)
    given = numbered(threads)
    assert sum(map(len, threads)) == 16 and given in landing_orders(threads)
    check_loops(threads, ORDERED_LOOPS, [given])
    assert identity(ORDERED_LOOPS, ORDERED_PRODUCTS, ORDERED_QUADRILATERALS)
    d = table(ORDERED_RING, ring_distance(12))
    assert min(d.values()) >= 1 and replay(threads, schedule(threads, given, d, F(1, 20)), d, given)
    print('16 operations with landing orders: identity and replay on a ring of twelve: ok')
    # Fifteen operations with the landing orders.
    threads = parse(FIFTEEN)
    given = {'x': (1, 2, 3, 4), 'y': (1, 2, 3), 'z': (1, 2, 3, 4)}
    assert sum(map(len, threads)) == 15 and given in landing_orders(threads)
    check_loops(threads, FIFTEEN_LOOPS, [given])
    assert sufficient(threads, given, FIFTEEN_LOOPS) == (45, True)
    planar_pairs()
    for n, points in [(10, [1, 5, 4, 9, 6, 0, 4]), (12, [1, 6, 5, 10, 7, 0, 4])]:
        d = table(points, ring_distance(n))
        assert slacks(FIFTEEN_LOOPS, d) == [2, 2, 2]
        assert replay(threads, schedule(threads, given, d, F(1, 10)), d, given)
    sums = [(0,), (1,), (2,), (0, 1), (0, 0, 0, 1, 2), (0, 0, 1, 2, 2)]
    assert ring_bound(FIFTEEN_LOOPS, sums, F(1, 5)) == 23040
    assert all(grid_excluded(FIFTEEN_LOOPS, n) for n in range(3, 10))
    print('15 operations with landing orders: 45 costs reduce to three, least regular ring has ten vertices')
    triangle_test()
    print('9 operations with final values or 11 with reads: possible exactly on a strict triangle')
    branch_test()
    print('11 operations with final values or 14 with reads: four forced inequalities and tripod replay')
    off_line_test()
    print('10 with final x or 11 binary operations with reads: strict triangles and four-point rectangles')
    four_point_test()
    print('12 operations with read values: two loops, timed four-point bound, ring replay')
    third_test()
    print('12 operations, one writer, reads alone: four inequalities, no circle, tripod and plane replays')
    twelve_test()
    print('12 operations, reads alone: three inequalities, neither tree nor circle, plane and branch replays')
    twelve_writes()
    print('12 writes with landing orders: four inequalities, four sites, plane and branch replays')
    # Theorem 5: the lower bound.
    jobs = [(n,) for n in range(8, 11)] + [(n, '--line') for n in range(4, 10)]
    jobs += [(n, '--ring') for n in range(4, 12 if full else 11)]
    jobs += [(n, '--line-reads') for n in (9, 10)]
    if full:
        jobs += [(11, p, 3, '--line-reads') for p in range(3)]
        jobs += [(11, p, 6) for p in range(6)] + [(9, p, 3, '--line', '--unpruned') for p in range(3)]
    results = search(jobs)
    line, unpruned, ring = [], [], []
    reads, obstructions = {}, Counter()
    for args, layouts, cases, failed in results:
        if args[-1] == '--line-reads':
            obstructions.update(read_obstructions(failed, args[0]))
            a, b, c = reads.get(args[0], (0, 0, 0))
            reads[args[0]] = a+layouts, b+cases, c+len(failed)
        elif '--ring' in args:
            missed = 0
            for case in failed:
                threads = parse(case.split('|'))
                orders = landing_orders(threads)
                assert numbered(threads) in orders
                if not ring_replay(threads, numbered(threads)):
                    assert args[0] == 11 and any(ring_replay(threads, o) for o in orders)
                    # Every metric table with two registers is realizable on a tree.
                    assert len(registers(threads)) == 2
                    assert any(k == 'R' for row in threads for k, _, _ in row)
                    missed += 1
            ring.append((args[0], cases, missed))
        elif '--line' not in args:
            assert not failed
        elif '--unpruned' in args:
            unpruned += failed
        else:
            assert bool(failed) == (args[0] == 9)
            line += failed
    totals = {}
    for args, layouts, cases, _ in results:
        if all(isinstance(arg, int) for arg in args):
            a, b = totals.get(args[0], (0, 0))
            totals[args[0]] = a + layouts, b + cases
    print('every execution that a metric space allows fits the plane:',
          ', '.join(f'n={n} ({a} layouts, {b} cases)' for n, (a, b) in totals.items()))
    print(f'the same search finds the first obstructions of the line at nine operations: {len(line)}')
    small = [parse(case.split('|')) for case in line]
    assert parse(TRIANGLE) in small
    assert all(writes_fail_on_trees(t) for t in small if t != parse(TRIANGLE))
    print('one is the triangle test, the others fail on every tree')
    print('circle (size, cases, impossible with specified orders):', ring)
    print('read values only on a line (size: layouts, cases, exact checks):', reads)
    if full:
        assert obstructions == {'triangle': 10, 'off_line': 6}, obstructions
        print('11-operation read obstructions: 10 for strict triangles, 6 for all spaces outside a line')
        assert ring[-1][2] == 8
        print('all eleven-operation reads fit a circle, all specified executions fit a circle or a tree')
        assert sorted(unpruned) == sorted(line)
        print('and the same ones without the reductions: ok')


if __name__ == '__main__':
    main()
