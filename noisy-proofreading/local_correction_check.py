"""Direct posterior enumeration for the proofreader experiment, using exact arithmetic."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def confidence_gap(n, flip):
    a = 1 - 2 * flip
    return (1 - a**2) * a ** (n - 1) / (1 - a ** (2 * n))


def noise_weights(n, flip):
    # Unnormalized. A common factor cancels from all posterior calculations.
    yes = flip.numerator
    no = flip.denominator - yes
    return [yes ** mask.bit_count() * no ** (n - mask.bit_count()) for mask in range(2**n)]


def check_parity(n, flip):
    likelihood = noise_weights(n, flip)
    for y in range(2**n):
        markers = []
        for parity in (0, 1):
            posterior = {x: likelihood[x ^ y] for x in range(2**n)
                         if x.bit_count() % 2 == parity}
            total = sum(posterior.values())
            markers.append([Fraction(sum(w for x, w in posterior.items() if not (x ^ y) & (1 << i)),
                                     total) for i in range(n)])
            for mask in range(1, 2**n):
                block = Counter()
                for x, weight in posterior.items():
                    block[x & mask] += weight
                best = max(block.values())
                size = mask.bit_count()
                if size < n:
                    assert block[y & mask] == best
                    tie = size == n - 1 and y.bit_count() % 2 != parity
                    assert (sum(v == best for v in block.values()) > 1) == tie
                else:
                    assert all(x.bit_count() % 2 == parity for x in block if block[x] == best)
        assert all(abs(a - b) == confidence_gap(n, flip) for a, b in zip(*markers))


def check_recovery(n, flip):
    count = 2**n
    clean = [((x + 2) * (x.bit_count() + 3)) % 11 for x in range(count)]
    likelihood = noise_weights(n, flip)
    relative = [Fraction(1)] + [None] * (count - 1)
    kappa = (1 - flip) / flip
    for y in range(count):
        weights = [clean[x] * likelihood[x ^ y] for x in range(count)]
        for i in range(n):
            bit = 1 << i
            correct = Fraction(sum(w for x, w in enumerate(weights) if not (x ^ y) & bit),
                               sum(weights))
            neighbor = y ^ bit
            next_value = relative[y] * (correct / kappa + kappa * (1 - correct))
            if relative[neighbor] is None:
                relative[neighbor] = next_value
            else:
                assert relative[neighbor] == next_value
    total = sum(relative)
    law = [w / total for w in relative]
    # Apply the inverse one-bit channel down each coordinate.
    for i in range(n):
        bit = 1 << i
        for y in range(count):
            if not y & bit:
                left, right = law[y], law[y | bit]
                law[y] = ((1 - flip) * left - flip * right) / (1 - 2 * flip)
                law[y | bit] = ((1 - flip) * right - flip * left) / (1 - 2 * flip)
    assert law == [Fraction(x, sum(clean)) for x in clean]


def check_hints(n, flip, reveal):
    # The target is bit zero. Directly condition both sources on clean zero hints
    # and on the all-zero noisy candidate on the remaining bits.
    observed = Fraction(0)
    for k in range(n):
        for subset in combinations(range(1, n), k):
            mask = sum(1 << i for i in subset)
            likelihood = noise_weights(n - k, flip)
            correct = []
            for parity in (0, 1):
                candidates = [x for x in range(2**n) if not (x & mask) and x.bit_count() % 2 == parity]
                weights = [likelihood[(1 << x.bit_count()) - 1] for x in candidates]
                correct.append(Fraction(sum(w for x, w in zip(candidates, weights) if not x & 1),
                                        sum(weights)))
            difference = abs(correct[0] - correct[1])
            observed += reveal**k * (1 - reveal) ** (n - 1 - k) * difference
    a = 1 - 2 * flip
    upper = (reveal + (1 - reveal) * a) ** (n - 1)
    assert (1 - a**2) * upper <= observed <= upper
    assert observed == sum(comb(n - 1, k) * reveal**k * (1 - reveal) ** (n - 1 - k)
                           * confidence_gap(n - k, flip) for k in range(n))


if __name__ == "__main__":
    for n in range(2, 6):
        for flip in (Fraction(1, 4), Fraction(2, 5)):
            check_parity(n, flip)
            check_recovery(n, flip)
            check_hints(n, flip, Fraction(1, 3))
    print("All block decisions, confidence gaps, channel inversions and random-hint averages passed.")
