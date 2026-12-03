"""Exact audits of compatibility-based majority vote, including constructive replication."""
from functools import cache
from itertools import combinations, product

EMPTY = (-1, 0)


def update(state, x, relation):
    p, k = state
    if not k:
        return x, 1
    k += 1 if relation[p][x] else -1
    return (p, k) if k else EMPTY


def result(word, relation):
    state = EMPTY
    for x in word:
        state = update(state, x, relation)
    return state


def graphs(n):
    edges = list(combinations(range(n), 2))
    for mask in range(1 << len(edges)):
        relation = [[i == j for j in range(n)] for i in range(n)]
        for edge, (i, j) in enumerate(edges):
            relation[i][j] = relation[j][i] = bool(mask & (1 << edge))
        yield relation


def subtract(counts, used):
    return tuple(x - y for x, y in zip(counts, used))


def enumerators(relation):
    @cache
    def literal(counts):
        if not any(counts):
            return {EMPTY}
        states = set()
        for x, avail in enumerate(counts):
            if avail:
                rest = list(counts)
                rest[x] -= 1
                for before in literal(tuple(rest)):
                    states.add(update(before, x, relation))
        return states

    @cache
    def block(counts):
        choices = set()
        for p, avail in enumerate(counts):
            if avail:
                margin = sum((v if accept else -v) for v, accept in zip(counts, relation[p]))
                if margin >= 0:
                    choices.add((p, margin) if margin else EMPTY)
        return choices

    @cache
    def partitions(counts):
        if not any(counts):
            return {EMPTY}
        states = set()
        for final in product(*(range(v + 1) for v in counts)):
            if any(final) and block(final) and EMPTY in partitions(subtract(counts, final)):
                states.update(block(final))
        return states

    return literal, partitions


def quotient(counts, relation):
    support = [i for i, v in enumerate(counts) if v]
    classes = {}
    for i in support:
        key = tuple(relation[i][j] for j in support)
        classes.setdefault(key, []).append(i)
    groups = list(classes.values())
    weights = [sum(counts[x] for x in group) for group in groups]
    graph = [[relation[a[0]][b[0]] for b in groups] for a in groups]
    return groups, weights, graph


def erasing_word(weights, graph, k):
    h = len(weights)
    total = sum(weights)
    K = max(range(h), key=weights.__getitem__)
    if (k * total) % 2 or 2 * weights[K] > total:
        return None
    blocks = {}
    if 2 * weights[K] == total:
        enemies = [i for i in range(h) if not graph[i][K]]
        for i in enemies:
            blocks[i] = ([i] * (k * weights[i]), [K] * (k * weights[i]))
        for i in range(h):
            if i != K and graph[i][K]:
                p = next((p for p in enemies if graph[p][i]), None)
                if p is None:
                    return None
                blocks[p][0].extend([i] * (k * weights[i]))
                blocks[p][1].extend([K] * (k * weights[i]))
    else:
        assert k >= 2 * h - 2
        remaining = [k * w for w in weights]
        for p in range(h):
            enemy = next((j for j in range(h) if not graph[p][j]), None)
            if enemy is not None:
                blocks[p] = ([p], [enemy])
                remaining[p] -= 1
                remaining[enemy] -= 1
        assert min(remaining) >= 0 and 2 * max(remaining) <= sum(remaining)
        tokens = [i for i, count in enumerate(remaining) for _ in range(count)]
        half = len(tokens) // 2
        for x, y in zip(tokens[:half], tokens[half:]):
            p = next(p for p in blocks if graph[p][x] != graph[p][y])
            if graph[p][y]:
                x, y = y, x
            blocks[p][0].append(x)
            blocks[p][1].append(y)
    word = [x for yes, no in blocks.values() for side in (yes, no) for x in side]
    assert all(word.count(i) == k * w for i, w in enumerate(weights))
    assert result(word, graph) == EMPTY
    return word


def assign_supplies(supplies, groups, half):
    """Integral assignment with class lower bounds, by two augmenting-flow stages."""
    left = len(supplies)
    sink = 1 + left + len(groups)
    cap = [[0] * (sink + 1) for _ in range(sink + 1)]
    lowers = []
    for j, (signature, available) in enumerate(groups):
        lower = max(0, available - half)
        lowers.append(lower)
        cap[1 + left + j][sink] = lower
    for i, (position, accepted, amount) in enumerate(supplies):
        cap[0][1 + i] = amount
        for j, (signature, _) in enumerate(groups):
            if signature[position] == accepted:
                cap[1 + i][1 + left + j] = amount

    def augment():
        total = 0
        while True:
            parent = {0: None}
            queue = [0]
            for at in queue:
                if sink in parent:
                    break
                for to, available in enumerate(cap[at]):
                    if available and to not in parent:
                        parent[to] = at
                        queue.append(to)
            if sink not in parent:
                return total
            path = []
            at = sink
            while at:
                path.append((parent[at], at))
                at = parent[at]
            amount = min(cap[a][b] for a, b in path)
            total += amount
            for a, b in path:
                cap[a][b] -= amount
                cap[b][a] += amount

    lower_total = sum(lowers)
    if augment() != lower_total:
        return False
    for j, (_, available) in enumerate(groups):
        cap[1 + left + j][sink] += available - lowers[j]
    return lower_total + augment() == sum(amount for _, _, amount in supplies)


def flow_reachable(counts, graph, state):
    """Test a specified final state directly from binary-encoded multiplicities."""
    c, k = state
    if k and not counts[c]:
        return False
    others = [p for p, n in enumerate(counts) if n and p != c]
    for size in range(len(others) + 1):
        left = sum(counts) - 2 * size - k
        if left < 0 or left % 2:
            continue
        for completed in combinations(others, size):
            pivots = completed + ((c,) if k else ())
            groups = {}
            for label, n in enumerate(counts):
                signature = tuple(graph[p][label] for p in pivots)
                groups[signature] = groups.get(signature, 0) + n - int(label in pivots)
            supplies = [(i, False, 1) for i in range(size)]
            if k > 1:
                supplies.append((size, True, k - 1))
            if assign_supplies(supplies, list(groups.items()), left // 2):
                return True
    return False


def check_graphs():
    cases = interior = boundary = 0
    for n in range(1, 5):
        for graph in graphs(n):
            literal, partitions = enumerators(graph)
            for counts in product(range(4), repeat=n):
                if not 1 <= sum(counts) <= 8:
                    continue
                states = literal(counts)
                assert states == partitions(counts)
                if n <= 3:
                    proposals = [EMPTY] + [(c, k) for c in range(n)
                                           for k in range(1, sum(counts) + 1)]
                    assert {s for s in proposals if flow_reachable(counts, graph, s)} == states
                cases += 1
                groups, weights, reduced = quotient(counts, graph)
                h = len(weights)
                K = max(range(h), key=weights.__getitem__)
                margin = 2 * weights[K] - sum(weights)
                if margin > 0:
                    winners = {p for p, k in states}
                    assert all(k >= margin for p, k in states)
                    assert winners == {u for group in groups for u in group if graph[u][groups[K][0]]}
                elif margin == 0:
                    possible = erasing_word(weights, reduced, 1) is not None
                    assert possible == (EMPTY in states)
                    boundary += 1
                else:
                    erasing_word(weights, reduced, 2 * h - 2)
                    erasing_word(weights, reduced, 2 * h if sum(weights) % 2 else 2 * h - 1)
                    interior += 1
    return cases, interior, boundary


def check_total_domination():
    tested = 0
    for t in range(2, 5):
        for comp in graphs(t):
            optimum = None
            for size in range(1, t + 1):
                if any(all(any(not comp[x][p] for p in subset) for x in range(t))
                       for subset in combinations(range(t), size)):
                    optimum = size
                    break
            graph = [[True] * (t + 1)] + [[True] + row for row in comp]
            for k in range(1, 2 * t + 3):
                counts = [k * (t - 1)] + [k] * t
                expected = k % 2 == 0 and optimum is not None and k >= 2 * optimum
                assert flow_reachable(counts, graph, EMPTY) == expected
                tested += 1
    return tested


def sharp_cases():
    for r in range(1, 9):
        h = 2 * r + 1
        graph = [[True] * h for _ in range(h)]
        for i in range(1, h, 2):
            graph[i][i + 1] = graph[i + 1][i] = False
        counts = [2 * r - 1] + [1] * (h - 1)
        assert len(quotient(counts, graph)[0]) == h
        assert erasing_word(counts, graph, 4 * r) is not None
        if r <= 3:
            for k in range(1, 4 * r + 1):
                assert flow_reachable(tuple(k * c for c in counts), graph, EMPTY) == (k == 4 * r)
        if r == 1:
            literal, _ = enumerators(graph)
            for k in (1, 2, 3, 4):
                assert (EMPTY in literal(tuple(k * c for c in counts))) == (k == 4)


if __name__ == '__main__':
    cases, interior, boundary = check_graphs()
    print(f'{cases} graph/histogram pairs: all literal outcomes agree with block decompositions.')
    print(f'{interior} strict-interior examples: two explicit replicated erasing orders executed per case.')
    print(f'{boundary} half-boundary examples: graph criterion agrees with literal permutations.')
    print(f'{check_total_domination()} replication decisions agree with independently enumerated total dominating sets.')
    sharp_cases()
    print('Sharp constructions at replications 4, 8, ..., 32; exact flow decisions through the first successes 4, 8 and 12.')
