"""FC37, FC77. Check folding, gauge equivalence, exact trials and the cut bound."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

from sympy import Matrix


def model(k, depth=None):
    d = k.bit_length()-1 if depth is None else depth
    tail = k-1-2*d
    assert tail >= 3
    lamp, edges = {}, defaultdict(dict)

    def vertex(y):
        i = len(lamp)
        lamp[i] = y  # None reads the sign
        return i

    def edge(i, u, v):
        table = edges[i]
        assert u != v and u not in table and v not in table
        table[u] = v
        table[v] = u

    level = []
    for j in range(1 << d):
        source = vertex(None)
        leaf = vertex(j % 2)
        edge(0, source, leaf)
        level.append(leaf)
    for j in range(d):
        parents = [vertex(i % 2) for i in range(len(level)//2)]
        for i, child in enumerate(level):
            y = i % 2
            mid = vertex(1-y)
            edge(1+2*j+y, child, mid)
            edge(1+2*j+1-y, mid, parents[i//2])
        level = parents
    u, = level
    for t in range(1, tail+1):
        v = vertex(t % 2 if t < tail else None)
        edge(2*d+t, u, v)
        u = v
    assert len(lamp) <= 6*k and len(edges) == k
    return d, lamp, edges


def gauge(k):
    _, lamp, edges = model(k)
    # Sign relabeling constraints. For the full set every source-sink
    # path crosses a twisted edge and both endpoint signs are observed.
    for omitted in range(k+1):
        adj = defaultdict(list)
        for i, pairs in edges.items():
            if i != omitted:
                for u, v in pairs.items():
                    adj[u].append((v, int(i == k-1)))
        flags = {x: 0 for x, b in lamp.items() if b is None}
        todo = list(flags)
        fail = False
        while todo:
            x = todo.pop()
            for y, diff in adj[x]:
                wanted = diff ^ flags[x]
                if y not in flags:
                    todo.append(y)
                    flags[y] = wanted
                fail |= flags[y] != wanted
        assert fail == (omitted == k)


def trial(k, p, copies, twist):
    d, lamp, edges = model(k)
    n = 2*len(lamp)*copies
    # All disabled states aggregate to one absorbing dark state between resets.
    weight = {(x, s): 1 for x in lamp for s in range(2)}
    weight[-1, 0] = n - 2*len(lamp)
    lamp[-1] = 0

    def bit(x, s):
        return s if lamp[x] is None else lamp[x]

    # Key is hidden vertex, sign, initial observation and current side choice.
    mass = Counter({(x, s, bit(x, s), 0): z for (x, s), z in weight.items() if z})
    den = n
    num, div = p.numerator, p.denominator
    for i in range(k):
        stepped = Counter()
        reset = Counter()
        first = 1 <= i <= 2*d and i % 2
        second = 1 <= i <= 2*d and not i % 2
        for (x, s, initial, side), amount in mass.items():
            old = bit(x, s)
            side = old if first else side if second else 0
            label = i + (side if first else -side if second else 0)
            y = edges[label].get(x, x)
            z = s ^ (twist and label == k-1 and y != x)
            stepped[y, z, initial, side, old] += amount*num*n
            reset[initial, side, old] += amount*(div-num)
        for (initial, side, old), amount in reset.items():
            if not amount:
                continue
            for (y, z), count in weight.items():
                if count:
                    stepped[y, z, initial, side, old] += amount*count
        mass.clear()
        for (y, z, initial, side, old), amount in stepped.items():
            new = bit(y, z)
            if (first or 2*d < i < k-1) and old == new:
                continue
            if i == k-1 and initial == new:
                continue
            mass[y, z, initial, side] += amount
        den *= div*n
    return Fraction(sum(mass.values()), den)


def cuts(k, r):
    # A fixed-order doubled cycle. Sign is readable at the origin.
    l = k+r
    paths = []
    for twist in (0, 1):
        counts = Counter()
        for u, s in product(range(k), range(2)):
            q = [int(u == 0 and s)]
            for i in list(range(k))+[0]*r:
                if u in (i, (i+1) % k):
                    u = (2*i+1-u) % k
                    s ^= twist and i == k-1
                q.append(int(u == 0 and s))
            counts[tuple(q)] += 1
        paths.append(counts)
    support = set(paths[0]) | set(paths[1])
    diff = {z: paths[0][z]-paths[1][z] for z in support}
    assert any(diff.values())
    qs = Counter()
    ranks, numcuts = 0, 0
    for i in range((k+2)//3, (2*k)//3+1):
        margins = []
        for c in paths:
            x, y = Counter(), Counter()
            for z, n in c.items():
                x[z[:i]] += n
                y[z[i:]] += n
            margins.append((x, y))
        assert margins[0] == margins[1]
        rank = Matrix([[diff.get(a+b, 0) for b in y] for a in x]).rank()
        ranks += rank
        numcuts += 1
        q = {z: x[z[:i]]*y[z[i:]] for z in support}
        qs.update(q)
        assert sum(Fraction(d*d, q[z]) for z, d in diff.items()) <= 4*rank
    assert ranks <= 4*k*(r+1)
    assert numcuts**2*sum(Fraction(d*d, qs[z]) for z, d in diff.items()) <= 4*ranks


if __name__ == "__main__":
    cases = (10, 11, 12, 15, 16, 17, 24, 31, 32, 48, 63)
    for k in cases:
        gauge(k)
        d, lamp, _ = model(k)
        for p, copies in ((Fraction(1), 1), (Fraction(1, 2), 8), (Fraction(2, 3), 3)):
            baseline, changed = [trial(k, p, copies, b) for b in (0, 1)]
            assert changed-baseline == p**k*(1 << d)/(len(lamp)*copies)
            if p == 1:
                assert baseline == 0
    for k in (8, 16, 24):
        for r in range(k//8+1):
            cuts(k, r)
    print("Folding trials and gauge relabelings on 11 sizes, rank and reset inequalities on 9 words")
