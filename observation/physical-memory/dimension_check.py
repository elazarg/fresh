"""How many clocks does an execution need, and what does that say about the shape of space?

A world "has k clocks" if one event can signal another exactly when each of k real
coordinates is no smaller at the receiver.  A line is such a world with k = 2 (t - x and
t + x), and so is every space whose unit ball is a polytope with k facets.  In such a world

  * thread events and the landings of one location increase strictly in every clock,
  * a write lands at the first point of its location that it reaches, so issue and landing
    agree in at least one clock,
  * a read returns the last landing that reaches it.

`clocks(x, k)` decides whether an execution fits k clocks.  For k = 2 this is exactly
"happens in some world on a line, threads and locations moving freely below signal speed";
every positive answer is replayed as such a world in exact arithmetic.

Checked here:
  * one clock is sequential consistency; every TSO execution fits two clocks;
  * every realizable execution of the ladder's enumeration happens on a line; a test of nine
    writes does not, and happens in the plane with fixed positions;
  * n writers and n readers, each reader seeing every write but its own (read last), need
    exactly n clocks; explicit worlds: a circle and the Euclidean plane for every n, the
    plane with square unit ball for n = 4;
  * with each location at its only writer, the test built from a partial order fits two
    clocks exactly when the order has dimension at most two;
  * "every pair of n writes is the first two seen by someone": 2 of 3 pairs on a line or a
    tree, 3 writes on a circle, 4 in the plane, 5 in space, 7 on a torus, and never 5 in the
    plane (random sampling; the note has the proofs);
  * every subset of 4 writes is someone's view in the plane, and of 5 writes in space;
  * every execution that happens in some world happens in a space with the sup norm: clocks
    are written down directly (one per write, one per pair that cannot signal) and replayed.

Run:  .venv/bin/python -B observation/physical-memory/dimension_check.py [--full]
      --sample instead looks for a three-clock execution among random larger programs (about 10 minutes)
"""
import math
import random
import sys
from fractions import Fraction

import z3

from ladder_check import Rel, executions, programs, solve, tc, test
from forward_check import broadcast, issue_graph, moving

SHAPES = [((2, 2), 'xy'), ((3, 2), 'xy'), ((2, 2, 1), 'xy'), ((2, 1, 1), 'xy'), ((3, 3), 'xy'),
          ((2, 2, 2), 'xy'), ((2, 2, 1, 1), 'xy'), ((2, 2, 2), 'xyz')]


def structure(x):
    """Nodes 0..n-1 are issues, n+w is the landing of write w.
    strict / weak: one event signals the other.  cannot: (a, b) with a unable to signal b."""
    n = x.n
    strict = [(a, b) for a in range(n) for b in range(n) if x.po[a] >> b & 1]
    weak, cannot, writes = [], [], []
    for w in range(n):
        if x.ev[w][1] != 'W':
            continue
        writes.append(w)
        for b in range(n):
            if x.mor[w] >> b & 1:
                strict.append((n + w, n + b))
                cannot.append((b, n + w))          # the later write does not reach the earlier landing
            if x.rfe[w] >> b & 1:
                weak.append((n + w, b))
        cannot += [(n + w, r) for r in x.rf if x.fr[r] >> w & 1]   # a missed landing
    return strict, weak, cannot, writes


def clocks(x, k, model=False, at_writer=False):
    """at_writer: every location travels with its writer, so a write lands where it is issued."""
    if not x.coherent():
        return None if model else False
    n = x.n
    strict, weak, cannot, writes = structure(x)
    c = [[z3.Real(f'c{m}_{a}') for a in range(2 * n)] for m in range(k)]
    s = z3.Solver()
    for a, b in strict:
        s.add(*[c[m][a] < c[m][b] for m in range(k)])
    for a, b in weak:
        s.add(*[c[m][a] <= c[m][b] for m in range(k)])
    for w in writes:
        s.add(*[c[m][w] <= c[m][n + w] for m in range(k)])
        s.add((z3.And if at_writer else z3.Or)(*[c[m][w] == c[m][n + w] for m in range(k)]))
    for a, b in cannot:
        s.add(z3.Or(*[c[m][a] > c[m][b] for m in range(k)]))
    if s.check() != z3.sat:
        return None if model else False
    if not model:
        return True
    mod = s.model()
    val = lambda e: Fraction(str(mod.eval(e, model_completion=True)))
    return [[val(c[m][a]) for a in range(2 * n)] for m in range(k)]


def one_clock(x):
    """k = 1 without a solver: landing and issue coincide, so it is one cycle test."""
    if not x.coherent():
        return False
    n = x.n
    strict, weak, cannot, _ = structure(x)
    node = lambda a: a - n if a >= n else a
    edges = {(node(a), node(b), True) for a, b in strict} | {(node(b), node(a), True) for a, b in cannot}
    edges |= {(node(a), node(b), False) for a, b in weak}
    if any(a == b and s for a, b, s in edges):
        return False
    reach = [[False] * n for _ in range(n)]
    for a, b, _ in edges:
        if a != b:
            reach[a][b] = True
    for m in range(n):
        for a in range(n):
            if reach[a][m]:
                for b in range(n):
                    if reach[m][b]:
                        reach[a][b] = True
    return not any(s and reach[b][a] for a, b, s in edges)


def replay_line(x, coords):
    """Turn two clocks into a world on a line and run the physics on it."""
    n = x.n
    u, v = coords
    t = [(u[a] + v[a]) / 2 for a in range(2 * n)]
    p = [(v[a] - u[a]) / 2 for a in range(2 * n)]
    timelike = lambda a, b: abs(p[b] - p[a]) < t[b] - t[a]
    for i in {e[0] for e in x.ev}:
        mine = [a for a in range(n) if x.ev[a][0] == i]
        assert all(timelike(a, b) for a, b in zip(mine, mine[1:]))
    for loc, order in x.mo.items():
        assert all(timelike(n + a, n + b) for a, b in zip(order, order[1:]))
        # on a path slower than signals, a point met exactly at signal speed is the first one reached
        assert all(abs(p[n + w] - p[w]) == t[n + w] - t[w] for w in order)
    for r, src in x.rf.items():
        i, _, loc = x.ev[r]
        order = x.mo[loc]
        seen = [w for w in order if abs(p[r] - p[n + w]) <= t[r] - t[n + w]]
        own = [w for w in order if x.ev[w][0] == i and w < r]
        got = max(seen + own, key=order.index, default=None)
        assert got == src, (x.ev, x.rf, x.mo)
    return True


def explicit_clocks(x):
    """For an execution that happens in some world: one clock per write and one per pair that
    cannot signal, written down without a solver.
    Write w: a linear order of all events in which the landing of w directly follows its issue,
    with the two given the same value.  Pair (a, b): a linear order, plus a jump at every event
    that a can signal."""
    n = x.n
    _, _, cannot, writes = structure(x)
    graph = issue_graph(x)
    nodes = list(range(n)) + [n + w for w in writes]
    reach = tc(graph)

    def ranks(merged=None):
        head = lambda v: merged[0] if merged and v == merged[1] else v
        succ = {v: set() for v in nodes if head(v) == v}
        for a in nodes:
            for b in nodes:
                if graph[a] >> b & 1 and head(a) != head(b):
                    succ[head(a)].add(head(b))
        indeg = {v: 0 for v in succ}
        for a in succ:
            for b in succ[a]:
                indeg[b] += 1
        order, ready = [], sorted(v for v in succ if indeg[v] == 0)
        while ready:
            v = ready.pop(0)
            order.append(v)
            for b in sorted(succ[v]):
                indeg[b] -= 1
                if indeg[b] == 0:
                    ready.append(b)
        assert len(order) == len(succ), 'not an execution of any world'
        rank = {v: i for i, v in enumerate(order)}
        return [rank.get(head(v), 0) for v in range(2 * n)]

    base, big = ranks(), 2 * n + 1
    out = [ranks((w, n + w)) for w in writes]
    out += [[base[v] + big * (v == a or bool(reach[a] >> v & 1)) for v in range(2 * n)] for a, b in cannot]
    return out or [base]


def replay_sup(x, coords):
    """Turn K clocks into events of K-dimensional space with the sup norm (time = sum of the
    clocks, coordinate m = time - clock m) and run the physics there."""
    n = x.n
    t = [sum(c[a] for c in coords) for a in range(2 * n)]
    far = lambda a, b: max(abs((t[b] - c[b]) - (t[a] - c[a])) for c in coords)
    for i in {e[0] for e in x.ev}:
        mine = [a for a in range(n) if x.ev[a][0] == i]
        assert all(far(a, b) < t[b] - t[a] for a, b in zip(mine, mine[1:]))
    for loc, order in x.mo.items():
        assert all(far(n + a, n + b) < t[n + b] - t[n + a] for a, b in zip(order, order[1:]))
        assert all(far(w, n + w) == t[n + w] - t[w] for w in order)          # first arrival
    for r, src in x.rf.items():
        i, _, loc = x.ev[r]
        order = x.mo[loc]
        seen = [w for w in order if far(n + w, r) <= t[r] - t[n + w]]
        own = [w for w in order if x.ev[w][0] == i and w < r]
        assert max(seen + own, key=order.index, default=None) == src, (x.ev, x.rf, x.mo)
    return len(coords)


def on_a_line(x):
    coords = clocks(x, 2, model=True)
    return coords is not None and replay_line(x, coords)


def iriw(n):
    """n writers of n locations; reader j sees every other write, then misses write j."""
    names = 'abcdefgh'[:n]
    readers = [[f'R{names[i]}1' for i in range(n) if i != j] + [f'R{names[j]}0'] for j in range(n)]
    return Rel(*test([[f'W{l}1'] for l in names] + readers))


def clock_number(x, limit=8):
    return next(k for k in range(1, limit + 1) if (one_clock(x) if k == 1 else clocks(x, k)))


# ---- worlds given directly: each landing is an event (time, place); an observer at a place
# ---- sees the landings in the order of time + distance

def first_seen(sites, points, dist):
    """All sets of sites that are exactly the ones seen at some moment at some sample point."""
    out = set()
    for q in points:
        arrive = sorted((t + dist(q, pos), i) for i, (t, pos) in enumerate(sites))
        for k in range(1, len(sites)):
            if arrive[k][0] - arrive[k - 1][0] > 1e-9:
                out.add(frozenset(i for _, i in arrive[:k]))
    return out


def last_arrivals(sites, points, dist):
    return {i for i in range(len(sites)) if frozenset(range(len(sites))) - {i} in first_seen(sites, points, dist)}


def pairs(sites, points, dist):
    return sum(len(s) == 2 for s in first_seen(sites, points, dist))


EUCLID = lambda a, b: math.dist(a, b)
SQUARE = lambda a, b: max(abs(a[0] - b[0]), abs(a[1] - b[1]))
ARC = lambda a, b: min(abs(a - b), 1 - abs(a - b))
TORUS = lambda a, b: math.hypot(ARC(a[0], b[0]), ARC(a[1], b[1]))
TREE = lambda a, b: abs(a[1] - b[1]) if a[0] == b[0] else a[1] + b[1]      # a star: (leg, distance from centre)


def explicit_worlds():
    for n in range(3, 9):
        ring = [(0.0, (math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n))) for i in range(n)]
        readers = [(-0.5 * pos[0], -0.5 * pos[1]) for _, pos in ring]
        assert last_arrivals(ring, readers, EUCLID) == set(range(n))
        circle = [(0.0, i / n) for i in range(n)]
        assert last_arrivals(circle, [(i / n + 0.5) % 1 for i in range(n)], ARC) == set(range(n))
    diamond = [(0.0, q) for q in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    assert last_arrivals(diamond, [(-0.5 * a, -0.5 * b) for _, (a, b) in diamond], SQUARE) == set(range(4))
    print('last arrivals: Euclidean plane and circle for 3..8 writers, square unit ball for 4')

    rng = random.Random(7)
    box = lambda d, r, k: [tuple(rng.uniform(-r, r) for _ in range(d)) for _ in range(k)]
    # every pair first: worlds that do it
    tri = [(0.0, (math.cos(2 * math.pi * i / 3), math.sin(2 * math.pi * i / 3))) for i in range(3)]
    tet = [(0.0, q) for q in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
    seven = [(0.0, (i / 7, 2 * i / 7 % 1)) for i in range(7)]
    assert pairs([(0.0, i / 3) for i in range(3)], [i / 60 for i in range(60)], ARC) == 3
    assert pairs(tri + [(0.0, (0.0, 0.0))], box(2, 6, 6000), EUCLID) == 6
    four = [(0.49, (-0.63, -0.12)), (0.29, (0.45, -0.42)), (0.19, (-0.82, -0.68)), (0.45, (-0.61, 0.96))]
    assert pairs(four, box(2, 4, 6000), SQUARE) == 6
    assert pairs(tet + [(0.0, (0.0, 0.0, 0.0))], box(3, 8, 20000), EUCLID) == 10
    assert pairs(seven, [(i / 70, j / 70) for i in range(70) for j in range(70)], TORUS) == 21
    # every subset: a late centre makes the corners visible without it
    ball = lambda d, r, k: [tuple(r * c / math.sqrt(sum(c * c for c in q)) for c in q)
                            for q in ([rng.gauss(0, 1) for _ in range(d)] for _ in range(k))]
    late = tri + [(0.75, (0.0, 0.0))]
    assert len(first_seen(late, box(2, 3, 6000) + ball(2, 300, 600), EUCLID)) == 14
    unit = [(0.0, tuple(c / math.sqrt(3) for c in q)) for _, q in tet]
    late = unit + [(0.6, (0.0, 0.0, 0.0))]
    assert len(first_seen(late, box(3, 3, 20000) + ball(3, 300, 3000), EUCLID)) == 30
    # ... and worlds that cannot
    worst = dict(line=0, tree=0, circle=0, plane=0, square=0, tree_last=0, square_last=0)
    for _ in range(300):
        sites = [(rng.uniform(0, 0.3), rng.uniform(-1, 1)) for _ in range(3)]
        worst['line'] = max(worst['line'], pairs(sites, [rng.uniform(-3, 3) for _ in range(300)], lambda a, b: abs(a - b)))
        legs = [rng.uniform(0.5, 3) for _ in range(rng.randint(3, 6))]
        spot = lambda: (lambda leg: (leg, rng.uniform(0, legs[leg])))(rng.randrange(len(legs)))
        sites = [(rng.uniform(0, 2), spot()) for _ in range(6)]
        probes = [spot() for _ in range(400)]
        worst['tree_last'] = max(worst['tree_last'], len(last_arrivals(sites, probes, TREE)))
        worst['tree'] = max(worst['tree'], pairs(sites[:3], probes, TREE))
        sites = [(rng.uniform(0, 0.1), rng.random()) for _ in range(4)]
        worst['circle'] = max(worst['circle'], pairs(sites, [rng.random() for _ in range(300)], ARC))
        sites = [(rng.uniform(0, 0.5), q) for q in box(2, 1, 5)]
        worst['plane'] = max(worst['plane'], pairs(sites, box(2, 4, 1500), EUCLID))
        sites = [(rng.uniform(0, 1), q) for q in box(2, 2, 8)]
        probes = box(2, 6, 400)
        worst['square_last'] = max(worst['square_last'], len(last_arrivals(sites, probes, SQUARE)))
        worst['square'] = max(worst['square'], pairs(sites[:5], probes, SQUARE))
    assert worst['line'] <= 2 and worst['tree'] <= 2 and worst['circle'] <= 4 and worst['plane'] <= 9
    assert worst['square'] <= 9 and worst['tree_last'] <= 2 and worst['square_last'] <= 4
    print('every pair first: a circle for 3 writes, the plane (round or square unit ball) for 4, space for 5, a torus for 7')
    print('every subset: 4 writes in the plane, 5 in space')
    print(f'random worlds, most pairs first / most last arrivals: {worst}')


def pairs_test(n):
    """n writers; one reader per pair, which sees that pair and then misses every other write."""
    names = 'abcdefgh'[:n]
    readers = [[f'R{names[i]}1', f'R{names[k]}1'] + [f'R{l}0' for l in names if l not in (names[i], names[k])]
               for i in range(n) for k in range(i + 1, n)]
    return Rel(*test([[f'W{l}1'] for l in names] + readers))


def from_order(n, less):
    """One thread and one location per element e: read every a < e, write, then miss every other a."""
    names = 'abcdefgh'[:n]
    threads = [[f'R{names[a]}1' for a in range(n) if less[a][e]] + [f'W{names[e]}1'] +
               [f'R{names[a]}0' for a in range(n) if a != e and not less[a][e]] for e in range(n)]
    return Rel(*test(threads))


def two_dimensional(n, less):
    """Dushnik-Miller: dimension <= 2 iff the incomparable pairs have a transitive orientation."""
    inc = [(a, b) for a in range(n) for b in range(a + 1, n) if not less[a][b] and not less[b][a]]
    for mask in range(1 << len(inc)):
        arc = {(a, b) if mask >> i & 1 else (b, a) for i, (a, b) in enumerate(inc)}
        if all((a, d) in arc for a, b in arc for c, d in arc if b == c):
            return True
    return False


def orders():
    rng = random.Random(11)
    crown = [[a < 3 <= b and b - 3 != a for b in range(6)] for a in range(6)]
    sample, three = [(6, crown)], 0
    while len(sample) < 40:
        n = rng.randint(4, 6)
        perms = [rng.sample(range(n), n) for _ in range(rng.choice([2, 3, 3]))]
        sample.append((n, [[a != b and all(p[a] < p[b] for p in perms) for b in range(n)] for a in range(n)]))
    for n, less in sample:
        x = from_order(n, less)
        flat = two_dimensional(n, less)
        three += not flat
        assert broadcast(x) and clocks(x, 2, at_writer=True) == flat and clocks(x, 3, at_writer=True)
    print(f'locations at their writers: two clocks exactly for the orders of dimension at most two '
          f'({len(sample)} orders, {three} of dimension three)')


def family():
    for n in range(2, 6):
        x = iriw(n)
        assert moving(x) and not clocks(x, n - 1) and clocks(x, n)
        assert (n == 2) == bool(on_a_line(x))
    print('n writers, n readers each missing its own write last: exactly n clocks, n = 2..5')
    # the pair test for three writes is the same test with the readers listed in another order
    assert not clocks(pairs_test(3), 2) and all(moving(pairs_test(n)) for n in (3, 4, 5))
    assert [clock_number(pairs_test(n)) for n in (4, 5)] == [3, 4]
    print('one reader per pair of n writes, seeing that pair first: 3 clocks for n = 4, 4 clocks for n = 5')

    # nine writes: every thread writes its own location first, yet its write lands there last
    ev, rf, mo = test([['Wx1', 'Wy1', 'Wz1'], ['Wy2', 'Wz2', 'Wx2'], ['Wz3', 'Wx3', 'Wy3']],
                      x='321', y='132', z='213')
    x = Rel(ev, rf, mo)
    assert moving(x) and not clocks(x, 2) and clocks(x, 3)
    corner = [(math.cos(2 * math.pi * i / 3), math.sin(2 * math.pi * i / 3)) for i in range(3)]
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    place = {'x': mid(corner[1], corner[2]), 'y': mid(corner[0], corner[2]), 'z': mid(corner[0], corner[1])}
    table = {(i, l): Fraction(round(math.dist(corner[i], place[l]) * 10**6), 10**6) for i in range(3) for l in 'xyz'}
    assert solve(ev, rf, mo, 'sym', table)
    print('nine writes: three clocks, so no line; a triangle in the plane with fixed positions does it')
    big = [iriw(5), pairs_test(5), x]
    print('sup-norm space, dimensions used for 5 last arrivals, 5 writes with every pair first, nine writes:',
          [replay_sup(y, explicit_clocks(y)) for y in big])


def scan(full):
    rng = random.Random(3)
    count = dict(executions=0, sc=0, moving=0, line=0, off_line=0)
    smallest, by_clocks, tso_checked, most = None, {}, 0, 0
    for shape, locs in SHAPES if full else SHAPES[:5]:
        for threads in programs(shape, locs):
            for ev, rf, mo in executions(threads):
                x = Rel(ev, rf, mo)
                count['executions'] += 1
                one = one_clock(x)
                assert one == x.sc(), ('one clock is not SC', ev, rf, mo)
                count['sc'] += one
                if not moving(x):
                    if rng.random() < 0.003:
                        assert not clocks(x, 2)
                    continue
                count['moving'] += 1
                most = max(most, replay_sup(x, explicit_clocks(x)))
                if x.tso():
                    if rng.random() < 0.01:
                        assert on_a_line(x), ('TSO off the line', ev, rf, mo)
                        tso_checked += 1
                    count['line'] += 1
                    continue
                if on_a_line(x):
                    count['line'] += 1
                    continue
                count['off_line'] += 1
                k = clock_number(x)
                by_clocks[k] = by_clocks.get(k, 0) + 1
                if smallest is None or len(ev) < len(smallest[0]):
                    smallest = (ev, rf, mo, k)
    print(f"{count['executions']} executions: one clock == SC ({count['sc']}); "
          f"{count['moving']} happen in some world, {count['line']} of them on a line "
          f"(TSO ones sampled: {tso_checked}), {count['off_line']} need more: {by_clocks}")
    print(f"  each of the {count['moving']} replayed in space with the sup norm, from clocks written down "
          f"directly (at most {most} dimensions)")
    if smallest:
        print('  smallest that needs more than a line:', smallest)
    return count, smallest


LARGER = [((3, 2, 2), 'xyz', 6000), ((2, 2, 2, 1), 'xyz', 6000), ((4, 3), 'xyz', 4000), ((4, 2, 1), 'xyz', 4000),
          ((3, 3, 1), 'xyz', 4000), ((3, 2, 1, 1), 'xyz', 4000), ((3, 2, 2), 'xy', 3000), ((2, 2, 2, 1), 'xy', 2000),
          ((3, 3, 2), 'xyz', 6000), ((2, 2, 2, 2), 'xyz', 6000), ((4, 2, 2), 'xyz', 4000), ((3, 2, 2, 1), 'xyz', 4000),
          ((3, 3, 1, 1), 'xyz', 3000), ((4, 4), 'xyz', 3000), ((2, 2, 2, 1, 1), 'xyz', 3000)]


def sample_larger():
    """Random programs with seven and eight operations: does any execution need three clocks?"""
    total = dict(programs=0, candidates=0, need_three=0)
    for shape, locs, budget in LARGER:
        chosen = random.Random(5).sample(list(programs(shape, locs)), budget)
        cand = found = 0
        for threads in chosen:
            for ev, rf, mo in executions(threads):
                x = Rel(ev, rf, mo)
                if moving(x) and not x.tso():
                    cand += 1
                    if not clocks(x, 2):
                        found += 1
                        print('   needs three clocks:', ev, rf, mo)
        print(f'{shape} on {locs}: {budget} programs, {cand} realizable executions outside TSO, {found} need three clocks',
              flush=True)
        total['programs'] += budget; total['candidates'] += cand; total['need_three'] += found
    print(total)


if __name__ == '__main__':
    if '--sample' in sys.argv:
        sample_larger()
        sys.exit()
    family()
    orders()
    explicit_worlds()
    scan('--full' in sys.argv)
    print('all checks passed')
