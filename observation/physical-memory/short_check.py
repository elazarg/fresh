"""Exact witnesses and size bounds for SHORT.md.

.venv/bin/python -B observation/physical-memory/short_check.py [--full]
--full builds the C++20 enumeration in a temporary directory and checks every
surviving execution. The seven-operation lower bound runs in either mode.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import subprocess
import sys
import tempfile

import z3

from echo_check import free_flight, pair_and_third
from horizon_check import landing, pairs, placed, possible, rest_pair, view
from ladder_check import Rel, simulate, solve, tc, test, union
from pattern_check import execution_terms
from seven_check import local_models, parts

# A thread is a sequence of three-character tokens. W writes, R reads.
FLIGHT = ['Wx1', 'Rx1 Wx2 Wx2 Wy0 Ry1', 'Wy1 Rx0 Rx2 Wx0 Rx2']
SPEED = ['Wx1', 'Wy1 Rx0 Rx2 Wx3 Rx4 Wx5 Rx6', 'Rx1 Wx2 Wx4 Wx6 Wy0 Ry1']
THREE_LEGS = ['Rx1 Wx0 Wx1 Wy1', 'Ry1 Rx0', 'Wx1']
FOUR_LEGS = ['Wx1 Wy1 Rx0', 'Ry1 Rx0 Rx1 Wx0']


def program(rows):
    return [(i, [(op[0], op[1], int(op[2])) for op in row.split()]) for i, row in enumerate(rows)]


def forced_tags(rows):
    """Recover the unique coherent interpretation, by merging the threads at each cell."""
    result = [row.split() for row in rows]
    for cell in 'xy':
        def visit(heads, value, rank, tags):
            if not any(heads):
                yield tuple(sorted(tags))
            for i, thread in enumerate(heads):
                if not thread:
                    continue
                j, (kind, _, v) = thread[0]
                if kind == 'R' and v != value:
                    continue
                tag = rank + (kind == 'W')
                rest = heads[:i] + [thread[1:]] + heads[i+1:]
                yield from visit(rest, v, tag, tags + [(i, j, tag)])

        heads = [[(j, op) for j, op in enumerate(ops) if op[1] == cell] for _, ops in program(rows)]
        only, = set(visit(heads, 0, 0, []))
        for i, j, tag in only:
            result[i][j] = result[i][j][:2] + str(tag)
    return result


def replay(rows, world, lines, times):
    """Times on the normalized clocks of SHORT.md. Replay in raw null coordinates."""
    t, m, events, values = [], [], [], []
    for (i, ops), row in zip(program(rows), times, strict=True):
        assert all(a < b for a, b in zip(row, row[1:]))
        for (kind, x, value), s in zip(ops, row, strict=True):
            assert s > 0
            p, q = lines[i], lines[x]
            # The middle clock is u. Normalize each clock by the outgoing flash.
            u = landing(world, 0, p, F(s))
            assert u is not None and world[p].holds(u)
            effective = (landing if kind == 'W' else view)(world, p, q, u)
            if effective is None:
                assert kind == 'R'
                effective = F(-1)
            t.append(u)
            m.append(effective)
            events.append((i, kind, x))
            values.append(value)
    rf, _ = simulate(events, t, m)
    assert all(values[r] == (0 if w is None else values[w]) for r, w in rf.items())


def flight(b, c):
    # Work in clocks measured from the last pass and scaled by b-1.
    world = free_flight(b, c)
    P = lambda t: 1+b*t
    Q = lambda t: c*t
    gap = (c-1)/(8*b*c+4*b+4*c)
    v0, v1, z, u0, u1 = [j*gap for j in range(1, 6)]
    v2, v3 = Q(u1)+gap, Q(u1)+2*gap
    u2, u3 = P(v3)/c+gap, P(v3)/c+2*gap
    assert u3 < P(v0)
    rows = [[z], [u0, u1, u2, u3, P(v0)+gap], [v0, v1, v2, v3, Q(u2)+gap]]
    times = [[1+(b-1)*t for t in row] for row in rows]
    replay(FLIGHT, world, {0: 0, 1: 2, 2: 1, 'x': 0, 'y': 2}, times)


def speed_program(m):
    return ['Wx1', 'Wy1 Rx0 Rx2' + ' Wx0 Rx2'*m, 'Rx1' + ' Wx2'*(m+1) + ' Wy0 Ry1']


def speed(k, m=2):
    s, h = F(1), (k-m)/(10*k+6*m)
    t = k*(s+2*h)
    u, v = [s-2*h, s-h, t+h], [s+h, s+2*h]
    for _ in range(m):
        u.append(t+2*h)
        t += 1+3*h
        u.append(t+h)
        v.append(t/k)
    assert t/k+h < s+1-2*h
    v.extend([t/k+h, s+1+h])
    lines = {0: 0, 1: 1, 2: 2, 'x': 0, 'y': 2}
    replay(speed_program(m), pair_and_third(k), lines, [[s], u, v])
    if m == 2:
        replay(SPEED, pair_and_third(k), lines, [[s], u, v])


def leg_program(n):
    # Fresh tags on x. A tag can be arbitrarily large.
    if n % 2:
        rows = [[('R', 'x', 1)], [], [('W', 'x', 1)]]
        receiver, rounds = 0, (n-3)//2
    else:
        rows = [ops for _, ops in program(['Wx1 Wy1', 'Ry1 Rx0 Rx1'])]
        receiver, rounds = 1, (n-2)//2
    for tag in range(2, rounds+2):
        rows[receiver].append(('W', 'x', tag))
        receiver = 1-receiver
        rows[receiver].append(('R', 'x', tag))
    if n % 2:
        tag = rounds+2
        rows[receiver].extend([('W', 'x', tag), ('W', 'x', tag+1), ('W', 'y', 1)])
        rows[1-receiver].extend([('R', 'y', 1), ('R', 'x', tag)])
    assert sum(map(len, rows)) == n+3+n%2
    return list(enumerate(rows))


def route_check():
    # The general family swaps the two long threads in FLIGHT.
    assert speed_program(1) == [FLIGHT[0], FLIGHT[2], FLIGHT[1]]
    for m, world, expected in [
        (1, free_flight(4, 4), (0, 1, 2)),
        (1, free_flight(2, 3), (0, 1, 2)),
        (2, pair_and_third(2), None),
        (2, pair_and_third(3), (0, 1, 2)),
    ]:
        execution = test(forced_tags(speed_program(m)))
        solver = z3.Solver()
        lines, issue, effective = placed(execution[0], world, solver)
        solver.add(execution_terms(*execution, issue, effective))
        for x, u, v in product(range(3), repeat=3):
            answer = solver.check(lines['x'] == x, lines[1] == u, lines[2] == v)
            assert answer == (z3.sat if (x, u, v) == expected else z3.unsat)
    print('Route comparison, all 27 role assignments in each of four worlds')


def witnesses():
    factors = [F(1001, 1000), F(21, 19), F(2), F(4), F(19)]
    for b, c in product(factors, repeat=2):
        flight(b, c)
    # Distinguish the two writes of 2 and the write of 0 on x.
    tagged = [['Wx1'], ['Rx1','Wx2','Wx4','Wy1','Ry2'], ['Wy2','Rx0','Rx2','Wx3','Rx4']]
    assert forced_tags(FLIGHT) == tagged
    assert forced_tags(['Wx3', 'Rx3 Wx4 Wx4 Wy0 Ry1', 'Wy1 Rx0 Rx4 Wx1 Rx4']) == tagged
    full = test(tagged, x='1234', y='12')
    assert not solve(*full, 'quasi') and solve(*full, 'aniso')
    # Theorem 5 in NETWORKS.md also uses the triangle inequality.
    twenty = test([row.split() for row in ['Wa1 Wb1 Rc1 Wd1 We1 Wf0 Rg1 Wh0 Rh1 Rf1',
                                          'Rb1 Wc1 Wh1 We0 Re1', 'Wf1 Wa0 Rd1 Wg1 Ra1']],
                  a='01', e='01', f='01', h='01')
    assert not solve(*twenty, 'quasi') and solve(*twenty, 'aniso')
    # If the later passer is faster, the two trip durations cross.
    for b, c in [(F(2), F(3)), (F(3), F(301, 100)), (F(3, 2), F(19))]:
        cross = 1/(c-b)
        early, late = cross/2, 2*cross
        P = lambda t: 1+b*t
        Q = lambda t: c*t
        gap = min(F(1, 8)/c, (Q(late)-P(early))/(8*c))
        rows = [[early, early+gap, late, late+gap],
                [Q(early+gap)+gap, Q(early+gap)+2*gap, P(late+gap)+gap, P(late+gap)+2*gap]]
        replay(['Wx1 Wy1 Wy2 Wx2', 'Ry1 Rx0 Rx2 Ry1'], free_flight(b, c),
               {0: 0, 1: 0, 'x': 1, 'y': 2}, [[1+(b-1)*t for t in r] for r in rows])
    print('11 operations, 25 post-pass schedules, directed triangle contradiction; 8 operations, 3 crossings')
    for k in [F(2001, 1000), F(5, 2), F(3), F(19), F(1000)]:
        speed(k)
    for k in [F(11, 10), F(1999, 1000), F(2), F(2001, 1000), F(4)]:
        assert possible(program(SPEED), pair_and_third(k)) == (k > 2)
    for m in range(1, 10):
        speed(m+F(1, 1000), m)
    assert forced_tags(speed_program(2)) == forced_tags(SPEED)
    print('14 operations, speed threshold and ternary variant, exact schedules for m = 1..9')
    route_check()
    for world, (a, b) in pairs().values():
        for legs, test_rows in [(3, THREE_LEGS), (4, FOUR_LEGS)]:
            assert possible(program(test_rows), world) == (max(a, b) >= legs)
    for n in range(2, 9):
        assert not possible(leg_program(n), rest_pair(n, n))
        assert possible(leg_program(n), rest_pair(n+1, n))
    print('7 operations on two bits, three- and four-leg tests on every pair, tagged family for 2..8 legs')


# ---- All coherent non-SC executions through six operations on two lines.

def small_cases(n):
    for shape in parts(n, n-2):
        if shape[1] < 2:
            continue
        ids = [i for i, k in enumerate(shape) for _ in range(k)]
        for tail in product(range(n//2), repeat=n-1):
            loc = (0, *tail)
            if any(a > 1+max(loc[:i]) for i, a in enumerate(loc) if i):
                continue
            groups = [[i for i in range(n) if loc[i] == a] for a in range(max(loc)+1)]
            if len(groups) < 2 or any(len({ids[i] for i in g}) < 2 for g in groups):
                continue
            if any(loc[i-k:i] > loc[i:i+k] for t, k in enumerate(shape)
                   for i in [sum(shape[:t])] if t and shape[t-1] == k):
                continue
            models = []
            for g in groups:
                labels = [ids[i] for i in g]
                # Pass False even on singleton threads. All local choices are needed.
                pool = local_models(tuple(labels.index(j) for j in labels), (False,)*len(g))
                models.append([item for item in pool if 'R' in item[0]])
            for choice in product(*models):
                events, rf, mo = [None]*n, {}, {}
                for x, (g, (kinds, reads, order, _)) in enumerate(zip(groups, choice)):
                    cell = chr(97+x)
                    for i, kind in zip(g, kinds):
                        events[i] = ids[i], kind, cell
                    rf.update({g[i]: None if j is None else g[j] for i, j in reads.items()})
                    mo[cell] = tuple(g[i] for i in order)
                case = Rel(events, rf, mo)
                if not case.sc():
                    yield case


def two_lines(x):
    n = x.n
    unbounded = False
    edges = union(x.mor, x.rfe, x.fr)
    po = [(i, j, 1) for i in range(n) for j in range(i+1, n) if x.po[i] >> j & 1]
    local = [(i, j) for i in range(n) for j in range(n) if edges[i] >> j & 1]
    sites = sorted({i for i, _, _ in x.ev}) + list(x.mo)
    # Scale by n+1 to turn strict bounds on times into unit slack.
    for q in product((0, 1), repeat=len(sites)-1):
        p = dict(zip(sites, (0, *q)))
        delta = [(n+1)*(p[i]^p[z])*(1 if k == 'W' else -1) for i, k, z in x.ev]
        bounds = po + [(i, j, 1+delta[i]-delta[j]) for i, j in local]
        t = [1]*n
        for _ in range(n-1):
            for i, j, d in bounds:
                t[j] = max(t[j], t[i]+d)
        if not all(t[j] >= t[i]+d for i, j, d in bounds):
            continue
        if any(all(t[a] < (3-(p[i]^side))*(n+1) for a, (i, _, _) in enumerate(x.ev)) for side in [0, 1]):
            m = [s+d for s, d in zip(t, delta)]
            assert simulate(x.ev, t, m) == (x.rf, x.mo)
            return True
        # Other placements could still work. Flag every case that needs a second look.
        unbounded = True
    assert not unbounded, (x.ev, x.rf, x.mo)
    return False


def six():
    for n, expected in [(4, (3, 1)), (5, (79, 37)), (6, (2595, 1371))]:
        counts = Counter(map(two_lines, small_cases(n)))
        assert (counts[True], counts[False]) == expected
        print(n, 'operations, two-line replays on (3,2) windows', counts[True], 'impossible even unbounded', counts[False])


# ---- The C++ enumeration leaves just the failures of stationary replay.

def parse(line):
    return test([block.split() for block in line.split('|')])


def cycles(x):
    ext = tc(union(x.rfe, x.fr, x.mor))

    def visit(path):
        u = path[-1]
        for v in range(x.n):
            if not (ext[u] >> v & 1) or v in path:
                continue
            if x.po[v] >> path[0] & 1:
                yield (*path, v)
            for w in range(path[0]+1, x.n):
                if x.po[v] >> w & 1 and w not in path:
                    yield from visit((*path, v, w))
    for a in range(x.n):
        yield from visit((a,))


def blocks(cycle, letters):
    # b >= c > 1. Track slope (b/c)^p c^q and signed reciprocal
    # monomials in the shift after division by that slope.
    p = q = 0
    plus, minus = [], []
    for i, u in enumerate(cycle):
        d = letters[u] if i % 2 == 0 else -letters[u]
        if d == -1:
            minus.append((p, q))
        p += (d == 1) - (d == -1)
        q += (d > 0) - (d < 0)
        if d == 1:
            plus.append((p, q))
    if p < 0 or q < 0:
        return False
    return any(all(a <= u and b <= v for (a, b), (u, v) in zip(terms, minus))
               for terms in permutations(plus, len(minus)))


def survives(x):
    routes = sorted((c[j:]+c[:j] for c in cycles(x) for j in range(0, len(c), 2)), key=len)
    names = sorted({i for i, _, _ in x.ev}) + list(x.mo)
    for p in product(range(3), repeat=len(names)):
        pos = dict(zip(names, p))
        letters = [(pos[i] if k == 'W' else -pos[z]) if pos[i] != pos[z] else 0 for i, k, z in x.ev]
        if not any(blocks(c, letters) for c in routes):
            return True
    return False


def final_writes(x):
    last = {i: j for j, (i, _, _) in enumerate(x.ev)}
    return [j for j in last.values() if x.ev[j][1] == 'W' and j not in x.rf.values()]


def finish(x):
    if x.n == 9:
        # One further operation must both follow one terminal write and read
        # the other. In either direction forwarding hides the required value.
        ends = final_writes(x)
        assert len(ends) == 2
        for u, v in [ends, ends[::-1]]:
            order = x.mo[x.ev[v][2]]
            assert any(x.ev[w][0] == x.ev[u][0] for w in order[order.index(v)+1:])
    else:
        assert x.n == 10 and not final_writes(x)
        # Explicit swaps in SHORT.md. The solver replays each new order.
        cell, j = ('a', 0) if x.ev[-1][0] == 1 else ('b', 1)
        order = list(x.mo[cell])
        order[j], order[j+1] = order[j+1], order[j]
        assert solve(x.ev, x.rf, {**x.mo, cell: tuple(order)}, 'quasi')


def enumerate_flight(limit):
    source = Path(__file__).with_name('short_search.cpp')
    with tempfile.TemporaryDirectory() as d:
        exe = Path(d) / 'search'
        subprocess.run(['g++', '-O3', '-std=c++20', str(source), '-o', str(exe)], check=True)
        output = subprocess.check_output([str(exe), str(limit)], text=True)
    counts, left = Counter(), Counter()
    for line in output.splitlines():
        x = Rel(*parse(line))
        counts[x.n] += 1
        assert x.coherent() and not solve(x.ev, x.rf, x.mo, 'quasi')
        if survives(x):
            left[x.n] += 1
            finish(x)
            print('Residual case', line)
    for n, count, exceptions in [(8, 3, 0), (9, 38, 2), (10, 402, 2)]:
        if n <= limit:
            assert (counts[n], left[n]) == (count, exceptions)
    print('Stationary failures', dict(counts), 'after the b >= c > 1 filter', dict(left))


if __name__ == '__main__':
    witnesses()
    six()
    if '--full' in sys.argv:
        enumerate_flight(10)
