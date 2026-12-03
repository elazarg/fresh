"""Direct reductions of the two-parameter construction, in odd and even characteristic."""

from collections import Counter
from itertools import product

from flint import fq_default_ctx


def vanishing_polynomial(space, field):
    coeffs = [field.one()]
    for root in space:
        expanded = [field.zero() for _ in range(len(coeffs) + 1)]
        for j, c in enumerate(coeffs):
            expanded[j] -= c * root
            expanded[j + 1] += c
        coeffs = expanded
    return {j: c for j, c in enumerate(coeffs) if not c.is_zero()}


def reduced_degree(poly, p, inverse_frobenius):
    poly = poly.copy()
    for e in range(max(poly), 0, -1):
        if e % p == 0 and e in poly:
            v = poly.pop(e)
            poly[e // p] = poly.get(e // p, 0) + v**inverse_frobenius
    return max((e for e, c in poly.items() if not c.is_zero()), default=0)


def check(p, n, labels, heights, basis):
    field = fq_default_ctx(p, n, 'a')
    elements = [field(list(c)) for c in product(range(p), repeat=n)]
    space = {sum((c * field(v) for c, v in zip(cs, basis)), field.zero())
             for cs in product(range(p), repeat=len(basis))}
    assert len(space) == p**sum(heights)
    subspace_poly = vanishing_polynomial(space, field)
    h, k = heights
    # S(T) = B(T)^(p^k) + L(T).
    def inv(j):
        return p**(-j % n)

    high = {e // p**k: c**inv(k) for e, c in subspace_poly.items() if e >= p**k}
    low = {e: c for e, c in subspace_poly.items() if e < p**k}

    def encode(terms, label, height):
        result = {}
        for e, (c, b) in terms.items():
            power = 0
            while p**power < e:
                power += 1
            assert p**power == e and power <= height
            result[label * p**(height-power)] = (c**inv(power), b**inv(power))
        return result

    # First equation B(t) - u. Second equation u^(p^k) + L(t).
    first = {e: (c, field.zero()) for e, c in high.items()}
    first[1] = (high.get(1, field.zero()), -field.one())
    second = {e: (c, field.zero()) for e, c in low.items()}
    second[p**k] = (field.zero(), field.one())
    encoded = encode(first, labels[0], h) | encode(second, labels[1], k)
    d = max(encoded)
    capacity_below = sum(max(j for j in range(n + 1) if label * p**j < d)
                         for label in labels)
    assert capacity_below < sum(heights)
    counts = Counter()
    for t in elements:
        completion = sum((c * t**e for e, c in high.items()), field.zero())
        for u in elements:
            poly = {e: a * t + b * u for e, (a, b) in encoded.items()}
            jump = reduced_degree(poly, p, inv(1))
            expected = labels[0] if u != completion else 0 if t in space else labels[1]
            assert jump == expected
            counts[jump] += 1
    print(f"F_{p**n}, |W|={len(space)}, degree {d}, counts {dict(sorted(counts.items()))}")


if __name__ == '__main__':
    check(2, 4, (7, 3), (1, 3), [[1], [0, 1], [0, 0, 1], [0, 0, 0, 1]])
    check(3, 3, (5, 2), (1, 1), [[1], [0, 1]])
    check(2, 8, (7, 3), (3, 5), [[0] * i + [1] for i in range(8)])
