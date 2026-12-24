"""Two clocks through eight operations, and the read-value bound through ten."""
from collections import Counter
from itertools import chain
from pathlib import Path
import subprocess
import sys
import tempfile

from dimension_check import clocks, replay_line
from forward_check import issue_graph, moving
from ladder_check import Rel, simulate, tc, test
from seven_check import cases


def two_clocks(x):
    """For a moving execution, split the extra constraints between two DAGs.
    Each step inserts a non-strict edge or a strict edge. Only cycles consisting
    entirely of a write and its own landing are permitted.
    """
    n = x.n
    graph = issue_graph(x)
    for a in range(2*n):
        graph[a] |= 1 << a
    initial = tc(graph)
    # Demand the first missed version only, and compare each new issue
    # against the preceding landing only. Later comparisons follow by order.
    demands = []
    for loc, order in x.mo.items():
        for a, b in zip(order, order[1:]):
            demands.append((n+a, b, True))
        for r, w in x.rf.items():
            if x.ev[r][2] == loc:
                p = 0 if w is None else order.index(w)+1
                if p < len(order):
                    demands.append((r, n+order[p], True))
    demands.extend((n+w, w, False) for w in range(n) if x.ev[w][1] == 'W')

    def insert(reach, u, v, strict):
        if strict:
            if reach[v] >> u & 1:
                return None
        else:
            # Merging v=issue and u=landing must identify no third vertex.
            between = reach[v] & ~((1 << v) | (1 << u))
            while between:
                bit = between & -between
                if reach[bit.bit_length()-1] >> u & 1:
                    return None
                between ^= bit
        if reach[u] >> v & 1:
            return reach
        return [row | reach[v] if row >> u & 1 else row for row in reach]

    def assign(a, b, index):
        if index == len(demands):
            # Reachable sets strictly shrink down any uncontracted edge.
            return [[-row.bit_count() for row in g] for g in (a, b)]
        demand = demands[index]
        left = insert(a, *demand)
        if left is not None:
            found = assign(left, b, index+1)
            if found is not None:
                return found
        if a != b:
            right = insert(b, *demand)
            if right is not None:
                return assign(a, right, index+1)
        return None

    return assign(initial, initial, 0)


def certify(x, coords):
    # Double all coordinates so the replay uses exactly representable
    # small integral positions and times. Check also with integer arithmetic.
    n = x.n
    for row in coords:
        assert all(row[i] < row[j] for i, edges in enumerate(x.po)
                   for j in range(n) if edges >> j & 1)
    for w in chain.from_iterable(x.mo.values()):
        assert min(c[n+w]-c[w] for c in coords) == 0
    for order in x.mo.values():
        for a, b in zip(order, order[1:]):
            assert all(c[n+a] < c[n+b] for c in coords)
    for r, src in x.rf.items():
        thread, _, loc = x.ev[r]
        visible = [w for w in x.mo[loc] if
                   (x.ev[w][0] == thread and w < r) or all(c[n+w] <= c[r] for c in coords)]
        assert (visible[-1] if visible else None) == src
    assert replay_line(x, [[2*v for v in row] for row in coords])


def read_values(full):
    eleven = Rel(*test([['Wb1', 'Wa1', 'Wc1'], ['Ra1', 'Rb0', 'Rb1', 'Rc0'],
                        ['Rc1', 'Rb0', 'Rb1', 'Ra0']]))
    assert moving(eleven) and two_clocks(eleven) is None and not clocks(eleven, 2)
    # Writer (0,0), a and c with their readers at (+/-8,0), b at (0,6).
    distances = [(8, 6, 8), (0, 10, 16), (16, 10, 0)]
    t = [0, 1, 2] + [12, 14, 18, 20]*2
    m = [s + (1 if k == 'W' else -1)*distances[i]['abc'.index(x)]
         for s, (i, k, x) in zip(t, eleven.ev, strict=True)]
    assert simulate(eleven.ev, t, m) == (eleven.rf, eleven.mo)
    print('Eleven operations on three bits, stationary plane versus moving line')
    if not full:
        return

    source = Path(__file__).with_name('short_search.cpp')
    with tempfile.TemporaryDirectory() as folder:
        exe = Path(folder)/'search'
        subprocess.run(['g++', '-O3', '-std=c++20', str(source), '-o', str(exe)], check=True)
        for n, mobile, failures in [(9, 1341866, 32), (10, 5420767, 4)]:
            r = subprocess.run([str(exe), '--line', str(n)], check=True, capture_output=True, text=True)
            print(r.stderr.strip())
            assert r.stderr.split()[-4:] == ['mobile', str(mobile), 'fail', str(failures)]
            assert len(r.stdout.splitlines()) == failures
            for line in r.stdout.splitlines():
                x = Rel(*test([row.split() for row in line.split('|')]))
                assert x.n == n and moving(x) and two_clocks(x) is None and not clocks(x, 2)
                if n == 9:
                    assert not x.rf and len(x.mo) == 3
                else:
                    assert len(x.mo['c']) == 2
                    y = Rel(x.ev, x.rf, {**x.mo, 'c': x.mo['c'][::-1]})
                    assert y.coherent() and moving(y)
                    certify(y, two_clocks(y))
    print('No separating read values through ten operations')


def main(limit):
    for n in range(4, limit+1):
        counts = Counter()
        for x in cases(n):
            counts['connected'] += 1
            if not moving(x):
                continue
            counts['moving'] += 1
            coords = two_clocks(x)
            if coords is None:
                print('Counterexample', x.ev, x.rf, x.mo, 'Z3 verdict', clocks(x, 2))
                raise AssertionError('not on a line')
            certify(x, coords)
            counts['line'] += 1
        print(n, dict(counts), flush=True)
    nine = Rel(*test([['Wx1','Wy1','Wz1'], ['Wy2','Wz2','Wx2'], ['Wz3','Wx3','Wy3']],
                     x='321', y='132', z='213'))
    assert moving(nine) and two_clocks(nine) is None
    assert not clocks(nine, 2) and clocks(nine, 3)
    print('Nine writes need exactly three clocks')
    read_values(limit == 8)


if __name__ == '__main__':
    main(8 if '--full' in sys.argv else 7)
