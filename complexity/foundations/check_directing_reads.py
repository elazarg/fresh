"""Exact finite checks for directing-reads.md. Only the display uses floats."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import comb, prod


def two_reads(posterior, payoffs):
    """Integer posterior weights and payoffs in fifths, conditional on one T."""
    actions = range(len(payoffs[0]))
    cells = range(4 + len(actions))
    rows = []
    for bits in product((0, 1), repeat=len(cells)):
        r, s, d0, d1, *h = bits
        j = r ^ s
        mass = sum(w * prod(5 + u[a] if h[a] == j else 5 - u[a] for a in actions)
                   for w, u in zip(posterior, payoffs))
        rows.append((bits, (d0, d1)[j], mass))

    def best_second(branch):
        # Each second reply can use its own majority vote.
        return max(sum(max(sum(w for x, y, w in branch if x[q] == b and y == guess)
                           for guess in (0, 1)) for b in (0, 1)) for q in cells)

    total = sum(w for _, _, w in rows)
    scores = [Fraction(sum(best_second([row for row in rows if row[0][q] == b])
                           for b in (0, 1)), total) for q in cells]
    values = [Fraction(sum(w * u[a] for w, u in zip(posterior, payoffs)),
                       5 * sum(posterior)) for a in actions]
    assert scores == [Fraction(3, 4)] * 4 + [(3 + v) / 4 for v in values]


def sums_accuracy(n):
    """Exact optimal success for odd n, rho = 3/5."""
    assert n % 2 == 1
    # With a minus signs, binom(n,a) J_s(n-2a) is the coefficient
    # of x^a in (1-x)^s (1+x)^(n-s). Use the common denominator 40^n.
    half = range(n // 2 + 1)
    odd = range(1, n + 1, 2)
    coeff = [[sum((-1)**j * comb(s, j) * comb(n-s, a-j) for j in range(a+1))
              for s in odd] for a in half]
    scales = [comb(n, s) * 3**s * 5**(n-s) for s in odd]
    mass = 0
    for i, j, k in combinations_with_replacement(half, 3):
        delta = sum(w * x * y * z for w, x, y, z in
                    zip(scales, coeff[i], coeff[j], coeff[k]))
        permutations = 1 if i == k else (3 if i == j or j == k else 6)
        # Each separate sign reversal negates delta.
        mass += 8 * permutations * abs(delta)
    return (1 + Fraction(mass, 40**n)) / 2


def difference(a, b, c, s, t):
    """Half the difference of history probabilities in units of 40^(-n)."""
    parities = [x * b[j] * c[k] for x, j, k in zip(a, s, t)]
    return (prod(5 + 3*p for p in parities) - prod(5 - 3*p for p in parities)) // 2


def direct_sums(n):
    identity = range(n)
    counts = Counter()
    histories = list(product((-1, 1), repeat=n))
    for a, b, c in product(histories, repeat=3):
        counts[sum(a), sum(b), sum(c)] += difference(a, b, c, identity, identity)
    return (1 + Fraction(sum(map(abs, counts.values())), 40**n)) / 2


def one_bit(law):
    """Enumerate all encoders up to complementation for n=3. Optimize the decoder."""
    histories = list(product((-1, 1), repeat=3))
    rows = [[sum(difference(a, b, c, s, t) for s, t in law) for a in histories]
            for b, c in product(histories, repeat=2)]
    assert all(sum(row) == 0 for row in rows)
    best = max(sum(abs(row[0] + sum(x*y for x, y in zip(row[1:], message)))
                   for row in rows) for message in product((-1, 1), repeat=7))
    bias = Fraction(best, len(law) * 40**3)

    # Bound lambda^2 by the Rayleigh quotients on e_i and the all-ones
    # vector from below, and the maximum row sum of the Gram matrix from above.
    cols = [Counter((s[i], t[i]) for s, t in law) for i in range(3)]
    gram = [[Fraction(sum(x[p]*y[p] for p in x), len(law)**2)
             for y in cols] for x in cols]
    sums = list(map(sum, gram))
    low = max(sum(sums)/3, *(gram[i][i] for i in range(3)))
    high = max(sums)
    # At rho=3/5 the supremum L_rho is rho. Check the stronger inequalities
    # using the adverse endpoint of each interval.
    assert Fraction(1, 15)**2 * high <= bias**2 <= Fraction(3, 5)**2 * low
    return bias, low, high


if __name__ == "__main__":
    for w in range(6):
        two_reads([w, 5-w], [[5, 0, 1], [0, 5, 4]])
    two_reads([2, 3, 5], [[1, 2, 3], [5, 1, 4], [0, 2, 2]])
    print("Two reads OK: all first and adaptive second addresses, seven posteriors")

    shifts = [tuple((i+d) % 3 for i in range(3)) for d in range(3)]
    assert one_bit([(shifts[0], shifts[0])])[0] == Fraction(3, 5)
    for offsets in ([(0, 0), (1, 1), (2, 2)], list(product(range(3), repeat=2)),
                    [(0, 0), (1, 1), (1, 2), (2, 1)]):
        _, low, high = one_bit([(shifts[u], shifts[v]) for u, v in offsets])
        counts = Counter((v-u) % 3 for u, v in offsets)
        assert low == high == sum(Fraction(k, len(offsets))**2 for k in counts.values())
    one_bit([(shifts[0], shifts[0]), ((1, 0, 2), (2, 1, 0)), (shifts[1], (0, 2, 1))])
    print("One bit OK: every encoder at length three, five alignment laws")

    print("Trials   aligned   three sums")
    for n in (1, 3, 5, 9, 15, 31, 81):
        aligned = Fraction(sum(comb(n, k)*4**(n-k) for k in range(n//2+1)), 5**n)
        sums = sums_accuracy(n)
        if n <= 5:
            assert sums == direct_sums(n)
        print(f"{n:6}  {float(aligned):.8%}  {float(sums):.8%}")
