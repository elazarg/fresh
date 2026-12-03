"""Check the construction by direct polynomial reduction in F_16."""

from collections import Counter
from itertools import combinations


def multiply(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 0b10011  # u^4 + u + 1
    return result


def frobenius(a, steps):
    for _ in range(steps % 4):
        a = multiply(a, a)
    return a


def chain(d, space):
    # Expand the product of (T - v) directly, including v = 0.
    coeffs = [1]
    for v in space:
        product = [0] * (len(coeffs) + 1)
        for i, c in enumerate(coeffs):
            product[i] ^= multiply(c, v)
            product[i + 1] ^= c
        coeffs = product
    height = len(space).bit_length() - 1
    terms = {}
    for i, c in enumerate(coeffs):
        if c:
            assert i and i & (i - 1) == 0
            k = i.bit_length() - 1
            terms[d << (height - k)] = frobenius(c, -k)
    return terms


def reduced_degree(terms, t):
    # Repeatedly translate y to cancel the current highest even power.
    poly = {e: multiply(c, t) for e, c in terms.items()}
    for e in range(max(poly), 1, -1):
        if e % 2 == 0:
            root = frobenius(poly.pop(e, 0), -1)
            poly[e // 2] = poly.get(e // 2, 0) ^ root
    return max((e for e, c in poly.items() if c), default=0)


def main():
    planes = {frozenset((0, a, b, a ^ b)) for a, b in combinations(range(1, 16), 2)}
    count = 0
    for plane in planes:
        for v in plane - {0}:
            line = {0, v}
            f = chain(7, plane) | chain(5, line) | {3: 1}
            assert max(f) == 28
            for t in range(16):
                expected = 7 if t not in plane else 5 if t not in line else 3 if t else 0
                assert reduced_degree(f, t) == expected
            count += 1
    assert count == 105
    example = dict.fromkeys((28, 7, 10, 5, 3), 1)
    profile = Counter(reduced_degree(example, t) for t in range(16))
    assert profile == {7: 12, 5: 2, 3: 1, 0: 1}
    print(f"{count} flags, {16 * count} parameter checks passed")
    print("Example counts by reduced degree:", dict(sorted(profile.items())))


if __name__ == "__main__":
    main()
