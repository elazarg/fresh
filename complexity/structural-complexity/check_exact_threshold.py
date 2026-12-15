"""Finite checks for the exact threshold. Standard library only."""

from fractions import Fraction
from itertools import product
from math import ceil, log2


def prices():
    for p in (4, 5, 11):
        k = 1 << p
        for q in range(1, 10):
            n = k**q
            A = 1024
            W = {j: 2**(q - 1 - j) for j in range(-1, q)}
            for s in ((1 << q)*p*q, n*n):
                m = [A*s*k**(i+1) for i in range(q)]
                P = [8*A*s*k**i for i in range(q+1)]
                d = [ceil(Fraction(2*P[i], W[i-1])) for i in range(q)]
                T = n*n*k*s*s//p
                U = n**8
                L = 8*n*s + 31*p*q
                D = n**10
                assert 2*P[q] >= L
                assert T < U and T+T*D+2 < n**30
                assert q*(U+sum(m)+L) < D
                assert (33*p+1)*T < A*s*n*k*n*s
                for i in range(q):
                    assert m[i] > P[i]
                    assert d[i]*W[i-1] >= 2*P[i]
                    assert d[i] <= 2*P[q]
                    assert 2*(P[i]+sum(m[:i+1])) <= P[i+1]
                    for j in range(i, q):
                        ell = j-i
                        assert W[i-1] == (1 << (ell+1))*W[j]
                        for spent in (m[j], max(m[j], T)):
                            r = spent//W[j]
                            Z = 128*(r+p*q)//d[i]
                            bill = p + ell + Fraction(Z, k*(1 << ell))
                            assert bill <= Fraction(33*p*spent, m[i])


def mixtures():
    # Each prescribed row fits the stated information budget, even
    # before adding any mass from repair or from other densities.
    for p in (1, 2, 4):
        for ell in range(4):
            denominator = 1 << (p+ell)
            for z in (0, 1, 3, 9, 64, 127):
                prob = (Fraction(1, 2*denominator**2)
                        * Fraction(denominator-1, denominator)**z)
                assert -log2(prob) <= 3*(p + ell + z/denominator)


def prefix():
    # Each of three independent blocks has four coordinates, even
    # parity and threshold four. Inspect a decision tree with adaptive
    # block order and repeated coordinates. Enumerate the probability
    # of matching the address up to (but excluding) a heavy final turn.
    words = [bits for bits in product((0, 1), repeat=4) if sum(bits)%2 == 0]
    for address in ((0,)*14, (0, 1)*7, (1,)*14, (1, 0, 1, 1, 0, 0, 0)*2):
        remaining = list(product(words, repeat=3))
        visited = [set() for _ in range(3)]
        for depth, bit in enumerate(address):
            # The next target depends only on the address prefix.
            block = ((depth // 5) + 2*sum(address[:depth])) % 3
            coordinate = (depth % 5) % 4
            visited[block].add(coordinate)
            heavy = sum(len(coords) == 4 for coords in visited)
            assert len(remaining) * 2**(3*heavy) <= len(words)**3
            remaining = [sample for sample in remaining
                         if sample[block][coordinate] == bit]


if __name__ == "__main__":
    prices()
    mixtures()
    prefix()
    print("DT184 exact prices, row mixtures and adaptive block prefixes passed")
