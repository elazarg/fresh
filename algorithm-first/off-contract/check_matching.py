"""Exact checks for serial deferred acceptance with tournament comparisons."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from graphlib import CycleError, TopologicalSorter
from random import Random


def tournaments(n):
    pairs = list(combinations(range(n), 2))
    for bits in product((0, 1), repeat=len(pairs)):
        rows = [0] * n
        for (i, j), bit in zip(pairs, bits):
            winner, loser = (i, j) if bit else (j, i)
            rows[winner] |= 1 << loser
        yield tuple(rows)


def beats(table, x, y):
    return bool(table[x] & (1 << y))


def outcomes(prefs, tables):
    n = len(prefs)

    @cache
    def visit(next_offer, holder):
        free = [p for p in range(n) if p not in holder]
        if not free:
            return {tuple(holder.index(p) for p in range(n))}
        result = set()
        for p in free:
            r = prefs[p][next_offer[p]]
            new_holder = list(holder)
            if holder[r] < 0 or beats(tables[r], p, holder[r]):
                new_holder[r] = p
            new_offer = list(next_offer)
            new_offer[p] += 1
            result.update(visit(tuple(new_offer), tuple(new_holder)))
        return result

    return visit((0,) * n, (-1,) * n)


def blockers(prefs, tables, matching):
    return {(p, r) for p, row in enumerate(prefs)
            for r in row[:row.index(matching[p])]
            if beats(tables[r], p, matching.index(r))}


def has_schedule_certificate(prefs, tables, target):
    n = len(prefs)
    visits = [[] for _ in range(n)]
    following = {}
    for p, row in enumerate(prefs):
        prefix = row[:row.index(target[p]) + 1]
        for r in prefix:
            visits[r].append(p)
        for r, next_r in zip(prefix, prefix[1:]):
            following[p, r] = (p, next_r)
    constraints = []
    for r in range(n):
        choices = []
        for agenda in permutations(visits[r]):
            edges = [((a, r), (b, r)) for a, b in zip(agenda, agenda[1:])]
            incumbent = agenda[0]
            defeats = {}
            for p in agenda[1:]:
                if beats(tables[r], p, incumbent):
                    defeats[incumbent] = (p, r)
                    incumbent = p
                else:
                    defeats[p] = (p, r)
            if incumbent == target.index(r):
                edges.extend((event, following[loser, r]) for loser, event in defeats.items())
                choices.append(edges)
        constraints.append(choices)
    for agendas in product(*constraints):
        graph = TopologicalSorter()
        for local_edges in agendas:
            for before, after in local_edges:
                graph.add(after, before)
        try:
            tuple(graph.static_order())
            return True
        except CycleError:
            pass
    return False


def local_check(n):
    checks = 0
    for table in tournaments(n):
        actual = set()
        for k in range(1, n + 1):
            for agenda in permutations(range(n), k):
                holder = agenda[0]
                for p in agenda[1:]:
                    if beats(table, p, holder):
                        holder = p
                blocking = frozenset(p for p in agenda if beats(table, p, holder))
                actual.add((holder, blocking))
        predicted = set()
        for h in range(n):
            threats = [p for p in range(n) if beats(table, p, h)]
            for k in range(1 + len(threats)):
                for subset in combinations(threats, k):
                    reached = {h, *(p for p in range(n) if beats(table, h, p))}
                    while True:
                        new = {b for b in subset if any(beats(table, p, b) for p in reached)}
                        if new <= reached:
                            break
                        reached.update(new)
                    if set(subset) <= reached:
                        predicted.add((h, frozenset(subset)))
        assert actual == predicted
        checks += 1
    return checks


def extremal(n, cyclic=None):
    """Construct lists and tournaments from the prescribed chain of displacements."""
    if cyclic is None:
        cyclic = n-1
    holders = list(range(n-1))
    free = n-1
    rows = [[r] for r in holders] + [[]]
    visits = [[h] for h in holders]
    for _ in range(n-1):
        for r in range(n-1):
            visits[r].append(free)
            rows[free].append(r)
            free, holders[r] = holders[r], free
    prefs = [tuple(row + [n-1]) for row in rows]
    assert all(len(set(row)) == len(row) == n for row in prefs)
    tables = []
    for r, order in enumerate(visits + [list(range(n))]):
        assert len(set(order)) == len(order) == n
        table = [0] * n
        for i, hi in enumerate(order):
            for j, hj in enumerate(order[:i]):
                winner, loser = (hj, hi) if r < cyclic and i == n-1 and j < i-1 else (hi, hj)
                table[winner] |= 1 << loser
        tables.append(tuple(table))
    matching = tuple((holders + [free]).index(p) for p in range(n))
    return prefs, tables, matching


def main():
    assert local_check(5) == 1024
    print("All 1,024 five-proposer tournaments agree with the blocker-set formula.")
    for n in range(2, 9):
        for cyclic in range(n+1) if n >= 3 else (0,):
            prefs, tables, matching = extremal(n, cyclic)
            assert outcomes(prefs, tables) == {matching}
            assert len(blockers(prefs, tables, matching)) == min(cyclic, n-1)*(n-2)
    print("Every schedule reaches the sharp blocker count at sizes 2 through 8.")
    orders = list(permutations(range(3)))
    ts = list(tournaments(3))
    census = Counter()
    for tail in product(orders, repeat=2):
        prefs = (orders[0], *tail)
        for tables in product(ts, repeat=3):
            possible = outcomes(prefs, tables)
            stable = {m for m in orders if not blockers(prefs, tables, m)}
            census[bool(stable), len(possible) > 1] += 1
            if stable:
                assert len(possible) == 1 and possible <= stable
            for m in possible:
                for s in stable:
                    assert all(row.index(m[p]) <= row.index(s[p]) for p, row in enumerate(prefs))
    print("Three by three up to receiver relabeling (stable exists, multiple outputs):", dict(census))
    prefs = [(0,1,2,3), (1,0,2,3), (0,2,3,1), (3,0,2,1)]
    priority = (14, 12, 8, 0)
    tables = [(2, 4, 1, 7), priority, priority, priority]
    assert outcomes(prefs, tables) == {(1,0,2,3)}
    assert {m for m in permutations(range(4)) if not blockers(prefs, tables, m)} == {(1,2,3,0)}
    rng = Random(6321)
    for _ in range(60):
        p = tuple(rng.choice(orders) for _ in range(3))
        t = tuple(rng.choice(ts) for _ in range(3))
        assert outcomes(p, t) == {m for m in orders if has_schedule_certificate(p, t, m)}
    print("Local-agenda certificates agree with executions on 360 target/profile pairs.")
    print("Four-by-four unique stable matching missed by all schedules.")


if __name__ == '__main__':
    main()
