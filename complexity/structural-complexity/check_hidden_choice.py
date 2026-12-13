"""DT73–75. Exhaustive small block games and hidden matching checks."""
from itertools import product, combinations, combinations_with_replacement
from math import isqrt


def blocks():
    # Three equally weighted records, each allowing any nonempty subset
    # of two-bit words. Units are sixths (two half-choices per record).
    subsets = [tuple(i for i in range(4) if mask >> i & 1) for mask in range(1, 16)]
    pure = split = experiments = branches = 0
    for row in combinations_with_replacement(subsets, 3):
        feasible = integral = False
        dual = {}
        for base in range(4):
            def distance(x):
                return ((x ^ base) & 1, (x ^ base) >> 1)

            costs = [[distance(i) for i in s] for s in row]
            simple = {(sum(a), sum(b)) for xs in product(*costs) for a, b in [zip(*xs)]}
            best = min(max(x+u, y+v) for x, y in simple for u, v in simple)
            # The lower envelope of linear costs per record can bend
            # only at 1/2. Thus the dual grid is exact here.
            values = [sum(min(p*x+(2-p)*y for x, y in c) for c in costs) for p in range(3)]
            assert best == max(values)
            dual[base] = values.index(best)
            feasible |= best <= 1
            integral |= any(x == y == 0 for x, y in simple)
        if integral:
            pure += 1
        elif feasible:
            split += 1
        else:
            experiments += 1
            for actual in set().union(*row):
                live = set().union(*row)
                for _ in range(3):
                    base = sum(bit for bit in (1, 2) if 2*sum(bool(i & bit) for i in live)>len(live))
                    # Use all positive-weight probes of this small dual.
                    p = dual[base]
                    old = len(live)
                    for bit in ((1,) if p == 2 else (2,) if not p else (1, 2)):
                        live = {i for i in live if not ((i ^ actual) & bit)}
                        if (base ^ actual) & bit:
                            assert 2*len(live) <= old
                            break
                    else:
                        assert any(not live.intersection(s) for s in row)
                        branches += 1
                        break
                else:
                    raise AssertionError("too many halvings")
    assert pure and split and experiments
    print("DT73 integral, mixed, experiment profiles and actual paths", pure, split, experiments, branches)


def parity(i):
    return i.bit_count() & 1


def matching(n):
    N = 1 << n
    words = []
    for h in range(N):
        for x in range(1 << N):
            y = sum((((x>>u)&1) ^ parity(u & (u^h))) << (u^h) for u in range(N))
            words.append((h, x, y))
    # For every possible base on the data, count all violated edges.
    rows = [sum(parity(u & v) << v for v in range(N)) for u in range(N)]
    worst = N*N
    for y in range(1 << N):
        counts = [(r ^ y).bit_count() for r in rows]
        for x in range(1 << N):
            bad = sum(N-c if x>>u & 1 else c for u, c in enumerate(counts))
            worst = min(bad, worst)
    assert 2*worst >= N*N-isqrt(N**3)
    # On each tag enumerate the reachable positive leaves by the
    # private index and observed x. The clear flag is a separate leaf.
    checks = 0
    for q in range(4):
        if q+q*q >= N-1:
            continue
        for probes in combinations(range(3*N), q):
            mask = sum(1<<j for j in probes)
            pos, neg = set(), set()
            for h, x, y in words:
                if mask & ((1<<h) | (x<<N) | (y<<(2*N))):
                    continue
                neg.update(set(range(N))-{h})
                pos.add((h, -1, 0))
                for u in range(N):
                    assert ((x>>u) ^ (y>>(u^h))) & 1 == parity(u & (u^h))
                    pos.add((h, u, (x>>u)&1))
            assert len(neg) == N
            assert len(pos) >= (N-q-q*q)*(1+2*N-q)
            checks += 1
    print("DT75 N, legal words, minimum violations, zero transcripts", N,len(words),worst,checks)


if __name__ == '__main__':
    blocks()
    for n in (1, 2, 3):
        matching(n)
