"""A test for unequal loops anywhere in a stationary space. See LOOP.md.

.venv/bin/python -B observation/physical-memory/loop_check.py
"""
import subprocess
import tempfile
from itertools import product
from pathlib import Path

import z3

import minimal_check as m
from ladder_check import simulate, solve, test


NINE = ['Wx1 Wy1 Rx2 Ry1', 'Ry1 Wx2 Wy2', 'Ry2 Rx0']
EIGHT = ['Wx2 Wy1 Rx3 Ry1', 'Ry1 Wx3', 'Wy2 Wx1']


def measurement(rows):
    """Check both implications for arbitrary real directed delays and minimum gap h."""
    threads = m.parse(rows)
    ops = m.operations(threads)
    solver = z3.SolverFor('QF_LRA')
    sites = 'ABCxy'
    d = {i+j: z3.Real(i+j) for i in sites for j in sites}
    for i, j in product(sites, repeat=2):
        solver.add(d[i+j] == 0 if i == j else d[i+j] >= 0)
        for k in sites:
            solver.add(d[i+j] <= d[i+k] + d[k+j])
    h = z3.Real('h')
    solver.add(h > 0)
    forward = d['Ay'] + d['yx'] + d['xA']
    diff = d['yA'] + d['xy'] + d['Ax'] - forward

    def schedule(t):
        effective = {a: t[a] + (d[a[0]+r] if kind == 'W' else -d[r+a[0]])
                     for a, (_, _, kind, r, _) in ops.items()}
        conditions = [t[a]+h <= t[b] for a, b in zip(ops, list(ops)[1:]) if a[0] == b[0]]
        for a, b in m.register_edges(threads, m.numbered(threads)):
            # Only an external read of this very write permits equality.
            hit = ops[a][2] == 'W' and ops[b][2] == 'R' and ops[a][4] == ops[b][4]
            conditions.append(effective[a] <= effective[b] if hit else effective[a] < effective[b])
        return z3.And(*conditions)

    solver.push()
    solver.add(diff <= 4*h, schedule({a: z3.Real(a) for a in ops}))
    assert solver.check() == z3.unsat
    solver.pop()
    for i, j in [('B', 'y'), ('C', 'y' if rows == NINE else 'x')]:
        solver.add(d[i+j] == 0, d[j+i] == 0)
    e = z3.Real('e')
    solver.add(e > 0, e < diff-4*h)
    r = forward-d['yA']+3*h+e
    common = [0, h, forward+2*h, forward+3*h, d['Ay']+h, d['Ay']+2*h]
    tail = [r, r, r+h] if rows == NINE else [r-d['xy'], r-d['xy']+h]
    assert solver.check() == z3.sat
    solver.add(z3.Not(schedule(dict(zip(ops, common+tail, strict=True)))))
    assert solver.check() == z3.unsat


def replay(rows, times, delays, scale, h):
    """The placements and schedules in LOOP.md. Scale all times to integers."""
    a, b, c, u, v, w = delays
    d = ((0, a, w), (u, 0, b), (c, v, 0))
    where = (0, 1, 1 if rows == NINE else 2)
    ops = [(i, kind, r, val) for i, row in enumerate(m.parse(rows)) for kind, r, val in row]
    ev = [(i, k, r) for i, k, r, _ in ops]
    assert len(times) == len(ops)
    assert all(s+h <= t for i, (s, t) in enumerate(zip(times, times[1:])) if ev[i][0] == ev[i+1][0])
    effective = []
    for t, (i, kind, r) in zip(times, ev):
        p, q = where[i], 1 if r == 'y' else 2
        effective.append(t + scale*(d[p][q] if kind == 'W' else -d[q][p]))
    rf, mo = simulate(ev, times, effective)
    assert all((0 if w is None else ops[w][3]) == ops[r][3] for r, w in rf.items())
    assert {r: tuple(ops[w][3] for w in order) for r, order in mo.items()} == m.numbered(m.parse(rows))


def examples():
    """All directed triangles with delays in {0,1,2,3,4} and a strictly faster forward loop."""
    assert m.landing_orders(m.parse(NINE)) == [m.numbered(m.parse(NINE))]
    count = 0
    for delays in product(range(5), repeat=6):
        a, b, c, u, v, w = delays
        if a > v+w or b > u+w or c > u+v or u > b+c or v > a+c or w > a+b:
            continue
        diff = u+v+w-a-b-c
        if diff <= 0:
            continue
        for k in (1, 100):
            scale, h = 4*k+2, k*diff
            t = scale*(a+b+c)
            common = [0, h, t+2*h, t+3*h, scale*a+h, scale*a+2*h]
            r = t-scale*u+3*h+diff
            replay(NINE, common + [r, r, r+h], delays, scale, h)
            replay(EIGHT, common + [r-scale*v, r-scale*v+h], delays, scale, h)
        count += 1
    assert count == 2110
    print('Replayed both programs on', count, 'directed triangles')


def on_three_sites(threads):
    """Unit delay clockwise, two counterclockwise. Decide each placement by integer relaxation."""
    ops = m.operations(threads)
    edges = m.register_edges(threads, m.numbered(threads))
    po = [(a, b, 1) for a, (i, k, *_) in ops.items() for b, (j, l, *_) in ops.items()
          if i == j and l == k+1]
    parts = list(range(len(threads))) + m.registers(threads)
    for places in product(range(3), repeat=len(parts)-1):
        p = dict(zip(parts, (0, *places)))   # rotate the first thread to 0
        shift = {a: (p[r]-p[i]) % 3 if k == 'W' else -((p[i]-p[r]) % 3)
                 for a, (i, _, k, r, _) in ops.items()}
        waits = po + [(a, b, (len(ops)+1)*(shift[a]-shift[b])+1) for a, b in edges]
        t = dict.fromkeys(ops, 0)
        for _ in ops:
            changed = False
            for a, b, w in waits:
                if t[a]+w > t[b]:
                    t[b] = t[a]+w
                    changed = True
            if not changed:
                return True
    return False


def lower_bound():
    """Only nine reduced histories through eight fail symmetric replay, and only two fit the triangle."""
    source = Path(__file__).with_name('short_search.cpp')
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'search'
        subprocess.run(['g++', '-O3', '-std=c++20', str(source), '-o', str(exe)], check=True)
        out = subprocess.check_output([str(exe), '8', '--symmetric'], text=True)
    assert len(out.splitlines()) == 9
    survivors, routes = [], []
    for line in out.splitlines():
        rows = line.replace('a', 'x').replace('b', 'y').split(' | ')
        threads = m.parse(rows)
        assert sum(map(len, threads)) == 8
        history = test([row.split() for row in rows])
        assert not solve(*history, 'metric')
        if on_three_sites(threads):
            survivors.append([rows[0], *sorted(rows[1:])])
        elif solve(*history, 'quasi'):
            # Put the thread starting with a read first, and name its first register x.
            a, b = sorted(rows)
            if a[1] == 'y':
                swap = str.maketrans('xy', 'yx')
                a, b = a.translate(swap), b.translate(swap)
            assert b == 'Wy1 Wx1 Ry2 Rx1'
            routes.append(a)
    assert survivors == [EIGHT, EIGHT]
    assert sorted(routes) == ['Rx1 Ry0 Wx2 Wy2']*2 + ['Rx1 Wx2 Ry0 Wy2']*2

    # Reorder the first two writes on x. All returned and last values stay the same.
    threads = m.parse(EIGHT)
    order = {'x': (2, 1, 3), 'y': (1, 2)}
    assert order in m.landing_orders(threads)
    assert all(order[r][-1] == values[-1] for r, values in m.numbered(threads).items())
    d = {i+r: 0 if r == 'x' else 10 for i in 'ABC' for r in 'xy'}
    times = dict(zip(m.operations(threads), (0, 1, 23, 24, 21, 22, 10, 11), strict=True))
    assert m.replay(threads, times, d, order)
    print('Complete orders need eight operations. Reads with or without last values need nine.')


if __name__ == '__main__':
    measurement(NINE)
    measurement(EIGHT)
    examples()
    lower_bound()
