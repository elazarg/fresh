"""Exact checks for a one-slot weighted reservoir on signed inputs."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, prod


def replacement(weight, total):
    # Probability that a fresh uniform(0,1) is below this threshold.
    return min(Fraction(1), max(Fraction(0), Fraction(weight, total)))


def reservoir(weights):
    total = 0
    law = []
    for w in weights:
        total += w
        if total == 0:
            return None
        p = replacement(w, total)
        law = [x * (1-p) for x in law] + [p]
    return law


def cancellation(weights):
    total = 0
    masses = []
    for w in weights:
        old = total
        total += w
        if total == 0:
            return None
        if old == 0 or old * total < 0:
            masses = [Fraction(0)] * len(masses) + [Fraction(abs(total))]
        elif w * old >= 0:
            masses.append(Fraction(abs(w)))
        else:
            shrink = Fraction(total, old)
            masses = [shrink * a for a in masses] + [Fraction(0)]
        assert sum(masses) == abs(total)
    return [a / abs(total) for a in masses]


def paths(up, down):
    if up == down == 0:
        yield ()
    if up:
        for suffix in paths(up-1, down):
            yield (1,) + suffix
    if down > up:
        for suffix in paths(up, down-1):
            yield (-1,) + suffix


def levels(path):
    height = 0
    profile = []
    for step in path:
        if step == 1:
            if height == len(profile):
                profile.append(0)
            profile[height] += 1
        height += step
    return tuple(profile)


def survival(path, initial):
    p = Fraction(1)
    total = initial
    for w in path:
        total += w
        p *= 1 - replacement(w, total)
    return p


def check_dyck(n):
    parameters = tuple(range(1, 2*n+2))
    responses = {}
    counts = Counter()
    for path in paths(n, n):
        sequence = levels(path)
        actual = tuple(survival(path, m) for m in parameters)
        if sequence not in responses:
            expected = tuple(prod(Fraction(m+h, m+h+1)**u for h, u in enumerate(sequence))
                             for m in parameters)
            assert actual == expected
            responses[sequence] = actual
        assert responses[sequence] == actual
        counts[sequence] += 1
    assert len(set(responses.values())) == len(responses) == 2**(n-1)
    for sequence, multiplicity in counts.items():
        parents = (1,) + sequence[:-1]
        assert multiplicity == prod(comb(a+b-1, a-1) for a, b in zip(parents, sequence))
    for i, m in enumerate(parameters):
        answers = [r[i] for r in responses.values()]
        assert min(answers) == Fraction(m, m+1)**n
        assert max(answers) == Fraction(m, m+n)
    return sum(counts.values())


if __name__ == '__main__':
    signed = valid = 0
    for n in range(1, 7):
        for stream in product((-2, -1, 1, 2), repeat=n):
            observed = reservoir(stream)
            assert observed == cancellation(stream)
            signed += 1
            valid += observed is not None
    print(f"{signed:,} signed streams, {valid:,} admissible, exact record laws verified")
    total_paths = sum(check_dyck(n) for n in range(1, 9))
    print(f"{total_paths:,} Dyck paths, exact response classes, multiplicities and extrema verified")
