"""Finite tests for the deadline hierarchy (DT170). Standard library only."""

from itertools import combinations, product
from random import Random


def deadlines():
    # One representative just below, at and above each possible endpoint.
    count = 0
    for p, q in product(range(1, 5), range(1, 6)):
        k = 2**p
        prices = [p * k**i for i in range(q + 1)]
        cutoff = (k**q)**6
        choices = sorted({w + j for w in prices + [cutoff]
                          for j in (-1, 0, 1) if w + j > 0})
        for size in range(1, q + 1):
            for tests in combinations(choices, size):
                count += 1
                if max(tests) <= prices[-1]:
                    continue
                i = next(i for i in range(q)
                         if not any(prices[i] < d <= prices[i+1] for d in tests))
                for d in tests:
                    for b in {1, p}:
                        delay = (prices[i+1] // b) if d > prices[i] else 0
                        if d > cutoff:
                            delay += (k**(2*q+1) * p) // b
                        assert b*delay <= d
    return count


def tournament():
    # Each flag is evaluated at the helper column for that device's own
    # chosen row. In an inactive subtree there are no constraints.
    checked = 0
    for k, q in [(2, 2), (2, 3), (3, 2)]:
        n = k**q
        for active in range(n):
            extra = [(i, j) for i in range(q) for j in range(n)
                     if j // k**i != active // k**i]
            for bits in product((0, 1), repeat=len(extra)):
                flags = dict(zip(extra, bits))
                # Retain every possible choice of passing representative.
                # Each nonempty candidate set at an active node must consist
                # entirely of winners, even from an inactive child.
                possible = [{j} for j in range(n)]
                for i in range(q):
                    passed = []
                    for v, candidates in enumerate(possible):
                        winners = {j for j in candidates if flags.get((i, j), 1)}
                        if v == active // k**i:
                            assert candidates and winners == candidates
                        passed.append(winners)
                    possible = [set.union(*passed[j:j+k])
                                for j in range(0, len(passed), k)]
                assert possible[0]
                checked += 1
    return checked


def coverage():
    # Price to cover each leaf at least h times. A placement at a node
    # covers every leaf below it. Compute with no symmetry assumption
    # on placements, using independence of costs in different subtrees.
    rng = Random(170)
    count = 0
    for p, q in product(range(1, 4), range(1, 5)):
        k = 2**p
        n = k**q
        h = min(n, 48)
        best = [d*k*p for d in range(h+1)]
        for i in range(1, q):
            best = [min(x*p*k**(i+1) + k*best[d-x] for x in range(d+1))
                    for d in range(h+1)]
        assert k*best[h] == n*h*k*p
        for _ in range(16):
            a = [[rng.randrange(1 + n//q) for _ in range(n//k**i)]
                 for i in range(q)]
            loads = [sum(row[j//k**i] for i, row in enumerate(a)) for j in range(n)]
            cost = sum(sum(row)*p*k**(i+1) for i, row in enumerate(a))
            assert cost == k*p*sum(loads)
            assert cost >= n*min(loads)*k*p
            count += 1
    return count


def omissions():
    # An entire chain can be queried out of order. The selected level's
    # exception must preserve every observed product, at every height.
    rng = Random(8170)
    count = 0
    for q in range(1, 7):
        for i in range(q):
            for _ in range(200):
                queries = [tuple(rng.randrange(32) for _ in range(rng.randrange(1, q+1)))
                           for _ in range(25)]
                omitted = next(iter(set(range(32)) - {c[i] for c in queries if len(c) > i}))
                for c in queries:
                    provisional = len(c) <= i
                    completed = all(j != i or v == omitted for j, v in enumerate(c))
                    assert completed == provisional
                    count += 1
    return count


def growing():
    # Exact scaled costs, without constructing the astronomical tree.
    count = 0
    for denominator in (3, 4, 5):
        previous = None
        for step in range(8, 28):
            p = denominator * step
            q = 2**step
            log_n = p*q
            k = 2**p
            # b=p. The k^i multiplier of the key cancels the number
            # of devices in a subtree, leaving n*p per height.
            # Consecutive ratios are at least 2*(8/9)^2, just below
            # two for denominator 3 because of the polynomial factor.
            if previous is not None:
                old_k, old_log_n = previous
                assert 2*k*old_log_n**2 >= 3*old_k*log_n**2
            previous = k, log_n
            # On an upper estimate t <= 256*n*log n, check the horizon
            # with c=1/(denominator+1) once the rounding error fits.
            upper = 9 + log_n + log_n.bit_length()
            assert upper <= (denominator+1)*q*(log_n.bit_length()-1)
            count += 1
    return count


if __name__ == "__main__":
    print("DT170 deadline sets, tournaments, activation profiles, chain probes:",
          deadlines(), tournament(), coverage(), omissions())
    print("DT176 growing horizons:", growing())
