"""Exact support checks with binary polynomials encoded by coefficient masks."""

from collections import Counter
from functools import reduce
from itertools import combinations
from math import gcd as integer_gcd


def divide(a, b):
    quotient = 0
    while a.bit_length() >= b.bit_length():
        shift = a.bit_length() - b.bit_length()
        quotient ^= 1 << shift
        a ^= b << shift
    return quotient, a


def gcd(a, b):
    while b:
        a, b = b, divide(a, b)[1]
    return a


def multiply(a, b):
    product = 0
    while b:
        bit = b & -b
        product ^= a << (bit.bit_length() - 1)
        b ^= bit
    return product


def binary_rank(vectors):
    pivots = {}
    for v in vectors:
        while v:
            pivot = v.bit_length()
            if pivot not in pivots:
                pivots[pivot] = v
                break
            v ^= pivots[pivot]
    return len(pivots)


def check_trace_pair():
    n = 35
    h = (1 << n) + 1
    trace_a = sum(1 << i for i in range(0, n, 5))
    trace_b = sum(1 << i for i in range(0, n, 7))
    g = gcd(trace_a, trace_b)
    e, remainder = divide(h, g)
    assert remainder == 0 and e.bit_length() - 1 == 11
    binary_witness = trace_a ^ trace_b ^ (trace_b << 1)
    assert gcd(binary_witness, h) == g
    assert binary_witness.bit_count() == 13
    assert (trace_a | trace_b).bit_count() == 11

    # Kernels on U are computed after folding indices modulo n.
    words = [(multiply(g, i), gcd(e, i)) for i in range(1, 1 << 11)]
    weights = Counter(word.bit_count() for word, common in words if common == 1)
    assert weights == {13: 105, 15: 70, 17: 210, 19: 315, 25: 35}

    # The space of words annihilating W is the scalar extension of the
    # binary row and column code. Restricting its support adds binary
    # linear equations. Its binary basis words must have common kernel W
    # for that support to yield a geometric witness.
    masks = {0}
    for word, _ in words:
        if word.bit_count() <= 10:
            masks |= {mask | word for mask in masks if (mask | word).bit_count() <= 10}
    assert len(masks) == 69
    for mask in masks:
        common = reduce(gcd, (factor for word, factor in words if word & mask == word), e)
        assert common != 1
    print("5 by 7: 2,047 words, 69 unions of weight at most ten; exact minima 13 and 11")


def check_counts():
    # g shares a factor with h/g. The quotient also has two distinct primes.
    g = 0b11
    primes = [0b11, 0b111]
    h = multiply(multiply(g, primes[0]), multiply(primes[0], primes[1]))
    checks = 0
    for mask in range(1 << 7):
        indices = [k for k in range(7) if mask & (1 << k)]
        predicted = 0
        for size in range(len(primes) + 1):
            for subset in combinations(primes, size):
                modulus = reduce(multiply, subset, g)
                rank = binary_rank(divide(1 << k, modulus)[1] for k in indices)
                predicted += (-1) ** size * (1 << (len(indices) - rank))
        observed = sum(gcd(word, h) == g for word in range(1 << 7) if word & mask == word)
        assert predicted == observed
        checks += 1
    print(f"Prime-field inclusion–exclusion agrees with enumeration on {checks} supports")


def check_cut_bounds():
    for a in range(3, 24, 2):
        for b in range(a + 2, 38, 2):
            if integer_gcd(a, b) == 1:
                weights = (r * b + s * a - 2 * r * s
                           for r in range(1, a) for s in range(1, b) if (r + s) % 2)
                assert min(weights) == b + 2 * a - 4


if __name__ == "__main__":
    check_trace_pair()
    check_counts()
    check_cut_bounds()
