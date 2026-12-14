"""ER108–109. Exhaustive small group and finite-field tests."""
from collections import Counter
from itertools import permutations, product
from functools import cache

from regular_classes import classify
from check_regular_classes import binary_tasks


def support():
    group = list(permutations(range(3)))
    table = [[group.index(tuple(y[i] for i in x)) for y in group] for x in group]

    @cache
    def mul(a, b):
        out = 0
        for i, j in product(range(6), repeat=2):
            if a >> i & b >> j & 1:
                out |= 1 << table[i][j]
        return out

    sets = range(1, 64)
    count = 0
    for x, y in product(sets, repeat=2):
        z = y
        h = mul(x, y)
        while mul(h, h) != h:
            z = mul(z, mul(x, y))
            h = mul(x, z)
        assert h == mul(x, z)
        extension = mul(mul(z, h), x)
        for s in sets:
            if mul(s, mul(x, y)) != s:
                continue
            parts = {mul(mul(1 << i, h), x) for i in range(6) if s >> i & 1}
            sx = mul(s, x)
            assert sum(parts) == sx
            assert sum(c.bit_count() for c in parts) == sx.bit_count()
            # Allow every cancellation pattern compatible with invertibility
            # of each disjoint part, including the loss of all but one point.
            t = sx
            while t:
                if all(c & t for c in parts):
                    assert mul(t, extension) == sx
                    count += 1
                t = (t-1) & sx
    return count


def stream():
    # All coin paths and all nonblank words through length 7. Blanks are identities.
    rows = [(0, 3, 1), (1, 2, 1), (2, 2, 3), (3, 3, 3)]
    r = classify(rows, [3])
    assert (r["individual_bits"], r["exact_degree"], r["simultaneous_degree"]) == (
        "bounded", 3, 1)
    p = 5
    top = 0
    for w in product((1, 2), repeat=7):
        q = 0
        law = Counter({(0, 0, 0, False): 1})
        for a in w:
            q = rows[q][a]
            new = Counter()
            for (x, y, c, bad), mass in law.items():
                z = c + ((a == 1 and y == 0) or (a == 2 and x != 0))
                fails = bad or ((z > 0) != (q == 3))
                for t in range(p):
                    new[(x+t*(a == 1)) % p, (y+t*(a == 2)) % p, z, fails] += mass
            law = new
        wrong = sum(m for (*_, bad), m in law.items() if bad)
        top = max(top, wrong)
    assert top * p*p == (2*p-1)*p**7  # independent failure opportunities on bab
    return top / p**7


def markers():
    from check_regular_classes import alternating

    for r in range(1, 9):
        yes, dead = r+1, r+2
        rows = [row + (yes if i == r else dead,) for i, row in enumerate(alternating(r))]
        rows.extend([(yes, yes, yes, dead), (dead,)*4])
        result = classify(rows, [yes])
        assert result["exact_degree"] == r+1
        assert result["simultaneous_degree_bounds"] == [1, 2]
    return 8


def bounds():
    # Count the finite-degree cases certified by the classifier in this census.
    levels = Counter()
    for rows, final in set(binary_tasks()):
        r = classify(rows, final)
        if r["forward_merge"]:
            continue
        if "simultaneous_degree_bounds" in r:
            lo, hi = r["simultaneous_degree_bounds"]
            assert 1 <= lo < hi <= r["exact_degree"]
            levels["gap"] += 1
        else:
            assert 0 <= r["simultaneous_degree"] <= r["exact_degree"]
            levels["determined"] += 1
    return sorted(levels.items())


if __name__ == "__main__":
    print("Compatible S3 supports checked", support())
    print("Worst simultaneous error through 7 ticks over F5", stream())
    print("Binary census through 3 states", bounds())
    print("Marked alternating tasks", markers())
