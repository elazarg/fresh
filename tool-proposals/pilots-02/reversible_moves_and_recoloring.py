from collections import deque
from itertools import combinations, permutations, product


def connected(n, edges):
    reached = {0}
    while True:
        larger = reached | {b for a, b in edges + [(y, x) for x, y in edges] if a in reached}
        if larger == reached:
            return len(reached) == n
        reached = larger


def loans(n, edges):
    start = (0,) * n
    target = (1,) * n
    for budget in range(n + 1):
        todo = deque([start])
        visited = {start}
        while todo:
            state = todo.popleft()
            if state == target:
                return budget
            for i in range(n):
                for color in set(range(3)) - {state[i]}:
                    next_state = state[:i] + (color,) + state[i+1:]
                    if next_state in visited or next_state.count(2) > budget:
                        continue
                    if all((next_state[a] == next_state[b] != 2)
                           or (next_state[a] != next_state[b] and 2 in (next_state[a], next_state[b]))
                           for a, b in edges):
                        visited.add(next_state)
                        todo.append(next_state)


def pathwidth(vertices, edges):
    best = len(vertices)
    for order in permutations(vertices):
        prefix = set()
        width = 0
        for vertex in order:
            prefix.add(vertex)
            separator = {v if v in prefix else w for v, w in edges if (v in prefix) != (w in prefix)}
            width = max(width, len(separator))
        best = min(best, width)
    return best


def formula(a, b, edges):
    lookup = set(edges)
    left = [(i, j) for i, j in combinations(a, 2)
            if any((i, k) in lookup and (j, k) in lookup for k in b)]
    right = [(i, j) for i, j in combinations(b, 2)
             if any((k, i) in lookup and (k, j) in lookup for k in a)]
    return 1 + min(pathwidth(a, left), pathwidth(b, right))


def test_recoloring():
    count = 0
    left, right = range(3), range(3, 6)
    pairs = list(product(left, right))
    for selection in product((False, True), repeat=len(pairs)):
        edges = [pair for pair, included in zip(pairs, selection) if included]
        if connected(6, edges):
            assert loans(6, edges) == formula(left, right, edges)
            count += 1
    for n in (4, 6, 8):
        assert loans(n, [(i, (i + 1) % n) for i in range(n)]) == (2 if n == 4 else 3)
    return count


def critical(moves):
    indices = tuple(range(len(moves)))

    def ends(word):
        x = 0
        for move in word:
            x = moves[move][x]
        return x

    for size in range(2, len(moves)):
        for subset in combinations(indices, size):
            if len({ends(word) for word in permutations(subset)}) > 1:
                return False
    return len({ends(word) for word in permutations(indices)}) > 1


def test_involutions():
    for n in range(2, 6):
        involutions = [p for p in permutations(range(n)) if all(p[p[i]] == i for i in range(n))]
        found = any(critical(moves) for moves in product(involutions, repeat=3))
        assert found == (n == 5)
    for n in range(3, 7):
        spare = 2 ** (n - 1)
        ordinary = [tuple(x ^ 1 << i if x < spare else spare for x in range(spare + 1))
                    for i in range(n - 1)]
        exceptional = (*range(spare - 1), spare, spare - 1)
        assert critical([*ordinary, exceptional])


if __name__ == "__main__":
    test_involutions()
    count = test_recoloring()
    print(f"Involution minimum and constructions checked; {count} bipartite instances agree with the formula.")
