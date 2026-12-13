"""DT123–125. Finite counts and probabilities using integers."""
from collections import Counter
from itertools import combinations, product
from math import comb, isqrt


def check_partial_assignments():
    # Fixed-weight form of the entropy estimate for one group.
    for m in range(1, 9):
        counts = Counter(sum(x != -1 for x in row)
                         for row in product((-1, 0, 1), repeat=m))
        for a, number in counts.items():
            assert number == comb(m, a)*2**a
            assert number*a**a*(m-a)**(m-a) <= 2**a*m**m


def check_predictions(k):
    # For each fixed X, translation allows X=0. Enumerate every posterior
    # y and prediction r, including a short adaptive binary transcript.
    vectors = range(2**k)
    weights = [7**(k-y.bit_count()) for y in vectors]
    candidates = set()
    for y in vectors:
        first = y & 1
        second = (y >> (1+first)) & 1
        candidates.add((1 << (first+1))*(1+second))
    assert len(candidates) <= 2**2
    successes = {}
    for r in vectors:
        total = sum(weights[y]*(y ^ r).bit_count() for y in vectors)
        assert total == (k+6*r.bit_count())*8**(k-1)
        successes[r] = sum(weights[y] for y in vectors
                           if (y ^ r).bit_count() <= k//8)
    lucky = sum(weights[y] for y in vectors
                if any((y ^ r).bit_count() <= k//8 for r in candidates))
    assert lucky <= sum(successes[r] for r in candidates)


def check_order():
    # Expected position of first discrepancy among j in random order.
    for d in range(1, 13):
        for j in range(1, d+1):
            total = sum(min(xs) for xs in combinations(range(1, d+1), j))
            assert total*(j+1) == (d+1)*comb(d, j)
            assert total*j <= d*comb(d, j)


def check_block(exponent):
    d = 2**exponent
    # Take N>d² large enough that rounding is unchanged.
    # Use 0.69 < ln 2 < 0.70 to check the source with a smaller
    # radius and target with a larger one. No floating point tails.
    low = d//8 + isqrt(138*d*exponent//100)
    high = d//8 + isqrt(140*d*exponent//100)
    failures = sum(comb(d, j)*7**(d-j) for j in range(low+1, d+1))
    assert d**4*failures <= 8**d
    unresolved = 2*low + 2*isqrt(207*d*exponent//100) + 1
    if unresolved <= d:
        successes = sum(comb(unresolved, j) for j in range(high+1))
        assert d**6*successes <= 2**unresolved
    assert 2**d+2*d <= d*2**d


if __name__ == "__main__":
    check_partial_assignments()
    check_order()
    for k in range(4, 9):
        check_predictions(k)
    for exponent in range(5, 12):
        check_block(exponent)
    print("Sparse assignment, prediction and block checks passed")
