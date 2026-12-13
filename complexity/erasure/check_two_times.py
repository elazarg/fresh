"""ER84–85. Exhaustive small support tests and two-time transcript checks."""
from collections import Counter
from itertools import combinations, product
from random import Random


def parity(x):
    return x.bit_count() % 2


def below():
    count = 0
    for w in range(1, 5):
        n = 1 << w
        for s in range(w):
            if 2*w >= 3*(s+1):
                continue
            views = [i for i in range(n) if i.bit_count() == s]
            for support in combinations(range(n), n//2):
                if any(set(Counter(i & v for i in support).values()) != {n//2 >> s}
                       for v in views):
                    continue
                # Check that low-degree tests on the support span all functions.
                # Full rank modulo 3 implies full rank over the reals.
                pivots = {}
                for a in range(n):
                    if a.bit_count() > s:
                        continue
                    row = [1+parity(a & x) for x in support]
                    for i in range(len(row)):
                        if not row[i]:
                            continue
                        if i not in pivots:
                            pivots[i] = [(v*row[i]) % 3 for v in row]
                            break
                        row = [(u-row[i]*v) % 3 for u, v in zip(row, pivots[i])]
                assert len(pivots) == len(support)
                count += 1
    print("ER84: full rank on", count, "legal supports below threshold")


def masks(k):
    a = (1 << k)-1
    b = a << ((k+1)//2)
    return a, b


def record_once():
    for k in range(1, 8):
        w = (3*k+1)//2
        a, b = masks(k)
        active = [x for x in range(1 << w) if not parity(x & a)]
        for view in range(1 << w):
            if view.bit_count() == k-1:
                dist = Counter((x & view, parity(x & b)) for x in active)
                assert set(dist.values()) == {1 << (w-k-1)}
                assert len(dist) == 1 << k
    print("ER84: every previous view and the changed bit at cutoffs for s=0–6")


def transitions(s, b, rng):
    k = s+1
    size = (3*k+1)//2
    w = size+2+b
    mask = (1 << size)-1
    labels = 1 << b
    full = list(range(1 << w))
    views = [v for v in full if v.bit_count() == s]
    a, target = masks(k)

    def state(x, key):
        z = (x >> size) & 1
        y = x >> (size+1)
        label = (y >> 1) ^ ((y & 1)*(labels-1))
        return z ^ parity(key & x), label

    def update(x, key, other, perm, rule):
        c, label = state(x, key)
        new_c = c ^ ((rule >> label) & 1)
        y0 = ((x >> (size+1)) & 1) ^ parity(other & x)
        new_y = ((perm[label] ^ (y0*(labels-1))) << 1) | y0
        out = (x & mask) | ((new_c ^ parity(other & x)) << size) | (new_y << (size+1))
        assert state(out, other) == (new_c, perm[label])
        return out

    tested = 0
    # All possible logical laws c=g(label), in both encodings.
    for key, other in ((a, target), (target, a)):
        for g in range(1 << labels):
            support = [x for x in full if state(x, key)[0] == (g >> state(x, key)[1]) & 1]
            assert len(support)*2 == len(full)
            for _ in range(2):
                perm = rng.sample(range(labels), labels)
                rule = rng.randrange(1 << labels)
                dest = [update(x, key, other, perm, rule) for x in full]
                assert sorted(dest) == full
                # Each changed coordinate is fair conditional on each view.
                # The unchanged base has the same comparison law as a fair cube.
                for view in views:
                    totals = Counter(x & view for x in support)
                    assert len(totals) == 2**s and len(set(totals.values())) == 1
                    for j in range(w):
                        bit = 1 << j
                        counts = Counter(x & view for x in support if dest[x] & bit)
                        if view & bit and j < size:
                            assert counts == {v: n for v, n in totals.items() if v & bit}
                        else:
                            assert counts == {v: n//2 for v, n in totals.items()}
                        tested += 1
    return tested


if __name__ == "__main__":
    below()
    record_once()
    rng = Random(85)
    count = sum(transitions(s, b, rng) for s, b in product(range(3), range(3)))
    print("ER85:", count, "joint distributions, all states and label laws through two label bits")
