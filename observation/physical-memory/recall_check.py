"""How much must a thread remember? Checks for RECALL.md.

.venv/bin/python -B observation/physical-memory/recall_check.py      (about half a minute)

An operation is (thread, 'W' or 'R', register). An execution gives every read its source, None for
the initial value, and every register its landing order. Times and distances are exact unless stated.
"""
import random
import time
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import cos, dist, pi, sin
from pathlib import Path
import re

import z3


# ---------------------------------------------------------------- playing a schedule

def play(ops, t, d):
    """What every read returns, and the landing order on every register."""
    m = [t[a] + (d(i, r) if k == 'W' else -d(i, r)) for a, (i, k, r) in enumerate(ops)]
    writes = [a for a, o in enumerate(ops) if o[1] == 'W']
    lands = {(ops[a][2], m[a]) for a in writes}
    assert len(lands) == len(writes), 'two landings at once'
    assert all(t[a] < t[a+1] for a in range(len(ops)-1) if ops[a][0] == ops[a+1][0])
    seen = {}
    for a, (i, k, r) in enumerate(ops):
        if k == 'R':
            assert (r, m[a]) not in lands
            near = [b for b in writes if ops[b][2] == r and (m[b] < m[a] or ops[b][0] == i and b < a)]
            seen[a] = max(near, key=lambda b: m[b]) if near else None
    return seen, {r: tuple(sorted((b for b in writes if ops[b][2] == r), key=lambda b: m[b])) for r in {o[2] for o in ops}}


# ---------------------------------------------------------------- one read per thread, read values only

def before(ops, source):
    """Program order and what the reads report, closed under composition, as bit masks."""
    n = len(ops)
    reach = [0]*n
    for a in range(n):
        for b in range(a+1, n):
            if ops[a][0] == ops[b][0]:
                reach[a] |= 1 << b
    for r, w in source.items():
        if w is not None:
            reach[w] |= 1 << r
    for m in range(n):
        for a in range(n):
            if reach[a] >> m & 1:
                reach[a] |= reach[m]
    return reach


def consistent(ops, source, order):
    """The necessary conditions of Theorem 1."""
    reach = before(ops, source)
    if any(reach[a] >> a & 1 for a in range(len(ops))):
        return False
    if any(reach[b] >> a & 1 for o in order.values() for a, b in combinations(o, 2)):
        return False
    for r, w in source.items():
        o = order.get(ops[r][2], ())
        if any(reach[b] >> r & 1 for b in o[o.index(w)+1 if w is not None else 0:]):
            return False
    return True


def first_free(nodes, edges):
    out, left = [], list(nodes)
    while left:
        a = next(a for a in left if not any((b, a) in edges for b in left))
        out.append(a)
        left.remove(a)
    return out


def at_the_register(ops, source, order):
    """Theorem 1: registers in a row, every reading thread at the register that it reads."""
    n, far = len(ops), F(1000)
    read = {ops[a][0]: a for a in source}
    spot = {i: ops[read[i]][2]*far if i in read else -far for i, _, _ in ops}
    d = lambda i, r: abs(spot[i]-r*far)
    writes = [a for a in range(n) if a not in source]
    late = [a for a in writes if ops[a][0] in read and read[ops[a][0]] < a]
    early = [a for a in writes if a not in late]
    local = lambda w: d(ops[w][0], ops[w][2]) == 0
    quick = [r for r, w in source.items() if w is None or w in early and local(w)]
    edges = {(a, b) for a in range(n) for b in range(a+1, n) if ops[a][0] == ops[b][0]}
    for x, o in order.items():
        o = [w for w in o if w in early and local(w)]
        edges |= set(zip(o, o[1:]))
        for r in quick:
            if ops[r][2] == x:
                w = source[r]
                if w is not None and w != r:
                    edges.add((w, r))
                after = o[o.index(w)+1 if w is not None else 0:]
                edges |= {(r, b) for b in after}
    t = {a: F(k, 10*n) for k, a in enumerate(first_free(early+quick, edges))}
    for r, w in source.items():
        if r not in t and w in early:                      # just after a landing from elsewhere
            t[r] = t[w]+d(ops[w][0], ops[w][2])+F(1, 100*n)
    now = 1000*far
    while len(t) < n:                                      # one write at a time, then its readers
        a = next(a for a in late if a not in t and all(b in t for b in range(a) if ops[b][0] == ops[a][0]))
        t[a] = now = now+100*far
        for r in source:
            if source[r] == a and r not in t:
                t[r] = now = now+100*far
    assert play(ops, t, d)[0] == source


def shapes(n, most=None):
    if n == 0:
        yield ()
    for k in range(min(n, most or n), 0, -1):
        for rest in shapes(n-k, k):
            yield (k,)+rest


def programs(n, reads):
    """All programs with n operations and at most the given number of reads per thread."""
    for shape in shapes(n):
        for kinds in product(*([k for k in product('WR', repeat=s) if k.count('R') <= reads] for s in shape)):
            flat = [(i, k) for i, row in enumerate(kinds) for k in row]
            regs = [()]
            for _ in flat:
                regs = [r+(x,) for r in regs for x in range(max(r, default=-1)+2)]
            for r in regs:
                yield [(i, k, x) for (i, k), x in zip(flat, r)]


def sources_and_orders(ops):
    writes = {}
    for a, (_, k, r) in enumerate(ops):
        if k == 'W':
            writes.setdefault(r, []).append(a)
    reads = [a for a, o in enumerate(ops) if o[1] == 'R']
    for src in product(*([None]+writes.get(ops[a][2], []) for a in reads)):
        for orders in product(*(permutations(w) for w in writes.values())):
            yield dict(zip(reads, src)), dict(zip(writes, orders))


def one_read(rng, seconds):
    exact = 0
    for n in range(1, 6):
        for ops in programs(n, 1):
            for source, order in sources_and_orders(ops):
                if consistent(ops, source, order):
                    at_the_register(ops, source, order)
                    exact += 1
    drawn, start = 0, time.time()
    while time.time()-start < seconds:
        rows = [['W']*rng.randint(1, 4) for _ in range(rng.randint(2, 7))]
        for row in rows:
            if rng.random() < .8:
                row[rng.randrange(len(row))] = 'R'
        ops = [(i, k, rng.randrange(rng.randint(1, 5))) for i, row in enumerate(rows) for k in row]
        writes = {}
        for a, (_, k, r) in enumerate(ops):
            if k == 'W':
                writes.setdefault(r, []).append(a)
        order = {}
        for r, w in writes.items():                        # shuffle, but keep every thread's own order
            who = [ops[a][0] for a in rng.sample(w, len(w))]
            own = {i: iter([a for a in w if ops[a][0] == i]) for i in who}
            order[r] = tuple(next(own[i]) for i in who)
        source = {a: rng.choice([None]+writes.get(ops[a][2], [])) for a, o in enumerate(ops) if o[1] == 'R'}
        if consistent(ops, source, order):
            at_the_register(ops, source, order)
            drawn += 1
    print(f'one read per thread, read values only: {exact} executions with up to 5 operations and {drawn} larger ones fit a line')


# ---------------------------------------------------------------- no reads, last values

def writes_only(rng, seconds):
    """Theorem 2: threads around a circle, each register opposite the thread that wrote its last value."""
    done, start = 0, time.time()
    while time.time()-start < seconds:
        k = rng.randint(2, 7)
        ops = [(i, 'W', rng.randrange(5)) for i in range(k) for _ in range(rng.randint(1, 6))]
        last = {}
        for r in {o[2] for o in ops}:
            i = rng.choice([o[0] for o in ops if o[2] == r])
            last[r] = max(a for a, o in enumerate(ops) if o[0] == i and o[2] == r)
        n = len(ops)
        place = lambda j, turn=0.: (cos(2*pi*j/k+turn), sin(2*pi*j/k+turn))

        def round_way(i, r):
            x = (F(i-ops[last[r]][0], k)-F(1, 2)) % 1
            return min(x, 1-x)
        straight = lambda i, r: dist(place(i), place(ops[last[r]][0], pi))
        for d, gap in ((round_way, F(1, k)), (straight, 2-2*cos(pi/k))):
            order = play(ops, [gap*a/(4*n) for a in range(n)], d)[1]
            assert all(order[r][-1] == a for r, a in last.items())
        done += 1
    print(f'writes only, last values: {done} random outcomes fit a circle and the plane')


def star_test():
    """The fourteen writes in RECALL.md: three branches allow the outcome and a line does not."""
    text = Path(__file__).with_name('RECALL.md').read_text()
    listing, last = re.search(r'```\n(A  We2.*?)\n\nFinal (.*?)\n```', text, re.S).groups()
    rows = [row.split()[1:] for row in listing.splitlines()]
    last = dict(x.split(' = ') for x in last.split(', '))
    ops = [(i, 'W', op[1]) for i, row in enumerate(rows) for op in row]
    value = [op[2] for row in rows for op in row]
    assert len(ops) == 14 and len({(o[2], v) for o, v in zip(ops, value)}) == 14
    height, home = (0, 1, 2, 3), dict(zip('abcde', (2, 3, 3, 2, 1)))     # A at the branching point
    d = lambda i, r: 0 if i == home[r] else height[i]+height[home[r]]
    order = play(ops, [F(a, 100) for a in range(14)], d)[1]
    assert all(value[order[r][-1]] == v for r, v in last.items())
    registers = [(ops[order[r][-1]][0], [ops[a][0] for a in order[r][:-1]]) for r in 'abcde']
    for i in range(4):                                     # every thread first writes the registers it wins
        won = [registers['abcde'.index(o[2])][0] == i for o in ops if o[0] == i]
        assert won == sorted(won, reverse=True)
    s, size = z3.Solver(), lambda x: z3.If(x >= 0, x, -x)
    p, q, a = ([z3.Real(f'{c}{k}') for k in range(5)] for c in 'pqa')
    for r, (w, others) in enumerate(registers):            # a win comes before the thread's losses
        s.add([a[j]+size(p[j]-q[r]) < a[w]+size(p[w]-q[r]) for j in others])
    assert s.check() == z3.unsat
    print('fourteen writes: possible on three branches, impossible on a line')


def six_points():
    """Writes with complete landing orders miss an equilateral triangle that reads can test."""
    d = {}
    for i, j in product(range(3), repeat=2):
        d['a', i, 'y', j] = d['y', j, 'a', i] = F(1 if i == j else 2)
    for c, sides in (('a', (12, 15, 18)), ('y', (22, 24, 26))):
        for (i, j), x in zip(combinations(range(3), 2), sides):
            d[c, i, c, j] = d[c, j, c, i] = F(x, 10)
    points = [(c, i) for c in 'ay' for i in range(3)]
    dd = lambda p, q: 0 if p == q else d[p+q]
    assert all(dd(p, r) <= dd(p, q)+dd(q, r) for p, q, r in permutations(points, 3))
    assert not any(dd(p, q) == dd(q, r) == dd(p, r) for p, q, r in combinations(points, 3))
    assert all(dd(('a', i), ('y', j)) == (i != j)+1 for i, j in product(range(3), repeat=2))
    print('six points without an equilateral triangle that writes cannot tell from one')


def eight_writes():
    """With complete landing orders eight writes show motion. The threads change places between two rounds."""
    ops = [(0, 'W', 'x'), (0, 'W', 'y'), (0, 'W', 'y'), (0, 'W', 'x'), (1, 'W', 'y'), (1, 'W', 'x'), (1, 'W', 'x'), (1, 'W', 'y')]
    t = [F(x, 100) for x in (0, 2, 100000, 100002, 1, 3, 100001, 100003)]
    home = {'x': 0, 'y': 1}

    def lands(a):
        i, _, r = ops[a]
        place = min(t[a]/1000, 1)                          # thread 1 goes from 0 to 1, thread 0 back
        return t[a]+abs((place if i else 1-place)-home[r])
    order = {r: sorted((a for a in range(8) if ops[a][2] == r), key=lands) for r in 'xy'}
    assert order == {'x': [5, 0, 3, 6], 'y': [1, 4, 7, 2]}
    # A resting table would need both signs of one difference: a loop through 1, 4, 5, 0 and one through 2, 3, 6, 7.
    turn = lambda loop: {k: sum(c for c, i, r in ((1, *ops[b][::2]) for b in loop[1::2]) if (i, r) == k)
                         - sum(1 for a in loop[::2] if ops[a][::2] == k) for k in product((0, 1), 'xy')}
    one, other = turn((1, 4, 5, 0)), turn((3, 6, 7, 2))
    assert all(one[k] == -other[k] for k in one) and any(one.values())
    print('eight writes with landing orders: possible in motion, impossible at rest')


# ---------------------------------------------------------------- one read and last values, or two reads

def walk_program(walk, two):
    """A closed walk through registers. Step k starts at the write of the value k+1."""
    rows, last = [], {}
    for k, (p, step) in enumerate(walk):
        q, v, w = walk[(k+1) % len(walk)][0], k+1, (k+1) % len(walk)+1
        if step == 'message':
            rows.append([('R', p, v), ('W', q, w)])
        else:
            rows.append([('R', p, v), ('W', f'y{k}', 0)]+[('R', f'y{k}', 1)]*two)
            rows.append([('W', f'y{k}', 1), ('W', q, w)])
            if not two:
                last[f'y{k}'] = 1
    return rows, last


def possible(rows, last, given):
    """Some metric extends the given distances of registers and allows the outcome. Exact."""
    s, registers = z3.Solver(), sorted({x for row in rows for _, x, _ in row})
    points, d = list(range(len(rows)))+registers, {}
    for i, a in enumerate(points):
        d[a, a] = z3.RealVal(0)
        for b in points[:i]:
            d[a, b] = d[b, a] = z3.RealVal(given[a, b]) if (a, b) in given else z3.Real(f'd{b}_{a}')
    s.add([x >= 0 for x in d.values()])
    s.add([d[a, c] <= d[a, b]+d[b, c] for a, b, c in permutations(points, 3)])
    ops = [(i, k, x, v) for i, row in enumerate(rows) for k, x, v in row]
    t = [z3.Real(f't{a}') for a in range(len(ops))]
    m = [t[a]+(d[i, x] if k == 'W' else -d[i, x]) for a, (i, k, x, _) in enumerate(ops)]
    s.add([t[a] < t[a+1] for a in range(len(ops)-1) if ops[a][0] == ops[a+1][0]])
    writes = [a for a, o in enumerate(ops) if o[1] == 'W']
    s.add([m[a] != m[b] for a, b in combinations(writes, 2) if ops[a][2] == ops[b][2]])
    for a, (i, k, x, v) in enumerate(ops):
        others = [b for b in writes if ops[b][2] == x and ops[b][3] != v]
        if k == 'R':
            w, = (b for b in writes if ops[b][2:] == (x, v))
            s.add(m[w] <= m[a])
            s.add([m[b] < m[w] if ops[b][0] == i and b < a else z3.Or(m[b] < m[w], m[b] > m[a]) for b in others])
        elif last.get(x) == v:
            s.add([m[b] < m[a] for b in others])
    return s.check() == z3.sat


def walks(rng, seconds):
    """Theorem 3 at rest: the outcome of a walk is possible exactly if its links are longer than its messages."""
    start, count = time.time(), {True: 0, False: 0}
    while time.time()-start < seconds:
        sides = [rng.randint(1, 6) for _ in range(3)]
        if 2*max(sides) > sum(sides):
            continue
        given = {}
        for (p, q), x in zip(('AB', 'BC', 'AC'), sides):
            given[p, q] = given[q, p] = x
        walk = [(rng.choice('ABC'), rng.choice(('message', 'link'))) for _ in range(rng.randint(2, 4))]
        steps = [(given.get((p, walk[(k+1) % len(walk)][0]), 0), s) for k, (p, s) in enumerate(walk)]
        room = sum(x if s == 'link' else -x for x, s in steps)
        for two in (False, True):
            rows, last = walk_program(walk, two)
            assert max(sum(o[0] == 'R' for o in row) for row in rows) == 1+(two and any(s == 'link' for _, s in walk))
            assert possible(rows, last, given) == (room > 0)
        count[room > 0] += 1
    print(f'one read and last values, or two reads: {count[True]} walks possible, {count[False]} impossible, as the lengths say')


def motion(rng, rounds):
    """Theorem 3 with motion: replay the program of the pattern of random events on moving lines."""
    largest = 0
    for _ in range(rounds):
        k = rng.randint(2, 4)
        start, speed = ([(rng.uniform(-s, s), rng.uniform(-s, s)) for _ in range(k)] for s in (1, .6))
        at = lambda p, t: tuple(x+v*t for x, v in zip(start[p], speed[p]))

        def arrive(p, q, t):
            here, lo, hi = at(p, t), t, t+1
            while dist(here, at(q, hi)) > hi-t:
                hi = t+2*(hi-t)
            for _ in range(60):
                mid = (lo+hi)/2
                lo, hi = (mid, hi) if dist(here, at(q, mid)) > mid-t else (lo, mid)
            return hi if p != q else t
        events = [sorted(rng.uniform(-3, 3) for _ in range(rng.randint(1, 4))) for _ in range(k)]
        marks = [(p, j, s) for p in range(k) for j, s in enumerate(events[p])]
        close = [abs(arrive(p, q, s)-u) for p, _, s in marks for q, _, u in marks if p != q]
        close += [b-a for row in events for a, b in zip(row, row[1:])]
        h = min(close, default=1)/200
        if h < 1e-6:
            continue
        ops, thread, relays = [], 0, 0                     # (thread, line of the thread, time, kind, register, value)
        fine = h/len(marks)**2                             # relays leave this far apart, and are read much sooner
        for p, j, s in marks:
            writer, tests = thread, 0
            thread += 1
            if j:
                ops.append((writer, p, events[p][j-1]+fine/100, 'R', (p,), ('e', p, j-1)))
            for q, i, u in marks:
                if q == p:
                    continue
                if arrive(q, p, u) < s:                    # (q, i) reaches (p, j)
                    note, leave, relays = ('m', q, i, p, j), u+h+relays*fine, relays+1
                    ops += [(thread, q, u+h/2, 'R', (q,), ('e', q, i)), (thread, q, leave, 'W', (p,), note)]
                    thread, seen, line = thread+1, arrive(q, p, leave), p
                elif arrive(p, q, s) > u:                  # (p, j) misses (q, i)
                    note, seen, line = ('e', q, i), u, q
                else:
                    continue                               # (p, j) reaches (q, i), which is tested there
                tests += 1
                y = ('y', p, j, q, i)
                ops += [(thread, line, seen+fine/100, 'R', (line,), note), (thread, line, seen+fine/50, 'W', y, 0),
                        (thread, line, 1e3, 'R', y, 1), (writer, p, s-tests*fine, 'W', y, 1)]
                thread += 1
            ops.append((writer, p, s, 'W', (p,), ('e', p, j)))
        home = {**{(p,): p for p in range(k)}, **{o[4]: o[1] for o in ops if o[3] == 'W' and o[5] == 0}}
        lands = {}
        for _, p, t, kind, x, v in ops:
            if kind == 'W':
                lands.setdefault(x, []).append((arrive(p, home[x], t), v))
        for i, p, t, kind, x, v in ops:
            if kind == 'R':
                assert home[x] == p and max(e for e in lands[x] if e[0] < t)[1] == v, (x, v)
        assert all(max(lands[x])[1] == 1 for x in lands if x[0] == 'y')
        largest = max(largest, len(ops))
    print(f'programs of random events on moving lines replayed, up to {largest} operations')


def main():
    rng = random.Random(1)
    one_read(rng, 4)
    writes_only(rng, 2)
    star_test()
    six_points()
    eight_writes()
    walks(rng, 8)
    motion(rng, 60)


if __name__ == '__main__':
    main()
