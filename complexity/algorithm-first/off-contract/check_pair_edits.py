"""Noncrossing edit-distance formula versus literal shortest paths of word edits."""
from collections import deque
from functools import cache
from itertools import combinations_with_replacement, product
from math import inf


def symmetric_graphs(n):
    pairs = list(combinations_with_replacement(range(n), 2))
    for mask in range(1 << len(pairs)):
        graph = [set() for _ in range(n)]
        for index, (a, b) in enumerate(pairs):
            if mask & (1 << index):
                graph[a].add(b)
                graph[b].add(a)
        yield graph


def parity_distances(graph):
    tables = []
    for a in range(len(graph)):
        d = {(a, 0): 0}
        queue = deque([(a, 0)])
        while queue:
            x, parity = queue.popleft()
            for y in graph[x]:
                target = (y, 1 - parity)
                if target not in d:
                    d[target] = d[x, parity] + 1
                    queue.append(target)
        tables.append(d)
    return tables


def edit_distance(first, last, distances):
    """Boundary dynamic program. A turn is one insertion or deletion."""
    boundary = first + last[::-1]
    split = len(first)

    @cache
    def cost(i, stop):
        if i == stop:
            return 0
        if (stop - i) % 2:
            return inf
        best = inf
        for j in range(i + 1, stop, 2):
            same_side = (i < split) == (j < split)
            arc = distances[boundary[i]].get((boundary[j], int(same_side)), inf)
            best = min(best, arc + cost(i + 1, j) + cost(j + 1, stop))
        return best

    return cost(0, len(boundary))


def stack(word, graph):
    remaining = []
    for x in word:
        if remaining and x in graph[remaining[-1]]:
            remaining.pop()
        else:
            remaining.append(x)
    return tuple(remaining)


def bounded_neighbors(word, cap, insertions):
    result = {word[:i] + word[i + 2:] for i in range(len(word) - 1) if word[i:i + 2] in insertions}
    if len(word) + 2 <= cap:
        result.update(word[:i] + ab + word[i:] for i in range(len(word) + 1) for ab in insertions)
    return result


def literal_check(graph, limit, extra):
    alphabet = range(len(graph))
    words = [w for n in range(limit + 1) for w in product(alphabet, repeat=n)]
    insertions = {(a, b) for a in alphabet for b in graph[a]}
    distances = parity_distances(graph)
    checked = 0
    for radius in range(limit + 1):
        cap = radius + extra

        @cache
        def neighbors(w):
            return bounded_neighbors(w, cap, insertions)

        for u in words:
            if len(u) > radius:
                continue
            queue = deque([u])
            visited = {u: 0}
            while queue:
                w = queue.popleft()
                for z in neighbors(w):
                    if z not in visited:
                        visited[z] = visited[w] + 1
                        queue.append(z)
            for v in words:
                if max(len(u), len(v)) == radius:
                    assert edit_distance(u, v, distances) == visited.get(v, inf)
                    checked += 1
    return checked


def structural_checks(graph):
    n = len(graph)
    distances = parity_distances(graph)
    difunctional = all(graph[a] == graph[c] for middle in graph for a in middle for c in middle)
    failed = False
    max_odd = max((d for row in distances for (_, parity), d in row.items() if parity), default=0)
    for size in range(0, 7, 2):
        actual_worst = 0
        for w in product(range(n), repeat=size):
            distance = edit_distance(w, (), distances)
            if size <= 4 and distance == size // 2 and stack(w, graph):
                failed = True
            if distance < inf:
                actual_worst = max(distance, actual_worst)
        assert actual_worst == size // 2 * max_odd
    assert difunctional == (not failed)


if __name__ == '__main__':
    checked = 0
    for graph in symmetric_graphs(3):
        checked += literal_check(graph, 3, 2)
        structural_checks(graph)
    assert checked == 102400
    print(f'{checked:,} endpoint pairs across all 64 three-letter graphs matched literal BFS at the peak bound.')
    deeper = sum(literal_check(g, 3, 4) for g in symmetric_graphs(2))
    print(f'{deeper:,} further binary-graph comparisons allowed four auxiliary letters.')
    print('Greedy recognition criterion tested through length four; sharp worst edit cost tested through length six.')
