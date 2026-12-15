"""Finite checks of planting, conditioning and neighboring layers in DT196–198."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb


def path(word, seed):
    """Interleaved two-bit probes, with global early stops and both error types."""
    n = len(word)
    unused = list(product(range(n), range(2)))
    state, transcript = seed, []
    while unused and state % 17 != 4:
        i, j = unused.pop(state % len(unused))
        v = word[i] >> j & 1
        transcript.append((i, j, v))
        state = 3*state + 5*v + 7
    return tuple(transcript), state % 3 == 0


def planting():
    count, n = 0, 4
    for negatives, positives in [((0, 1, 2), (3,)), ((0, 3), (1, 2))]:
        for seed in range(26):
            base = defaultdict(F)
            for word in product(negatives, repeat=n):
                base[path(word, seed)] += F(1, len(negatives)**n)
            for y in positives:
                planted = defaultdict(F)
                for word in product(negatives, repeat=n):
                    for i in range(n):
                        changed = word[:i]+(y,)+word[i+1:]
                        planted[path(changed, seed)] += F(1, n*len(negatives)**n)
                common_miss = F(0)
                for leaf, mass in base.items():
                    transcript, yes = leaf
                    ratios = []
                    for i in range(n):
                        def compatible(x):
                            return all((x >> j & 1) == v
                                       for slot, j, v in transcript if slot == i)
                        cell = sum(map(compatible, negatives))
                        ratios.append(F(compatible(y)*len(negatives), cell))
                    assert planted[leaf] == mass * sum(ratios)/n
                    if not yes:
                        common_miss += mass * sum(ratios)/n
                    count += 1
                assert common_miss <= sum(q for (_, yes), q in planted.items() if not yes)
    return count


def adjacent():
    checked = 0
    for n in range(1, 25):
        for k in range(n):
            p = F(k+1, n+1)
            masses = [comb(n, j)*p**j*(1-p)**(n-j) for j in range(n+1)]
            assert masses[k] == masses[k+1] == max(masses)
            checked += 1

    for n in range(1, 13):
        for a in range(n+1):
            for b in range(n+1-a):
                ps = [F(1, 5)]*a + [F(1, 2)]*b + [F(6, 7)]*(n-a-b)
                masses = [F(1)]
                for p in ps:
                    masses = [x*(1-p)+y*p for x, y in
                              zip(masses+[0], [0]+masses)]
                variance = sum(p*(1-p) for p in ps)
                assert max(abs(x-y) for x, y in zip(masses, masses[1:]))*variance <= 1
                checked += 1
    return checked


def one_bit():
    # Symmetric mixture on OR. Verify all Hamming layers and both resource bounds.
    checked = 0
    for n in range(1, 40):
        for num in range(5):
            for miss in range(5-num):
                a, b = F(num, 5), F(miss, 5)
                z = n*(1-b/(1-a))
                low = int(z)
                high = low+int(z > low)
                for positives in range(n+1):
                    no = (1-a)*sum(weight*F(comb(n-positives, k), comb(n, k))
                                   for k, weight in [(low, 1-z+low), (high, z-low)])
                    if positives:
                        assert no <= b
                    else:
                        assert no == 1-a
                    checked += 1
                assert (1-a)*z == n*(1-a-b)
                assert high-1 < z <= high
    return checked


if __name__ == "__main__":
    print("Planted likelihoods on adaptive transcripts", planting())
    print("Modes and adjacent masses", adjacent())
    print("One-bit OR layers", one_bit())
