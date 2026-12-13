"""DT80. Exact load games and rational potential checks."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, product


def tree_game(peak, diffuse):
    # Binary height two. Raw inputs are independent bits indexed by
    # 0,1 (child indices), 2..5 (parent list), 6..11 (node data).
    groups = [(0, 1), (2, 3)] + list(product((0, 1), (2, 3)))
    groups += [(i,) for i in (4, 5, 6) for _ in range(2)]
    inputs = 1 << len(groups)
    full = (1 << inputs)-1
    masks = [sum(1 << x for x in range(inputs) if x >> j & 1)
             for j in range(len(groups))]

    def output(x):
        a, b = x & 1, x >> 1 & 1
        c = (x >> (2+2*a+b)) & 1
        return ((x >> (6+a)) ^ (x >> (8+b)) ^ (x >> (10+c))) & 1

    target = sum(output(x) << x for x in range(inputs))

    @cache
    def can(active, caps):
        if not (active & target and active & ~target):
            return True
        for j, g in enumerate(groups):
            yes = active & masks[j]
            no = active ^ yes
            if not yes or not no:
                continue
            charges = [(bank, bank) for bank in g]
            if diffuse and len(g) == 2:
                charges.insert(0, g)
            for a, b in charges:
                if caps[a] < 1+(a == b) or not caps[b]:
                    continue
                rest = list(caps)
                rest[a] -= 1
                rest[b] -= 1
                if can(yes, tuple(rest)) and can(no, tuple(rest)):
                    return True
        return False

    ok = can(full, (2*peak,)*7)
    states = can.cache_info().currsize
    can.cache_clear()
    return ok, states


def potential(d, R):
    # Explore all subsets (size >= 2) and all minimizing ties, stopping
    # whenever the next diffuse operation would exceed unit capacity.
    groups = [g for k in range(2, d+1) for g in combinations(range(d), k)]

    @cache
    def visit(spent, loads, H):
        before = [R**x/h for x, h in zip(loads, H)]
        assert sum(before) <= d
        for g in groups:
            a = Q(1, len(g))
            if any(spent[i]+a > 1 for i in g):
                continue
            nxt = tuple(x + (a if i in g else 0) for i, x in enumerate(spent))
            prod = tuple(h*(1+(R-1)*a) if i in g else h for i, h in enumerate(H))
            w = [R**x/h for x, h in zip(loads, prod)]
            for j in g:
                if w[j] == min(w[i] for i in g):
                    assert sum(w)+(R-1)*w[j] <= sum(before)
                    visit(nxt, tuple(x+(i == j) for i, x in enumerate(loads)), prod)

    visit((Q(0),)*d, (0,)*d, (Q(1),)*d)
    return visit.cache_info().currsize


def parity(d):
    # All partial observations of d bits in any single bank.
    words = range(1 << d)
    for partial in product((0, 1, None), repeat=d):
        possible = {x.bit_count() % 2 for x in words if
                    all(b is None or b == (x >> i & 1) for i, b in enumerate(partial))}
        assert len(possible) == 1 + (None in partial)
    for prices in product(range(4), repeat=d):
        assert min(prices)*d <= sum(prices)


def sizes():
    # DT82. Check the minimal binary group size and integer loads.
    count = 0
    for C, k in product(range(1, 65), range(1, 65)):
        m = 1
        while 2**m < C*k*m:
            m += 1
        s = 2**m
        assert all(2**i < C*k*i for i in range(1, m))
        assert k*m*Q(C, s) <= 1
        assert s >= C*k and m <= s
        assert sum(s**i for i in range(k+1)) < 2*s**k
        count += 1
    print("Parity bundle sizes", count)


if __name__ == "__main__":
    sizes()
    for d in range(2, 8):
        parity(d)
    print("Partial words and fixed prices passed for 2 to 7 banks")
    for peak, diffuse, expected in [(1, True, True), (1, False, False), (2, False, True)]:
        ok, count = tree_game(peak, diffuse)
        assert ok == expected
        print("peak", peak, "diffuse", diffuse, "feasible", ok, "states", count)
    print("Exact potential states", sum(potential(4, R) for R in (2, 3, 5)))
