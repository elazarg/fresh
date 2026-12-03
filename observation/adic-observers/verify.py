"""Exact checks for finite abelian group probes. Standard Python 3."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, prod


def survive(p, n):
    return 1 - Fraction(1, p**n)


def valuation(n, p):
    count = 0
    while n % p == 0 and n:
        n //= p
        count += 1
    return count


def primitive_part(p, n):
    """Remove every prime factor already present at a smaller exponent."""
    d = p**n - 1
    for i in range(1, n):
        old = p**i - 1
        factor = gcd(d, old)
        while factor > 1:
            d //= factor
            factor = gcd(d, old)
    return d


def decode(p, probability, reciprocal_sum=None):
    """Return all hidden width multisets compatible with the supplied exact data.

    probability and reciprocal_sum refer only to hidden widths. Remove the
    known output contribution before this call. The input is valid model data.
    """
    total = valuation(probability.denominator, p)
    numerator = probability.numerator
    widths = Counter()
    if probability.denominator != p**total:
        raise ValueError("survival denominator is not a power of p")
    for n in range(total, 1 if p == 2 else 2, -1):
        if p == 2 and n == 6:
            continue
        marker = primitive_part(p, n)
        assert marker > 1
        while numerator % marker == 0:
            numerator, remainder = divmod(numerator, p**n - 1)
            if remainder:
                raise ValueError("inconsistent survival numerator")
            widths[n] += 1
    leftover = total - sum(n*count for n, count in widths.items())
    if p != 2:
        ratio = Fraction(numerator, (p-1)**leftover)
        base = Fraction(p+1, p-1)
        while ratio > 1:
            ratio /= base
            widths[2] += 1
        if ratio != 1:
            raise ValueError("inconsistent low widths")
        widths[1] = leftover - 2*widths[2]
        offsets = (0,)
    else:
        if numerator != 1:
            raise ValueError("unexplained numerator")
        widths[1] = leftover
        offsets = range(max(0, -widths[1]), min(widths[2]//2, widths[3]) + 1)
    answers = []
    for h in offsets:
        corrected = widths.copy()
        if h:
            corrected.update({1: h, 6: h, 2: -2*h, 3: -h})
        profile = tuple(sorted(corrected.elements()))
        if reciprocal_sum is None or sum(Fraction(1, p**n) for n in profile) == reciprocal_sum:
            answers.append(profile)
    return answers


def rows(p, source, height):
    """Every possible coefficient row of a homomorphism, each equally likely."""
    return product(*(range(0, p**height, p**max(0, height-u)) for u in source))


def full_law(p, layers):
    """Enumerate actual full map laws for short chains of mixed p-groups."""
    start = layers[0]
    identity = tuple(tuple(int(i == j) for j in range(len(start))) for i in range(len(start)))
    counts = Counter({identity: 1})
    for source, target in zip(layers, layers[1:]):
        following = Counter()
        moduli = [p**v for v in target]
        for step in product(*(rows(p, source, v) for v in target)):
            for partial, count in counts.items():
                composed = tuple(tuple(sum(c*x[j] for c, x in zip(row, partial)) % modulus
                                       for j in range(len(start))) for row, modulus in zip(step, moduli))
                following[composed] += count
        counts = following
    total = sum(counts.values())
    return {key: Fraction(count, total) for key, count in counts.items()}


def scalar_chain_law(p, height, hidden):
    """Directly propagate one vector using the image of each uniform row."""
    modulus = p**height
    states = Counter({(1,): Fraction(1)})
    for rank in (*hidden, 1):
        image_masses = Counter()
        for vector, mass in states.items():
            image_masses[gcd(modulus, *vector)] += mass
        states = Counter()
        for step, mass in image_masses.items():
            multiples = range(0, modulus, step)
            per_tuple = mass / len(multiples)**rank
            for vector in product(multiples, repeat=rank):
                states[vector] += per_tuple
    return {x[0]: v for x, v in states.items()}


def binary_two_port(hidden):
    """Return the full 2-by-2 matrix law, with rows encoded by integers 0..3."""
    law = {(1, 2): Fraction(1)}
    for n in (*hidden, 2):
        by_span = Counter()
        for matrix, mass in law.items():
            span = {0}
            for row in matrix:
                span.update({x ^ row for x in span})
            by_span[tuple(sorted(span))] += mass
        law = Counter()
        for span, mass in by_span.items():
            per_outcome = mass / len(span)**n
            for matrix in product(span, repeat=n):
                law[matrix] += per_outcome
    return law


def run():
    profiles = 0
    for p in (2, 3, 7):
        for count in range(1, 5):
            for profile in combinations_with_replacement(range(1, 8), count):
                probability = prod(survive(p, n) for n in profile)
                moment = sum(Fraction(1, p**n) for n in profile)
                assert decode(p, probability, moment) == [profile]
                if p > 2:
                    assert decode(p, probability) == [profile]
                profiles += 1
    print(f"Two-digit decoder recovered {profiles} width profiles.")
    for height in (1, 2):
        a = scalar_chain_law(2, height, (1, 6))
        b = scalar_chain_law(2, height, (2, 2, 3))
        if height == 1:
            assert a == b and a[1] == Fraction(63, 256)
            assert set(decode(2, 2*a[1])) == {(1, 6), (2, 2, 3)}
        else:
            assert a[2] == Fraction(4095, 16384) and b[2] == Fraction(567, 2048)
        print(f"mod {2**height}: two scalar output laws {a}, {b}")

    assert binary_two_port((1, 1, 6)) == binary_two_port((1, 2, 2, 3))
    assert binary_two_port((1, 6))[(1, 2)] == 0
    assert binary_two_port((2, 2, 3))[(1, 2)] > 0
    print("Full two-port binary map laws agree with the common bottleneck and differ without it.")

    # Each tuple lists the exponents of the cyclic summands in one group.
    left = full_law(2, [(1, 1), (1,), (1, 1), (1, 1)])
    right = full_law(2, [(1, 1), (1, 1), (1,), (1, 1)])
    assert left == right
    left = full_law(2, [(2,), (2,), (2, 2), (2,)])
    right = full_law(2, [(2,), (2, 2), (2,), (2,)])
    assert left == right
    # Above and below the same height, and a simultaneous change in the rank order.
    left = full_law(2, [(1, 2), (2,), (3, 3), (2,), (2, 1)])
    right = full_law(2, [(1, 2), (2, 2), (1,), (2,), (2, 1)])
    assert left == right
    print("Exact full-map equality on a mixed probe across a peak/dip and rank permutation.")
    down_first = full_law(2, [(2,), (1,), (2,), (1,)])
    up_first = full_law(2, [(2,), (2,), (1,), (1,)])
    assert down_first == {((0,),): Fraction(1)} and up_first[((1,),)] == Fraction(1, 8)
    print("C4 to C2 probe: nonzero probabilities 0 and 1/8 under reversal.")


if __name__ == "__main__":
    run()
