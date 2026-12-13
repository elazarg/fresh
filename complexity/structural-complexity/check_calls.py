"""Finite checks for DT1–8. All comparisons use integers or rational numbers."""
from fractions import Fraction as F
from functools import cache
from math import ceil
from itertools import combinations, product


def splits(mask, questions):
    for q in questions:
        left = mask & q
        if left and left != mask:
            yield left, mask ^ left


def mask_of(values):
    return sum(1 << i for i, value in enumerate(values) if value)


def solve(labels, questions, *, tails=None, exclude=False):
    """Minimax on raw input subsets, allowing every legal order of probes."""
    masks = {y: mask_of(v == y for v in labels) for y in set(labels)}

    @cache
    def visit(active):
        possible = [y for y, mask in masks.items() if active & mask]
        if exclude and len(possible) < 3:
            return 0
        if len(possible) == 1:
            return 0 if tails is None else tails[possible[0]]
        return 1+min(max(visit(a), visit(b)) for a, b in splits(active, questions))

    answer = visit((1 << len(labels))-1)
    visit.cache_clear()
    return answer


def depths(labels, questions):
    """All Pareto-minimal vectors, one coordinate per individual input."""
    n = len(labels)

    @cache
    def visit(active):
        if len({labels[i] for i in range(n) if active >> i & 1}) == 1:
            return {(0,)*n}
        candidates = set()
        for a, b in splits(active, questions):
            for x, y in product(visit(a), visit(b)):
                candidates.add(tuple(u+v+((active >> i) & 1)
                                     for i, (u, v) in enumerate(zip(x, y))))
        ans = set()
        for v in sorted(candidates, key=sum):
            if not any(all(a <= b for a, b in zip(u, v)) for u in ans):
                ans.add(v)
        return ans
    return visit((1 << n)-1)


def full_calls():
    # A three-answer selector, then a different independent one-bit
    # problem on either of two branches. The third branch stops.
    cases = 0
    grid = list(product(range(4), range(3), range(3)))
    common = [mask_of(p[i] == j for p in grid) for i in (1, 2) for j in (0, 1)]
    for menu in combinations(range(1, 8), 3):
        for root in ((0, 1, 2, 2), (0, 1, 2, 0), (0, 1, 1, 2)):
            profiles = depths(root, menu)
            if not profiles:
                continue
            queries = common+[mask_of(q >> i & 1 for i, _, _ in grid) for q in menu]
            for a, b in product((0, 2), repeat=2):
                def answer(i, j, k):
                    y = root[i]
                    return (y, (j == a, k == b, False)[y])
                value = solve([answer(*p) for p in grid], queries)
                penalty = (1 if a == 0 else 2, 1 if b == 0 else 2, 0)
                predicted = min(max(v[i]+penalty[root[i]] for i in range(4))
                                for v in profiles)
                assert value == predicted
                cases += 1
    print("DT1:", cases, "global searches allowing speculative questions")


def small_examples():
    count = 0
    for menu in combinations(range(1, 8), 3):
        for d in depths(tuple(range(4)), menu):
            prior = tuple(F(1, 2**x) for x in d)
            assert sum(prior) == 1
            for e in depths(tuple(range(4)), tuple(range(1, 8))):
                if e != d:
                    assert sum(p*(y-x) for p, x, y in zip(prior, d, e)) > 0
            count += 1
        for f in range(1, 8):
            labels = tuple(f >> i & 1 for i in range(4))
            for d in depths(labels, menu):
                assert {x for x, v in zip(labels, d) if v == max(d)} == {0, 1}
    labels = tuple(int(i < 2) for i in range(7))
    menu = (55, 16, 14, 36, 25, 8)
    old = depths(labels, menu)
    new = depths(labels, menu+(42,))
    t = (3, 3, 2, 3, 2, 3, 2)
    assert len(old) == 7 and new == old | {t}
    u, v = (3, 3, 1, 2, 3, 1, 2), (3, 3, 3, 2, 1, 3, 2)
    assert {u, v} <= old and all(i+j <= 2*k for i, j, k in zip(u, v, t))
    for frontier, want in ((old, 4), (new, 3)):
        assert min(map(max, frontier)) == 3
        assert min(max(x+3-y for x, y in zip(d, t)) for d in frontier) == want
    print("DT2/5/8:", count, "Kraft priors and the seven-input separation")


def masked():
    # Worst-case formulas only require N>m. Use the smallest instances
    # here, then separately check the exponential loss regime.
    count = 0
    for m in (3, 4):
        n = m+1
        inputs = [(b, e, c, u, v) for b, e, c, u, v in
                  product(range(2), range((1 << n)-1), range(2), range(2), range(2))]
        labels = [b*(1+c) for b, _, c, _, _ in inputs]
        tests = [mask_of(b == bit and not (e >> i & 1) for b, e, *_ in inputs)
                 for bit in (0, 1) for i in range(n)]
        tests += [mask_of(x[j] for x in inputs) for j in (2, 3, 4)]
        for a in (0, 1):
            extra = mask_of(u ^ v ^ (b if c == a else 1) for b, _, c, u, v in inputs)
            for s in (0, 1, 3, m+2):
                got = solve(labels, tests+[extra], tails=(0, s, 0))
                assert got == (m+2+s if a else max(m+2, s+4))
                count += 1
    print("DT3:", count, "exact minimax values on masked inputs")


def risk():
    count = 0
    for z, m, binary in product((F(1), F(3, 2), F(2), F(7)), range(1, 9), (False, True)):
        denominator = 2*z*z+2*z+1 if binary else z+1
        n = ceil(m*denominator)
        for erased in range(m+1):
            remain = F(1)
            mean = moment = F(0)
            for i in range(erased+1):
                hit = remain*F(n-erased, n-i)
                remain -= hit
                costs = (2*i+1, 2*i+2) if binary else (i+1,)
                mean += hit*F(sum(costs), len(costs))
                moment += hit*sum(z**t for t in costs)/len(costs)
            assert remain == 0 and mean <= 2 and moment <= z*z
            count += 1
    print("DT3–4:", count, "rational loss and mean comparisons")


def trits():
    count = 0
    for n in range(2, 5):
        inputs = list(product(range(1 << n), repeat=2))
        labels = [x.bit_count() % 3 for x, _ in inputs]
        flag = mask_of(y if y < 2 else u.bit_count() % 2
                       for y, (_, u) in zip(labels, inputs))
        ordinary = [mask_of(pair[i] >> j & 1 for pair in inputs)
                    for i in (0, 1) for j in range(n)]
        for questions, expected in ((ordinary, n-1), (ordinary+[flag], 1)):
            assert solve(labels, questions) == n
            assert solve(labels, questions, exclude=True) == expected
            for f in range(8):
                got = solve([f >> y & 1 for y in labels], questions)
                assert got == (0 if f in (0, 7) else n)
                count += 1
    print("DT6:", count, "Boolean projections, plus full and exclusion queries")


def partial():
    # Every antitone deadline is measured by the monotone penalty
    # construction, compared with direct pruning using individual sets.
    labels, tests = (0, 1, 2, 2), (1, 2, 5)
    sizes = range(1, 8)
    budget = len(tests)

    def plans(active, depth):
        support = sum(1 << y for y in {labels[i] for i in range(4) if active >> i & 1})
        yield [(support, depth)]
        for a, b in splits(active, tests):
            for x, y in product(plans(a, depth+1), plans(b, depth+1)):
                yield x+y

    all_plans = list(plans(15, 0))
    pairs = [(s, t) for s in sizes for t in sizes if s != t and s & t == s]
    profiles = [tuple(max((d for w, d in leaves if s & w == s), default=-1)
                      for s in sizes) for leaves in all_plans]
    count = 0
    for b in product(range(-1, budget+1), repeat=7):
        if any(b[s-1] < b[t-1] for s, t in pairs):
            continue
        direct = min(max(d+budget-b[s-1] for s, d in plan) for plan in all_plans)
        fits = any(all(x <= y for x, y in zip(p, b)) for p in profiles)
        assert fits == (direct <= budget)
        count += 1
    print("DT7:", count, "partial-return deadline probes")


def returning():
    # The first four labels are the data pair. Consecutive masks name
    # nonempty answer subsets, including pairs and larger sets.
    inputs = list(product((0, 1), range(4), range(3)))
    all_rows = (1 << len(inputs))-1
    index = [i for i, y, j in inputs]
    full = [y for i, y, j in inputs]
    part = [2*i+(y >> (1-i) & 1) for i, y, j in inputs]
    questions = [full, part, index]+[[j == a for i, y, j in inputs] for a in range(3)]
    target = [(j, y >> j & 1) for i, y, j in inputs]
    replies = [tuple(mask_of(x == a for x in q) for a in set(q)) for q in questions]

    @cache
    def branches(active, q):
        return tuple(active & part for part in replies[q] if part & active)

    @cache
    def answers(active):
        return frozenset(y for i, y in enumerate(full) if active >> i & 1)

    targets = [mask_of(x == a for x in target) for a in set(target)]
    subsets = range(1, 16)
    for h in range(2, 11):
        costs = (2*h, h, 1, h, h, h)

        @cache
        def value(active, preview):
            if any(not active & ~m for m in targets):
                return 0
            return min(costs[q]+max(value(x, preview) for x in branches(active, q))
                       for q in range(6) if (preview or q != 2) and len(branches(active, q)) > 1)

        @cache
        def front(active, preview):
            possible = sum(1 << y for y in answers(active))
            profiles = {tuple(0 if s & possible == s else -1 for s in subsets)}
            for q in range(2+preview):
                kids = branches(active, q)
                if len(kids) <= 1:
                    continue
                for ps in product(*(front(k, preview) for k in kids)):
                    profiles.add(tuple(-1 if max(v) < 0 else max(v)+costs[q]
                                       for v in zip(*ps)))
            return {a for a in profiles if not any(
                b != a and all(x <= y for x, y in zip(b, a)) for b in profiles)}

        assert front(all_rows, 0) == front(all_rows, 1)
        assert value(all_rows, False) == 4*h
        assert value(all_rows, True) == 3*h+1
        front.cache_clear()
        value.cache_clear()
    print("DT9: equal partial frontiers and exact interleaving costs for h=2 through 10")


if __name__ == "__main__":
    full_calls()
    small_examples()
    masked()
    risk()
    trits()
    partial()
    returning()
