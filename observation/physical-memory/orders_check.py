"""What observing the landing orders saves. See ORDERS.md.

.venv/bin/python -B observation/physical-memory/orders_check.py      (a few seconds)

Exact arithmetic throughout. Threads are A, B, C. Wo3 writes 3 to register o, Ro3 reads 3 there.
The values number the writes of a register in their landing order; 0 is the initial value.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import acosh, cosh, sinh

import minimal_check as minimal
from acceleration_check import replay as replay_bits, shared
from compact_check import at_rest, forced, name, parse, quadratic
from ladder_check import simulate
from short_check import landing, pair_and_third, program, replay as replay_clocks

# The six reads in brackets only show landing orders.
HYPERBOLIC = [
    'Ro2 Wo3 Ro4 Wo6 Wx1 [Rx2] Wz2 Wx3 Wo8 [Rx4]',
    'Wo2 Wo4 Wx2 Wy1 Ro6 Wo7 Ro8 Wo9 [Ry2] [Ro10]',
    'Wy2 Wo1 Ro2 Wx4 Wo5 [Ro6] Wo10 Wz1 [Rz2]',
]
RING_ORDERED = ['Wy3 Wz1 Rz2 Wz4 Wx4', 'Wx2 Wx5 Wy1 Rz1 Wz3', 'Wz2 Wx1 Rx2 Wx3 Ry1 Wy2']      # MINIMAL.md
# Loops in the numbering of all 29 operations, with the inequality each one requires (left < 0) in
# the lengths a, b, c from the threads to o and the distances AB, BC, CA.
LOOPS = [
    ('A2 B2 A3 A5 B3 B4 C1 C2 B1 A1', (3, 0, 1, -1, -1, 0)),
    ('C2 B1 C3 C5 A4 A5 B3 B4 C1', (-1, 0, 3, -1, -1, 0)),
    ('B6 A9 B7 B8 C7 C8 A7 A8 C4 C5 A4 B5', (0, 4, 0, 0, 0, -2)),
]
HOME = {'x': 0, 'y': 1, 'z': 2}                 # x, y, z belong to A, B, C
SIDE = {frozenset((0, 1)): 3, frozenset((1, 2)): 4, frozenset((2, 0)): 5}


def shorten(rows):
    """Drop the bracketed reads. Returns the threads and the new name of every kept operation."""
    threads, new = [], {}
    for i, row in enumerate(rows):
        kept = []
        for k, op in enumerate(row.split()):
            if op[0] != '[':
                kept.append(op)
                new['ABC'[i]+str(k+1)] = 'ABC'[i]+str(len(kept))
        threads.append(' '.join(kept))
    return parse(threads), new


def ranks(threads):
    """The landing orders, one line per register, that the values describe. Reads follow their source."""
    order = {}
    for x in {x for ops in threads for _, x, _ in ops}:
        entries = [(v, kind == 'R', i, k) for i, ops in enumerate(threads)
                   for k, (kind, y, v) in enumerate(ops) if y == x]
        writes = sorted(v for v, read, _, _ in entries if not read)
        assert writes == list(range(1, len(writes)+1))
        order[x] = ' '.join('ABC'[i]+str(k+1) for v, _, i, k in sorted(entries))
    return order


def given(threads):
    """Comparisons at the registers when the landing orders are observed."""
    out = set()
    ops = [(i, k) + op for i, row in enumerate(threads) for k, op in enumerate(row)]
    for i, k, kind, x, v in ops:
        for j, l, other, y, w in ops:
            if x != y or (i, k) == (j, l):
                continue
            if other == 'W' and w > v:                                  # lands after what is seen
                out.add(((i, k), (j, l)))
            if kind == 'W' and (other, w) == ('R', v) and i != j:
                out.add(((i, k), (j, l)))
    return out


def bound(threads, edges, line):
    """Lower bound for the loop sum in a, b, c, AB, BC, CA from the triangle inequality."""
    ops = [name(e) for e in line.split()]
    total = {}
    for e, f in zip(ops, ops[1:]+ops[:1]):
        if e[0] == f[0]:                         # a step of the thread itself
            assert e[1] < f[1], (line, e, f)
            continue
        assert (e, f) in edges, (line, e, f)
        for (i, k), leaving in ((e, 1), (f, -1)):
            kind, x, _ = threads[i][k]
            total[i, x] = total.get((i, x), 0) + leaving*(1 if kind == 'W' else -1)
    out = [total.pop((i, 'o'), 0) for i in range(3)] + [0]*3
    for x, i in HOME.items():                    # d(i,x) - d(j,x) >= -ij for the other two threads j
        for j in range(3):
            if j != i:
                c = total.pop((j, x), 0)
                total[i, x] = total.get((i, x), 0) + c
                assert c <= 0
                out[SIDE[frozenset((i, j))]] += c
        assert total.pop((i, x), 0) == 0
    assert not total
    return tuple(out)


def hyperbolic():
    long = parse([row.replace('[', '').replace(']', '') for row in HYPERBOLIC])
    short, new = shorten(HYPERBOLIC)
    assert (sum(map(len, long)), sum(map(len, short))) == (29, 23)
    lines = [' '.join(new[e] for e in line.split()) for line, _ in LOOPS]
    for (line, want), brief in zip(LOOPS, lines):
        assert bound(long, forced(long), line) == want          # from the values alone
        assert bound(short, given(short), brief) == want        # with the landing orders
    # The 23 without the orders force less: some step of a loop is lost.
    def forced_there(line):
        ops, e = [name(q) for q in line.split()], forced(short)
        return all((p, q) in e or p[0] == q[0] for p, q in zip(ops, ops[1:]+ops[:1]))
    assert not all(map(forced_there, lines))
    assert len({e for line in lines for e in line.split()}) == 23       # every operation is used

    # 120|a|^2+80|c|^2 = 45|a-b|^2+30|b-c|^2+5|3a+3b+2c|^2+30(|a-c|^2-4|b|^2), dot products as monomials.
    v = lambda *c: list(c)
    assert quadratic([(120, v(1, 0, 0), v(1, 0, 0)), (80, v(0, 0, 1), v(0, 0, 1))]) == quadratic(
        [(45, v(1, -1, 0), v(1, -1, 0)), (30, v(0, 1, -1), v(0, 1, -1)), (5, v(3, 3, 2), v(3, 3, 2)),
         (30, v(1, 0, -1), v(1, 0, -1)), (-120, v(0, 1, 0), v(0, 1, 0))])
    # 45X^2+30Y^2-18(X+Y)^2 = 3(3X-2Y)^2, and the two cases in the lengths a, c.
    assert quadratic([(45, v(1, 0), v(1, 0)), (30, v(0, 1), v(0, 1)), (-18, v(1, 1), v(1, 1))]) == \
        quadratic([(3, v(3, -2), v(3, -2))])
    flat = [(-60, v(1, 0), v(1, 0)), (-40, v(0, 1), v(0, 1))]
    assert quadratic([(9, v(3, 1), v(3, 1))]+flat) == \
        quadratic([(1, v(2, -1), v(8, 31)), (5, v(1, 0), v(1, 0))])
    assert quadratic([(9, v(-1, 3), v(-1, 3))]+flat) == \
        quadratic([(1, v(-2, 1), v(28, 41)), (5, v(1, 0), v(1, 0))])

    def table(r, ab, bc, ca):
        side = {3: ab, 4: bc, 5: ca}
        return [{'o': r[i], **{x: 0 if i == h else side[SIDE[frozenset((i, h))]] for x, h in HOME.items()}}
                for i in range(3)]
    for threads in (long, short):
        order = ranks(threads)
        assert at_rest(threads, order, table((3, 4, 6), 7, 10, 9), F(1, 8))      # three branches
        r = (12, 16, 24)                         # hyperbolic plane, three directions at 120 degrees
        ends = [(r[i]+r[j]-F(1, 2), r[i]+r[j]) for i, j in ((0, 1), (1, 2), (2, 0))]
        for sides in product(*ends):             # schedules form a convex set, so corners suffice
            assert at_rest(threads, order, table(r, *sides), F(1, 100))
        # Each inequality matters: at equality the outcome is impossible.
        for r, sides in (((4, 4, 7), (8, 11, 11)), ((3, 4, 7), (7, 11, 10)), ((3, 4, 5), (7, 9, 8))):
            assert not at_rest(threads, order, table(r, *sides), F(1, 10**6))
    for i, j in ((0, 1), (1, 2), (2, 0)):
        r = (12, 16, 24)
        d = acosh(cosh(r[i])*cosh(r[j]) + sinh(r[i])*sinh(r[j])/2)
        assert r[i]+r[j]-.5 < d < r[i]+r[j]
    print('hyperbolic plane or a branch against Euclidean space: 29 operations, 23 with landing orders')


def negative():
    """The 55 operations of BEND without the ten reads that only show landing orders."""
    x, e = F(1, 100), F(1, 10**6)
    rows, r, base = shared(x, e)
    sides = [s+200*e for s in base]
    replay_bits(rows, r, sides, saved=2)
    kept = [q for q in rows if q[2][0] == 'W' or q[2][1:-1] == 'O']
    assert (len(rows), len(kept)) == (55, 45)

    def distance(i, cell):
        if cell == 'O':
            return 0 if i == 3 else r[i]
        a, b = map('ABC'.index, cell)
        return 0 if i == a else sides[a if b == (a+1) % 3 else b]
    ev = [(i, op[0], op[1:-1]) for i, _, op in kept]
    times = [t for _, t, _ in kept]
    rf, mo = simulate(ev, times, [t + (1 if k == 'W' else -1)*distance(i, c) for t, (i, k, c) in zip(times, ev)])
    assert len(rf) == 9 and all(w is not None and kept[w][2] == 'WO1' for w in rf.values())
    for cell, writes in mo.items():
        if cell != 'O':                          # the order that the dropped reads used to show
            assert [kept[k][2][-1] for k in writes] == ['0', '1']*(len(writes)//2)
            assert all('ABC'[kept[k][0]] == cell[int(kept[k][2][-1])] for k in writes)
    # Lower bound for this method: links cost two operations now.
    options = [(p, q) for p in range(1, 24) for q in range(1, 12) if 2*p+4*q <= 47]
    for budget, replies in ((47, sum), (45, max)):
        found = [t for t in combinations_with_replacement(options, 3)
                 if replies(p for p, _ in t)+sum(2*p+4*q for p, q in t) <= budget
                 and sum(F(q, p)**2 for p, q in t) == 1]
        assert found == [((3, 1), (3, 2), (3, 2))]
    assert 2*9+4*5+7 == 45 and 3*9+4*5 == 47
    print('some negative curvature: 55 operations, 45 with landing orders, the least for this method')


def loop_test():
    """The test for directed delays in COMPLETE.md without its three final reads."""
    program = {0: ['Wa1', 'Wb1', 'Rc1', 'Wd0'], 1: ['Rb1', 'We1', 'Wd1', 'Wf0'], 2: ['Wf1', 'Wa0', 'Re1', 'Wc1']}
    home = {'a': 2, 'b': 0, 'c': 2, 'd': 0, 'e': 1, 'f': 1}
    walk = [(0, 'Wb1', 1, 'Rb1'), (1, 'We1', 2, 'Re1'), (2, 'Wc1', 0, 'Rc1'),
            (0, 'Wd0', 1, 'Wd1'), (1, 'Wf0', 2, 'Wf1'), (2, 'Wa0', 0, 'Wa1')]
    g, now, at = F(1, 8), F(0), {}
    def d(i, j):                                 # one unit forwards round the loop, two backwards
        return 0 if i == j else 1 if j == (i+1) % 3 else 2
    for i, first, j, second in walk:
        at[i, first] = now
        now += d(i, j)+g if second[0] == 'R' else g-d(j, i)
        at[j, second] = now
        now += g
    assert now-g < 0 and len(at) == 12           # back before the start: the loop has room
    ev, t, m, label = [], [], [], []
    for i, ops in program.items():
        assert [at[i, op] for op in ops] == sorted(at[i, op] for op in ops)
        for op in ops:
            ev.append((i, op[0], op[1]))
            t.append(at[i, op])
            m.append(t[-1]+d(i, home[op[1]]) if op[0] == 'W' else t[-1]-d(home[op[1]], i))
            label.append(op)
    rf, mo = simulate(ev, t, m)
    assert all(w is not None and label[w] == 'W'+label[r][1:] for r, w in rf.items()) and len(rf) == 3
    assert all([label[w] for w in mo[x]] == ['W'+x+'0', 'W'+x+'1'] for x in 'adf')
    print('one sense of a loop faster: 15 operations, 12 with landing orders')


def speed(k, m):
    """The family of SHORT.md without its two final reads. Replays the reads and the landing orders."""
    s, h = F(1), (k-m)/(10*k+6*m)
    t = k*(s+2*h)
    u, v = [s-2*h, s-h, t+h], [s+h, s+2*h]
    for _ in range(m):
        u.append(t+2*h)
        t += 1+3*h
        u.append(t+h)
        v.append(t/k)
    v.append(t/k+h)
    rows = ['Wx1', 'Wy1 Rx0'+' Rx2 Wx0'*m, 'Rx1'+' Wx2'*(m+1)+' Wy0']
    times = [[s], u[:-1], v]
    assert sum(len(r.split()) for r in rows) == 3*m+6
    world, lines = pair_and_third(k), {0: 0, 1: 1, 2: 2, 'x': 0, 'y': 2}
    replay_clocks(rows, world, lines, times)
    lands = {'x': [], 'y': []}
    for (i, ops), row in zip(program(rows), times):
        for (kind, x, value), q in zip(ops, row, strict=True):
            if kind == 'W':
                lands[x].append((landing(world, lines[i], lines[x], landing(world, 0, lines[i], q)), value))
    assert [w for _, w in sorted(lands['x'])] == [1, 2]+[0, 2]*m
    assert [w for _, w in sorted(lands['y'])] == [0, 1]


# The 23 again with two more registers: p stands where o does, w where x does. The numbers are those of
# HYPERBOLIC. Now the last value on each register replaces the landing orders.
DOUBLED = ['Ro2 Wo3 Ro4 Wp6 Wx1 Wz2 Ww3 Wo8', 'Wo2 Wo4 Wx2 Wy1 Rp6 Wo7 Ro8 Wo9', 'Wy2 Wo1 Ro2 Ww4 Wp5 Wo10 Wz1']
DOUBLED_LAST = {'o': 10, 'p': 6, 'w': 4, 'x': 2, 'y': 2, 'z': 2}


def last_values(rows, last, loops, tables):
    """The returned values and the last value on every register force each comparison in the loops,
    and the outcome is possible on each of the tables."""
    threads = minimal.parse(rows)
    ops = minimal.operations(threads)
    possible = {}
    for order in minimal.landing_orders(threads):
        if all(order[r][-1] == v for r, v in last.items()):
            for r, writes in order.items():
                possible.setdefault(r, set()).add(writes)
    first = {r: min(orders) for r, orders in possible.items()}
    known = set()
    for r, orders in possible.items():           # comparisons at r depend on the order at r alone
        edges = [{e for e in minimal.register_edges(threads, {**first, r: w}) if ops[e[0]][3] == r} for w in orders]
        known |= set.intersection(*edges)
    for loop in loops:
        loop = loop.split()
        for a, b in zip(loop, loop[1:]+loop[:1]):
            assert (a, b) in known or a[0] == b[0] and int(a[1:]) < int(b[1:]), (a, b)
    for d in tables:
        for orders in product(*(sorted(possible[r]) for r in sorted(possible))):
            orders = dict(zip(sorted(possible), orders))
            t = minimal.schedule(threads, orders, d, F(1, 100))
            if t is not None:
                assert minimal.replay(threads, t, d, orders)
                break
        else:
            raise AssertionError('not possible here')
    return sum(map(len, threads))


def final_values():
    """Whatever the landing orders save, the last values save as well."""
    ring = minimal.table(minimal.ORDERED_RING, minimal.ring_distance(12))
    assert last_values(minimal.ORDERED, {'x': 5, 'y': 3, 'z': 4}, minimal.ORDERED_LOOPS.values(), [ring]) == 16

    lines = [' '.join(shorten(HYPERBOLIC)[1][e] for e in line.split()) for line, _ in LOOPS]
    r, sides = (3, 4, 6), {3: 7, 4: 10, 5: 9}    # three branches
    branch = {}
    for i, thread in enumerate('ABC'):
        for x in 'op':
            branch[thread+x] = F(r[i])
        for x, home in {**HOME, 'w': 0}.items():
            branch[thread+x] = F(0 if i == home else sides[SIDE[frozenset((i, home))]])
    assert last_values(DOUBLED, DOUBLED_LAST, lines, [branch]) == 23

    # The 45: every link gets a side bit of its own. The 0 lands first exactly if the last value is 1.
    rows, _, _ = shared(F(1, 100), F(1, 10**6))
    links = [(rows[k], rows[k+1]) for k in range(len(rows)) if rows[k][2][0] == 'W' and rows[k][2][1:-1] != 'O'
             and rows[k][2][-1] == '0']
    assert len(links) == 10 and all(a[2][1:-1] == b[2][1:-1] and b[2][-1] == '1' and a[0] != b[0] for a, b in links)
    centre = sum(q[2][1:-1] == 'O' for q in rows)
    assert centre + 2*len(links) == 45

    # The speed family: V's m+1 twos and U's m zeros must alternate if a two is last.
    for m in (1, 2, 3):
        found = set()
        for zeros in combinations(range(2*m+1), m):
            order = [0 if k in zeros else 2 for k in range(2*m+1)]
            # U returns a 2 before each of its zeros, later than its own previous zero.
            gaps = [-1, *zeros]
            if order[-1] == 2 and all(2 in order[a+1:b] for a, b in zip(gaps, gaps[1:])):
                found.add(tuple(order))
        assert found == {(2,)+(0, 2)*m}
    print('the last values replace the landing orders in the tests of 9, 12, 16, 23 and 45 operations')


def reader(rows):
    """One extra thread per register reads its writes in turn. Then the values alone force every loop."""
    threads = parse(rows)
    order = ranks(threads)
    writes = {x: sum(op[:2] == ('W', x) for row in threads for op in row) for x in order}
    longer = threads+[[('R', x, v) for v in range(1, n+1)] for x, n in sorted(writes.items()) if n > 1]
    ids = [(i, k) for i, row in enumerate(threads) for k in range(len(row))]

    def close(edges, writes_only):
        edges = set(edges)
        for b, a, c in product(writes_only, ids, ids):
            if (a, b) in edges and (b, c) in edges:
                edges.add((a, c))
        return edges
    ws = [(i, k) for i, k in ids if threads[i][k][0] == 'W']
    old = {(a, b) for a, b in given(threads) if a[0] != b[0]}
    new = {(a, b) for a, b in forced(longer) if a in ids and b in ids}
    for _ in range(3):
        new = close(new, ws)
    assert old <= new
    return sum(map(len, threads)), sum(map(len, longer))


def main():
    hyperbolic()
    short = [' '.join(op for op in row.split() if op[0] != '[') for row in HYPERBOLIC]
    assert reader(short) == (23, 41)
    assert reader(RING_ORDERED) == (16, 28)
    negative()
    loop_test()
    for m in (1, 2, 3, 5):
        for excess in (F(1, 1000), F(1), F(50)):
            speed(m+excess, m)
    print('speed threshold of SHORT.md: 3m+8 operations, 3m+6 with landing orders')
    final_values()


if __name__ == '__main__':
    main()
