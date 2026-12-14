"""Enumerate independent Cartesian splits directly from deadline tables."""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial, prod
from operator import xor

identity = frozenset([0])


def subsets_with_idle(whole):
    elements = list(whole - {0})
    for n in range(len(elements)+1):
        for s in combinations(elements, n):
            yield identity.union(s)


def join(a, b, mul):
    return frozenset(mul(x, y) for x in a for y in b)


def closure(a, mul):
    b = identity
    while True:
        c = join(a, b, mul)
        if b == c:
            return b
        b = c


def refines(u, v):
    return all(any(a <= b for b in v) for a in u)


def translation_splits(n):
    group = frozenset(range(2**n))
    # Enumerate all subspaces by adjoining new directions.
    spaces = {identity}
    for v in group:
        spaces |= {a.union(x ^ v for x in a) for a in spaces}
    proper = sorted(spaces - {identity}, key=lambda a: tuple(sorted(a)))
    splits = []

    def extend(i, span, chosen):
        if span == group:
            splits.append(chosen)
            return
        for j in range(i, len(proper)):
            a = proper[j]
            if a & span == identity:
                extend(j+1, join(span, a, xor), chosen+(a,))

    extend(0, identity, ())
    return splits


def independent(c, split, mul):
    # Do all combinations of the available factor moves give exactly c?
    available = [c & axis for axis in split]
    if prod(map(len, available)) != len(c):
        return False
    moves = identity
    for s in available:
        moves = join(moves, s, mul)
    return moves == c


def translations(n):
    group = frozenset(range(1 << n))
    splits = translation_splits(n)

    @lru_cache(None)
    def valid(c):
        return {i for i, split in enumerate(splits) if independent(c, split, xor)}

    def verify(tables):
        periods = [v for v in group if all(all(x ^ v in t for x in t) for t in tables)]
        k = len(periods).bit_length()-1
        expected = (2**(k*(n-k)) * prod(2**k-2**i for i in range(k))) // factorial(k)
        candidates = sorted(set.intersection(*(valid(c) for c in tables)),
                            key=lambda i: -len(splits[i]))
        finest = []
        for i in candidates:
            if not any(refines(other, splits[i]) for other in finest):
                finest.append(splits[i])
        assert len(finest) == expected
        return finest

    if n == 4:
        serial = frozenset([0, 1, 2, 4, 8])
        pair = join([0, 1, 2], [0, 4, 8], xor)
        assert verify([serial]) == [(group,)]
        assert verify([pair]) == [(frozenset(range(4)), frozenset([0, 4, 8, 12]))]
        assert len(verify([group])) == 840
        # A second deadline can destroy a one-tick period. Flip bit 0
        # freely and one other bit at a time, with a shortcut at tick 2.
        first = join([0, 1], [0, 2, 4, 8], xor)
        second = join(first, first, xor) | {14}
        assert len(verify([first])) == 8
        assert len(verify([first, second])) == 1
        return 4

    count = 0
    for first in subsets_with_idle(group):
        if closure(first, xor) != group:
            continue
        required = join(first, first, xor)
        for extra in subsets_with_idle((group - required) | identity):
            verify([first, required | extra, group])
            count += 1
    return count


def nonabelian():
    # C2 x S3 on itself, and on two rows of three points.
    perms = list(permutations(range(3)))
    group = frozenset(range(12))

    @lru_cache(None)
    def mul(x, y):
        p, q = perms[x//2], perms[y//2]
        return 2*perms.index(tuple(p[i] for i in q)) + (x ^ y) % 2

    center = {v for v in group if all(mul(v, x) == mul(x, v) for x in group)}
    assert center == {0, 1}
    subgroups = [a for a in subsets_with_idle(group)
                 if 1 < len(a) < 12 and join(a, a, mul) == a]
    decomps = [(a, b) for a, b in combinations(subgroups, 2)
               if len(a)*len(b) == 12 and join(a, b, mul) == group
               and all(mul(x, y) == mul(y, x) for x in a for y in b)]
    assert len(decomps) == 2  # in both cases C2 times a copy of S3
    stabilizers = [identity, frozenset(2*i for i, p in enumerate(perms) if p[0] == 0)]
    count = nonunique = 0
    for c in subsets_with_idle(group):
        if closure(c, mul) != group:
            continue
        # Other deadlines are ordinary powers, so a split need only
        # preserve c. Its periods automatically persist at later times.
        for h in stabilizers:
            possible = [s for s in decomps
                        if independent(h, s, mul) and independent(c, s, mul)]
            if len(possible) > 1:
                assert join(center, c, mul) == c
                nonunique += 1
            count += 1
    assert nonunique > 0
    return count, nonunique


if __name__ == "__main__":
    count = sum(translations(i) for i in range(1, 5))
    actions, ambiguous = nonabelian()
    print(f"Deadline checks passed: {count} translation tables, "
          f"{actions} nonabelian cases ({ambiguous} ambiguous), 840 four-bit bases")
