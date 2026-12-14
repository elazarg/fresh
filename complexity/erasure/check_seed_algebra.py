"""ER139–140. Zero-sum obstructions, short codes and nested random indices."""
from itertools import combinations_with_replacement, product
from math import ceil, isqrt, log
from random import Random


def zeros():
    checked = 0
    for p, d in [(2, 3), (3, 2), (5, 1)]:
        origin = (0,)*d
        space = list(product(range(p), repeat=d))

        def hit(seq):
            sums = set()
            for v in seq:
                sums.update({tuple((a+b) % p for a, b in zip(s, v))
                             for s in sums | {origin}})
                if origin in sums:
                    return True
            return False

        limit = d*(p-1)
        assert not hit([tuple(int(i == j) for j in range(d))
                        for i in range(d) for _ in range(p-1)])
        for seq in combinations_with_replacement(space, limit+1):
            assert hit(seq)
            checked += 1
    return checked


def blocks():
    # Fixed seed for the test generator. Check the resulting table on
    # every nonzero block-count vector, including partly used blocks.
    rng = Random(139)
    checked = 0
    for p, d, m in [(2, 3, 8), (3, 2, 5), (7, 1, 3)]:
        H = p**d
        S = 1 << ceil(4*H*m*log(p)).bit_length()
        table = [[[rng.randrange(p) for _ in range(m)] for _ in range(d)]
                 for _ in range(S)]
        for counts in product(range(p), repeat=m):
            if not any(counts):
                continue
            misses = sum(all(sum(x*y for x, y in zip(row, counts)) % p == 0
                             for row in matrix) for matrix in table)
            assert misses*H <= 2*S
            checked += 1
    return checked


def prime_at_least(x):
    while any(x % p == 0 for p in range(2, isqrt(x)+1)):
        x += 1
    return x


def epochs():
    checks = 0
    for g in range(2, 8):
        for k in range(1, g):
            L, old = 0, 1
            for j in range(23):
                H = 1 << (j//(k+1))
                p = prime_at_least((2 << g)*H)
                m = ((1 << j)+p-2)//(p-1)
                L += m*log(p)
                size = 1 << ceil(4*p*L).bit_length()
                assert size % old == size % H == 0
                assert L+(size/p)*(1-log(4)) < 0
                assert p >= 2*(1 << g)*H
                old = size
                checks += 1
    return checks


def inherited():
    # Two epoch tables with repeated parent indices and a modulus change.
    # Test requests meeting a new block, even with arbitrary old residues.
    rng = Random(140)
    old = [[rng.randrange(5) for _ in range(2)] for _ in range(256)]
    new = [[rng.randrange(7) for _ in range(2)] for _ in range(512)]
    checked = 0
    for i, j in product(range(5), repeat=2):
        residues = [(x*i+y*j) % 5 for x, y in old]
        for a, b in product(range(7), repeat=2):
            if a or b:
                missed = sum((residues[t//2]+x*a+y*b) % 7 == 0
                             for t, (x, y) in enumerate(new))
                assert 7*missed <= 2*len(new)
                checked += 1
    return checked


if __name__ == "__main__":
    for test in (zeros, blocks, epochs, inherited):
        print(test.__name__, test())
