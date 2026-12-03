"""Check inverse-channel pairing bounds for rational disjoint source laws."""

from fractions import Fraction
from random import Random


def posterior_scores(source, channel, n):
    scores = []
    for y in range(1 << n):
        weights = [prior * channel[(x ^ y).bit_count()] for x, prior in enumerate(source)]
        total = sum(weights)
        scores.append([
            sum(weight for x, weight in enumerate(weights) if not ((x ^ y) & (1 << i))) / total
            for i in range(n)
        ])
    return scores


def check_pair(left, right, n, a):
    e = (1 - a) / 2
    q = 1 - e
    channel = [e**k * q**(n - k) for k in range(n + 1)]
    scores = [posterior_scores(source, channel, n) for source in (left, right)]
    delta = max(abs(l - r) for ls, rs in zip(*scores) for l, r in zip(ls, rs))
    d = 4 * a * delta / (1 - a**2)
    b_squared = d**2 / (4 + d**2)
    parity_bound = (1 - a**2) * a**(n - 1) / (1 - a**(2 * n))

    for source in (left, right):
        e_twice = 2 * e * q
        two_step = [e_twice**k * (1 - e_twice)**(n - k) for k in range(n + 1)]
        for x, mass in enumerate(source):
            if mass:
                smoothed = sum(prior * two_step[(x ^ z).bit_count()]
                               for z, prior in enumerate(source))
                assert (a**n * mass)**2 <= b_squared * smoothed**2

    parity_classes = [
        {x.bit_count() % 2 for x, mass in enumerate(source) if mass}
        for source in (left, right)
    ]
    complementary = parity_classes in [[{0}, {1}], [{1}, {0}]]
    if n <= 2 or complementary or a <= Fraction(1, 16 * n**2):
        assert delta >= parity_bound
    if complementary and delta == parity_bound:
        assert all(set(source) == {0, Fraction(1, 2**(n - 1))} for source in (left, right))
    return delta, parity_bound


def normalized(weights):
    return [Fraction(weight, sum(weights)) for weight in weights]


def verify():
    rng = Random(172)
    pairs = 0
    for n in range(1, 5):
        words = range(1 << n)
        even = {x for x in words if x.bit_count() % 2 == 0}
        all_words = set(words)
        for a in (Fraction(1, 16 * n**2), Fraction(1, 4), Fraction(3, 4), Fraction(19, 20)):
            uniform = [normalized([int(x in support) for x in words])
                       for support in (even, all_words - even)]
            delta, parity_bound = check_pair(*uniform, n, a)
            assert delta == parity_bound
            partitions = [even]
            if n <= 2:
                partitions.extend({x for x in words if mask & (1 << x)}
                                  for mask in range(1, (1 << len(words)) - 1))
            else:
                partitions.extend(set(rng.sample(words, rng.randrange(1, len(words))))
                                  for _ in range(16))
            for subset in partitions:
                for _ in range(4):
                    sources = []
                    for support in (subset, all_words - subset):
                        weights = [rng.randrange(10) if x in support else 0 for x in words]
                        if not any(weights):
                            weights[min(support)] = 1
                        sources.append(normalized(weights))
                    check_pair(*sources, n, a)
                    pairs += 1
    print(f"Checked {pairs} rational disjoint pairs plus uniform parity on all sampled cubes.")


if __name__ == "__main__":
    verify()
