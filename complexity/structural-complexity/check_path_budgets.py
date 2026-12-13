"""DT99. Deterministic multi-budget 2-CNF and movable-repeat placements.

Literals are signed integers starting at one. A clause is (literals, colors).
Colors are zero-based. An empty color tuple denotes a hard clause.
"""
from collections import Counter, deque
from itertools import combinations, product
from random import Random


def paths_and_side(n, arcs, limit):
    """Edmonds-Karp with individual arc IDs, including parallel arcs."""
    adj = [[] for _ in range(n)]
    for i, (a, b, _) in enumerate(arcs):
        adj[a].append((b, i, 1))
        adj[b].append((a, i, -1))
    flow = [0]*len(arcs)
    cap = [1 if colors else limit+1 for _, _, colors in arcs]

    def search(forward):
        seen = {0: None}
        queue = deque([0])
        while queue:
            v = queue.popleft()
            for w, i, sign in adj[v]:
                if w in seen:
                    continue
                if forward:
                    usable = sign == 1 and flow[i] > 0
                else:
                    usable = flow[i] < cap[i] if sign == 1 else flow[i] > 0
                if usable:
                    seen[w] = (v, i, sign)
                    queue.append(w)
        path, v = [], 1
        if v in seen:
            while v != 0:
                v, i, sign = seen[v]
                path.append((i, sign))
        return path, set(seen)

    for value in range(limit+1):
        path, side = search(False)
        if not path:
            break
        for i, sign in path:
            flow[i] += sign
    else:
        return None
    paths = []
    for _ in range(value):
        path, _ = search(True)
        assert path
        paths.append([i for i, _ in path])
        for i, _ in path:
            flow[i] -= 1
    return paths, side


def color_guesses(size, budgets):
    if not budgets:
        yield ()
        return
    for k in range(min(size, budgets[0])+1):
        for selected in combinations(range(size), k):
            for rest in color_guesses(size, budgets[1:]):
                yield (selected,)+rest


def cut(n, arcs, pairs, budgets, stats, lower=0, colored=False):
    # 0 and 1 are the source and sink.
    result = paths_and_side(n, arcs, sum(budgets))
    if result is None:
        return None
    paths, side = result
    assert len(paths) >= lower
    for pair in pairs:
        if all(v in side for v in pair):
            stats["pair"] += 1
            for v in pair:
                answer = cut(n, arcs+[(v, 1, ())], pairs, budgets, stats, len(paths)+1)
                if answer is not None:
                    return answer
            return None

    cost = Counter()
    for a, b, colors in arcs:
        if a in side and b not in side:
            assert colors
            cost.update(colors)
    if all(cost[i] <= b for i, b in enumerate(budgets)):
        return side
    assert not colored or len(paths) > lower
    stats["color"] += 1
    for guess in color_guesses(len(paths), budgets):
        new = list(arcs)
        for j, path in enumerate(paths):
            for i in path:
                a, b, colors = arcs[i]
                if any(j not in guess[c] for c in colors):
                    new[i] = (a, b, ())
        answer = cut(n, new, pairs, budgets, stats, len(paths), True)
        if answer is not None:
            return answer
    return None


def satisfied(lits, values):
    return any(values[abs(x)] == (x > 0) for x in lits)


def compress(n, clauses, old, budgets, stats):
    base, other = [], []
    for clause in clauses[:-1]:
        (other if satisfied(clause[0], old) else base).append(clause)
    base.append(clauses[-1])
    names = sorted({abs(x) for lits, _ in base for x in lits})
    arcs, pairs, size = [], [], n+2
    for lits, colors in other:
        terms = [(-x if old[abs(x)] else x) for x in lits]
        terms.sort()
        a = 1-terms[0]
        assert terms[0] < 0
        if len(terms) == 1:
            arcs.append((a, 1, colors))
        elif terms[1] > 0:
            arcs.append((a, terms[1]+1, colors))
        elif not colors:
            pairs.append((a, 1-terms[1]))
        else:
            arcs.append((a, size, colors))
            pairs.append((size, 1-terms[1]))
            size += 1

    for vals in product((False, True), repeat=len(names)):
        pins = dict(zip(names, vals))
        left = list(budgets)
        for lits, colors in base:
            if not satisfied(lits, pins):
                if not colors:
                    break
                for c in colors:
                    left[c] -= 1
        else:
            if any(b < 0 for b in left):
                continue
            fixed = [(0, i+1, ()) if pins[i] != old[i] else (i+1, 1, ()) for i in names]
            side = cut(size, arcs+fixed, pairs, tuple(left), stats)
            if side is not None:
                return [False]+[old[i] ^ (i+1 in side) for i in range(1, n+1)]
    return None


def solve(n, clauses, budgets, stats=None):
    stats = Counter() if stats is None else stats
    values = [False]*(n+1)
    for k, (lits, _) in enumerate(clauses, 1):
        if not satisfied(lits, values):
            values = compress(n, clauses[:k], values, budgets, stats)
            if values is None:
                return None
    return values


def place(requests, paths, stats=None):
    """Return the bank per node or None. Paths are tuples of request indices."""
    slots, clauses = {}, []
    for i, menu in enumerate(requests):
        assert len(menu) in (1, 2)
        for bank in menu:
            slots[i, bank] = len(slots)+1
        ids = tuple(slots[i, bank] for bank in menu)
        colors = tuple(j for j, p in enumerate(paths) if i in p)
        assert colors
        clauses.append((ids, colors))
        if len(ids) == 2:
            clauses.append((tuple(-v for v in ids), ()))
    for a, b in sorted({pair for path in paths for pair in combinations(path, 2)}):
        for bank in set(requests[a]) & set(requests[b]):
            clauses.append(((-slots[a, bank], -slots[b, bank]), ()))
    values = solve(len(slots), clauses, (1,)*len(paths), stats)
    if values is None:
        return None
    return tuple(next((j for j in row if values[slots[i, j]]), row[0])
                 for i, row in enumerate(requests))


def test():
    rng = Random(99)
    stats = Counter()
    for _ in range(1200):
        budgets = tuple(rng.randrange(3) for _ in range(rng.randrange(1, 4)))
        n = rng.randrange(1, 7)
        clauses = []
        for _ in range(rng.randrange(4, 18)):
            colors = tuple(j for j in range(len(budgets)) if rng.randrange(2))
            terms = tuple(rng.choice((-1, 1))*rng.randint(1, n)
                          for _ in range(rng.randint(1, 2)))
            clauses.append((terms, colors))

        def legal(v):
            used = Counter()
            for terms, colors in clauses:
                if not satisfied(terms, v):
                    if not colors:
                        return False
                    used.update(colors)
            return all(used[j] <= b for j, b in enumerate(budgets))

        sol = solve(n, clauses, budgets, stats)
        assert (sol is not None) == any(legal(v) for v in product((0, 1), repeat=n+1))
        assert sol is None or legal(sol)
    print("1200 formulas", dict(stats))

    menus = [(0,), (1,), (0, 1)]
    paths = ((0, 1, 2, 3), (0, 1, 2, 4), (0, 5))
    count = 0
    for requests in product(menus, repeat=6):
        req = (requests[0]+(2,) if len(requests[0]) == 1 else (2,),)+requests[1:]
        check_tree(req, paths, stats)
        count += 1
    for _ in range(200):
        rows = [tuple(rng.sample(range(4), rng.randint(1, 2))) for _ in range(7)]
        check_tree(rows, ((0, 1, 3, 4), (0, 1, 3, 5), (0, 2, 6)), stats)
    print(count+200, "trees", dict(stats))
    assert stats["pair"] and stats["color"]


def check_tree(rows, paths, stats):
    def legal(choice):
        return all(len(p)-len({choice[i] for i in p}) <= 1 for p in paths)
    answer = place(rows, paths, stats)
    assert (answer is not None) == any(legal(v) for v in product(*rows))
    assert answer is None or legal(answer)


if __name__ == "__main__":
    test()
