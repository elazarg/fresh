"""ER166–168, ER170. Finite tests for common access and the adaptive cut proof."""
from collections import defaultdict
from itertools import combinations, permutations
from math import comb, factorial
from random import Random

from check_offline_returns import rank, terminal


def core(first, second):
    return [*range(3), *(i for pair in zip(first, second) for i in pair)]


def function(word, order, linear):
    parity = answer = 0
    for t, i in enumerate(order):
        bit = word >> i & 1
        answer ^= bit & (parity ^ (i == linear))
        if t < 3 or t % 2:
            parity ^= bit
    return answer


def adjacency(order):
    graph = [0]*len(order)
    for t, i in enumerate(order):
        if t < 3 or t % 2:
            for j in order[t+1:]:
                graph[i] |= 1 << j
                graph[j] |= 1 << i
    return graph


def one_bit():
    for m in range(1, 6):
        n = 2*m+3
        order = core(range(3, m+3), range(m+3, n))
        adj = adjacency(order)
        table = []
        for x in range(1 << n):
            expected = sum((adj[i] & x).bit_count() for i in range(n) if x >> i & 1)//2
            xy = tuple(function(x, order, i) for i in (0, 1))
            assert xy == tuple((expected+(x >> i & 1)) % 2 for i in (0, 1))
            table.append(xy)
        def in_order(x):
            return sum((x >> i & 1) << j for i, j in enumerate(order))
        pair = [table[in_order(x)] for x in range(1 << n)]
        assert terminal(pair) == terminal([v[0] for v in pair]) == 2
    for order in permutations(range(4)):
        table = [(x >> order[0] & x >> order[1] & 1,
                  x >> order[2] & x >> order[3] & 1) for x in range(16)]
        assert terminal(table) == 4


def additive():
    # Single-block terminal copies for each order, and joint copies
    # for every fixed interleaving and local order of two blocks.
    def label(x):
        return x if x.bit_count() % 2 else None

    for blocks in (1, 2):
        n = 3*blocks
        answers = [tuple(label(x >> (3*i) & 7) for i in range(blocks)) for x in range(1 << n)]
        for order in permutations(range(n)):
            table = [answers[sum((x >> i & 1) << j for i, j in enumerate(order))]
                     for x in range(1 << n)]
            assert terminal(table) == 2**blocks
        # At every proper prefix of one block all distinct assignments
        # have distinct residuals, irrespective of the order.
        for length in (1, 2):
            for order in permutations(range(3)):
                table = [label(sum((x >> i & 1) << j for i, j in enumerate(order))) for x in range(8)]
                assert len({tuple(table[i::1 << length]) for i in range(1 << length)}) == 1 << length


def words():
    for m in range(1, 9):
        for mask in range(1 << (2*m)):
            a = [mask >> (2*i) & 1 for i in range(m)]
            b = [mask >> (2*i+1) & 1 for i in range(m)]
            changes = sum((mask >> i ^ mask >> (i+1)) & 1 for i in range(2*m-1))
            ranks = []
            for v in (0, 1):
                columns = sum(1 << j for j in range(m) if b[j] != v)
                r = rank([columns & (-1 << i) for i in range(m) if a[i] == v])
                assert sum(a[i] == v != b[i] for i in range(m)) <= r
                assert sum(a[i+1] == v != b[i] for i in range(m-1)) <= r+1
                ranks.append(r)
            assert changes <= 4*max(ranks)+2
    for r in range(1, 9):
        for fixed in ([1 << j for j in range(r)], [1]*r):
            counts = [0]*(r+1)
            for perm in permutations(range(r)):
                counts[rank([v ^ (1 << j) for v, j in zip(fixed, perm)])] += 1
            for d in range(r+1):
                assert sum(counts[:d+1])*factorial(r-d) <= factorial(r)*comb(r, d)*(d+1)**(r-d)


def cut_example():
    # A finite instance, evaluated on the core without the three leading bits.
    m = 7
    a, b = range(3, 3+m), range(3+m, 3+2*m)
    left = adjacency(core(a, b))
    p = [v+9 for v in (5, 1, 4, 6, 7, 3, 2)]
    q = [v+2 for v in (3, 7, 4, 5, 2, 6, 1)]
    right = adjacency(core(p, q))
    graph = [(x ^ y) >> 3 for x, y in zip(left[3:], right[3:])]
    counts = defaultdict(int)
    for size in range(6, 9):
        for subset in combinations(range(2*m), size):
            side = sum(1 << i for i in subset)
            counts[rank([graph[i] & ~side for i in subset])] += 1
    assert counts == {4: 148, 5: 2064, 6: 6230, 7: 996}
    return dict(counts)


def adaptive():
    # At each layer randomly pair work states. On a pair read the
    # same address and swap iff its bit is one. Then randomly relabel.
    rng = Random(168)
    n, width = 7, 8
    mid = n//2
    for _ in range(15):
        layers = []
        for t in range(n+1):
            order = rng.sample(range(width), width)
            rename = rng.sample(range(width), width)
            layer = {}
            for a, b in zip(order[::2], order[1::2]):
                j = rng.choice([t % n, (t+1) % n, rng.randrange(n)])
                layer[a] = (j, rename[a], rename[b])
                layer[b] = (j, rename[b], rename[a])
            layers.append(layer)

        paths = {}
        blocks = defaultdict(set)
        for x in range(1 << n):
            s, visits = 0, []
            for t, layer in enumerate(layers):
                if t == mid:
                    key = s, frozenset(visits)
                    blocks[key].add(x)
                j, u, v = layer[s]
                s = v if x >> j & 1 else u
                visits.append(j)
            paths[x] = key, visits[mid:], s, n-len(set(visits))
        for (_, old), points in blocks.items():
            assert all(x ^ (1 << j) in points for x in points for j in range(n) if j not in old)
        for w in (0, 1, 29, 58, 127):
            descriptions = {}
            for x, (key, tail, end, omitted) in paths.items():
                start, old = key
                if omitted > 2 or any((x ^ w) >> j & 1 for j in range(n) if j not in old):
                    continue
                flags = tuple((w ^ x) >> j & 1 for j in tail)
                extra = old ^ (set(range(n))-set(tail))
                assert sum(flags) <= 1+omitted and len(extra) <= 1+2*omitted
                desc = end, flags, frozenset(extra)
                assert descriptions.setdefault(desc, key) == key
                s = end
                for layer, flag, addr in zip(reversed(layers[mid:]), reversed(flags), reversed(tail)):
                    inverse = {row[1+((w >> row[0] & 1) ^ flag)]: v for v, row in layer.items()}
                    s = inverse[s]
                    assert layer[s][0] == addr
                assert s == start


if __name__ == "__main__":
    one_bit()
    additive()
    words()
    adaptive()
    print("Copy counts, additive blocks, alternating words, cancellation counts and adaptive decoding passed.")
    print("Cut ranks on the 14-variable core:", cut_example())
