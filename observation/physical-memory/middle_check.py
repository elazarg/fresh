"""Three given thread positions, free registers. See MIDDLE.md.

.venv/bin/python -B observation/physical-memory/middle_check.py
"""
from functools import cache
from itertools import product

import minimal_check as m


# In this file thread A is the centre, B and C the other two.
ORDERS = ['Wy3 Wx1', 'Wx2 Wy1', 'Wx3 Wy2']
FINAL = ['Wy3 Wx1 Rx2', 'Wx2 Wy1', 'Wx3 Wy2']
READS = ['Rx1 Ry0', 'Ry1 Rx0', 'Ry1 Rx0', 'Wx1', 'Wy1']


def distance(a, b):
    return min((a-b) % 4, (b-a) % 4)


def examples():
    """All 64 choices of the three positions and all 16 register placements on the square."""
    assert [sum(map(len, m.parse(rows))) for rows in (ORDERS, FINAL, READS)] == [6, 7, 8]
    for rows in (ORDERS, FINAL, READS):
        threads = m.parse(rows)
        orders = m.landing_orders(threads)
        if rows == ORDERS:
            orders = [m.numbered(threads)]
        if rows == FINAL:
            orders = [o for o in orders if o['x'][-1] == o['y'][-1] == 3]
            assert len(orders) == 2   # y is allowed either order before its last write
        for a, b, c in product(range(4), repeat=3):
            for x, y in product(range(4), repeat=2):
                d = {i+r: 16*distance(p, q) for i, p in zip('ABCDE', (a, b, c, a, a))
                     for r, q in zip('xy', (x, y))}
                possible = False
                for order in orders:
                    t = m.schedule(threads, order, d, 1)
                    if t is not None:
                        assert m.replay(threads, t, d, order)
                        possible = True
                delta = [d[i+'x'] - d[i+'y'] for i in 'ABC']
                assert possible == (delta[0] < min(delta[1:]))
            # At the antipode of a, the two strict triangle inequalities hold iff a differs from both.
            assert any(all(distance(p, y) < distance(p, a) + distance(a, y) for p in (b, c))
                       for y in range(4)) == (a != b and a != c)


def layouts(n, used=0):
    """Register names in order of first appearance. Each needs a read and a write."""
    if not n:
        yield ()
        return
    for i in range(min(3, used + 1)):
        for rest in layouts(n-1, max(used, i+1)):
            yield (i,) + rest


def outcomes(shape):
    """Tag a write with its operation number. Enumerate read sources before choosing landing orders."""
    n = sum(shape)
    ends = [sum(shape[:i+1])-1 for i in range(len(shape))]
    for cells in layouts(n):
        groups = [[i for i, r in enumerate(cells) if r == x] for x in range(max(cells)+1)]
        if len(groups) == 1 or min(map(len, groups)) < 2:
            continue
        for kinds in product('WR', repeat=n):
            if any(len({kinds[i] for i in ids}) < 2 for ids in groups):
                continue
            writes = [[i+1 for i in ids if kinds[i] == 'W'] for ids in groups]
            needed = {i+1 for i in ends if kinds[i] == 'W'}
            if len(needed) > kinds.count('R'):
                continue
            choices = [[i+1] if k == 'W' else [0, *writes[cells[i]]] for i, k in enumerate(kinds)]
            for values in product(*choices):
                if not needed <= {v for k, v in zip(kinds, values) if k == 'R'}:
                    continue
                ops = [(k, 'xyz'[x], v) for k, x, v in zip(kinds, cells, values)]
                yield [ops[i+1:j+1] for i, j in zip([-1]+ends, ends)]


@cache
def possible(costs, at):
    """Exact integer cycle sums. A one-operation helper has no thread edge and drops out."""
    names = {e for row in costs for side in row for e in side}
    cells = sorted({e[1] for e in names})
    for pos in product(range(4), repeat=len(cells)):
        d = {i+r: distance(at['ABC'.index(i)], pos[cells.index(r)]) for i, r in names}
        if all(sum(d[e] for e in left) < sum(d[e] for e in right) for left, right in costs):
            return True
    return False


def lower_bound():
    """On the square, can reads alone separate (0,1,1) from all cases with A=B or A=C?"""
    for shape, expected in [((2, 2, 2), (2944, 2811)), ((3, 2, 2), (31213, 88020)),
                            ((2, 2, 2, 1), (33525, 32497))]:
        count = hits = 0
        for threads in outcomes(shape):
            orders = m.landing_orders(threads)
            if not orders:
                continue
            count += 1
            systems = [tuple(sorted(m.loop_costs(threads, order))) for order in orders]
            # Only the thread of length three is distinguished. Try the centre in each role.
            for centre in range(3 if shape[0] == 3 else 1):
                def admits(sites):
                    at = tuple(sites[(i-centre) % 3] for i in range(3))
                    return any(possible(costs, at) for costs in systems)

                if admits((0, 1, 1)):
                    hits += 1
                    assert any(admits(bad) for bad in [(0, 0, 0), (0, 0, 1), (0, 1, 0),
                                                       (0, 0, 2), (0, 2, 0)]), (threads, centre)
        assert (count, hits) == expected
        print(shape, count, 'tagged outcomes,', hits, 'positive cases, all reproduced with a coincidence')


if __name__ == '__main__':
    examples()
    lower_bound()
