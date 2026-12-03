"""Exact blind identification of a binary Markov source with state-dependent readout errors."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def sqrt_fraction(q):
    root = F(isqrt(q.numerator), isqrt(q.denominator))
    assert root * root == q
    return root


def observations(occupancy, persistence, means):
    """Sum over hidden paths, weighting by the probability both pairs are kept."""
    def hidden_paths(gaps):
        for states in product((0, 1), repeat=len(gaps) + 1):
            mass = occupancy[states[0]]
            for i, gap in enumerate(gaps):
                x = persistence ** gap
                mass *= (1 - x) * occupancy[states[i + 1]] + x * (states[i] == states[i + 1])
            yield states, mass

    def keep(i, j):
        return (1 - means[i] * means[j]) / 2

    singles = [sum(mass * keep(i, j) for (i, j), mass in hidden_paths((lag,)))
               for lag in (1, 2, 3)]
    doubles = [sum(mass * keep(i, j) * keep(k, l)
                   for (i, j, k, l), mass in hidden_paths((lag, 1, lag)))
               for lag in (1, 2)]
    return singles, doubles


def reconstruct(singles, doubles):
    correlations = [1 - 2 * q for q in singles]
    c1, c2, c3 = correlations
    x = (c2 - c3) / (c1 - c2)
    v = (c1 - c2) / (x * (1 - x))
    m = sqrt_fraction(c1 - v * x)  # Choose a visible label orientation.
    a, b = (4 * (joint - keep ** 2) / (v * x) for joint, keep in zip(doubles, singles))
    if m:
        u, t = 1 / x, 1 / x ** 2
        w = (a * u ** 2 - b * t ** 2 - m ** 2 * (u ** 2 - t ** 2)) / (2 * m * (u - t))
    else:
        w = sqrt_fraction(a) / x
    delta = w - m
    width = sqrt_fraction(delta * delta + 4 * v)
    low, high = (delta - width) / 2, (delta + width) / 2
    return x, [(m + low, high / width), (m + high, -low / width)]


def canonical(labeled):
    return min(sorted(labeled), sorted((-g, p) for g, p in labeled))


def main():
    total = 0
    levels = [F(j, 4) for j in range(-4, 5)]
    for x, p, means in product((F(1, 5), F(1, 2), F(3, 4)),
                               (F(1, 4), F(1, 3), F(1, 2), F(2, 3), F(3, 4)),
                               combinations(levels, 2)):
        occupancy = (1 - p, p)
        singles, doubles = observations(occupancy, x, means)
        recovered_x, recovered_labels = reconstruct(singles, doubles)
        assert x == recovered_x
        assert canonical(list(zip(means, occupancy))) == canonical(recovered_labels)
        total += 1
    print(f'{total} exact five-counter reconstructions including balanced and noisy readouts.')


if __name__ == '__main__':
    main()
