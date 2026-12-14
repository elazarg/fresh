"""DT129–131. Exact checks for the symmetric exponent 4/7 and small lists."""
from math import comb, lcm
from fractions import Fraction as F


def check_correlation(k):
    # Joint probabilities in units of 1/16**k.
    N = 2**k
    atoms = [[7**(k-(x ^ y).bit_count()) for y in range(N)] for x in range(N)]
    sets = [[i for i in range(N) if mask >> i & 1] for mask in range(2**N)]
    for A in sets:
        weights = [sum(row[y] for y in A) for row in atoms]
        for B in sets:
            p = sum(weights[x] for x in B)
            assert p**7 * N**8 <= (len(A)*len(B))**4 * 16**(7*k)


def check_rank(M, d):
    k = M*d
    denom = lcm(*range(1, M+1))
    mask = 2**d-1
    sums = [[2*((x >> (i*d)) & mask).bit_count()-d
             for i in range(M)] for x in range(2**k)]
    winners = [[i for i in range(M) if row[i] == max(row)] for row in sums]
    orders = [sorted(range(M), key=lambda i: -row[i]) for row in sums]
    counts = [0]*M
    marginal = [0]*M
    for y, choices in enumerate(winners):
        for i in choices:
            marginal[i] += denom//len(choices)
        for x, order in enumerate(orders):
            weight = 7**(k-(x ^ y).bit_count())*(denom//len(choices))
            for i in choices:
                counts[order.index(i)] += weight
    assert len(set(marginal)) == 1
    assert sum(counts) == denom*16**k
    for length in range(1, M+1):
        success = F(sum(counts[:length]), sum(counts))
        assert success**7 * M <= length**4
        assert success >= F(length, M)


def check_atoms():
    for d in range(2, 64, 2):
        ratio = F(1)
        for j in range(1, d//2+1):
            ratio *= F(d//2-j+1, d//2+j)
            atom = F(comb(d, d//2+j), 2**d)
            assert atom == ratio*F(comb(d, d//2), 2**d)
            assert atom >= ratio/(d+1)


if __name__ == "__main__":
    for k in (1, 2, 3):
        check_correlation(k)
    for size in (2, 3, 4):
        check_rank(size, 2)
    check_atoms()
    print("Noisy correlation, shortlist and block checks passed")
