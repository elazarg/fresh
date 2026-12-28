"""Exact Hedetniemi compatibility via neighborhood covers and linear orders.

Use classify(G) on a simple NetworkX graph. For a prescribed threshold q,
order_test(rows, q) takes integer adjacency masks. The method is finite but
can still be exponential. See CLASSIFICATION.md for the proof and bounds.
"""
from dataclasses import dataclass
from functools import cache, reduce
from itertools import combinations, permutations
from operator import or_

import z3


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def union(parts):
    return reduce(or_, parts, 0)


def below(a, b):
    return all(not (x & ~y) for x, y in zip(a, b))


class Shores:
    """Closed sets for the polarity S* = V minus the open neighborhood of S."""

    def __init__(self, rows):
        self.rows = tuple(rows)
        self.full = (1 << len(rows)) - 1
        for i, row in enumerate(rows):
            if row < 0 or row > self.full or row & (1 << i):
                raise ValueError("expected simple graph adjacency masks")
            if any(not (rows[j] >> i) & 1 for j in bits(row)):
                raise ValueError("undirected graph required")
        self.star = cache(self._star)

    def _star(self, mask):
        return self.full ^ union(self.rows[i] for i in bits(mask))

    def close(self, mask):
        return self.star(self.star(mask))

    def opposite(self, a):
        return tuple(map(self.star, a))

    def all_shores(self):
        family = {self.full}
        for row in self.rows:
            family |= {shore & ~row for shore in family}
        return family

    def minimize(self, a):
        """Shrink a cover to a minimal closed cover in one pass."""
        if union(a) != self.full:
            raise ValueError("not a cover")
        a = list(map(self.close, a))
        for i, part in enumerate(a):
            private = part & ~union(a[:i] + a[i+1:])
            a[i] = self.close(private)
        return tuple(a)

    def live(self, a):
        return union(self.opposite(a)) == self.full

    def by_intersections(self, q):
        """Independent enumeration by closed sets to cross-check the prefix method."""
        bottom = self.close(0)
        if bottom == self.full:
            yield (bottom,) * q
            return
        family = sorted(self.all_shores() - {bottom})
        for r in range(1, min(q, len(family)) + 1):
            for parts in combinations(family, r):
                if union(parts) != self.full:
                    continue
                if r == q and not self.live(parts):
                    continue
                if self.minimize(parts) != parts:
                    continue
                for positions in permutations(range(q), r):
                    a = [bottom] * q
                    for index, part in zip(positions, parts):
                        a[index] = part
                    yield tuple(a)

    def prefixes(self, q):
        """Unordered minimal covers of successive prefixes, live on the whole graph."""
        if q < 1:
            raise ValueError("need a positive threshold")
        frontier = {(self.close(0),) * q}
        prefix = 0
        yield prefix, frontier
        for v in range(len(self.rows)):
            bit = 1 << v
            prefix |= bit
            new = set()
            for a in frontier:
                if union(a) & bit:
                    new.add(a)
                    continue
                for i, part in enumerate(a):
                    if i and a[i-1] == part:
                        continue
                    larger = self.close(part | bit)
                    b = a[:i] + (larger,) + a[i+1:]
                    if not self.live(b):
                        continue
                    if all(self.close(prefix & x & ~union(b[:j] + b[j+1:])) == x
                           for j, x in enumerate(b)):
                        new.add(tuple(sorted(b)))
            frontier = new
            yield prefix, frontier

    def minimal_covers(self, q):
        """Compute by prefix extension, restoring coordinate order only at the end."""
        for _, frontier in self.prefixes(q):
            pass
        bottom = self.close(0)
        for a in sorted(frontier):
            parts = [x for x in a if x != bottom]
            for positions in permutations(range(q), len(parts)):
                ordered = [bottom] * q
                for i, part in zip(positions, parts):
                    ordered[i] = part
                yield tuple(ordered)


@dataclass(frozen=True)
class OrderTest:
    # An order is a permutation of the indices of the elements.
    covers: tuple
    elements: tuple
    orders: tuple | None

    @property
    def passed(self):
        return self.orders is not None


def strict_inclusions(points, q):
    """Intersect bit sets of all elements containing each required vertex."""
    containing = [{} for _ in range(q)]
    for j, a in enumerate(points):
        for table, part in zip(containing, a):
            for v in bits(part):
                table[v] = table.get(v, 0) | (1 << j)
    full = (1 << len(points)) - 1
    for i, a in enumerate(points):
        candidates = full
        for table, part in zip(containing, a):
            for v in bits(part):
                candidates &= table[v]
        for j in bits(candidates ^ (1 << i)):
            yield i, j


def check_orders(shores, q, test):
    """Verify the linear orders directly, without the solver."""
    points = test.elements
    if test.orders is None or len(test.orders) != q:
        return False
    if set(points) != set(test.covers) | {shores.opposite(a) for a in test.covers}:
        return False
    index = {a: i for i, a in enumerate(points)}
    ranks = []
    for order in test.orders:
        if sorted(order) != list(range(len(points))):
            return False
        ranks.append({i: pos for pos, i in enumerate(order)})
    for i, j in strict_inclusions(points, q):
        if any(r[i] >= r[j] for r in ranks):
            return False
    return all(any(r[index[a]] > r[index[shores.opposite(a)]] for r in ranks)
               for a in test.covers)


def solve_orders(shores, q, family):
    """Test one family. A failed subfamily already proves failure at q."""
    covers = tuple(dict.fromkeys(family))
    points = tuple(sorted(set(covers) | {shores.opposite(a) for a in covers}))
    index = {a: i for i, a in enumerate(points)}
    solver = z3.Solver()
    # Upper sets, each disjoint from its image under the polarity.
    up = [[z3.Bool(f'u{i}_{j}') for j in range(q)] for i in range(len(points))]
    for a in covers:
        solver.add(z3.Or(*up[index[a]]))
    # Constant covers must use distinct orders. Name those orders up front.
    bottom, full = shores.close(0), shores.full
    if bottom != full:
        for c in range(q):
            constant = (bottom,) * c + (full,) + (bottom,) * (q-c-1)
            if constant in covers:
                solver.add(up[index[constant]][c])
    for i, a in enumerate(points):
        j = index[shores.opposite(a)]
        if i <= j:
            for c in range(q):
                solver.add(z3.Or(z3.Not(up[i][c]), z3.Not(up[j][c])))
    for i, j in strict_inclusions(points, q):
        for c in range(q):
            solver.add(z3.Implies(up[i][c], up[j][c]))

    verdict = solver.check()
    if verdict == z3.unsat:
        return OrderTest(covers, points, None)
    if verdict != z3.sat:
        raise RuntimeError(solver.reason_unknown())
    model = solver.model()
    sizes = [sum(x.bit_count() for x in a) for a in points]
    orders = []
    for c in range(q):
        flags = [z3.is_true(model.eval(row[c], model_completion=True)) for row in up]
        orders.append(tuple(sorted(range(len(points)), key=lambda i: (flags[i], sizes[i]))))
    test = OrderTest(covers, points, tuple(orders))
    if not check_orders(shores, q, test):
        raise AssertionError("invalid order certificate")
    return test


def order_test(rows, q):
    """Pass iff every H with chi(H) > q has chi(G x H) > q (nonempty G)."""
    if not rows or q < 1:
        raise ValueError("need a nonempty graph and positive q")
    shores = Shores(rows)
    return solve_orders(shores, q, shores.minimal_covers(q))


def adjacency_masks(graph):
    if graph.is_directed() or graph.is_multigraph():
        raise ValueError("simple graph required")
    number = {v: i for i, v in enumerate(graph)}
    return tuple(sum(1 << number[w] for w in graph[v]) for v in graph)


def chromatic_number(rows):
    if not rows:
        return 0
    solver = z3.Solver()
    colors = [z3.Int(f'x_{i}') for i in range(len(rows))]
    for i, row in enumerate(rows):
        solver.add(colors[i] >= 0, colors[i] <= i)
        for j in bits(row & ((1 << i) - 1)):
            solver.add(colors[i] != colors[j])
    for k in range(1, len(rows) + 1):
        verdict = solver.check(*(c < k for c in colors))
        if verdict == z3.sat:
            return k
        if verdict != z3.unsat:
            raise RuntimeError(solver.reason_unknown())
    raise ValueError("graph not loopless")


def classify(graph):
    """Return (chromatic number, compatibility) for a finite simple graph."""
    import networkx as nx

    rows = adjacency_masks(graph)
    if nx.number_of_selfloops(graph):
        raise ValueError("simple graph required")
    k = chromatic_number(rows)
    if k <= 4:
        return k, True
    core = adjacency_masks(nx.k_core(graph, k=2))
    return k, order_test(core, k-1).passed
