"""Black-box checks of FC51 and FC53. No hidden edges go to the decoders."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from random import Random

from check_cascades import legal, rows, trace, types
from count_decoder import colors, design, edge, learn_groups, learn_observers, weigh


def check_word(word):
    n = len(word)//2
    data = rows(word)
    asked = []

    def query(live):
        assert len(live) >= 4
        asked.append(live)
        return len(set(types(data, sum(1 << x for x in live)).values()))

    arcs = learn_observers(n, query)
    truth = {(a, b) for a, bits in enumerate(trace(word)) for b in range(n) if bits >> b & 1}
    assert arcs == truth or arcs == {(b, a) for a, b in truth}
    return len(asked)


def bridge(r):
    left = (0, 2, 1, 3, 2, 1, 3, 0)
    right = tuple(x+4 for x in left)
    chain = tuple(range(8, 8+r))
    for first in (left, left[::-1]):
        yield first + chain + right + chain[::-1]


def check_groups(rng, n, d):
    # Generate a graph of arbitrary hidden vertices subject to the degree
    # and neighbor conditions. The graph need not be a circle or bipartite.
    labels = [i for i in range(n) for _ in range(rng.randint(1, 3))]
    adj = [set() for _ in labels]
    degrees = [0]*n
    truth = Counter()
    pairs = list(combinations(range(len(labels)), 2))
    rng.shuffle(pairs)
    for u, v in pairs:
        a, b = labels[u], labels[v]
        if a == b or max(degrees[a], degrees[b]) >= d:
            continue
        if any(labels[w] == b for w in adj[u]) or any(labels[w] == a for w in adj[v]):
            continue
        adj[u].add(v)
        adj[v].add(u)
        degrees[a] += 1
        degrees[b] += 1
        truth[edge(a, b)] += 1

    @cache
    def matching(vertices):
        if not vertices:
            return 0
        u = min(vertices)
        without = vertices-{u}
        return max([matching(without)] + [1+matching(without-{v}) for v in adj[u] & without])

    def query(group):
        assert len(group) <= n-4
        return matching(frozenset(u for u, a in enumerate(labels) if a in group))

    assert learn_groups(degrees, query) == dict(truth)
    return len(truth), max(truth.values())


def check_design(rng):
    for d, size in [(1, 10), (2, 7), (4, 5)]:
        for vector in product(range(d+1), repeat=size):
            answer = weigh(range(size), d, lambda subset: sum(vector[i] for i in subset))
            assert answer == dict(enumerate(vector))
    # Exercise the regime where a sum conveys more than one entry.
    for d in (1, 2, 4):
        size = 1024
        values = [rng.randrange(d+1) for _ in range(size)]
        answer = weigh(range(size), d, lambda subset: sum(values[i] for i in subset))
        assert answer == dict(enumerate(values))
        assert len(design(size, d)[0]) < size
    for d, size in [(1, 40), (2, 73), (4, 140)]:
        code = colors(range(size), d)
        for x, y in combinations(range(size), 2):
            assert sum(c[x] == c[y] for c in code)*4*d*d <= len(code)


def main():
    rng = Random(204)
    check_design(rng)
    totals = [check_word(w) for w in legal(8)]
    assert len(totals) == 4738
    for r in range(20):
        for word in bridge(r):
            check_word(word)
    for n in (10, 17, 35, 63):
        for _ in range(6):
            names = list(range(n))
            rng.shuffle(names)
            offsets = list(range(n))
            while any(offsets[i] in (i, (i+1) % n) for i in range(n)):
                rng.shuffle(offsets)
            check_word(tuple(names[v] for pair in enumerate(offsets) for v in pair))
    # Interleaved colors on a large even cycle create many conflicts.
    n = 144
    order = [i//2+(i % 2)*(n//2) for i in range(n)]
    check_word(tuple(x for i in range(n) for x in (order[i], order[(i+3) % n])))
    instances = [check_groups(rng, 8+i % 11, 1+i % 5) for i in range(100)]
    assert max(w for _, w in instances) >= 2
    print("Group decoder: 4738 eight-name orders, 40 bridges, 25 larger circles,",
          "100 general graphs, three 1024-entry decodings.")


if __name__ == "__main__":
    main()
