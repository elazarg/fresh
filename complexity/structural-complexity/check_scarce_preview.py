"""DT148–150. Compare the two-period allocation, threat and batch inequalities."""
from fractions import Fraction as F
from itertools import product
from math import sqrt


def allocation():
    # Normalize by L. Independently minimize the maximum early/late peak over
    # the fraction of revisions assigned early, by bisection on the fraction.
    checked = 0
    for num in range(1, 81):
        s = num/16
        for deficit in range(1, 100):
            u = deficit/100
            left, right = 0., 1.
            for _ in range(60):
                z = (left+right)/2
                early = 1+s*u/z
                late = s*(1-u)/(1-z)
                if early > late:
                    left = z
                else:
                    right = z
            p = (s+1+sqrt((s-1)**2+4*u*s))/2
            assert abs(p-early) < 1e-9 and abs(p-late) < 1e-9
            checked += 1
    return checked


def batching():
    # Two banks with simultaneous fractional charges, scaled by two.
    # Check every history for every cut. Retain all distinct
    # states, including every distinct total and triggering time.
    A, B, V = 6, 9, 2
    checked = 0
    for cut in range(12):
        # -1 means the bank has left its initial stage.
        states = {((0, 0), 0, 0, 0, 0, 0)}
        for tick in range(1, 13):
            after = set()
            for coords, total, early, n, late, last in states:
                for inc in product(*(range(3) if x >= 0 else (0,) for x in coords)):
                    z = [x+b for x, b in zip(coords, inc)]
                    x = total+sum(inc)
                    e, m, h, keep = early, n, late, last
                    if tick <= cut:
                        if max(z) >= A:
                            assert 2*(tick-last) >= A-V
                            keep = tick
                            e += sum(v for v in z if v >= V)
                            m += 1
                            z = [-1 if v >= V else v for v in z]
                        if tick == cut:
                            z = [-1 if v >= V else v for v in z]
                    else:
                        h += sum(v >= B for v in z)
                        z = [-1 if v >= B else v for v in z]
                    assert m*A <= e and m*(A-V) <= min(e, 2*cut)
                    assert h*B <= x-e
                    if tick >= cut:
                        y = min(e, 2*cut)
                        assert (m+h)*(A-V)*B <= y*B+(x-y)*(A-V)
                    after.add((tuple(z), x, e, m, h, keep))
            states = after
            checked += len(states)
    return checked


def threat():
    # All histories of paid and blind ticks. Starting with fresh reference
    # on 8 banks, any three blind ticks force three extra loads on a survivor.
    checked = 0
    for mask in product((0, 1), repeat=10):
        if sum(mask) > 7:
            continue
        survivors = list(range(8))
        spent = set()
        loads = [0]*8
        for t, paid in enumerate(mask):
            if paid or len(survivors) == 1:
                continue
            weights = [(7*j+3*t) % 11+1 for j in range(8)]
            ordered = sorted(survivors, key=lambda j: weights[j])
            winners, donors = ordered[::2], ordered[1::2]
            assert sum(weights[j] for j in winners) <= sum(weights[j] for j in donors)
            assert not spent.intersection(ordered)
            spent.update(donors)
            for j in winners:
                loads[j] += 1
            survivors = winners
        assert len(survivors) == 1 and loads[survivors[0]] == 3
        checked += 1
    return checked


def early_promotion():
    # Delayed low-to-high split on banks that overshoot the promotion
    # threshold by arbitrary factors. Check the two budget charges.
    checked = 0
    for delta in (F(1, 5), F(1, 10)):
        for ratio in (1, 2, 5, 100, 10000):
            for total in (120, 300, 700):
                low = F(total)*ratio
                high = low*delta/2
                assert low-(1-delta)*low == high+delta*low/2
                assert high >= total*delta/2
                checked += 1
    return checked


if __name__ == "__main__":
    print("Continuous allocation comparisons", allocation())
    print("Batch histories after identical states are merged", batching())
    print("Blind continuations", threat())
    print("Promotion budget splits", early_promotion())
