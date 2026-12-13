"""ER81–83. Orbit, Walsh support and dynamic rank checks."""
from collections import Counter
from itertools import combinations, product
from math import prod
from random import Random


def adjacent(d, i):
    row = list(range(d))
    row[i], row[i+1] = row[i+1], row[i]
    return tuple(row)


def verify_lifts():
    d = 5
    rng = Random(81)
    swaps = [adjacent(d, i) for i in range(d-1)]
    counts = Counter()
    for j in range(32):
        if j < 16:
            flips = [rng.randrange(1 << d) for _ in swaps]
        else:
            flips = [(3 << i)*((j >> i) & 1) ^ (31*rng.randrange(2))
                     for i in range(d-1)]
        # The state (p,u) sends f_i to (-1)^u_i f_{p(i)}.
        initial = (tuple(range(d)), 0)
        group, stack = {initial}, [initial]
        while stack:
            p, u = stack.pop()
            for q, v in zip(swaps, flips):
                w = sum(((v >> x) & 1) << i for i, x in enumerate(p))
                item = tuple(q[x] for x in p), u ^ w
                if item not in group:
                    group.add(item)
                    stack.append(item)
        kernel = {u for p, u in group if p == initial[0]}
        if kernel <= {0, 31}:
            counts["global"] += 1
            for i, v in enumerate(flips):
                mask = 3 << i
                assert v & mask in (0, mask) and v & ~mask in (0, 31 ^ mask)
        else:
            counts["even"] += 1
            assert all(v in kernel for v in range(32) if v.bit_count() % 2 == 0)
    assert len(counts) == 2
    print("ER81: generated signed swap groups", dict(counts))


def character(a, x):
    return 1-2*((a & x).bit_count() % 2)


def supports(w):
    frequencies = [x for x in range(1 << w) if x.bit_count() <= 2]
    for a, b, c in combinations(frequencies, 3):
        d = a ^ b ^ c
        if d > c and d.bit_count() <= 2:
            yield (a, b, c, d)


def verify_supports():
    # Exhaust all sign functions in four variables and use Fourier inversion.
    cube = range(16)
    chars = [[character(a, x) for x in cube] for a in cube]
    observed = Counter()
    for bits in range(1 << 16):
        if bits.bit_count() % 2:
            continue  # A zero top-degree Walsh coefficient needs even parity.
        minus = [i for i in cube if bits >> i & 1]
        if any(sum(chars[a][i] for i in minus) for a in cube if a.bit_count() > 2):
            continue
        coeff = [(16 if a == 0 else 0)-2*sum(chars[a][i] for i in minus)
                 for a in cube]
        support = tuple(i for i in cube if coeff[i])
        observed[support] += 1
        if len(support) > 1:
            assert len(support) == 4
            assert all(abs(coeff[i]) == 8 for i in support)
            assert prod(coeff[i] for i in support) < 0
    assert observed == Counter({(x,): 2 for x in cube if x.bit_count() <= 2}) + Counter(
        {plane: 8 for plane in supports(4)})
    print("ER82: all", sum(observed.values()), "quadratic signs in four variables")
    count = 0
    for w in range(3, 11):
        for plane in supports(w):
            for a in plane:
                assert sum(1 <= (a ^ b).bit_count() <= 2 for b in plane) >= 2
                count += 1
    print("ER82: two light vectors at", count, "marked plane supports")


def model_plane(a, b, c):
    # Walsh support 0, ab, bc, ac. Light edges ab, bc give the basis.
    return 0, (1 << a) ^ (1 << b), (1 << b) ^ (1 << c), (1 << a) ^ (1 << c)


def product_numerator(planes):
    # Coefficients are ±1/2 with a minus on the last frequency.
    partial = Counter({0: 1})
    for plane in planes:
        nxt = Counter()
        for freq, value in partial.items():
            for i, edge in enumerate(plane):
                nxt[freq ^ edge] += value*(1 if i != 3 else -1)
        partial = nxt
    return partial[0]


def verify_cycles():
    for k in range(3, 9):
        # k edge-disjoint triangles sharing consecutive vertices on a cycle.
        cycle = [model_plane(i, k+i, (i+1) % k) for i in range(k)]
        assert product_numerator(cycle) != 1
        for i in range(k):
            assert product_numerator(cycle[:i] + cycle[i+1:]) == 1
        if k % 2:
            cycle.append(model_plane(2*k, 2*k+1, 2*k+2))
        independent = [model_plane(3*i, 3*i+1, 3*i+2) for i in range(len(cycle))]
        assert product_numerator(cycle) != product_numerator(independent) == 1
    print("ER82: minimal dependent plane cycles of lengths 3 to 8")


def rank(v):
    return sum(x*(len(v)-i) for i, x in enumerate(sorted(map(abs, v), reverse=True)))


def verify_rank():
    rng = Random(83)
    count = 0
    for d in range(2, 9):
        for _ in range(400):
            p = [rng.randint(-8, 8) for _ in range(d)]
            a, b = [rng.sample(p, d) for _ in range(2)]
            b = [x*rng.choice((-1, 1)) for x in b]
            drop = 2*rank(p)-rank([x+y for x, y in zip(a, b)])
            assert sum(abs(x-y) for x, y in zip(a, b)) <= 2*drop
            count += 1
    print("ER83: signed ℓ1 rank drop on", count, "updates")


if __name__ == "__main__":
    verify_lifts()
    verify_supports()
    verify_cycles()
    verify_rank()
