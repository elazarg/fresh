"""Replay FC50, FC52 and FC54–56 on rows and on relaxed component transitions."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, log2, sqrt

from check_local_erasure import Apparatus


def ternary(net, output):
    # Work backwards. The center m has the large row at the second split.
    m, (p, ell) = net.branch(output, 2)
    a, b, z, w = net.objects(4)
    net.rows[m] = {a, b, z}
    net.rows[p] = {a, b}
    net.rows[ell] = {a, b, w}
    pairs = [net.objects(2) for _ in range(3)]
    net.rows[z] = {c for c, _ in pairs}
    for i, (c, d) in zip((a, b, w), pairs, strict=True):
        net.rows[i] = net.rows[z] - {c} | {d}
    return pairs


def replay(blocks):
    net = Apparatus()
    out = net.objects(2)
    inputs = [out]
    for _ in range(blocks):
        inputs = [p for state in inputs for p in ternary(net, state)]
    assert len(set(x for pair in inputs for x in pair)) == 2*len(inputs)
    net.complete(2)
    counts = Counter()
    for state in inputs:
        target, lost = net.run(state, 3*blocks)
        assert target == frozenset(out)
        counts[lost] += 1
    assert counts == Counter({blocks+j: comb(blocks, j)*2**j for j in range(blocks+1)})
    return counts


def delayed(q, blocks, length, fixed=False):
    """All rows of the waiting and synchronizing construction."""
    net = Apparatus()
    if fixed:
        a, b, x, s, t = net.objects(5)
        net.rows[a], net.rows[b], net.rows[x] = {b, x, s}, {a, b, x, s}, {b, x, t}
    else:
        a, b, x, y, z, s, t = net.objects(7)
        net.rows[a], net.rows[b] = {x, y}, {x, y, z}
        net.rows[z], net.rows[x], net.rows[y] = {s, a}, {s, b}, {t, a}
    leaves = [(s, t)]
    for _ in range(blocks):
        leaves = [p for state in leaves for p in (
            ternary(net, state) if q == 2 else net.split(state, q))]
    k = len(leaves)
    line, ring = net.objects(length+1), net.objects(k)
    gates, aux = net.objects(k), net.objects(k)
    for i in range(length):
        net.rows[line[i]] = {line[i+1]}
    for j, (f, g) in enumerate(leaves):
        nxt = ring[(j+1) % k]
        net.rows[nxt] = {ring[j]}
        net.rows[gates[j]] = {line[0], ring[j]}
        net.rows[f] = {nxt, aux[j]}
        net.rows[g] = {gates[j], aux[j]}
    net.complete(q)
    depth = blocks*(3 if q == 2 else 2)
    for i in range(length+1):
        for v in ring:
            initial = (line[i], v)
            # The delay and arrival need no loss until the last pair at the gate.
            assert net.run(initial, i)[1] == 0
            assert net.run(initial, i+1)[1] == 1
            for extra in (0, 1):
                target, _ = net.run(initial, length+depth+4+extra)
                assert target == frozenset((z, x) if not fixed and (length+extra-i) % 2 else (a, b))



def fixed_three(length):
    net = Apparatus()
    a, b = net.objects(2)
    line = net.objects(length+1)
    net.rows[a], net.rows[b] = {b, line[0]}, {a, b, line[0]}
    for i in range(length):
        net.rows[line[i]] = {b, line[0], line[i+1]}
    net.complete(2)
    target = frozenset((a, b))
    assert net.run((a, b), 1)[0] == target
    count = 0
    for i, j in combinations(range(length+1), 2):
        if (j-i) % 2:
            initial = (line[i], line[j])
            assert net.run(initial, j)[0] != target
            assert net.run(initial, j+1)[0] == target
            count += 1
    assert count == (length+1)**2//4



def orbit_audit():
    # Every four-object table, including empty rows. Only count outputs
    # having a real merger in their basin and a legal infinite future.
    names = range(4)
    pairs = list(map(frozenset, combinations(names, 2)))
    tables = [frozenset(a for a in names if mask >> a & 1) for mask in range(15)]
    eligible = Counter()
    for table in permutations(tables, 4):
        successor = {}
        for p in pairs:
            images = [(row-p, bool(row & p)) for row in table]
            ties = [q for q in pairs if len({images[i] for i in q}) == 1]
            if len(ties) == 1:
                successor[p] = ties[0]
        if len(successor) == len(set(successor.values())):
            continue
        for start in set(successor.values()):
            orbit, here = [], start
            while here is not None and here not in orbit:
                orbit.append(here)
                here = successor.get(here)
            if here is None or any(not p & q for p, q in combinations(orbit, 2)):
                continue
            basin = {start}
            for _ in pairs:
                basin |= {p for p, q in successor.items() if q in basin}
            if not any(sum(q == t for q in successor.values()) > 1 for t in basin):
                continue
            core = set.intersection(*map(set, orbit))
            if core:
                a = min(core)
                seen = set(start | table[a])
                controlled = {a}.union(here, *orbit[1:])
                assert len(seen-controlled) <= 1, (table, orbit, here)
                for x in controlled:
                    assert len(table[x]-seen) <= 1
                    assert table[x] <= seen | controlled
                eligible["star"] += 1
            else:
                seen = set.union(*map(set, orbit))
                assert len(seen) == 3
                assert len({table[x]-seen for x in seen}) == 1
                eligible["triangle"] += 1
    assert eligible == {"star": 6912, "triangle": 576}
    return eligible



def costs(value, n):
    # table[r][c] maximizes the sum of values over c positive ranks of sum r.
    table = [[float('-inf')]*(n+1) for _ in range(n+1)]
    table[0][0] = 0
    for r in range(1, n+1):
        for c in range(1, r+1):
            table[r][c] = max(value(i)+table[r-i][c-1] for i in range(1, r-c+2))
    return table


def check_q(q, depth):
    lam = sqrt(q)

    def value(r):
        return (r+lam+max(0, r-q)/lam)*max(1, r/(10*q*q))

    tab = costs(value, depth+q)
    for r in range(1, depth+1):
        limit = lam*value(r) + 1e-9
        assert max(tab[r]) <= limit  # exchanges
        # With an inclusion, R+c <= r+q. Values are increasing in rank.
        for c in range(1, r+1):
            assert tab[r+q-c][c] <= limit


def check_discount(z, depth):
    lam = (z+2*z*z)**(1/3)
    special = (1+2*z)/lam

    def value(r):
        f = 1 if r == 1 else lam/z if r == 2 else r/lam
        return f*max(1, r/10) if z == 1 else f

    tab = costs(value, depth+2)
    for r in range(1, depth+1):
        limit = lam*value(r) + 1e-9
        assert max(tab[r]) <= limit
        whole = max(tab[r+2-c][c] for c in range(1, r+1))
        if r == 2:
            assert max(special, z*whole) <= limit
        else:
            free = max(tab[r-1])
            assert z*whole + (1-z)*free <= limit
    # One heavy edge and any number of light edges on at most four names.
    bound = lam*special + 1e-9
    assert z*max(tab[3]) + (1-z) <= bound
    whole = max(tab[4][1], tab[3][2], 2*value(2))
    assert z*whole <= bound  # heavy edge is an inclusion
    assert z*z*whole + (z-z*z)*max(tab[2]) + (1-z) <= bound
    p = 2*z/(1+2*z)
    budget = (1+p)/3
    entropy = -p*log2(p)-(1-p)*log2(1-p)
    assert abs(log2(lam)-budget*log2(z)-(entropy+p)/3) < 1e-10


if __name__ == "__main__":
    print("Intersecting output orbits:", orbit_audit())
    for q, blocks in [(2, 0), (2, 2), (3, 2), (5, 1)]:
        delayed(q, blocks, 7)
        if q >= 3:
            delayed(q, blocks, 7, fixed=True)
    for length in range(1, 16):
        fixed_three(length)
    for levels in range(1, 5):
        counts = replay(levels)
        for z in (0.5, 0.625, 0.8, 1):
            assert abs(sum(n*z**loss for loss, n in counts.items())
                       - (z+2*z*z)**levels) < 1e-9
    for q in range(3, 13):
        check_q(q, 115 if q == 3 else 48)
    for j in range(51):
        check_discount(0.5+j/100, 40)
    print("Erasure rates: delay lines and rings, row trajectories through four blocks, q=3..12, 51 discounts.")
