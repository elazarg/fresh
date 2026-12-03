"""Check the graph test against simple paths and independent shortest distances."""
from itertools import combinations, permutations, product
from math import inf


def reachable(start, arcs, blocked=frozenset()):
    if start in blocked:
        return set()
    seen = {start}
    todo = [start]
    while todo:
        u = todo.pop()
        for a, b in arcs:
            if a == u and b not in blocked and b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


def paths(s, arcs):
    todo = [(s,)]
    while todo:
        path = todo.pop()
        yield path
        todo.extend(path + (b,) for a, b in arcs if a == path[-1] and b not in path)


def dijkstra(n, weights, tie_order):
    labels = [inf] * n
    labels[0] = 0
    unsettled = list(tie_order)
    while unsettled:
        u = min(unsettled, key=labels.__getitem__)
        unsettled.remove(u)
        for v in unsettled:
            if (u, v) in weights:
                labels[v] = min(labels[v], labels[u] + weights[u, v])
    return labels


def distances(n, weights, simple):
    result = [inf] * n
    for path in simple:
        total = sum(weights[a, b] for a, b in zip(path, path[1:]))
        result[path[-1]] = min(result[path[-1]], total)
    return result


def graph_checks():
    n = 4
    all_arcs = list(permutations(range(n), 2))
    tested = witnesses = 0
    for flags in product((False, True), repeat=len(all_arcs)):
        arcs = [e for e, flag in zip(all_arcs, flags) if flag]
        domain = reachable(0, arcs)
        if len(domain) < n:
            continue
        descendants = {u: domain - reachable(0, arcs, {u}) for u in domain}
        ancestors = {v: {u for u in domain if v in descendants[u]} for v in domain}
        simple = list(paths(0, arcs))
        for u, v in arcs:
            tested += 1
            bad = next((p for p in simple if (u, v) in zip(p, p[1:])
                        and p[-1] not in descendants[u]), None)
            found = reachable(v, arcs, ancestors[u]) - descendants[u]
            assert bool(bad) == bool(found)
            if bad:
                suffix = set(bad[bad.index(v):])
                weights = {}
                for a, b in arcs:
                    if (a, b) == (u, v):
                        cost = -n - 1
                    elif b == u:
                        cost = n + 1
                    else:
                        cost = int(a not in suffix and b in suffix)
                    weights[a, b] = cost
                shortest = distances(n, weights, simple)
                assert shortest[bad[-1]] == 0
                assert dijkstra(n, weights, range(n))[bad[-1]] > 0
                assert dijkstra(n, weights, reversed(range(n)))[bad[-1]] > 0
                witnesses += 1
    print(f'{tested} arc tests over reachable four-vertex digraphs; {witnesses} failure certificates')


def compatible_weight_checks():
    # The tail of each of the first three arcs dominates all its descendants.
    # The two branches can reach the final vertex independently.
    arcs = ((0, 1), (1, 2), (1, 3), (2, 4), (3, 4))
    simple = list(paths(0, arcs))
    cases = 0
    for vals in product((-2, 0, 2), (-2, 0, 2), (-2, 0, 2), (0, 2), (0, 2)):
        weights = dict(zip(arcs, vals))
        optimum = distances(5, weights, simple)
        for rest in permutations(range(1, 5)):
            assert dijkstra(5, weights, (0,) + rest) == optimum
            cases += 1
    print(f'{cases} safe signed DAG runs with every tie order')


def weighted_checks():
    n = 4
    arcs = list(combinations(range(n), 2))
    simple = list(paths(0, arcs))
    tested = 0
    for vals in product((-2, -1, 0, 1, 4), repeat=len(arcs)):
        weights = dict(zip(arcs, vals))
        result = dijkstra(n, weights, range(n))
        optimum = distances(n, weights, simple)
        for path in simple:
            if len(path) > 1:
                costs = [weights[a, b] for a, b in zip(path, path[1:])]
                bound = costs[0] + sum(max(0, c) for c in costs[1:])
                assert optimum[path[-1]] <= result[path[-1]] <= bound
        tested += 1
    print(f'{tested} signed complete DAG weightings checked against every path envelope')
    sharp = 0
    for costs in product((-3, 0, 2), repeat=5):
        weights = {(i, i + 1): c for i, c in enumerate(costs)}
        upper = costs[0]
        for i, c in enumerate(costs[1:], start=2):
            upper += max(0, c)
            weights[0, i] = upper
        result = dijkstra(6, weights, reversed(range(6)))
        assert result[-1] == upper and distances(6, weights, paths(0, weights))[-1] == sum(costs)
        sharp += 1
    print(f'{sharp} prescribed five-edge paths attained their additive upper bound')


if __name__ == '__main__':
    graph_checks()
    compatible_weight_checks()
    weighted_checks()
