"""ER88–90. Temporal transcripts, sharp periods, and binary field checks."""
from itertools import combinations, product
from functools import reduce
from operator import xor
from math import comb


def simplex(s, d):
    cols = list(range(1, 2**d))*((s+d+2**(d-1)-1)//2**(d-1))
    for j in range(d):
        cols.remove(1 << j)
    return [sum(1 << i for i, c in enumerate(cols) if c >> j & 1)
            for j in range(d)]


def transcripts():
    # One initial read and two later looks, with b=1 logical label bit.
    masks = simplex(1, 3)
    m = max(masks).bit_length()
    assert m == 4
    size = 1 << (m+3)
    states = list(range(size))
    def change(v, t, bit):
        x = v % (1 << m)
        z, y, w = ((v >> i) & 1 for i in range(m, m+3))
        old, new = ((x & masks[i % 3]).bit_count() % 2 for i in (t,t+1))
        label = w ^ y
        z ^= old ^ new ^ (bit & label)
        y ^= old ^ new
        return x+((z+2*y+4*(y ^ label ^ bit)) << m)

    for t, bit in product(range(3), range(2)):
        assert sorted(change(v, t, bit) for v in states) == states
    start = [v for v in states if (v & masks[0]).bit_count()%2 == (v >> m)&1]
    assert len(start)*2 == size
    def moment(paths, times, columns):
        return sum((-1)**sum(path[t] >> j & 1 for t, j in zip(times,columns))
                   for path in paths)
    count = 0
    for bits in product(range(2), repeat=4):
        paths = [[v] for v in start]
        for t, bit in enumerate(bits):
            for path in paths:
                path.append(change(path[-1],t,bit))
        for n in (1,2,3):
            for times in combinations(range(5),n):
                if times[-1]-times[0] >= 3:
                    continue
                for cols in product(range(m+3), repeat=n):
                    a = moment(paths,times,cols)
                    assert a == (len(start) if n == 2 and cols[0] == cols[1] < m else 0)
                    count += 1
        # A delayed pair sees a reused label mask.
        assert moment(paths,(0,3),(m+2,m+2)) == len(start)*(-1)**sum(bits[:3])
    print("ER88:",count,"moments, including checks of single-time uniformity")


def periods():
    for d in range(2, 9):
        for copies in range(1, 4):
            s = (1 << (d-1))*copies-d
            if s < 1:
                continue
            masks = simplex(s,d)
            m = max(masks).bit_length()
            assert (m+d)*2**(d-1) == (2**d-1)*(s+d)
            for t in range(1,d+1):
                for subset in combinations(masks,t):
                    assert reduce(xor,subset).bit_count() == s+d-t
    print("ER89: sharp periods through eight phases")


def selectable():
    def mul(a,b):
        v = 0
        while b:
            if b & 1:
                v ^= a
            a = (a << 1) ^ (0b10011 if a & 8 else 0)
            b >>= 1
        return v

    # d=5, s=1. Use repetition for the finite distance extension.
    masks = []
    for v in range(1,16):
        row = 1+(v << 1)+(mul(mul(v,v),v) << 5)
        masks.append(sum(row << (9*i) for i in range(5)))
    for t in range(1,6):
        for subset in combinations(masks,t):
            assert reduce(xor,subset).bit_count() >= 6-t
    print("ER90:",sum(comb(15,j) for j in range(1,6)),"subsets in GF(16)")


def four_looks():
    names = (0, 1, 2, 4, 3, 6, 5, 7)

    def mul(a, b):
        value = 0
        while b:
            if b & 1:
                value ^= a
            a = (a << 1) ^ (0b1011 if a & 4 else 0)
            b >>= 1
        return value

    for extra in (False, True):
        rows = []
        for v in names:
            affine = sum(1 << j for j in range(8) if (j & v).bit_count() % 2 == 0)
            rows.append(affine ^ (mul(mul(v, v), v) << 8 if extra else 0))
        for count in (1, 2, 3):
            assert all(reduce(xor, a).bit_count() >= 5-count
                       for a in combinations(rows, count))
        bad = [a for a in combinations(range(8), 4)
               if reduce(xor, (rows[i] for i in a)) == 0]
        assert len(bad) == (0 if extra else 14)
        assert all(a[-1]-a[0] > 3 for a in bad)
        assert ((0, 1, 2, 4) in bad) == (not extra)
    print("ER90: all 70 four-look schedules, with and without the three extra bits")


if __name__ == "__main__":
    four_looks()
    transcripts()
    periods()
    selectable()
