"""How many operations show that there are n different places? See PLACES.md.

.venv/bin/python -B observation/physical-memory/places_check.py [--full]
"""
import random
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations, permutations, product
from pathlib import Path

import z3

import minimal_check as m

FARTHER = ['Wz2 Wx1 Ry1 Ww1 Rw2', 'Rx1 Wy1', 'Ww2 Wz1 Rz2']
NAMES = 'xyzwuvst'


def size(rows):
    return sum(len(row.split()) for row in rows)


def count_places(n):
    """The writer O, then the readers with the registers that each compares: (seen, missed)."""
    if n == 2:
        return ['Wx1 Wy1', 'Ry1 Rx0'], [(1, [0])]
    k = n-1
    rows = [' '.join([f'W{r}1' for r in NAMES[:k]] + [f'W{NAMES[k-2]}2'])]
    readers = []
    for i in range(k):
        miss = list(range(i)) + ([k-1] if i == k-2 else [])
        if miss:
            rows.append(' '.join([f'R{NAMES[i]}{2 if i == k-2 else 1}'] + [f'R{NAMES[j]}0' for j in miss]))
            readers.append((i, miss))
    return rows, readers


def row_of_places(n):
    r = NAMES[:n]
    return [' '.join(f'R{a}1 R{b}0' for a, b in zip(r, r[1:])), ' '.join(f'W{a}1' for a in reversed(r))]


# ---------------------------------------------------------------- spaces

def closure(d):
    for k, i, j in product(range(len(d)), repeat=3):
        d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    return d


def some_space(k, rng):
    kind = rng.randrange(4)
    if kind == 0:
        return [[int(i != j) for j in range(k)] for i in range(k)]
    if kind == 1:
        p = rng.sample(range(12), k)
        return [[abs(a-b) for b in p] for a in p]
    if kind == 2 and k > 2:
        return [[min((i-j) % k, (j-i) % k) for j in range(k)] for i in range(k)]
    d = [[0]*k for _ in range(k)]
    for i, j in combinations(range(k), 2):
        d[i][j] = d[j][i] = rng.randint(1, 5)
    return closure(d)


def run(rows, d, threads_at, registers_at):
    """Schedule and simulate one placement, with distances d."""
    threads = m.parse(rows)
    order = m.numbered(threads)
    delays = {chr(65+i)+r: 1000*d[p][q] for i, p in enumerate(threads_at)
              for r, q in zip(NAMES, registers_at)}
    t = m.schedule(threads, order, delays, 1)
    if t is not None:
        assert m.replay(threads, t, delays, order)
    return t is not None


def placement(d):
    """The placement in the proof of Theorem 1: O with two neighbours, the others by distance."""
    points = range(len(d))
    for o in points:
        near = [a for a in points if a != o and all(d[o][b]+d[b][a] > d[o][a] for b in points if b not in (o, a))]
        if len(near) > 1:
            return o, sorted((a for a in points if a not in (o, *near[:2])), key=lambda a: -d[o][a]) + near[:2]
    raise AssertionError(d)


def counting(rng):
    for n in range(2, 9):
        rows, readers = count_places(n)
        threads = m.parse(rows)
        assert size(rows) == {2: 4, 3: 7}.get(n, n*(n+1)//2)
        assert m.landing_orders(threads) == [m.numbered(threads)]
        # Each comparison in the proof is a loop of the program. The compared pairs cover all pairs.
        ops = m.operations(threads)
        edges = m.register_edges(threads, m.numbered(threads))
        for a, (seen, miss) in zip('BCDEFGHI', readers):
            write = [f'A{i+1}' for i, op in enumerate(threads[0]) if op[1:] == ops[a+'1'][3:]][0]
            for k, j in enumerate(miss):
                loop = ['A'+str(j+1), write, a+'1', a+str(k+2)]
                assert ops[loop[0]][3:] == (NAMES[j], 1) and int(write[1:]) > j+1
                assert (write, a+'1') in edges and (loop[3], loop[0]) in edges
                x, y = NAMES[seen], NAMES[j]
                assert m.loop_sum(threads, loop) == (Counter(['A'+x, a+x]), Counter(['A'+y, a+y]))
        assert {frozenset((s, j)) for s, miss in readers for j in miss} == \
            {frozenset(p) for p in combinations(range(n-1), 2)} or n == 2
        for _ in range(100):
            d = some_space(n, rng)
            o, reg = placement(d) if n > 2 else (0, [1, 0])
            assert run(rows, d, [o] + [reg[seen] for seen, _ in readers], reg)
        # With one point too few no placement satisfies the inequalities.
        for _ in range(40 if n < 6 else 0):
            d = some_space(n-1, rng)
            for o, *reg in product(range(n-1), repeat=len(threads[0])-(n > 2)+1):
                assert not all(any(all(d[o][reg[s]]+d[reg[s]][t] < d[o][reg[j]]+d[reg[j]][t] for j in miss)
                                   for t in range(n-1)) for s, miss in readers)
        rows = row_of_places(n)
        assert size(rows) == 3*n-2
        for _ in range(20):
            p = sorted(rng.sample(range(30), n))
            d = [[abs(a-b) for b in p] for a in p]
            assert run(rows, d, [0, 0], range(n))
            # Any placement works exactly if the ways through the registers increase.
            d = some_space(max(2, n-1), rng)
            a, b, *reg = (rng.randrange(len(d)) for _ in range(n+2))
            ways = [d[a][r]+d[r][b] for r in reg]
            assert run(rows, d, [a, b], reg) == all(s < t for s, t in zip(ways, ways[1:]))
    print('counting places: sizes', [size(count_places(n)[0]) for n in range(2, 9)],
          'for every space and', [size(row_of_places(n)) for n in range(2, 9)], 'for a row')


def farther():
    """The ten operations run exactly if AC > AB, by linear arithmetic over all metric spaces."""
    assert size(FARTHER) == 10
    threads = m.parse(FARTHER)
    order = m.numbered(threads)
    assert m.landing_orders(threads) == [order]
    points = 'ABCwxyz'
    d = {a+b: z3.Real(min(a, b)+max(a, b)) for a, b in permutations(points, 2)}
    metric = z3.And([d[a+b] >= 0 for a, b in combinations(points, 2)]
                    + [d[a+c] <= d[a+b]+d[b+c] for a, b, c in permutations(points, 3)])
    ops = m.operations(threads)
    effective = {a: z3.Real(a) + (d[a[0]+r] if kind == 'W' else -d[a[0]+r]) for a, (_, _, kind, r, _) in ops.items()}
    rules = [z3.Real(a) < z3.Real(b) for a, b in zip(ops, list(ops)[1:]) if a[0] == b[0]]
    for a, b in m.register_edges(threads, order):
        hit = ops[a][2] == 'W' and ops[b][2] == 'R' and ops[a][4] == ops[b][4]
        rules.append(effective[a] <= effective[b] if hit else effective[a] < effective[b])
    solver = z3.SolverFor('QF_LRA')
    solver.add(metric, *rules, d['AC'] <= d['AB'])
    assert solver.check() == z3.unsat
    # Conversely stand x and y at B, w at A and z at C.
    for ab, ac in product(range(12), range(1, 13)):
        for bc in range(abs(ab-ac), ab+ac+1):
            table = [[0, ab, ac], [ab, 0, bc], [ac, bc, 0]]
            assert run(FARTHER, table, range(3), [1, 1, 2, 0]) == (ac > ab)
    print('ten operations with reads alone: possible exactly if C is farther from A than B is')


def canonical(row):
    best = None
    for rows in permutations(row.split(' | ')):
        name = {}
        text = ' | '.join(' '.join(op[0]+name.setdefault(op[1], NAMES[len(name)])+op[2:] for op in r.split())
                          for r in rows)
        best = min(best or text, text)
    return best


def searches(full):
    source = Path(__file__).with_name('places_search.cpp')
    jobs = [('places', n, 3, 0, 1) for n in range(4, 8)] + [('places', 8, 4, 0, 1)]
    jobs += [('places', 9, 4, i, 6) for i in range(6)] + [('compare', n, 0, 1) for n in (6, 7)]
    jobs += [('compare', 8, i, 2) for i in range(2)] + [('compare', 9, i, 24) for i in range(24 if full else 0)]
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'search'
        subprocess.run(['g++', '-O3', '-std=c++20', str(source), '-o', str(exe)], check=True)
        with ThreadPoolExecutor(3) as pool:
            texts = pool.map(lambda job: subprocess.check_output([exe, *map(str, job)], text=True), jobs)
            found, tried = {}, Counter()
            for job, text in zip(jobs, texts):
                *rows, totals = text.splitlines()
                key = job[:3] if job[0] == 'places' else job[:2]
                found.setdefault(key, []).extend(rows)
                tried[key] += int(totals.split()[2])
    for key, rows in found.items():
        if key == ('places', 7, 3):
            short = {canonical(row) for row in rows}
            assert len(short) == 28 and canonical(' | '.join(count_places(3)[0])) in short
        else:
            assert not rows, (key, rows)
    assert tried['places', 7, 3] == 1_482_496 and tried['places', 9, 4] == 5_533_179
    assert not full or tried['compare', 9] == 5_148_145
    print('three equidistant points need seven operations and four need ten, even with complete orders')
    print('no test of AC > AB with reads alone has', 'nine' if full else 'eight', 'operations or fewer')


if __name__ == '__main__':
    note = Path(__file__).with_name('PLACES.md').read_text()
    for text in count_places(3)[0] + count_places(4)[0] + row_of_places(4) + FARTHER:
        assert text in note, text
    counting(random.Random(3))
    farther()
    searches('--full' in sys.argv[1:])
