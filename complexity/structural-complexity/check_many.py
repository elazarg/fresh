"""DT78–79. Exhaustive small search costs, lookahead, and box games."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product

from check_exclusion import covers


def device(extra):
    rows = [(q, r, int(y)) for q, r in product(range(2), repeat=2)
            for y in ("023" if not q else "12" if not r else "23" if extra else "3")]

    def mask(f):
        return sum(1 << i for i, row in enumerate(rows) if f(*row))

    menus = [mask(lambda q, r, y: q), mask(lambda q, r, y: r)]
    menus += [mask(lambda q, r, y: s >> y & 1) for s in range(1, 8)]
    full = (1 << len(rows)) - 1
    labels = [frozenset(y for i, (_, _, y) in enumerate(rows) if u >> i & 1)
              for u in range(full + 1)]
    moves = [[(i, u & p, u & ~p) for i, p in enumerate(menus) if 0 < u & p < u]
             for u in range(full + 1)]
    return full, labels, moves


A, B = device(False), device(True)


def optimum(dev, goals, n, big):
    full, labels, moves = dev
    cost = [1, n] + [big] * 7

    @cache
    def solve(u):
        if any(labels[u] <= g for g in goals):
            return 0
        return min(cost[i] + max(solve(a), solve(b)) for i, a, b in moves[u])

    return solve(full)


def formula(goals, n, big):
    def k(ys):
        if any(ys <= g for g in goals):
            return 1
        if any(ys <= g | h for g in goals for h in goals):
            return 2
        return 3  # capped
    s, d = k({0, 2, 3}), k({1, 2, 3})
    if k(set(range(4))) == 1:
        return 0
    if s == d == 1:
        return 1
    if s == k({1, 2}) == 1:
        return n+1
    if k(set(range(4))) == 2:
        return big
    if max(s, d) <= 2:
        return big+1
    return big+n+1 if s == 2 else 2*big


def loop(dev, t):
    # A policy using no fallback costs <= t(t+1)/2, so omit pricier moves.
    full, labels, moves = dev

    @cache
    def solve(states, bit_known):
        for u in states:
            if labels[u] <= {1, 2} or labels[u] <= {3}:
                return 0
            if not labels[u] <= {0, 2, 3}:
                break
        else:
            if bit_known:
                return 0
        best = 10**6
        if not bit_known:
            best = 1 + solve(states, True)
        for j, u in enumerate(states):
            for i, a, b in moves[u]:
                if i < 2:
                    fee = t-j-1 if i else 1
                    best = min(best, fee + max(solve(states[:j]+(v,)+states[j+1:],
                                                    bit_known) for v in (a, b)))
        return best

    return solve((full,)*(t-1), False)


def boxes(h, timed, mode, stats):
    # A selector with an extra helper-only branch. In mode 1 a second
    # device can affect the result. In mode 2 the helper determines it.
    # A trit has four private rows. B can replay each winning A tree.
    labels = (0, 1, 2, 2)
    menus = ({1, 2}, {0}, {1}, {2, 3})
    ys = frozenset(labels)
    rows = frozenset(range(4))
    zvals = range(h + 1)
    t = h + 5
    universe = tuple(product(*([ys]*h + [zvals])))

    def path(x, reply):
        z = x[-1]
        if z == h or mode == 2:
            return z % 3
        for j in ([z, (z+1) % h] if mode else [z]):
            # First ask the private flag, then check the named trit.
            bit = int(reply(j, menus[0]))
            value = bit if reply(j, menus[1+bit]) else 2
            if value != 2:
                return value
        return 2

    cover = set()
    for r in product(*([rows]*h + [zvals])):
        sets = [rows]*h

        def real(j, q):
            b = r[j] in q
            sets[j] = sets[j] & q if b else sets[j] - q
            return b

        c = path(r, real)
        cover.add((tuple(frozenset(labels[i] for i in u) for u in sets), r[-1], c))

    def contains(box, x):
        return box[1] == x[-1] and all(a in u for a, u in zip(x, box[0]))

    def pairs(live):
        return sum(b[2] != a[2] for a in live for b in live)//2

    @cache
    def run(live):
        p = pairs(live)
        if not p:
            return
        mass = {a: Fraction(sum(a[2] != b[2] for b in live), 2*p) for a in live}
        assert sum(mass.values()) == 1

        def missed(j, u):
            s = {labels[i] for i in u}
            return frozenset(b for b in live if not (b[0][j] & s))

        def progress(gone):
            return sum(mass[a] for a in gone)

        @cache
        def win(j, u, s):
            if s and progress(missed(j, u)) >= (Fraction(s, 4*t) if timed
                                                else Fraction(1, 4*h)):
                return ((u, s),)
            if s < t:
                for q in menus:
                    if u & q and u - q:
                        left, right = win(j, u & q, s+1), win(j, u-q, s+1)
                        if left and right:
                            return left + right
            return ()

        def descend(gone, valid):
            assert gone and pairs(live-gone) <= p*(1-progress(gone))
            assert all(not any(contains(b, x) for b in gone)
                       for x in universe if valid(x))
            run(live-gone)

        for j in range(h):
            outcomes = win(j, rows, 0)
            if outcomes:
                for u, s in outcomes:
                    stats["local"] += 1
                    descend(missed(j, u), lambda x: x[j] in {labels[i] for i in u})
                return
        for z in zvals:
            stats["helper"] += 1
            sets = [rows]*h
            depth = [0]*h

            def reply(j, q):
                depth[j] += 1
                for b, v in enumerate((sets[j]-q, sets[j] & q)):
                    if v and not win(j, v, depth[j]):
                        sets[j] = v
                        return b
                raise AssertionError("missing adversary move")

            c = path((z,), reply)
            avoided = frozenset().union(*(missed(j, u) for j, u in enumerate(sets)))
            gone = frozenset(b for b in live-avoided if b[2] != c)
            assert progress(gone) > Fraction(1, 4)
            descend(gone, lambda x: x[-1] == z)

    for x in universe:
        colors = {b[2] for b in cover if contains(b, x)}
        expected = x[-1] % 3
        if x[-1] < h and mode != 2:
            expected = x[x[-1]]
            if mode and expected == 2:
                expected = x[(x[-1]+1) % h]
        assert colors == {expected}
    run(frozenset(cover))


if __name__ == "__main__":
    goals = tuple(covers(frozenset(range(4))))
    for n in range(1, 6):
        for big in (n+2, 2*n+5):
            for family in goals:
                assert (optimum(A, family, n, big) == optimum(B, family, n, big)
                        == formula(family, n, big))
    print(len(goals), "covering antichains at 10 cost settings")
    for t in range(1, 6):
        assert (loop(A, t), loop(B, t)) == (t, t*(t+1)//2)
    print("Unrestricted lookahead, T = 1 to 5 passed")
    stats = Counter()
    for args in product(range(2, 5), (False, True), range(3)):
        boxes(*args, stats)
    assert min(stats["local"], stats["helper"]) > 0
    print("Verified box deletions", dict(stats))
