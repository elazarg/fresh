"""Exact transfer polynomials, reconstruction from A, and ambiguity certificates."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod


def add_scaled(a, b, scale, delay=0):
    out = defaultdict(F, a)
    for time, value in b.items():
        out[time + delay] += scale * value
    return {time: v for time, v in out.items() if v}


def column(r, delays):
    """Transfer column omitting its common positive flux normalization."""
    a, b = {0: F(1)}, {0: r[-1]}
    for ri, delay in reversed(list(zip(r, delays))):
        a, b = add_scaled(a, b, ri, delay), add_scaled({k: ri*v for k, v in a.items()}, b, 1, delay)
    return a, b


def autocorrelation(p):
    result = defaultdict(F)
    for i, v in p.items():
        for j, w in p.items():
            result[i-j] += v*w
    return dict(result)


def check_recovery(r, delays):
    a, b = column(r, delays)
    energy = add_scaled(autocorrelation(a), autocorrelation(b), -1)
    assert energy == {0: prod(1-ri*ri for ri in r)}
    explained = {0}
    gaps = []
    while unexplained := a.keys() - explained:
        gap = min(unexplained)
        gaps.append(gap)
        explained |= {t + gap for t in explained}
    assert sorted(delays) == gaps
    adjacent = defaultdict(list)
    magnitude_sq = {}
    for i, j in combinations(gaps, 2):
        ratio = a[i+j] / (a[i]*a[j])
        if ratio != 1:
            assert ratio > 1
            adjacent[i].append(j)
            adjacent[j].append(i)
            magnitude_sq[frozenset((i, j))] = 1/ratio
    end = next(j for j in gaps if len(adjacent[j]) == 1)
    order = [end]
    while len(order) < len(gaps):
        nxt, = set(adjacent[order[-1]]) - set(order)
        order.append(nxt)
    assert order in (list(delays), list(reversed(delays)))
    contrasts = r if order == list(delays) else r[::-1]
    for j, gap in enumerate(order):
        assert a[gap] == contrasts[j] * contrasts[j+1]
        if j:
            assert magnitude_sq[frozenset(order[j-1:j+1])] == contrasts[j]**2


def check_example():
    a = [F(1, 20), F(50, 203), F(3, 10)]
    b = [F(1, 10), F(10, 29), F(3, 20)]
    den, num = column(a, [1, 1])
    other_den, other_num = column(b, [1, 1])
    assert den == other_den == {0: 1, 1: F(5, 58), 2: F(3, 200)}
    assert num != other_num and autocorrelation(num) == autocorrelation(other_num)
    for r in (a, b):
        check_recovery(r, [1000, 1001])
    den1, _ = column(a, [1000, 1001])
    den2, _ = column(b, [1000, 1001])
    assert autocorrelation(den1) != autocorrelation(den2)


def check_equal_delay():
    # Directly multiply either orientation of each root factor.
    family = set()
    target = None
    for bits in product((False, True), repeat=6):
        p = {0: F(1)}
        for t, flip in enumerate(bits, start=2):
            left, right = (t, 1) if flip else (1, t)
            p = add_scaled({k: left*v for k, v in p.items()}, p, right, 1)
        ac = autocorrelation(p)
        target = ac if target is None else target
        assert ac == target
        family.add(tuple(p[k] for k in range(len(p))))
    assert len(family) == 64


if __name__ == "__main__":
    for delays in permutations((1, 2, 4, 8)):
        for signs in product((-1, 1), repeat=5):
            r = [F(sign, i+2) for i, sign in enumerate(signs)]
            check_recovery(r, delays)
    check_example()
    check_equal_delay()
    print("768 signed five-interface orders, equal-delay pair, detuning and 64 root flips verified.")
