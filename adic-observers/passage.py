"""Compare independent-row homomorphism counts with first-passage laws."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, prod

from verify import rows


def order_exponent(p, height, value):
    power = 0
    while value:
        value = (p * value) % (p**height)
        power += 1
    return power


def orders(p, heights, vector):
    return tuple(max(order_exponent(p, h, x) for h, x in zip(heights, vector) if h == v)
                 for v in sorted(set(heights)))


@lru_cache(maxsize=None)
def direct_row(p, source, vector, height):
    outcomes = Counter(sum(a*x for a, x in zip(row, vector)) % (p**height)
                       for row in rows(p, source, height))
    total = sum(outcomes.values())
    return tuple((y, Fraction(n, total)) for y, n in outcomes.items())


def direct_step(p, source, target, distribution):
    result = Counter()
    for vector, mass in distribution.items():
        possible = [direct_row(p, source, vector, v) for v in target]
        for outputs in product(*possible):
            point, probabilities = zip(*outputs)
            result[point] += mass * prod(probabilities)
    return result


def toll_step(p, source, target, distribution):
    result = Counter()
    for record, mass in distribution.items():
        possible = []
        for v in sorted(set(target)):
            best = max(0, max(r-max(0, u-v) for u, r in zip(sorted(set(source)), record)))
            q = Fraction(1, p**target.count(v))
            outcomes = [(0, q**best)]
            outcomes.extend((r, (1-q)*q**(best-r)) for r in range(1, best+1))
            possible.append(outcomes)
        for outputs in product(*possible):
            point, probabilities = zip(*outputs)
            result[point] += mass * prod(probabilities)
    return result


def compare(p, layers, start):
    actual = {start: Fraction(1)}
    predicted = {orders(p, layers[0], start): Fraction(1)}
    for source, target in zip(layers, layers[1:]):
        actual = direct_step(p, source, target, actual)
        predicted = toll_step(p, source, target, predicted)
        collapsed = Counter()
        for vector, mass in actual.items():
            collapsed[orders(p, target, vector)] += mass
        assert predicted == collapsed and sum(predicted.values()) == 1


def lifetime_prefix(p, target, u, bound):
    probabilities = [Fraction(1)] + [Fraction(0)] * bound
    for height in sorted({h for h in target if h >= u}):
        failure = Fraction(1, p**target.count(height))
        probabilities = [sum(probabilities[t-k] * failure * (1-failure)**k
                             for k in range(t+1)) for t in range(bound+1)]
    return probabilities


def main():
    for p in (2, 3):
        for start in ((0, 0), (0, 1), (1, 1), (1, p), (1, p*p)):
            compare(p, ((1,3), (1,2,2), (2,3), (1,2)), start)
    print("Mixed-height order-vector laws agree at all 30 intermediate stages.")
    for group in ((1, 2), (1, 1, 2, 2), (1, 3, 3), (2, 3)):
        for u in range(1, max(group)+2):
            law = {(2**(u-1),): Fraction(1)}
            source = (u,)
            extinction = lifetime_prefix(2, group, u, 8)
            last_alive = Fraction(1)
            for time in range(9):
                law = direct_step(2, source, group, law)
                source = group
                alive = 1 - law[(0,) * len(group)]
                assert last_alive - alive == extinction[time]
                last_alive = alive
    print("Exact lifetime masses at times 0 through 8 match on 14 group/probe combinations.")
    for t in (1, 2, 4, 8):
        survival = 1-sum(lifetime_prefix(2, (1,2,3), 1, t-1))
        assert survival == Fraction(sum(comb(t+2,k) for k in range(3)), 2**(t+2))
        print(f"C2 + C4 + C8: survives {t} rounds with probability {survival}")


if __name__ == "__main__":
    main()
