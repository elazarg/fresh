"""Check the nonabelian split criterion and count via subgroup enumeration."""
from itertools import combinations, permutations, product

from check_deadlines import closure, independent, join, subsets_with_idle

one = frozenset([0])


def factors(table):
    """All complementary pairs of commuting subgroups, without using shears."""
    n = len(table)
    mul = lambda x, y: table[x][y]
    group = frozenset(range(n))
    subs = {one}
    todo = [one]
    while todo:
        h = todo.pop()
        for x in group-h:
            if any(y < x for y in (table[x][i] for i in h)):
                continue  # only one representative per coset
            span = closure(h | {x}, mul)
            if span not in subs:
                todo.append(span)
                subs.add(span)
    return [(a, b) for a, b in combinations(subs-{one, group}, 2)
            if len(a)*len(b) == n and a & b == one
            and all(mul(x, y) == mul(y, x) for x in a for y in b)]


def rectangle():
    perms = list(permutations(range(3)))

    def mul(x, y):
        p, q = perms[x//2], perms[y//2]
        return 2*perms.index(tuple(p[i] for i in q)) + (x ^ y) % 2

    group = frozenset(range(12))
    pairs = factors([[mul(x, y) for y in range(len(group))] for x in range(len(group))])
    assert len(pairs) == 2
    h = frozenset(2*i for i, perm in enumerate(perms) if perm[0] == 0)
    n = 0
    for c in subsets_with_idle(group):
        if closure(c, mul) != group:
            continue
        for fixed in (one, h):
            valid = [s for s in pairs if independent(c, s, mul) and independent(fixed, s, mul)]
            if valid:
                # In both splits only the S3 sign can map to the other center.
                common = {mul(x, 1) for x in c} == c
                assert len(valid) == 1 + (common and fixed == one)
                n += 1
    return n


def square_pair():
    # D8 on its 8 elements, or on 4 vertices with a reflection stabilizer.
    def single(x, y):
        return ((x ^ y) & 4) | ((x + (-y if x & 4 else y)) % 4)

    def mul(x, y):
        return single(x % 8, y % 8) + 8*single(x//8, y//8)

    group = frozenset(range(64))
    pairs = factors([[mul(x, y) for y in range(len(group))] for x in range(len(group))])
    assert len(pairs) == 16
    assert all(len(a) == len(b) == 8 for a, b in pairs)
    # No finer split exists, as it would also give a different factor size.
    tests = 0
    for i, j, k, l in product((0, 1), repeat=4):
        h = frozenset(x+8*y for x in (0, 4*i) for y in (0, 4*j))
        # One-tick sets have either full or trivial central period.
        a = {0, 1, 4} if not k else {0, 1, 4, 2, 3, 6}
        b = {0, 1, 4} if not l else {0, 1, 4, 2, 3, 6}
        c = frozenset(x+8*y for x in a for y in b)
        assert closure(c, mul) == group
        allowed = [s for s in pairs if independent(h, s, mul) and independent(c, s, mul)]
        assert len(allowed) == 2**((2-i)*l+(2-j)*k)
        tests += 1
    return tests


if __name__ == "__main__":
    print("Shears OK:", rectangle(), "decomposable C2 x S3 cases and",
          square_pair(), "D8 x D8 action/deadline combinations")
