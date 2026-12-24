"""Compare the graph on issue and landing events to the two physical models."""

import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ladder_check import (Rel, executions, free_feasible, maxspeed_feasible,
                          programs, simulate, solve, tc, test)


def issue_graph(x):
    """Use nodes 0..n-1 for issues and n+w for the landing of each write w."""
    n = x.n
    edges = x.po[:] + [0] * n
    for w, (_, kind, _) in enumerate(x.ev):
        if kind == 'W':
            edges[w] |= 1 << (n + w)
            edges[n+w] |= x.rfe[w] | (x.mor[w] << n)
    return edges


def moving(x):
    if not x.coherent():
        return False
    reach = tc(issue_graph(x))
    if any(row >> i & 1 for i, row in enumerate(reach)):
        return False
    for v, (_, kind, _) in enumerate(x.ev):
        if kind != 'W':
            continue
        for w in range(x.n):
            if x.mor[v] >> w & 1 and reach[w] >> (x.n + v) & 1:
                return False
        for r in x.rf:
            if x.fr[r] >> v & 1 and reach[x.n + v] >> r & 1:
                return False
    return True


def broadcast(x):
    return (x.coherent() and x.causal_read()
            and all(not (row >> i & 1) for i, row in enumerate(x.hb)))


def embedding(x, at_writer=False):
    """Integer path metric. Only issue-to-landing edges run at signal speed."""
    edges = x.hb if at_writer else issue_graph(x)
    reach = tc(edges)
    n = len(edges)
    scale = 2*n + 1
    time = [scale * sum(row >> a & 1 for row in reach) for a in range(n)]
    far = (n+1)*scale
    dist = [[0 if i == j else far for j in range(n)] for i in range(n)]
    for i, row in enumerate(edges):
        for j in range(n):
            if row >> j & 1:
                light = not at_writer and j == x.n+i
                dist[i][j] = dist[j][i] = time[j]-time[i] - (not light)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k]+dist[k][j])
    for i, row in enumerate(reach):
        for j in range(n):
            if i != j:
                assert (dist[i][j] <= time[j]-time[i]) == bool(row >> j & 1)
    if not at_writer:
        for w, (_, kind, _) in enumerate(x.ev):
            if kind == 'W':
                assert dist[w][w+x.n] == time[w+x.n]-time[w]
    for r, source in x.rf.items():
        thread, _, loc = x.ev[r]
        def available(w):
            origin = w if at_writer else w+x.n
            return (time[origin]+dist[origin][r] <= time[r]
                    or (w < r and x.ev[w][0] == thread))
        assert next((w for w in reversed(x.mo[loc]) if available(w)), None) == source


def witnesses():
    # Two rounds. Locations x,y stay at 0,10 throughout.
    eight = test([['Wx1','Wy1','Wy2','Wx2'], ['Ry1','Rx0','Rx2','Ry1']])
    twelve = test([['Wx1','Wx2'], ['Wy1','Wy2'], ['Rx1','Ry0','Ry2','Rx1'],
                   ['Ry1','Rx0','Rx2','Ry1']])
    for case, t, pos in [
            (eight, [0,1,100,101, 2,3,102,103], [10,10,0,0, 10,10,0,0]),
            (twelve, [0,100,0,100, 2,3,102,103, 2,3,102,103],
             [0,0,10,10, 0,0,10,10, 10,10,0,0])]:
        ev, rf, mo = case
        x = Rel(*case)
        for i, (thread, _, _) in enumerate(ev):
            for j in range(i):
                if ev[j][0] == thread:
                    assert abs(pos[i]-pos[j]) < t[i]-t[j]
        m = [t[i] + (1 if k == 'W' else -1) * abs(pos[i]-{'x': 0, 'y': 10}[l])
             for i, (_, k, l) in enumerate(ev)]
        assert simulate(ev, t, m) == (rf, mo)
        assert moving(x) and not solve(*case, 'aniso')
        embedding(x)
    x = Rel(*twelve)
    assert x.ra() and not solve(*twelve, 'bcast')
    embedding(x, True)
    print('Replayed the 8- and 12-operation witnesses on the line')


def compare(full):
    shapes = [((2, 2), 'xy'), ((3, 2), 'xy'), ((2, 2, 1), 'xy'), ((2, 1, 1), 'xy'),
              ((3, 3), 'xy')]
    if full:
        shapes += [((2, 2, 2), 'xy'), ((2, 2, 1, 1), 'xy'), ((2, 2, 2), 'xyz')]
    count = singles = embedded = 0
    for shape, locs in shapes:
        for threads in programs(shape, locs):
            for case in executions(threads):
                x = Rel(*case)
                possible = moving(x)
                assert possible == x.metric() == maxspeed_feasible(*case), case
                assert x.geo() == free_feasible(*case), case
                assert not (x.sra() and not x.geo()), case
                assert not (possible and x.causal_read() and not x.ra()), case
                if possible:
                    embedding(x)
                    embedded += 1
                if all(len({x.ev[w][0] for w in ww}) <= 1 for ww in x.mo.values()):
                    assert broadcast(x) == x.ra(), case
                    if x.ra():
                        embedding(x, True)
                    singles += 1
                count += 1
    print('Issue graph, maximal speed, free delays and inclusions agree on', count,
          'executions, including', singles, 'single-writer cases and', embedded, 'embeddings')


def at_writers(full):
    """Release-acquire executions that no fixed table produces with every register at its only writer."""
    symmetric = {4: (1, 0), 5: (3, 0), 6: (32, 0), 7: (135, 0), 8: (1536, 0), 9: (11114, 2)}
    directed = {n: (count, 0) for n, (count, _) in symmetric.items()}
    directed[10] = 125384, 0
    if full:
        directed[11] = 1176384, 0
    with tempfile.TemporaryDirectory() as folder:
        exe = str(Path(folder)/'search')
        subprocess.run(['g++', '-O2', '-std=c++20', str(Path(__file__).with_name('broadcast_search.cpp')), '-o', exe],
                       check=True)
        def run(job):
            n, extra = job
            lines = subprocess.run([exe, str(n), *extra], check=True, capture_output=True, text=True).stdout.splitlines()
            return n, tuple(map(int, lines[-1].split()[2:])), lines[:-1]
        jobs = [(n, ()) for n in symmetric] + [(n, ('--directed',)) for n in directed]
        with ThreadPoolExecutor(3) as pool:
            results = list(pool.map(run, jobs))
    for (n, extra), (_, counts, lines) in zip(jobs, results):
        assert counts == (directed if extra else symmetric)[n], (n, extra, counts)
        if lines:
            assert (n, extra) == (9, ()) and lines == ['Wa1 Rb1 Rc0 | Wb1 Rc1 Ra0 | Wc1 Ra1 Rb0',
                                                       'Wa1 Rc1 Rb0 | Wb1 Ra1 Rc0 | Wc1 Rb1 Ra0']
    print('Registers at their only writers: symmetric tables first fail at 9 operations, directed ones not before',
          max(directed)+1)


if __name__ == '__main__':
    witnesses()
    at_writers('--full' in sys.argv)
    compare('--full' in sys.argv)
