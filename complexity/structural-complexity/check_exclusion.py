"""DT45–49. Exact small elimination games, interleaving, and boards."""
from functools import cache
from itertools import combinations, product


def cost(parts, goals):
    """Reach a set contained in one legal output's acceptance set."""
    @cache
    def visit(u):
        if any(u <= g for g in goals):
            return 0
        return 1+min(max(visit(u & p), visit(u-p)) for p in parts
                     if u & p and u-p)
    return visit(frozenset.union(*goals))


def covers(universe):
    """Remove outputs dominated by another. Enumerate covering antichains."""
    subs = [frozenset(c) for r in range(1, len(universe)+1)
            for c in combinations(universe, r)]

    def grow(pool, family, reached):
        if reached == universe:
            yield family
        for i, s in enumerate(pool):
            yield from grow([t for t in pool[i+1:] if not s <= t and not t <= s],
                            family+(s,), reached | s)
    yield from grow(subs, (), frozenset())


def small():
    labels = (0, 0, 1, 2)
    x = frozenset(range(len(labels)))
    y = frozenset(labels)
    questions = [frozenset(i for i in x if mask >> i & 1) for mask in range(1, 8)]
    menus = [qs for r in (2, 3) for qs in combinations(questions, r)
             if all(any((i in p) != (j in p) for p in qs)
                    for i, j in combinations(x, 2) if labels[i] != labels[j])]
    subsets = [frozenset(c) for r in (2, 3) for c in combinations(y, r)]
    prices = {}
    for qs in menus:
        @cache
        def survive(u, s, t):
            if not s <= {labels[i] for i in u}:
                return False
            return not t or all(survive(u & p, s, t-1) or survive(u-p, s, t-1)
                                for p in qs)

        for s in subsets:
            e = cost(qs, tuple(frozenset(i for i in x if labels[i] != j) for j in s))
            prices[qs, s] = e
            for t in range(4):
                assert survive(x, s, t) == (t < e)
        for j in y:
            g = frozenset(i for i in x if labels[i] == j)
            prices[qs, j] = cost(qs, (g, x-g))

    # Attach one independent external bit. A pair of acceptance sets
    # covering the six possible (answer,bit) inputs specifies a relation.
    domain = list(product(y, (0, 1)))
    full = frozenset(product(x, (0, 1)))
    def lift(q):
        return frozenset((i, z) for i, z in full if i in q)
    probes = {qs: tuple(map(lift, qs))+(frozenset((i, 1) for i in x),) for qs in menus}
    count = 0
    for spec in product((1, 2, 3), repeat=len(domain)):
        allowed = dict(zip(domain, spec))
        tests = y if 3 not in spec else subsets
        goals = tuple(frozenset((i, z) for i, z in full
                                if allowed[labels[i], z] & b) for b in (1, 2))
        costs = {qs: cost(probes[qs], goals) for qs in menus}
        for a, b in product(menus, repeat=2):
            t = costs[a]
            ceiling = max((prices[b, s] for s in tests if prices[a, s] <= t), default=0)
            assert costs[b] <= t+2*ceiling
            count += 1
    print(len(menus), "menus,", count, "interleaved client comparisons passed.")


def boards(n):
    # In a multi-column request, repetitions and order are immaterial
    # for empty-board paths. If a request reveals a hit, the task is done.
    full = (1 << n)-1
    masks = list(range(1, full+1))
    # A standalone output valid on the empty board can be described
    # by which marks it would exclude. A miss path on row i needs an
    # output excluding only marks in that row, all tested. Exhaust the
    # covering antichains for the 2x2 board separately below.
    if n == 2:
        base = frozenset(range(n*n+1))
        num = 0
        for goals in covers(base):
            a = max(min([n]+[len(base-g) for g in goals if base-g <= row])
                    for row in (frozenset((0, 1)), frozenset((2, 3))))
            if a == 0:
                assert base in goals
            else:
                # Directly test every cost-one request table on B.
                cheap = any(all(any(base-{i*n+j} <= g for g in goals)
                                for i, j in enumerate(cols))
                            for cols in product(range(n), repeat=n))
                assert (a == 1) == cheap
            num += 1
        print(num, "standalone relations up to output inclusion on a 2x2 board.")

    # Interleaved board: state is the tested mask in each row after misses,
    # the observed lookup values, and the stable row for A if known.
    @cache
    def win(budget, tested, known, stable):
        if any(bits == full or bits & target for bits, target in zip(tested, known)):
            return True
        if budget >= n:
            return True  # fallback
        if not budget:
            return False
        for i in range(n):
            if not known[i] and all(win(budget-1, tested, known[:i]+(1 << j,)+known[i+1:],
                                        stable) for j in range(n)):
                return True
        # A complete table can specify its list independently at each row.
        # Check "there exists a table, all row choices win" by choosing
        # each row's list separately. No repeat can make progress on
        # every row, since the previously returned row gains nothing.
        rows = range(n) if stable < 0 else (stable,)
        for t in range(1, budget+1 if stable == -2 else 2):
            def works(i):
                return any(win(budget-t, tested[:i]+(tested[i] | bits,)+tested[i+1:],
                               known, -2 if stable == -2 else i)
                           for bits in masks if bits.bit_count() == t)
            if all(works(i) for i in rows):
                return True
        return False

    def value(mode):
        return next(t for t in range(n+1) if win(t, (0,)*n, (0,)*n, mode))
    a, b = value(-1), value(-2)
    assert (a, b) == (min(3, n), n)
    print("Board", n, "costs", a, b, "states", win.cache_info().currsize)
    win.cache_clear()


if __name__ == "__main__":
    small()
    for size in range(2, 6):
        boards(size)
