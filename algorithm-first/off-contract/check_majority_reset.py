"""Compare literal ballot orders with the two graph thresholds. Standard library only."""
from collections import Counter, deque
from functools import cache
from itertools import combinations


def graph(n, edges):
    neighbors = [set() for _ in range(n)]
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    return neighbors


def graphs(n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        yield graph(n, [edge for i, edge in enumerate(pairs) if mask & (1 << i)])


def dominates(g, vertices):
    return all(row.intersection(vertices) for row in g)


def smallest_set(g):
    for size in range(1, len(g) + 1):
        for vertices in combinations(range(len(g)), size):
            if dominates(g, vertices):
                return vertices
    return None


def shortest_walk(g):
    """Breadth first on (last vertex, set already visited), with path recovery."""
    initial = [(p, frozenset([p])) for p in range(len(g))]
    parent = dict.fromkeys(initial)
    queue = deque(initial)
    while queue:
        state = queue.popleft()
        p, visited = state
        if dominates(g, visited):
            walk = []
            while state is not None:
                walk.append(state[0])
                state = parent[state]
            return walk[::-1]
        for q in g[p]:
            nxt = (q, visited | {q})
            if nxt not in parent:
                parent[nxt] = state
                queue.append(nxt)
    return None


def step(g, pivot, count, x, retain):
    if pivot is None or (count == 0 and not retain):
        return x, 1
    # len(g) is the wildcard label.
    if pivot == len(g) or x not in g[pivot]:
        return pivot, count + 1
    if count == 0:
        return x, 1
    return pivot, count - 1


def seed(g, k):
    return (k,) * len(g) + (k * (len(g) - 1),)


def literal(g, k, retain):
    @cache
    def can_finish(remaining, pivot, count):
        left = sum(remaining)
        if left == 0:
            return count == 0
        if count > left or (count + left) % 2:
            return False
        for x, copies in enumerate(remaining):
            if copies:
                rest = list(remaining)
                rest[x] -= 1
                if can_finish(tuple(rest), *step(g, pivot, count, x, retain)):
                    return True
        return False

    answer = can_finish(seed(g, k), None, 0)
    can_finish.cache_clear()
    return answer


def certificate(g, pivots, k):
    leaders = list(pivots) + [pivots[-1]] * (k // 2 - len(pivots))
    stock = [k] * len(g)
    blocks = [[] for _ in leaders]
    for p in leaders:
        stock[p] -= 1
    for p, block in zip(leaders, blocks):
        q = next(q for q in sorted(g[p]) if stock[q] > 0)
        block.append(q)
        stock[q] -= 1
    for q, copies in enumerate(stock):
        i = next(i for i, p in enumerate(leaders) if p in g[q])
        blocks[i].extend([q] * copies)
    word = []
    for p, negatives in zip(leaders, blocks):
        word.extend([p] + [len(g)] * (len(negatives) - 1) + negatives)
    return word


def run_word(g, k, word, retain):
    assert Counter(word) == dict(enumerate(seed(g, k)))
    pivot, count = None, 0
    for x in word:
        pivot, count = step(g, pivot, count, x, retain)
    return count


def check():
    literal_tests = witnesses = 0
    for n in range(2, 6):
        for g in graphs(n):
            for retain, pivots in [(False, smallest_set(g)), (True, shortest_walk(g))]:
                limit = {2: 6, 3: 6, 4: 2, 5: 0}[n]
                for k in range(1, limit + 1):
                    expected = pivots is not None and k % 2 == 0 and k >= 2 * len(pivots)
                    assert literal(g, k, retain) == expected, (g, k, retain)
                    literal_tests += 1
                if pivots:
                    for k in (2 * len(pivots), 2 * len(pivots) + 2):
                        assert run_word(g, k, certificate(g, pivots, k), retain) == 0
                        witnesses += 1
    path = graph(7, [(i, i + 1) for i in range(6)])
    fork = graph(8, [(0, i) for i in (1, 2, 3)] + [(i, i + 4) for i in range(4)])
    for g in (path, fork):
        for retain, pivots in [(False, smallest_set(g)), (True, shortest_walk(g))]:
            k = 2 * len(pivots)
            assert k == (10 if retain else 8)
            assert run_word(g, k, certificate(g, pivots, k), retain) == 0
    edges = graph(4, [(0, 1), (2, 3)])
    word = []
    for p, q in ((0, 1), (1, 0), (2, 3), (3, 2)):
        word.extend([p] + [4] * 6 + [q] * 7)
    assert run_word(edges, 8, word, False) == 0
    assert shortest_walk(edges) is None
    print(f'{literal_tests} literal replication decisions matched the two thresholds.')
    print(f'{witnesses} constructed orders executed on labeled graphs of sizes 2 through 5.')
    print('Verified 8/10 thresholds and orders on the path and fork, and the 56-ballot example.')


if __name__ == '__main__':
    check()
