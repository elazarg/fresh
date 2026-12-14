"""Exact checks for transport between equal-mass lists with n-1 common moments."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement


def check_pair(a, b):
    n = len(a)
    assert all(sum(x**k for x in a) == sum(y**k for y in b) for k in range(1, n))
    moves = [(min(x, y), max(x, y)) for x, y in zip(a, b)]
    assert all(right <= left for (_, right), (left, _) in zip(moves, moves[1:]))
    length = sum(right - left for left, right in moves)
    span = max(a[-1], b[-1]) - min(a[0], b[0])
    delta = abs(F(sum(x**n for x in a) - sum(y**n for y in b), n))
    assert span * length**(n - 1) <= 4**(n - 1) * delta <= span**n
    equality = length == span
    assert (span * length**(n - 1) == 4**(n - 1) * delta) == equality
    assert (4**(n - 1) * delta == span**n) == equality
    assert n <= 3 or not equality

    counts = Counter(a)
    counts.subtract(b)
    imbalance = cdf_area = 0
    knots = sorted(counts)
    for x, y in zip(knots, knots[1:]):
        imbalance += counts[x]
        assert abs(imbalance) <= 1
        cdf_area += abs(imbalance) * (y - x)
    assert cdf_area == length
    return length, span, delta


def integer_pairs(n, highest):
    grouped = defaultdict(list)
    for sample in combinations_with_replacement(range(highest + 1), n):
        key = tuple(sum(x**k for x in sample) for k in range(1, n))
        grouped[key].append(sample)
    checked = 0
    for bucket in grouped.values():
        for a, b in combinations(bucket, 2):
            check_pair(a, b)
            checked += 1
    return checked


def check_quartics():
    # t -> (1-t^2, 2t)/(1+t^2), convergents t -> sqrt(2)-1.
    t = F(1, 2)
    prev_gap = 2
    for _ in range(12):
        a, b = sorted([(1-t*t)/(1+t*t), 2*t/(1+t*t)], reverse=True)
        length, span, _ = check_pair((-1, 0, 0, 1), (-a, -b, b, a))
        gap = span - length
        assert 0 < gap < prev_gap and gap == 2*(a-b)
        prev_gap = gap
        t = 1 / (2 + t)


def check_quintic():
    a = F(377, 1220)
    b = -F(1, 2) - a
    u0, v0 = -1-a, b
    slope = v0/u0 + F(1, 377)
    step = -2*(a*u0 + b*v0*slope) / (a + b*slope**2)
    u, v = u0 + step, v0 + slope*step
    points = sorted([F(1), a+u, a-u, b+v, b-v])
    reflected = sorted(-x for x in points)
    length, span, _ = check_pair(points, reflected)
    assert length/span > F(99, 100)
    print("A rational five-entry pair attains over 99% of the real optimum.")


def check_sextic():
    q = F(683, 500)
    denominator = q*q - q + 1
    a = (q*q - 1)/denominator
    b = q*(2 - q)/denominator
    assert a*a + a*b + b*b == 1
    positive_level = [a, b, -a-b]
    points = sorted(positive_level + [-x for x in positive_level])
    length, span, delta = check_pair(points, (-1, -1, 0, 0, 1, 1))
    assert delta == (a**3 - a)**2
    assert length/span == F(216489, 216500)
    print("The rational six-entry pair has exact transport ratio 216489/216500.")


def multiply(p, q):
    result = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            result[i+j] += x*y
    return result


def check_chebyshev():
    old, current = [1], [0, 1]
    for n in range(1, 25):
        assert current[-1] == 2**(n-1)
        derivative = [i * v for i, v in enumerate(current) if i]
        lhs = multiply([1, 0, -1], multiply(derivative, derivative))
        rhs = [-n*n * v for v in multiply(current, current)]
        rhs[0] += n*n
        assert lhs == rhs
        new = [0] + [2*v for v in current]
        for i, v in enumerate(old):
            new[i] -= v
        old, current = current, new


def main():
    assert check_pair((0,F(3,4),F(3,4)), (F(1,4),F(1,4),1)) == (1,1,F(1,16))
    for n, highest in [(2, 14), (3, 14), (4, 14), (5, 22)]:
        count = integer_pairs(n, highest)
        assert count > 0
        print(f"{count} matched pairs of {n}-entry integer lists in [0,{highest}] checked.")
    check_quartics()
    check_quintic()
    check_sextic()
    check_chebyshev()
    print("Twelve rational quartic pairs approach equality; Chebyshev identities through degree 24 pass.")


if __name__ == "__main__":
    main()
