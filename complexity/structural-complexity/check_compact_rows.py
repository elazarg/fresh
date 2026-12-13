"""DT118–120. Finite tests for the delayed code, helper and plan counting."""
from itertools import combinations, product
from math import comb


def decode(weights):
    active = [v for v in weights if v >= 2]
    bits = [int(v >= 5) for v in active]
    flag = (sum(weights) - sum(3 + 3*b for b in bits)) % 2
    return tuple(bits), flag


def delayed():
    # Try every possible occupancy of six 7-bit bins after an arbitrary
    # prefix of zeros. A flip may remove a one or add one anywhere.
    tested = 0
    for free in product(range(8), repeat=6):
        bins = [i for i, f in enumerate(free) if f >= 6]
        if len(bins) < 3:
            assert sum(free) <= 2*7 + 4*5
            continue
        for word in product((0, 1), repeat=3):
            base = [0]*6
            for i, bit in zip(bins, word):
                base[i] = 3 + 3*bit
            assert decode(base) == (word, 0)
            for i, f in enumerate(free):
                for step in (-1, 1):
                    if 0 <= base[i]+step <= f:
                        base[i] += step
                        assert decode(base) == (word, 1)
                        base[i] -= step
                        tested += 1
    print("DT118: possible last-bin changes", tested)


def helper():
    # Prime field here to check the graph argument with small arrays.
    p, q, k = 101, 8, 4
    graphs = []
    for row in combinations(range(q), k):
        graph = {(x, sum(pow(x, a, p) for a in row) % p) for x in range(p)}
        assert len(graph) == p
        graphs.append(graph)
    assert max(len(a & b) for a, b in combinations(graphs, 2)) < q
    groups = 0
    for triple in combinations(graphs, 3):
        a, b, c = triple
        assert len(a | b | c) >= 3*p - 3*(q-1)
        assert len(c - a - b) - (p+1)//2 >= k-1
        groups += 1
    for existing in range(p+1):
        assert len({(existing+ones) % k for ones in range(k)}) == k
    print("DT119: overlapping lookup triples", groups)


def colors():
    # Two overlapping special 12-sets, t=3. They share one label.
    rows = [set(range(12)), set(range(11, 23))]
    palette = {}
    for i, row in enumerate(rows):
        half = set(sorted(row)[:6])
        for a in combinations(sorted(row), 3):
            assert a not in palette
            palette[a] = i, len(half.intersection(a)) % 2
    # The only potentially restrictive X-parts have size >= 10.
    # Check all minimal ones. A larger X-part inherits their witness.
    count = 0
    for subset in combinations(range(23), 10):
        seen = set()
        for a in combinations(subset, 3):
            if a not in palette:
                break
            seen.add(palette[a])
            if len(seen) == 2:
                assert len({i for i, _ in seen}) == 1 or any(
                    b not in palette for b in combinations(subset, 3))
                break
        else:
            raise AssertionError(subset)
        count += 1
    # If all three tests went on the first plan, each pair of menu
    # outputs solves exactly one program. A mixed output is forbidden.
    for left, right in product(*[list(combinations(sorted(s), 3)) for s in rows]):
        assert sum(all(palette[a] == (i, bit) for i, (a, bit) in
                       enumerate(zip((left, right), bits)))
                   for bits in product(range(2), repeat=2)) == 1
    print("DT120: minimal X-parts", count, "and 48,400 first-plan pairs")


def parameters():
    for q in range(8, 2001):
        m = 1 << ((2**16*q**6-1).bit_length())
        H = m//(8*q)
        size = 256*q**3
        assert 5*((2*q*q*m+size-1)//size) + 2*q*size < H
        k = q//2
        assert m//2 - k*q >= k-1
        assert m//2 - (k-1)*(q-1) >= m//4
        assert (k+1)*(m-H) > k*m+q
    for k in range(24, 1001, 4):
        assert comb(k, k//4-1) * 2**k < 1024**(k//4-1)


if __name__ == "__main__":
    parameters()
    delayed()
    helper()
    colors()
