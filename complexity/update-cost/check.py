"""Finite checks for the update-cost proofs. No external packages."""
from collections import Counter
from bisect import bisect_right
from itertools import permutations, product
from math import factorial


def centralizers():
    # Check the permitted changes of names on the entire eight-state space.
    n = 8
    perms = list(permutations(range(n)))
    for k in (1, 2, 3):
        commuting = sum(all(f[x ^ (1 << j)] == f[x] ^ (1 << j)
                            for x in range(n) for j in range(k)) for f in perms)
        assert commuting == (2**k)**(n >> k) * factorial(n >> k)
    assert sum(all(f[(x+1) % n] == (f[x]+1) % n for x in range(n))
               for f in perms) == n
    print("RU1/2: 40320 changes of state names, flip and cycle centralizers")


def inner(x, y):
    return (x & y).bit_count() & 1


def check_delay():
    # On (u_2,u_1,u_0), if t, do NOT 0, CNOT 0->1, CNOT 1->2.
    # The controlled circuit is one CNOT and two Toffolis.
    def perm(u):
        u ^= 1
        u ^= (u & 1) << 1
        return u ^ ((u & 2) << 1)

    count = 0
    for x, a, b, t, side in product(range(16), range(2), range(2), range(2), range(8)):
        u, p = x >> 1, x & 1
        u ^= a ^ (b << 1)
        target = ((perm(u) if t else u) << 1) | (p ^ (side.bit_count() & 1))
        for i in range(3):
            u ^= (t & (1 if i == 0 else (u >> (i-1)) & 1)) << i
            p ^= (side >> i) & 1
        for y in range(16):
            assert inner(2*u+p, y) == inner(target, y)
            count += 1
    print(f"RU1: all {count} words of a controlled reversible example")


def check_cache():
    count = 0
    for table in range(16):
        for x, side in product(range(8), range(16)):
            u, p, cache = x >> 1, x & 1, 0
            for i in range(4):
                cache ^= (u == i) & (table >> i)
                p ^= (side >> i) & 1
                # The physical cache is determined by the word and layer.
                assert cache == ((table >> u) & 1 if u <= i else 0)
            for t, a, y in product(range(2), range(2), range(8)):
                word = (2*u + (p ^ (t & cache)) + a) % 8
                target = x ^ (side.bit_count() & 1) ^ (t & (table >> u))
                assert inner(word, y) == inner((target + a) % 8, y)
                count += 1
    print(f"RU2: all 16 tables, {count} table/input pairs")


def retention():
    # Fix branch zero to be the identity, and give each unmerged entry
    # of branch one a private extra name. Record partial matching data.
    m = 4
    counts = Counter()
    for perm in permutations(range(m)):
        for mask in range(1 << (2*m)):
            second = [2*perm[x >> 1]+(x & 1) if mask >> x & 1 else 2*m+x
                      for x in range(2*m)]
            pairs = tuple((x, y) for x, y in enumerate(second) if y < 2*m)
            assert len(pairs) == mask.bit_count()
            known = {x >> 1: y >> 1 for x, y in pairs}
            assert 2*len(known) >= len(pairs)
            counts[pairs] += 1
    for pairs, num in counts.items():
        assert num == factorial(m-len({x >> 1 for x, _ in pairs}))
    print(f"RU3: {len(counts)} partial matchings, exact completion counts")


def check_witness():
    # All 24 two-bit permutations. Read the low bit of the inverse.
    for perm in permutations(range(4)):
        names = {}
        for x, d, p, t in product(range(4), range(8), range(2), range(2)):
            row = 0
            for y in range(32):
                row |= inner(4*d+x, y) << y
                z = y >> 3
                row |= ((perm[z] == x) & (p ^ (t & z))) << (32+y)
            q = p ^ (t & perm.index(x))
            assert names.setdefault((x, d, q), row) == row
        assert len(set(names.values())) == len(names) == 64
        for x in range(4):
            # Recover the bit by comparing the two forward-only rows.
            first = names[x, 0, 0] & ((1 << 32)-1)
            assert first == names[x, 0, 0]
            other = first + sum(((perm[y >> 3] == x) & (y >> 3)) << (32+y) for y in range(32))
            assert (first != other) == perm.index(x) % 2
    print("RU5: 24 permutations, 64 residuals each, all 196608 full inputs")


def budgets(s):
    # A failure probability at most 2^-64. Use M! >= (M/4)^M
    # and 4^(N/4) (N/4)! <= N^(N/4). Include unused output wires.
    n = 1 << s
    m = n // 2

    def code(g):
        return 4*g + (2*g+s)*(s+g+2).bit_length()

    def lower_bound(ticks, allowance):
        lo, hi = -1, n
        while hi-lo > 1:
            mid = (lo+hi)//2
            if ticks*code(mid) + 64 <= allowance:
                lo = mid
            else:
                hi = mid
        return hi

    return (lower_bound(3, m*(s-3)-1-n*s//4),
            lower_bound(2, m-s))


def dictionary(keys, r, group_size, window):
    """Store unary high parts and a directory as in RU4."""
    values = sorted(keys)
    marks = [(key >> r)+i for i, key in enumerate(values)]
    stream = [0]*(marks[-1]+1 if marks else 0)
    for i in marks:
        stream[i] = 1
    starts, directory = [], []
    for i in range(0, len(values), group_size):
        group = values[i:i+group_size]
        starts.append(group[0])
        low = [key % (1 << r) for key in group]
        heavy = marks[i+len(group)-1]-marks[i] >= window
        high = [key >> r for key in group] if heavy else None
        directory.append((marks[i], low, high))

    def recover(index):
        offset, low, high = directory[index]
        if high is None:
            ones = [offset+i for i, v in enumerate(stream[offset:offset+window]) if v]
            high = [v-index*group_size-j for j, v in enumerate(ones[:len(low)])]
        return [(h << r)+l for h, l in zip(high, low, strict=True)]

    def rank(key):
        index = bisect_right(starts, key)-1
        if index < 0:
            return None
        group = recover(index)
        return index*group_size+group.index(key) if key in group else None

    def select(i):
        return recover(i//group_size)[i % group_size]

    return rank, select


def check_removal():
    # Deliberately small windows exercise both directory paths.
    for mask in range(1 << 12):
        keys = [i for i in range(12) if mask >> i & 1]
        for r in (1, 2, 3):
            rank, select = dictionary(keys, r, 3, 4)
            assert [select(i) for i in range(len(keys))] == keys
            assert all(rank(i) == (keys.index(i) if i in keys else None)
                       for i in range(12))
    # Check the secondary-name budget in the restricted permutation example.
    for k in range(3, 9):
        states = {(u, p, t * (u < k)) for u, p, t in product(range(8), range(2), range(2))}
        assert len(states) == 16 + 2*k
        after = {((u+1) % k if t else u, p ^ bit, t)
                 for (u, p, t), bit in product(states, range(2))}
        assert len(after) == len(states)
        assert len({(u, p) for u, p, _ in after}) == 16
    print("RU4: 12288 dictionary layouts, both span cases and secondary-name counts")


if __name__ == "__main__":
    centralizers()
    check_delay()
    check_cache()
    retention()
    check_removal()
    check_witness()
    assert budgets(16) == (2030, 675)
    for bits in (12, 16, 20, 24, 32):
        print(f"RU1/2: s={bits}, gate lower bounds at failure probability 2^-64: {budgets(bits)}")
