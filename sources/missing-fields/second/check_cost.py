"""Exact cut recovery for small BR3 laws and divisor bounds for a million histories."""
from bisect import bisect_left
from math import isqrt, prod

from flint import fmpq as Q, fmpq_poly as Poly

X = Poly([0, 1])


def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]


def threshold(e):
    return Q(13*e - 7, 4*e - 2)


def construct(n, low, high):
    k = (n + high - 1) // high
    t = (threshold(k) + threshold(k-1))/2 if k > 1 else Q(2)
    delta = Q(1, 16*n**3)
    p = 1009  # prime for all cases below
    assert p > 15*n
    w = Poly([1, delta, -Q(2*low - 3, 4)*delta**2, 1, 1 + Q(1, p), 1])
    raw = Poly([0, 4, -t, 1])(w**n)
    return (raw - raw[0]) / (raw(1) - raw[0])


def split(poly, d):
    """From coefficients alone, try to write poly = outer(inner) with deg inner = d."""
    h = poly.degree() // d
    monic = poly / poly.leading_coefficient()
    inner = X**d
    for k in range(1, d):
        # Lower outer powers cannot affect the leading d coefficients.
        i = poly.degree() - k
        inner += ((monic[i] - (inner**h)[i]) / h) * X**(d-k)
    outer = Poly()
    remainder = poly
    for i in range(h, -1, -1):
        c = remainder[i*d]
        outer += c * X**i
        remainder -= c * inner**i
    if remainder:
        return None
    assert inner(1) != 0
    return outer(inner(1)*X), inner / inner(1)


def full(poly):
    assert poly[0] == 0 and poly(1) == 1
    if min(poly.coeffs()[1:]) < 0:
        return False
    assert min(poly.coeffs()[1:]) > 0
    return True


def check_small(n, low, high):
    law = construct(n, low, high)
    assert full(law)
    legal, algebraic = {}, set()
    for d in divisors(law.degree())[1:-1]:
        factors = split(law, d)
        if factors is None:
            continue
        algebraic.add(d)
        outer, inner = factors
        assert outer(inner) == law
        left, right = full(outer), full(inner)
        assert (left, right) == (d <= 5*high, d >= 5*low)
        if left and right:
            legal[d] = inner
    assert algebraic == {5*d for d in divisors(n)}
    assert set(legal) == {5*d for d in divisors(n) if low <= d <= high}
    for d, inner in legal.items():
        for e in legal:
            if e < d and d % e == 0:
                step, suffix = split(inner, e)
                assert full(step) and suffix == legal[e]
    print(f"BR3: degree {law.degree()}, legal right degrees {sorted(legal)}")


def check_extension():
    def cuts(law):
        assert full(law)
        legal = set()
        for d in divisors(law.degree())[1:-1]:
            factors = split(law, d)
            if factors and all(full(f) for f in factors):
                legal.add(d)
        return legal

    base = construct(6, 2, 3)
    assert cuts(base) == {10, 15}
    step = Poly([0, 10**6, 1]) / (10**6 + 1)
    assert cuts(step(base)) == {10, 15, 90}
    assert cuts(base(step)) == {2, 20, 30}
    # A more strongly nonlinear step restores a previously forbidden cut.
    assert cuts(base(Poly([0, 1, 1])/2)) == {2, 10, 20, 30}
    print("BR5: compulsory steps at either end, extra right degree 10 at v=1")



def least_with_divisors(target, primes):
    """Minimize n with tau(n) >= target, using decreasing exponent vectors."""
    initial = prod(primes[:target.bit_length()])
    best = initial

    def visit(n, count, i, bound):
        nonlocal best
        if count >= target:
            best = min(n, best)
            return
        if i == len(primes):
            return
        for e in range(1, bound + 1):
            n *= primes[i]
            if n >= best:
                break
            visit(n, count*(e+1), i+1, e)

    assert len(primes) >= target.bit_length()
    visit(1, 1, 0, initial.bit_length())
    return best


def check_million():
    primes = [p for p in range(2, 100) if all(p % i for i in range(2, isqrt(p)+1))]
    lower = least_with_divisors(1_000_002, primes)
    assert lower == 278_914_005_382_139_703_576_000
    # Split the prime powers across two lists, counting products by binary search.
    a, b = [1], [1]
    for p, e in zip(primes, [8, 5, 3, 2, 2] + [1]*14):
        if len(a) > len(b):
            a, b = b, a
        a = [x * p**i for i in range(e+1) for x in a]
    a.sort()
    n = a[-1]*max(b)
    assert len(a)*len(b) == 31_850_496
    assert n == 156_839_524_845_080_402_008_057_229_856_000

    def below(x):
        return sum(bisect_left(a, (x+y-1)//y) for y in b)

    low = isqrt(n//2)
    high = 16_514_119_486_398_996
    assert n % high == 0 and low <= high < 2*low
    assert below(high+1) - below(low) == 1_000_000
    print(f"BR3: exactly 1,000,000 histories for [{low}, {high}] with N={n}")
    print(f"BR3: {lower} <= D_1000000 <= {15*n}")


if __name__ == "__main__":
    # Include a singleton, a comparable pair, even N, N divisible by five,
    # two incomparable divisors, and a longer interval with both kinds of pairs.
    for case in [(1, 1, 1), (2, 1, 2), (5, 5, 5), (6, 2, 3), (12, 2, 6)]:
        check_small(*case)
    check_million()
    check_extension()
