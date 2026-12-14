"""Exact thinned-sum laws on cyclic groups and their products."""

from itertools import combinations_with_replacement, product
from math import gcd


def addition_table(moduli):
    elements = list(product(*(range(m) for m in moduli)))
    indices = {v: i for i, v in enumerate(elements)}
    return [[indices[tuple((a+b) % m for a, b, m in zip(x, y, moduli))]
             for y in elements] for x in elements]


def release_numerators(records, a, b, add):
    # For samples of the same size the common denominator is (a+b)^n.
    mass = [1] + [0] * (len(add) - 1)
    for g in records:
        new = [b*x for x in mass]
        for h, x in enumerate(mass):
            new[add[h][g]] += a*x
        mass = new
    return tuple(mass)


def first_collision(moduli, a, b, limit):
    add = addition_table(moduli)
    for n in range(1, limit + 1):
        seen = set()
        for records in combinations_with_replacement(range(len(add)), n):
            law = release_numerators(records, a, b, add)
            if law in seen:
                return n
            seen.add(law)
    return None


def prime_factors(n):
    prime = 2
    while prime * prime <= n:
        if n % prime == 0:
            yield prime
            while n % prime == 0:
                n //= prime
        prime += 1
    if n > 1:
        yield n


def multiplicative_order(unit, prime):
    power = unit % prime
    order = 1
    while power != 1:
        power = power * unit % prime
        order += 1
    return order


def check_primes():
    count = 0
    for a, b in [(1, 2), (2, 1), (1, 3), (3, 2)]:
        for d in range(3, 10):
            s = 2*d if d % 2 else (d if d % 4 == 0 else d//2)
            difference = abs(a**s - b**s)
            primes = [ell for ell in prime_factors(difference)
                      if gcd(ell, a*b*(a+b)) == 1 and
                      multiplicative_order(-b * pow(a, -1, ell), ell) == d]
            assert bool(primes) == (d != 3 or {a, b} != {1, 2})
            count += bool(primes)
    print(f"{count} modular isolating-prime certificates and both order-three exceptions verified.")


def monic_quotient(poly, divisor):
    """Divide exactly in Z[x], with coefficients in increasing degree."""
    assert divisor[-1] == 1
    work = poly.copy()
    quotient = [0] * (len(work) - len(divisor) + 1)
    for shift in reversed(range(len(quotient))):
        coeff = work[shift + len(divisor) - 1]
        quotient[shift] = coeff
        for j, value in enumerate(divisor):
            work[shift + j] -= coeff * value
    assert not any(work)
    return quotient


def cyclotomic_powers(n):
    """Coefficient vectors of 1,x,...,x^(n-1) in Q[x]/Phi_n(x)."""
    factors = {}
    for d in range(1, n+1):
        if n % d == 0:
            poly = [-1] + [0]*(d-1) + [1]
            for k, factor in factors.items():
                if d % k == 0:
                    poly = monic_quotient(poly, factor)
            factors[d] = poly
    modulus = factors[n]
    current = [1] + [0]*(len(modulus)-2)
    table = []
    for _ in range(n):
        table.append(tuple(current))
        top = current[-1]
        shifted = [0] + current[:-1]
        current = [v - top*c for v, c in zip(shifted, modulus)]
    assert tuple(current) == table[0]
    assert len(set(table)) == n
    return table


def check_fifth_roots():
    # The exponent intervals give 0 < arg(r)/2 < 2pi/5 and
    # 0 < arg(R)/2 < 4pi/5, with unwrapped arguments.
    table = cyclotomic_powers(420)
    assert len(table[0]) == 96
    pairs = []
    for j in range(1, 168):
        for k in range(1, 336):
            positive = (168, j-84, k+84, j+k-168)
            negative = (84, j+168, k-168, j+k-84)
            rows = [table[e % 420] for e in positive + negative]
            if all(a+b+c+d == e+f+g+h for a,b,c,d,e,f,g,h in zip(*rows)):
                pairs.append((j, k))
    assert pairs == [(42, 42), (56, 70), (70, 112), (84, 168),
                     (98, 224), (112, 266), (126, 294)]
    # A primitive transfer of s records between phases ±1 and t between
    # phases ±2 costs |s|+|t| records on each side after cancellation.
    minima = []
    for j, k in pairs:
        assert j % 14 == k % 14 == 0
        a, b = j // 14, k // 14
        # The transfer (30,0) always works, so this box contains a minimizer.
        minima.append(min(abs(s)+abs(t) for s in range(-30, 31) for t in range(-30, 31)
                          if (s or t) and (a*s+b*t) % 30 == (b*s-a*t) % 30 == 0))
    assert minima == [10, 30, 30, 3, 18, 18, 10]
    print(f"C5: all {167*335} phase pairs reduced modulo Phi_420; exactly seven biases.")


def main():
    add = addition_table((3,))
    assert release_numerators([1]*6, 1, 2, add) == release_numerators([2]*6, 1, 2, add)
    assert release_numerators([1]*2, 2, 1, add) == release_numerators([2]*2, 2, 1, add)
    for moduli in [(3,), (6,), (3, 3)]:
        assert first_collision(moduli, 1, 2, 6) == 6
        assert first_collision(moduli, 2, 1, 2) == 2
        assert first_collision(moduli, 1, 3, 6) is None
    for moduli in [(5,), (4, 2)]:
        for a, b in [(1, 2), (2, 1), (3, 2)]:
            assert first_collision(moduli, a, b, 6) is None
    print("C3, C6 and C3 x C3 have first collisions at sizes 6 and 2 at the two biases.")
    print("All stated finite injectivity checks through six records passed.")
    check_primes()
    check_fifth_roots()


if __name__ == "__main__":
    main()
