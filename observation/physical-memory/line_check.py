"""Construct and replay two clocks on every connected candidate of size at most eight."""
from collections import Counter
from itertools import chain
import sys

from dimension_check import clocks, replay_line
from forward_check import issue_graph, moving
from ladder_check import Rel, tc, test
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


if __name__ == '__main__':
    main(8 if '--full' in sys.argv else 7)
