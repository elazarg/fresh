"""Check the inverse histogram theorem against direct capacity simulations."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product


def schedules(n, deposits=0, withdrawals=0, prefix=""):
    if withdrawals == n:
        yield prefix
    if deposits < n:
        yield from schedules(n, deposits+1, withdrawals, prefix+"U")
    if withdrawals < deposits:
        yield from schedules(n, deposits, withdrawals+1, prefix+"D")


def simulate(word, capacity):
    stock = accepted = 0
    levels = Counter()
    for step in word:
        if step == "U":
            if stock < capacity:
                stock += 1
                accepted += 1
        elif stock:
            stock -= 1
        levels[stock] += 1
    return accepted, tuple(levels[j] for j in range(max(levels)+1))


def lengths_from_curve(curve):
    differences = [v-u for u, v in zip(curve, curve[1:])] + [0]
    lengths = []
    for k, (count, following) in enumerate(zip(differences, differences[1:]), 1):
        assert count >= following
        lengths.extend([k] * (count - following))
    return lengths


def predicted_histograms(lengths):
    h = max(lengths)
    predictions = set()
    for shifts in product(*(range(h-l+1) for l in lengths)):
        counts = [0] * (h+1)
        for s, length in zip(shifts, lengths):
            for j in range(s, s+length):
                counts[j] += 1
                counts[j+1] += 1
        predictions.add(tuple(counts))
    return predictions


def check(n):
    groups = defaultdict(lambda: defaultdict(set))
    schedules_seen = 0
    for word in schedules(n):
        accepted, hist = simulate(word, n)
        assert accepted == n
        h = len(hist)-1
        measurements = [simulate(word, k) for k in range(1, h)] + [(n, hist)]
        small = [accepted for accepted, _ in measurements]
        curve = tuple([0] + small + [n] * (n-h))
        for k, (_, histogram) in enumerate(measurements, 1):
            groups[curve][k].add(histogram)
        schedules_seen += 1

    worst = Fraction(1)
    for curve, measurements in groups.items():
        lengths = lengths_from_curve(curve)
        assert sum(lengths) == n
        h = max(lengths)
        minimum_word = "".join("U"*l + "D"*l for l in lengths)
        maximum_word = "U"*h + "".join("D"*l + "U"*l for l in lengths[:-1]) + "D"*h
        for k, actual in measurements.items():
            clipped = [min(length, k) for length in lengths]
            idle_pairs = n - curve[k]
            predicted = set()
            for hist in predicted_histograms(clipped):
                counts = list(hist)
                counts[0] += idle_pairs
                counts[k] += idle_pairs
                predicted.add(tuple(counts))
            assert predicted == actual
            a, low_hist = simulate(minimum_word, k)
            b, high_hist = simulate(maximum_word, k)
            assert a == b == curve[k] and high_hist == low_hist[::-1]
            costs = [sum(j*count for j, count in enumerate(hist)) for hist in actual]
            minimum = sum(l * min(k,l) for l in lengths)
            assert min(costs) == minimum and max(costs) == 2*k*n-minimum
            if k == max(lengths):
                worst = max(worst, Fraction(max(costs), min(costs)))
    h = next(i for i in range(1, n+1) if i*(i+1) >= n)
    assert worst == Fraction(2*h*n, h*h+n-h)-1
    return schedules_seen, len(groups)


if __name__ == "__main__":
    census = [check(n) for n in range(1, 11)]
    print(f"Verified full histogram sets for {sum(s for s, _ in census)} schedules "
          f"in {sum(g for _, g in census)} throughput classes.")
    for word, cost in [("U"*10 + "D"*10 + "UD"*90, 190),
                       ("U"*9 + "UD"*90 + "U" + "D"*10, 1810)]:
        assert tuple(simulate(word, k)[0] for k in range(11)) == (0, *range(91, 101))
        _, hist = simulate(word, 100)
        assert sum(j*c for j, c in enumerate(hist)) == cost
    print("Same 100-deposit throughput curve; holding costs 190 and 1810.")
