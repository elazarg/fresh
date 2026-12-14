"""Check the replacement law using exact paired transcript spans.

The independent minimum calculation closes over any number of calls and
controls, increasing the reading budget one at a time. All mixtures in
the checks draw uniformly from lists, allowing repeated entries.
"""
from collections import deque
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations
from math import gcd
from random import Random


def extend(basis, column):
    """Store one new independent direction, using integer elimination."""
    v = tuple(column)
    for i in range(len(v)):
        a = v[i]
        if not a:
            continue
        if i not in basis:
            common = gcd(*v)
            basis[i] = tuple(x // common for x in v)
            return True
        w = basis[i]
        v = tuple(w[i]*x - a*y for x, y in zip(v, w))
    return False


def minimum(controls, lamp, left, right, weights=None, extra=()):
    """Least reads with a differing transcript, or None if interchangeable."""
    n = len(lamp)
    if weights is None:
        weights = (1,)*n
    basis = {}
    todo = deque([(0, (1,)*(2*n))])
    while todo:
        depth, v = todo.popleft()
        if not extend(basis, v):
            continue
        if sum(w*(v[i]-v[n+i]) for i, w in enumerate(weights)):
            return depth
        for g in controls:
            todo.appendleft((depth, tuple(v[j] for j in g)
                             + tuple(v[n+j] for j in g)))
        # Clear common denominators in the two components together.
        u = tuple(len(right)*sum(v[g[i]] for g in left) for i in range(n))
        w = tuple(len(left)*sum(v[n+g[i]] for g in right) for i in range(n))
        todo.appendleft((depth, u+w))
        # The other lamp answer gives v minus this vector.
        for h in (lamp, *extra):
            todo.append((depth+1, tuple(a*b for a, b in zip(v, h+h))))
    return None


def restriction_rank(group, tests):
    basis = {}
    for g in group:
        extend(basis, (v[j] for v in tests for j in g))
    return len(basis)


def generators(n):
    """A flip, a cyclic shift, and an adjacent swap on n bits."""
    states = range(1 << n)
    flip = tuple(x ^ 1 for x in states)
    turn = tuple((x >> 1) | ((x & 1) << (n-1)) for x in states)
    if n == 1:
        return flip, turn
    swap = tuple((x & ~3) | ((x & 1) << 1) | ((x >> 1) & 1) for x in states)
    return flip, turn, swap


def signed_cube():
    for n in range(1, 6):
        states = range(1 << n)
        lamp = tuple(x & 1 for x in states)
        even, odd = [], []
        for mask in states:
            pool = odd if mask.bit_count() % 2 else even
            pool.append(tuple(x ^ mask for x in states))
        assert minimum(generators(n), lamp, even, odd) == 2*n
        if n <= 3:
            group = [tuple(sum(((x >> p) & 1) << i for i, p in enumerate(order))
                           ^ mask for x in states)
                     for order in permutations(range(n)) for mask in states]
            full = [tuple(int(x == y) for x in states) for y in states]
            rank = restriction_rank(group, full)
            for k in range(n+1):
                tests = [tuple(int(x & mask == mask) for x in states)
                         for mask in states if mask.bit_count() <= k]
                assert (restriction_rank(group, tests) == rank) == (k == n)


def distances(rows):
    dist = {0: 0}
    queue = deque([0])
    while queue:
        x = queue.popleft()
        for r in rows:
            y = x ^ r
            if y not in dist:
                dist[y] = dist[x]+1
                queue.append(y)
    return dist


@lru_cache(None)
def matching(edges):
    if not edges:
        return 0
    return max(matching(edges[1:]),
               1 + matching(tuple(e for e in edges[1:] if not e & edges[0])))


def lamps():
    for n in range(1, 6):
        states = range(1 << n)
        bits = [1 << i for i in range(n)]
        edges = [x for x in states if x.bit_count() == 2]
        for subset in range(1 << len(edges)):
            active = tuple(e for i, e in enumerate(edges) if subset >> i & 1)
            dist = distances(bits + list(active))
            assert max(dist.values()) == n - matching(active)
    # Every nonempty bank of distinct nonzero lamps on three hidden bits.
    masks = [tuple(x ^ z for x in range(8)) for z in range(8)]
    lamps = [tuple((x & u).bit_count() % 2 for x in range(8)) for u in range(8)]
    for subset in range(1, 128):
        rows = [u for u in range(1, 8) if subset >> (u-1) & 1]
        bank = [lamps[u] for u in rows]
        dist = distances(rows)
        for u in range(1, 8):
            a = [masks[z] for z in range(8) if not lamps[u][z]]
            b = [masks[z] for z in range(8) if lamps[u][z]]
            cost = minimum([masks[i] for i in (1, 2, 4)], bank[0], a, b, extra=bank[1:])
            assert cost == (2*dist[u] if u in dist else None)


def external():
    for n in (2, 4, 6):
        states = range(1 << n)
        maps = [tuple(x ^ (((x.bit_count()+a) % 2)*((1 << n)-1)) for x in states)
                for a in (0, 1)]
        for f in maps:
            assert all(f[f[x]] == x for x in states)
            assert all((f[x] ^ (x >> 1).bit_count()) & 1 == (f[0] & 1)
                       for x in states)
        lamp = tuple(x & 1 for x in states)
        assert minimum(generators(n), lamp, [maps[0]], [maps[1]]) == n


def finite_groups():
    rng = Random(2026)
    for n in range(2, 9):
        # Cyclic controls, including lamps which collapse hidden points.
        group = [tuple((i+t) % n for i in range(n)) for t in range(n)]
        for _ in range(24):
            lamp = tuple(rng.randrange(2) for _ in range(n))
            x = [tuple(lamp[g[i]] for g in group) for i in range(n)]
            left = rng.choices(group, k=rng.randrange(1, n+1))
            right = rng.choices(group, k=rng.randrange(1, n+1))
            s = max(len({x[g[i]] for g in mix})
                    for mix in (left, right) for i in range(n))
            k = min(len(set(x)), 2*s).bit_length()-1
            predicted = None
            for j in range(1, k+1):
                tests = [tuple(int(all(y[i] for i in indices)) for y in x)
                         for indices in combinations(range(n), j)]
                if any(len(right)*sum(v[g[i]] for g in left)
                       != len(left)*sum(v[g[i]] for g in right)
                       for v in tests for i in range(n)):
                    predicted = 2*j
                    break
            assert minimum([group[1]], lamp, left, right) == predicted
    # Every pair of uniform two-term mixtures of the six controls on 3 points.
    group = list(permutations(range(3)))
    pairs = combinations_with_replacement(group, 2)
    for a, b in combinations(pairs, 2):
        assert minimum(group, (0, 0, 1), a, b) == 2
    assert minimum([(1, 0)], (0, 1), [(0, 1)], [(1, 0)], (1, 2)) == 1


if __name__ == "__main__":
    finite_groups()
    signed_cube()
    lamps()
    external()
    print("Replacement checks passed: transcript spans, ranks, sharp masks, "
          "sensor banks, pair matchings, external components, biased preparation")
