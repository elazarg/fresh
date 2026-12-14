"""Exact checks for two power traces of an SU(2) matrix."""

from fractions import Fraction
from math import comb, factorial, gcd


def first_degree(m, n):
    a = 2 * pow(m, -1, n) % n
    b = (a * m - 2) // n
    assert 0 < a < n and 0 < b < m
    return min(a + b, n + m - a - b)


def laurent_difference(m, n, a, b):
    """Compute H−U on x^a y^b by multiplying both Laurent binomials."""
    coefficient = 0
    for i in range(a + 1):
        for j in range(b + 1):
            freq = (2 * i - a) * m + (2 * j - b) * n
            if abs(freq) == 2:
                coefficient -= comb(a, i) * comb(b, j)
    return Fraction(coefficient, 2 ** (a + b + 1))


def check_laurent():
    cases = 0
    for n in range(4, 23):
        for m in range(3, n):
            if gcd(m, n) != 1:
                continue
            expected = first_degree(m, n)
            for d in range(expected):
                assert all(laurent_difference(m, n, a, d - a) == 0 for a in range(d + 1))
            assert any(laurent_difference(m, n, a, expected - a) for a in range(expected + 1))
            cases += 1
    print(f"Raw Laurent moments confirm the first detecting degree for {cases} coprime pairs.")


def normal_moment(k):
    if k % 2:
        return 0
    return factorial(k) // (2 ** (k // 2) * factorial(k // 2))


def check_deconvolution():
    # Average the polynomial (x+sigma*Z+i*sigma*W)^k by expanding both noises.
    sigma = Fraction(2, 3)
    for x in [Fraction(-1, 3), Fraction(0), Fraction(1)]:
        for k in range(17):
            value = 0
            for w in range(0, k + 1, 2):
                for z in range(0, k - w + 1, 2):
                    value += (
                        comb(k, w) * comb(k - w, z) * (-1) ** (w // 2)
                        * sigma ** (w + z) * normal_moment(w) * normal_moment(z)
                        * x ** (k - w - z)
                    )
            assert value == x**k
    print("Gaussian deconvolution of every monomial through degree 16 is exact.")


def main():
    check_laurent()
    largest = 0
    for n in range(4, 251):
        largest = max(largest, *(first_degree(m, n) for m in range(3, n) if gcd(m, n) == 1))
        if n >= 15:
            assert largest == n - (3 if n % 2 else 4)
    m, n, a, b = 97, 101, 50, 48
    assert first_degree(m, n) == a + b and m * a - n * b == 2
    print("Sharp degree budgets agree through 250. The 97/101 witness first appears at 98.")
    check_deconvolution()


if __name__ == "__main__":
    main()
