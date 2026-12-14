"""Exact checks and two decoders for hidden pairs of switches over F_2."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from operator import xor
from random import Random

from check_deadlines import join, subsets_with_idle, translation_splits
from check_shears import factors


def units(d):
    return tuple(1 << i for i in range(d))


def indices(x):
    while x:
        yield (x & -x).bit_length()-1
        x &= x-1


def nullspace(rows, d):
    """Binary rows and basis vectors packed as integers, least bit first."""
    pivots = {}
    for x in rows:
        while x:
            p = x.bit_length()-1
            if p not in pivots:
                pivots[p] = x
                break
            x ^= pivots[p]
    for j in range(d):
        if j in pivots:
            continue
        v = 1 << j
        for p in sorted(pivots):
            if (v & pivots[p]).bit_count() % 2:
                v |= 1 << p
        yield v


def coordinates(v, basis):
    out = 0
    for i in indices(v):
        out ^= basis[i]
    return out


def four_members(u, v):
    return frozenset((0, u, v, u ^ v))


def parities(samples, d):
    heavy = set()
    for a in range(1, 1 << d):
        mass = sum((-1)**((a & x).bit_count() % 2) for x in samples)
        if 9*abs(mass) > 2*len(samples):
            heavy.add(a)
    planes = set()
    while heavy:
        a = min(heavy)
        group = {b for b in heavy if a == b or (a ^ b) in heavy}
        assert len(group) == 3
        planes.add(frozenset(group))
        heavy -= group
    return frozenset(four_members(*nullspace((a for q in planes-{p} for a in q), d))
                     for p in planes)


def quadratics(samples, d):
    """Recover a split without enumerating the ambient vectors or signs."""
    pairs = list(combinations(range(d), 2))
    def evaluate(v):
        return 1 | (v << 1) | sum(1 << (1+d+h) for h, (i, j) in enumerate(pairs)
                                  if (v >> i) & (v >> j) & 1)
    relations = list(nullspace((evaluate(v) for v in samples), 1+d+len(pairs)))
    assert len(relations) == d//2
    tests = list(units(d))+[(1 << i) | (1 << j) for i, j in pairs]
    def constraints():
        for q in relations:
            terms = [pairs[h] for h in indices(q >> (1+d))]
            for v in tests:
                row = 0
                for i, j in terms:
                    if v & (1 << i):
                        row ^= v << (d*j)
                    if v & (1 << j):
                        row ^= v << (d*i)
                yield row
    maps = list(nullspace(constraints(), d*d))
    assert len(maps) == d//2
    spaces = [units(d)]
    for matrix in maps:
        rows = [(matrix >> (d*i)) & ((1 << d)-1) for i in range(d)]
        pieces = []
        for space in spaces:
            for root in (0, 1):
                eqs = [sum((((row ^ (root << i)) & v).bit_count() % 2) << h
                           for h, v in enumerate(space)) for i, row in enumerate(rows)]
                part = tuple(coordinates(v, space) for v in nullspace(eqs, len(space)))
                if part:
                    pieces.append(part)
        spaces = pieces
    return frozenset(four_members(*p) for p in spaces)


def table(basis):
    allowed = [0]
    split = set()
    for u, v in zip(basis[::2], basis[1::2], strict=True):
        allowed = [x ^ y for x in allowed for y in (0, u, v)]
        split.add(four_members(u, v))
    return frozenset(allowed), frozenset(split)


def laws():
    # Generate every ordered basis independently of the factor enumeration.
    def extend(span, columns):
        if len(columns) == 4:
            yield table(columns)
            return
        for x in set(range(16))-span:
            yield from extend(span | {x ^ y for y in span}, columns+[x])
    cases = set(extend({0}, []))
    assert len(cases) == 2520
    assert len({planes for _, planes in cases}) == 280
    base, original = table(units(4))
    nearest = min(len(base-c) for c, split in cases if split != original)
    assert nearest == 1 and len(base) == 9
    sheared, tilted = table((5, 2, 4, 8))
    assert tilted != original and len(base-sheared) == 1
    for c, split in cases:
        assert quadratics(c, 4) == split == parities(c, 4)
        # Replace one out of 27 entries with a forbidden move.
        samples = sorted(c)*3
        samples[0] = min(set(range(16))-c)
        assert parities(samples, 4) == split
    return len(cases)


def sample():
    rng = Random(24570)
    for r in (3, 5, 8, 12):
        d = 2*r
        basis = list(units(d))
        for _ in range(8*d):
            i, j = rng.sample(range(d), 2)
            basis[i] ^= basis[j]
        samples = [coordinates(sum(rng.randrange(3) << (2*i) for i in range(r)), basis)
                   for _ in range(12*d*d)]
        expected = frozenset(four_members(*basis[i:i+2]) for i in range(0, d, 2))
        assert quadratics(samples, d) == expected
        if r <= 5:
            assert parities(samples, d) == expected


def projection(pair, mul):
    a, b = pair
    return {mul(x, y): x for x in a for y in b}


def compare(c, original, alternatives, mul):
    """Check the two FC21 inequalities directly for all product competitors."""
    p = [projection(pair, mul) for pair in (original, original[::-1])]
    @lru_cache(None)
    def overlap(i, b):
        allowed = c & original[i]
        return Fraction(sum(mul(x, b) in allowed for x in allowed), len(allowed))
    count = 0
    for pair in alternatives:
        q = projection(pair, mul)
        other = projection(pair[::-1], mul)
        cross = max(overlap(i, x)*(1-overlap(1-i, p[1-i][q[x]]))
                    for i, plane in enumerate(original) for x in plane)
        splice = Fraction(sum(mul(q[x], other[y]) not in c for x in c for y in c), len(c)**2)
        for left, right in product(*(subsets_with_idle(a) for a in pair)):
            rival = join(left, right, mul)
            eps = Fraction(len(c ^ rival), len(c))
            assert cross <= 2*eps and splice <= 3*eps
            count += 1
    return count


def margins():
    c, split = table(units(4))
    planes = tuple(split)
    for plane in planes:
        allowed = c & plane
        for x in plane-{0}:
            assert sum((v ^ x) in allowed for v in allowed) == 2
        for i, j in combinations(plane-{0}, 2):
            pair = ({0, i}, {0, j})
            q, other = projection(pair, xor), projection(pair[::-1], xor)
            assert sum((q[x] ^ other[y]) not in allowed for x in allowed for y in allowed) == 1
    count = compare(c, planes, (s for s in translation_splits(4) if len(s) == 2), xor)
    # Independent nonabelian comparison on the two splits of C2 times S3.
    perms = list(permutations(range(3)))
    def mul(x, y):
        a, b = perms[x//2], perms[y//2]
        return 2*perms.index(tuple(a[i] for i in b))+(x ^ y) % 2
    pairs = factors([[mul(x, y) for y in range(12)] for x in range(12)])
    assert len(pairs) == 2
    for pair in pairs:
        for a, b in product(*(subsets_with_idle(s) for s in pair)):
            count += compare(join(a, b, mul), pair, pairs, mul)
    # One false negative. Every grouping into two or more blocks fails.
    c, planes = table(units(8))
    broken = c-{85}
    assert len(broken) == 80
    for size in (1, 2, 3):
        for group in combinations(planes, size):
            mask = sum(max(plane) for plane in group)
            assert len({x & mask for x in broken}) == 3**size
    return count


if __name__ == "__main__":
    n = margins()
    total = laws()
    sample()
    print(f"Checked {n} product comparisons, all {total} four-bit laws, "
          "and quadratic recovery through 12 scrambled pairs")
