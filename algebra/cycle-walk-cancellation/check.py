"""Exact modular walk scores and carry-free digit selections."""
from fractions import Fraction
from itertools import combinations
from math import gcd


def digits(n, p):
    tokens = []
    place = 1
    while n:
        n, multiplicity = divmod(n, p)
        tokens.extend([place] * multiplicity)
        place *= p
    return tokens


def minimum(tokens, b, extra=()):
    # Map residues to the minimum cost among NONEMPTY selections so far.
    best = {}
    for cost, residue in [(v, v % b) for v in tokens] + [(0, u % b) for u in extra]:
        updated = best.copy()
        for total, price in [(0, 0), *best.items()]:
            target = (total + residue) % b
            candidate = price + cost
            if target not in updated or candidate < updated[target]:
                updated[target] = candidate
        best = updated
    return best.get(0)


def walk_check(p, b):
    # Count paths on the cycle, retaining the actual final vertex and score.
    paths = {(0, 0): 1}
    for n in range(1, 161):
        following = {}
        for (vertex, score), count in paths.items():
            for state in ((vertex, score + 1), ((vertex + 1) % b, score)):
                following[state] = (following.get(state, 0) + count) % p
        paths = {state: count for state, count in following.items() if count}
        survived = [score for vertex, score in paths if vertex == 0 and score < n]
        direct = n - max(survived) if survived else None
        tokens = digits(n, p)
        assert minimum(tokens, b) == direct
        if len(tokens) < 14:
            brute = min((sum(s) for j in range(1, len(tokens) + 1)
                         for s in combinations(tokens, j) if sum(s) % b == 0), default=None)
            assert brute == direct
        if len(tokens) >= b:
            assert direct * len(tokens) <= b*n
    return 160


def check_sequences(p, b):
    period = 1
    while pow(p, period, b) != 1 % b:
        period += 1
    base = p**period
    for j in range(1, b + 1):
        n = sum(base**a for a in range(j))
        small = sum(digits(n, p)[:j-1])
        target = Fraction(small, n)
        previous = None
        for a in range(1, 8):
            lifted = base**a * n + 1
            lhs = Fraction(sum(digits(lifted, p)[:j]), lifted)
            assert lhs == Fraction(base**a * small + 1, lifted)
            assert lhs > target and (previous is None or lhs < previous)
            previous = lhs
            if j == b:
                assert minimum(digits(lifted, p), b) == lhs * lifted
    # Materialize a list of zero-cost residues with separated low digit positions.
    for n in range(1, 30):
        low = 1 + p**3
        extra = (1, p**3 % b)
        value = minimum(digits(n, p), b, extra)
        scale = base**8
        meet = minimum(digits(n*scale + low, p), b)
        if value is None:
            assert meet is None
        else:
            assert scale*value <= meet <= scale*value + low


def check_prime_factor(p, b):
    factor, coprime = 1, b
    while coprime % p == 0:
        factor *= p
        coprime //= p
    for n in range(1, 241):
        reduced = minimum(digits(n // factor, p), coprime)
        expected = None if reduced is None else factor * reduced
        assert minimum(digits(n, p), b) == expected


if __name__ == "__main__":
    total = 0
    for prime in (2, 3, 5, 7):
        for length in range(1, 9):
            if gcd(prime, length) == 1:
                total += walk_check(prime, length)
                check_sequences(prime, length)
            else:
                total += walk_check(prime, length)
                check_prime_factor(prime, length)
    print(f"{total} modular walk-score comparisons passed, including positive-characteristic power-sum cases.")
