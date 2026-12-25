"""What do register programs see of parts at rest?  (COMPLETE.md)

A table d gives the delay d[a][b] of a signal from part a to part b.  It obeys the triangle
inequality and need not be symmetric.  Checked here:

  * normal form: whenever an execution has a schedule it has one with room in every
    comparison, so the tables on which an outcome is possible form an open cone;
  * the walk construction: for an integer combination of delays around closed loops it
    gives programs whose reads all return 1 exactly on the tables where the combination
    is negative, wherever the bits are stored (schedules are replayed exactly, the
    impossible cases are refuted by exact linear arithmetic over all bit positions);
  * comparisons: one fixed program of 4p + 6q operations returns all ones exactly when
    q times one round trip exceeds p times another, for every table and not only near a
    tight one;
  * the lower bound: test the two layers of sites and the cycle attaining equality for
    ratios and a directed triangle, in exact arithmetic;
  * other fixed programs: 24 operations fail exactly when one of three threads lies between
    the other two, 15 operations on three threads run exactly when the delays are not
    symmetric up to clock offsets, 180 operations run in space and not in the plane;
  * rankings by distance become one fixed program, which is the reduction behind the
    hardness statement.

Run:  .venv/bin/python -B observation/physical-memory/complete_check.py [--show]
"""
import math
import random
import sys
from fractions import Fraction as F
from itertools import combinations, permutations, product

import z3

from ladder_check import executions, programs, read_cases, simulate


# ---- tables of delays

def closure(d):
    n = len(d)
    d = [row[:] for row in d]
    for k in range(n):
        for a in range(n):
            for b in range(n):
                d[a][b] = min(d[a][b], d[a][k] + d[k][b])
    return d


def table(rng, n, symmetric, top=12):
    d = [[F(0) if a == b else F(rng.randint(1, top)) for b in range(n)] for a in range(n)]
    if symmetric:
        for a, b in combinations(range(n), 2):
            d[b][a] = d[a][b]
    return closure(d)


def clone(rng, d):
    """The same table with its last part replaced by a second copy of another part."""
    n, twin = len(d), rng.randrange(len(d) - 1)
    pick = lambda a: twin if a == n - 1 else a
    return [[d[pick(a)][pick(b)] for b in range(n)] for a in range(n)]


def euclid(points):
    return closure([[F(math.dist(p, q)) for q in points] for p in points])


def mix(d1, d2, share):
    return [[share * x + (1 - share) * y for x, y in zip(r1, r2)] for r1, r2 in zip(d1, d2)]


# ---- loops and closed walks

def lift(k):
    """k[a, b] for a < b is an integer.  Returns an integer loop c on ordered pairs with
    c[a, b] + c[b, a] = -s k[a, b], where s is 1 if the odd pairs form closed trails and 2
    if not.  For a symmetric table <c, d> < 0 says that the sum of k d is positive."""
    odd = {}
    for (a, b), v in k.items():
        if v % 2:
            odd.setdefault(a, []).append(b)
            odd.setdefault(b, []).append(a)
    if any(len(v) % 2 for v in odd.values()):
        return {e: -v for (a, b), v in k.items() for e in ((a, b), (b, a)) if v}
    flow = {}
    for start in sorted(odd):
        while odd[start]:
            a = start
            while odd[a]:
                b = odd[a].pop()
                odd[b].remove(a)
                flow[a, b], flow[b, a] = 1, -1
                a = b
    c = {}
    for (a, b), v in k.items():
        c[a, b], c[b, a] = (-v + flow.get((a, b), 0)) // 2, (-v - flow.get((a, b), 0)) // 2
    return {e: v for e, v in c.items() if v}


def chain(walk):
    c = {}
    for a, b, kind in walk:
        e, s = ((a, b), 1) if kind == 'M' else ((b, a), -1)
        c[e] = c.get(e, 0) + s
    return {e: v for e, v in c.items() if v}


def closed_walk(c):
    """One closed walk of steps (from, to, kind).  A message step a -> b counts +[a -> b],
    a link step a -> b counts -[b -> a]; the walk adds up to the loop c."""
    steps, balance, group = [], {}, {}
    for (a, b), v in sorted(c.items()):
        steps += [(a, b, 'M')] * v if v > 0 else [(b, a, 'L')] * -v
        balance[a], balance[b] = balance.get(a, 0) + v, balance.get(b, 0) - v
    assert steps and not any(balance.values()), 'not a loop'

    def find(a):
        while group.setdefault(a, a) != a:
            a = group[a]
        return a
    for a, b, _ in steps:
        group[find(a)] = find(b)
    roots = sorted({find(a) for a in balance})
    for r in roots[1:]:                                 # a message out and a link back cancel
        steps += [(roots[0], r, 'M'), (r, roots[0], 'L')]
    out = {}
    for s in steps:
        out.setdefault(s[0], []).append(s)
    stack, walk = [(steps[0][0], None)], []
    while stack:
        a, came = stack[-1]
        if out.get(a):
            s = out[a].pop()
            stack.append((s[1], s))
        else:
            stack.pop()
            if came:
                walk.append(came)
    walk.reverse()
    assert len(walk) == len(steps) and all(s[1] == t[0] for s, t in zip(walk, walk[1:] + walk[:1]))
    assert chain(walk) == c
    return walk


def gain(walk, d):
    """Links minus messages.  The outcome forces this to be positive."""
    return sum(d[b][a] if kind == 'L' else -d[a][b] for a, b, kind in walk)


# ---- the program of a walk, with a schedule

def block(walk, d, tag, weights):
    unit = gain(walk, d) / sum(weights)
    assert unit > 0
    rows, home, late, t = [], {}, [], F(0)
    for k, (a, b, kind) in enumerate(walk):
        bit = (tag, k)
        home[bit] = a
        if kind == 'M':                                 # a writes 1, b reads 1
            arrive = t + d[a][b] + unit * weights[2 * k]
            rows += [(a, t, 'W', bit, 1), (b, arrive, 'R', bit, 1)]
        else:                                           # a writes 0, b writes 1, a reads 1 at the end
            arrive = t - d[b][a] + unit * weights[2 * k]
            rows += [(a, t, 'W', bit, 0), (b, arrive, 'W', bit, 1)]
            late.append((a, bit))
        t = arrive + unit * weights[2 * k + 1]
    assert t == 0
    return rows, home, late


def comparison(a, b, c, e, p, q):
    """The block that forces q r(c, e) > p r(a, b), where r is the round trip between two
    threads (twice the distance in a symmetric table).  The gaps of the schedule are in
    fixed proportions, which makes the local orders the same for every table."""
    p, q = p // math.gcd(p, q), q // math.gcd(p, q)
    shared = {a, b} & {c, e}
    assert len(shared) < 2
    if shared:
        s = shared.pop()
        mid, end = (b if a == s else a), (e if c == s else c)
        walk = [(s, mid, 'M'), (mid, s, 'M')] * p + [(s, end, 'L'), (end, s, 'L')] * q
    else:
        walk = [(a, b, 'M'), (b, a, 'M')] * p + [(a, c, 'M')] + [(c, e, 'L'), (e, c, 'L')] * q + [(c, a, 'L')]
    return walk, [q, 1] * len(walk)


def even(walk):
    return walk, None


def experiment(blocks, d):
    """Rows (thread, time, kind, bit, value) and the thread at which each bit is stored.
    One block per walk, one after another; all the reads of link bits come last.  Without
    given weights the gaps are equal, and random if that makes two times of a thread equal."""
    rng = random.Random(0)
    rows, home, late, clock = [], {}, [], F(0)
    for tag, (walk, given) in enumerate(blocks):
        weights = given or [1] * (2 * len(walk))
        while True:
            part, where, reads = block(walk, d, tag, weights)
            if len({(r[0], r[1]) for r in part}) == len(part):
                break
            assert not given
            weights = [rng.randint(1, 97) for _ in weights]
        shift = clock - min(r[1] for r in part)
        rows += [(i, t + shift, kind, bit, v) for i, t, kind, bit, v in part]
        clock = max(r[1] for r in rows) + gain(walk, d) + 1     # after the last landing of the block
        home.update(where)
        late += reads
    for a, bit in late:
        rows.append((a, clock, 'R', bit, 1))
        clock += 1
    return rows, home


def program(rows):
    """What each thread does, in its own order: (kind, bit, value written or returned)."""
    return tuple((i, tuple(r[2:] for r in sorted(rows, key=lambda r: r[1]) if r[0] == i))
                 for i in sorted({r[0] for r in rows}))


def show(title, prog):
    print(title)
    names = {}
    for i, ops in prog:
        text = []
        for kind, bit, v in ops:
            name = names.setdefault(bit, 'abcdefghijklmnop'[len(names)])
            text.append(f'{name} := {v}' if kind == 'W' else f'read {name}')
        print(f'  thread {i}: ' + '; '.join(text))


def size(prog):
    return sum(len(ops) for _, ops in prog)


def replay(rows, home, d):
    """Run the ladder's simulator on the schedule.  True if every read returns its value."""
    ev = [(i, kind, bit) for i, _, kind, bit, _ in rows]
    seen = [t + d[i][home[bit]] if kind == 'W' else t - d[home[bit]][i] for i, t, kind, bit, _ in rows]
    rf, _ = simulate(ev, [r[1] for r in rows], seen)
    return all((0 if w is None else rows[w][4]) == rows[r][4] for r, w in rf.items())


def run(blocks, d):
    rows, home = experiment(blocks, d)
    assert replay(rows, home, d)
    return program(rows)


# ---- exact decisions

def number(x):
    return z3.RealVal(str(F(x)))


def possible(prog, d, symmetric=False):
    """Can every read of the program return its value when thread i sends to thread j with
    delay d[i][j] and each bit sits anywhere, in any extension of the table that keeps the
    triangle inequality?  Every landing order and every source of every read is tried."""
    ev, val = [], []
    for i, ops in prog:
        for kind, bit, v in ops:
            ev.append((i, kind, bit))
            val.append(v)
    n, threads = len(ev), [i for i, _ in prog]
    t = z3.RealVector('t', n)
    s = z3.Solver()
    om, rho = {}, {}
    for x in sorted({e[2] for e in ev}):
        for i in threads:
            om[i, x] = z3.Real(f'o{i}_{x}')
            rho[i, x] = om[i, x] if symmetric else z3.Real(f'r{i}_{x}')
            s.add(om[i, x] >= 0, rho[i, x] >= 0)
        for i in threads:
            for j in threads:
                s.add(om[i, x] + rho[j, x] >= number(d[i][j]))
                if i != j:
                    s.add(om[i, x] <= number(d[i][j]) + om[j, x], rho[i, x] <= rho[j, x] + number(d[j][i]))
    m = [t[e] + om[ev[e][0], ev[e][2]] if ev[e][1] == 'W' else t[e] - rho[ev[e][0], ev[e][2]] for e in range(n)]
    s.add([t[a] < t[a + 1] for a in range(n - 1) if ev[a][0] == ev[a + 1][0]])
    for x in sorted({e[2] for e in ev}):
        writes = [e for e in range(n) if ev[e][1:] == ('W', x)]
        reads = [e for e in range(n) if ev[e][1:] == ('R', x)]
        sources = [[w for w in writes if val[w] == val[r]] + ([None] if val[r] == 0 else []) for r in reads]
        options = []
        for order in permutations(writes):
            for choice in product(*sources):
                cases = read_cases(ev, dict(zip(reads, choice)), {x: order})
                if cases is None:
                    continue
                parts = [m[a] < m[b] for a, b in zip(order, order[1:])]
                parts += [z3.Or([z3.And([m[a] < m[b] if strict else m[a] <= m[b] for a, b, strict in alt])
                                 for alt in case]) for case in cases]
                options.append(z3.And(parts))
        s.add(z3.Or(options))
    return s.check() == z3.sat


def schedule(ev, rf, mo, where, d, room):
    """Does this execution have a schedule with every part at its place in the table?  With
    room, every comparison must hold with one common positive margin."""
    cases = read_cases(ev, rf, mo)
    if cases is None:
        return False
    n = len(ev)
    t, mu = z3.RealVector('t', n), z3.Real('mu')
    delay = lambda a, b: number(d[where[a]][where[b]])
    m = [t[e] + delay(ev[e][0], ev[e][2]) if ev[e][1] == 'W' else t[e] - delay(ev[e][2], ev[e][0]) for e in range(n)]
    less = (lambda a, b, strict: a + mu <= b) if room else (lambda a, b, strict: a < b if strict else a <= b)
    s = z3.Solver()
    s.add(mu > 0)
    s.add([less(t[a], t[b], True) for a, b in combinations(range(n), 2) if ev[a][0] == ev[b][0]])
    s.add([less(m[a], m[b], True) for order in mo.values() for a, b in zip(order, order[1:])])
    s.add([z3.Or([z3.And([less(m[a], m[b], strict) for a, b, strict in alt]) for alt in case]) for case in cases])
    return s.check() == z3.sat


# ---- checks

def normal_form(rng):
    """Weak comparisons only run from a landing to a view, and room never costs anything."""
    tried = found = 0
    for shape, rate in (((2, 2), 1.0), ((2, 1, 1), 0.3), ((3, 2), 0.04)):
        where = {**{i: i for i in range(len(shape))}, 'x': len(shape), 'y': len(shape) + 1}
        for threads in programs(shape, 'xy'):
            for ev, rf, mo in executions(threads):
                for case in read_cases(ev, rf, mo) or []:
                    assert all(strict or (ev[a][1], ev[b][1]) == ('W', 'R') for alt in case for a, b, strict in alt)
                if rng.random() > rate:
                    continue
                d = table(rng, len(where), rng.random() < 0.5, top=4)
                if rng.random() < 0.3:
                    d = clone(rng, d)
                plain = schedule(ev, rf, mo, where, d, False)
                assert plain == schedule(ev, rf, mo, where, d, True), (ev, rf, mo, d)
                tried += 1
                found += plain
    print(f'normal form: {tried} executions on random tables, {found} with a schedule, '
          'each of them also with room in every comparison')


def random_loop(rng, n):
    c = {}
    for _ in range(rng.randint(1, 2)):
        loop, sign = rng.sample(range(n), rng.randint(2, n)), rng.choice((1, -1))
        for a, b in zip(loop, loop[1:] + loop[:1]):
            c[a, b] = c.get((a, b), 0) + sign
    return {e: v for e, v in c.items() if v}


def walks_at_random(rng, n, symmetric, rounds):
    loops = programs_seen = refuted = replayed = 0
    while loops < rounds:
        if symmetric:
            c = lift({pair: v for pair in combinations(range(n), 2) if (v := rng.randint(-2, 2))})
        else:
            c = random_loop(rng, n)
        if not c:
            continue
        walk = closed_walk(c)
        value = lambda d: sum(v * d[a][b] for (a, b), v in c.items())
        tables = [table(rng, n, symmetric) for _ in range(20)]
        tables += [clone(rng, d) for d in tables[:4]]
        inside = [d for d in tables if value(d) < 0]
        outside = [d for d in tables if value(d) >= 0]
        if not inside:
            continue
        loops += 1
        edge = [mix(d, e, value(e) / (value(e) - value(d))) for d, e in zip(inside, outside)]
        assert all(value(d) == 0 for d in edge)
        family = {}
        for d in inside:
            assert gain(walk, d) == -value(d)
            family.setdefault(run([even(walk)], d), d)
            replayed += 1
        for prog, d in list(family.items())[:2]:
            assert possible(prog, d, symmetric)
            for other in outside[:3] + edge[:2]:
                assert not possible(prog, other)
                refuted += 1
        programs_seen += len(family)
    kind = 'symmetric' if symmetric else 'directed'
    print(f'{n} threads, {kind} tables: {loops} random combinations, {replayed} tables replayed, '
          f'{programs_seen} programs, {refuted} refutations on tables where the combination is not negative')


def fixed(blocks, inside, outside, symmetric=True, sample=3):
    """One program for all the tables inside; it is impossible on the tables outside."""
    progs = {run(blocks, d) for d in inside}
    assert len(progs) == 1, len(progs)
    prog = progs.pop()
    assert not any(possible(prog, d) for d in outside)
    assert all(possible(prog, d, symmetric) for d in inside[:sample])
    return prog


def triangle(a, b, c):
    return [[0, a, c], [a, 0, b], [c, b, 0]]             # d01, d12, d02


def price():
    """The price of a comparison, COMPLETE.md. Test the construction, not the general proof."""
    h = F(1, 16)

    def check(d, walk, length, symmetric):
        coeff = chain(walk)
        assert len(walk) == sum(map(abs, coeff.values())) == length
        assert gain(walk, d) == 0
        n = len(d)
        expanded = []
        for a in range(2*n):
            row = []
            for b in range(2*n):
                i, j = a % n, b % n
                c = coeff.get((i, j), 0)
                change = 0 if a//n == b//n else h if i == j else -h*((c > 0) - (c < 0))
                row.append(d[i][j] + change)
            expanded.append(row)
        assert closure(expanded) == expanded
        assert [row[:n] for row in expanded[:n]] == d
        assert all(expanded[i][j] > 0 for i, j in permutations(range(2*n), 2))
        assert symmetric == all(expanded[i][j] == expanded[j][i] for i, j in permutations(range(2*n), 2))
        # In the optimal construction each register is at the departing label. Its copy
        # adds h to the departing write. The other leg of every step loses exactly h.
        yes = [[expanded[i][j+n] if i != j else 0 for j in range(n)] for i in range(n)]
        assert gain(walk, yes) == length*h
        cost = 0
        for i, j, kind in walk:
            cell = n+i
            cost += expanded[i][cell] + (expanded[cell][j] if kind == 'M' else -expanded[j][cell])
        assert cost == 0
        rows, _ = experiment([even(walk)], yes)
        assert sum(kind == 'W' or walk[x[1]][2] == 'M' for _, _, kind, x, _ in rows) == 2*length

    for p, q in product(range(1, 8), repeat=2):
        if math.gcd(p, q) == 1:
            walk, _ = comparison(0, 1, 0, 2, p, q)
            assert sum(map(abs, lift({(0, 1): -p, (0, 2): q}).values())) == 2*(p+q)
            check(triangle(q, max(p, q), p), walk, 2*(p+q), True)
    turn = [(i, (i+1) % 3, kind) for kind in 'ML' for i in range(3)]
    check(triangle(1, 1, 1), turn, 6, False)
    print('two layers: the optimal cycle is tight for coprime ratios through 7 and a named directed triangle')


def comparisons(rng):
    """One program for each comparison of two round trips, on every table."""
    total = 0
    for symmetric in (True, False):
        round_trip = lambda d, a, b: d[a][b] + d[b][a]
        for p, q in ((1, 1), (2, 1), (1, 3), (3, 2), (5, 3), (5, 4), (2, 7), (7, 5)):
            for pairs, n in (((0, 1, 0, 2), 3), ((0, 1, 2, 3), 4)):
                a, b, c, e = pairs
                value = lambda d: q * round_trip(d, c, e) - p * round_trip(d, a, b)
                tables = [table(rng, n, symmetric) for _ in range(30)]
                tables += [table(rng, n, symmetric, top=60) for _ in range(30)]
                tables += [clone(rng, d) for d in tables[:10]]
                if symmetric and n == 3:                 # from far inside up to the tight case
                    tables += [triangle(F(1), F(1), F(p, q) + F(j * j, 40)) for j in range(1, 7)
                               if F(p, q) + F(j * j, 40) <= 2]
                    tables += [triangle(F(1), F(1), F(p, q) + F(1, 10 ** j)) for j in (2, 4, 6) if p < 2 * q]
                inside = [d for d in tables if value(d) > 0]
                outside = [d for d in tables if value(d) <= 0]
                edge = [mix(d, o, value(o) / (value(o) - value(d))) for d, o in zip(inside, outside) if value(o) < 0]
                prog = fixed([comparison(a, b, c, e, p, q)], inside, outside[:2] + edge[:2], symmetric, sample=2)
                assert size(prog) == 4 * p + 6 * q + (5 if n == 4 else 0)
                total += len(inside)
    print(f'comparisons of two round trips: for 8 ratios, with and without a shared thread, on symmetric and on '
          f'directed tables, one program of 4p + 6q operations (5 more without a shared thread) runs on all '
          f'{total} tables where the comparison holds and on none tried where it fails')

    rect = [(0, 1, 2, 5, 3), (2, 1, 0, 5, 4), (3, 2, 1, 5, 3), (3, 0, 1, 5, 4)]         # q d(s, e) > p d(s, m)
    blocks = [comparison(s, mid, s, e, p, q) for s, mid, e, p, q in rect]
    quad = lambda a, b, c, e, x, y: closure([[0, a, x, e], [a, 0, b, y], [x, b, 0, c], [e, y, c, 0]])
    flat = quad(*map(F, (3, 4, 3, 4, 5, 5)))
    inside = [quad(F(299, 100), F(399, 100), F(299, 100), F(399, 100), F(5), F(5)),
              quad(F(1), F(3, 2), F(1), F(3, 2), F(5, 2), F(5, 2)), quad(F(1), F(3), F(1), F(3), F(4), F(4)),
              quad(F(1), F(1), F(1), F(1), F(2), F(2))]
    holds = lambda d: all(q * d[s][e] > p * d[s][mid] for s, mid, e, p, q in rect)
    assert all(holds(d) for d in inside) and not holds(flat)
    prog = fixed(blocks, inside, [flat], sample=1)
    assert size(prog) == 164
    print('the four comparisons of POSITIVE.md: one program of 164 operations for near and far cases alike, '
          'impossible on the flat rectangle')


def named(rng):
    # three threads, none between the other two
    blocks = [even([(a, b, 'M'), (b, c, 'L'), (c, a, 'L')]) for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1))]
    assert chain(blocks[0][0]) == {(0, 1): 1, (2, 1): -1, (0, 2): -1}
    inside = [triangle(*map(F, s)) for s in ((1, 1, 1), (3, 4, 5), (2, 3, 4), (7, 7, 13), (9, 2, 8), (50, 50, 1))]
    inside += [d for d in (table(rng, 3, True) for _ in range(60)) if all(
        d[a][b] < d[a][c] + d[c][b] for a, b, c in permutations(range(3)))]
    outside = [triangle(*map(F, s)) for s in ((1, 1, 2), (3, 4, 7), (7, 4, 3), (5, 9, 4), (2, 2, 0), (0, 3, 3))]
    prog = fixed(blocks, inside, outside)
    bits = len({op[1] for _, ops in prog for op in ops})
    assert (size(prog), bits) == (24, 9)
    print(f'no thread between the other two: one program of {size(prog)} operations on {bits} bits; '
          f'it runs on {len(inside)} proper triangles and on none of {len(outside)} degenerate ones')

    # delays that are not symmetric up to clock offsets, with three threads
    turn = [(0, 1, 'M'), (1, 2, 'M'), (2, 0, 'M'), (0, 1, 'L'), (1, 2, 'L'), (2, 0, 'L')]
    assert chain(turn) == {(0, 1): 1, (1, 2): 1, (2, 0): 1, (1, 0): -1, (2, 1): -1, (0, 2): -1}
    ring = lambda g: [[0, 1 - g, 1 + g], [1 + g, 0, 1 - g], [1 - g, 1 + g, 0]]
    tables = [table(rng, 3, False) for _ in range(400)] + [table(rng, 3, False, top=60) for _ in range(400)]
    tables += [clone(rng, table(rng, 3, False)) for _ in range(100)]
    inside = [ring(F(1, 10)), ring(F(1, 1000)), ring(F(3, 10))] + [d for d in tables if gain(turn, d) > 0]
    still = []
    for _ in range(4):                                   # symmetric tables with clocks set apart
        d, o = table(rng, 3, True), [F(rng.randint(-2, 2), 4) for _ in range(3)]
        still.append([[d[a][b] + (o[b] - o[a] if a != b else 0) for b in range(3)] for a in range(3)])
        assert gain(turn, still[-1]) == 0 and min(min(row) for row in still[-1]) >= 0
    prog = fixed([even(turn)], inside, still + [ring(F(-1, 10))], symmetric=False)
    assert size(prog) == 15
    print(f'forward loop faster than the reverse loop: one program of 15 operations on three threads runs on all '
          f'{len(inside)} such tables, and on no symmetric table with offset clocks or with the opposite turn')

    # a combination that is not a comparison of two round trips: how many programs?
    walk = closed_walk(lift({(0, 1): 2, (0, 2): -1, (0, 3): -1}))                        # 2 d01 > d02 + d03
    grid = [closure([[0, 1, x, y], [1, 0, 1, 1], [x, 1, 0, 1], [y, 1, 1, 0]])
            for x in (F(j, 5) for j in range(1, 10)) for y in (F(j, 5) for j in range(1, 10)) if x + y < 2]
    family = {}
    for d in grid:
        family.setdefault(run([even(walk)], d), []).append(d)
    cover = [sum(possible(prog, d, True) for d in grid) for prog in family]
    assert all(c >= len(v) for c, v in zip(cover, family.values()))
    print(f'2 d01 > d02 + d03 on {len(grid)} tables: the general construction uses {len(family)} programs of '
          f'{size(next(iter(family)))} operations; the widest of them runs on {max(cover)} tables')


def rankings(points, voters, choices):
    square = lambda p, q: sum((x - y) ** 2 for x, y in zip(p, q))
    out = []
    for v in voters:
        order = sorted(choices, key=lambda a: square(points[v], points[a]))
        if any(square(points[v], points[a]) == square(points[v], points[b]) for a, b in zip(order, order[1:])):
            return None
        out.append(tuple(order))
    return tuple(out)


def ranking_blocks(profile, voters):
    """Voter v is nearer to a than to b, for neighbours a, b in its ranking: ten operations each."""
    return [comparison(v, a, v, b, 1, 1) for v, order in zip(voters, profile) for a, b in zip(order, order[1:])]


def ranking_programs(rng):
    voters, choices = (0, 1), (2, 3, 4)
    agree = differ = 0
    for _ in range(3):
        while True:
            base = [(rng.randint(0, 40), rng.randint(0, 40)) for _ in range(5)]
            profile = rankings(base, voters, choices)
            if profile:
                break
        blocks = ranking_blocks(profile, voters)
        prog = run(blocks, euclid(base))
        assert size(prog) == 10 * len(blocks) == 40
        trials = [[(x + rng.randint(-3, 3), y + rng.randint(-3, 3)) for x, y in base] for _ in range(8)]
        trials += [[(rng.randint(0, 40), rng.randint(0, 40)) for _ in range(5)] for _ in range(10)]
        for points in trials:
            other = rankings(points, voters, choices)
            if other is None:
                continue
            d = euclid(points)
            if other == profile:
                assert run(blocks, d) == prog
                agree += 1
            else:
                differ += 1
            assert possible(prog, d, True) == (other == profile)
    print(f'rankings by distance in the plane: the program of a profile runs on all {agree} placements '
          f'with that profile and on none of {differ} with another')


def space_not_plane(rng):
    corners = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    profile = [(0, 1, 2, 3), (2, 3, 1, 0), (0, 2, 1, 3), (1, 3, 0, 2), (0, 3, 2, 1), (1, 2, 3, 0)]
    assert {frozenset(r[:2]) for r in profile} == {frozenset(p) for p in combinations(range(4), 2)}
    assert {r[3] for r in profile} == set(range(4))
    people = [tuple(sum(w * corners[a][k] for w, a in zip((4, 3, 2, 1), r)) for k in range(3)) for r in profile]
    points, voters = corners + people, tuple(range(4, 10))
    assert rankings(points, voters, range(4)) == tuple(profile)
    prog = run(ranking_blocks(profile, voters), euclid(points))
    assert size(prog) == 180 and len(prog) == 10

    def region(four, order):                            # is some point of the plane nearer in this order?
        x, y = z3.Reals('x y')
        s = z3.Solver()
        for a, b in zip(order, order[1:]):
            (ax, ay), (bx, by) = four[a], four[b]
            s.add(2 * x * (bx - ax) + 2 * y * (by - ay) < bx * bx + by * by - ax * ax - ay * ay)
        return s.check() == z3.sat
    trials = 150
    for _ in range(trials):
        four = [(rng.randint(-20, 20), rng.randint(-20, 20)) for _ in range(4)]
        assert not all(region(four, r) for r in profile)
    print(f'space and not the plane: six rankings of the corners of a tetrahedron give one program of '
          f'{size(prog)} operations on {len(prog)} threads, replayed in space; '
          f'in {trials} random placements of four points in the plane some ranking is missing')


if __name__ == '__main__':
    rng = random.Random(7)
    if '--show' in sys.argv:
        tri = [[0, 3, 5], [3, 0, 4], [5, 4, 0]]
        show('d02 > d01, ten operations, every read returns 1:', run([comparison(0, 1, 0, 2, 1, 1)], tri))
        turn = [(0, 1, 'M'), (1, 2, 'M'), (2, 0, 'M'), (0, 1, 'L'), (1, 2, 'L'), (2, 0, 'L')]
        ring = [[0, 1, 2], [2, 0, 1], [1, 2, 0]]
        show('loop 0 -> 1 -> 2 -> 0 faster than its reverse, fifteen operations, every read returns 1:',
             run([even(turn)], [[F(x) for x in row] for row in ring]))
    normal_form(rng)
    walks_at_random(rng, 3, False, 10)
    walks_at_random(rng, 4, False, 8)
    walks_at_random(rng, 3, True, 10)
    walks_at_random(rng, 4, True, 8)
    price()
    comparisons(rng)
    named(rng)
    ranking_programs(rng)
    space_not_plane(rng)
    print('all checks passed')
