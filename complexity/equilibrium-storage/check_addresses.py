"""Support obstructions and all-address affine transitions in ES5–6."""
from fractions import Fraction as F
from itertools import combinations_with_replacement


def support():
    count = 0
    for d in range(2, 5):
        full = (1 << d)-1
        mandatory = {0} | {1 << i for i in range(d)}
        for w in range(d, d+3):
            for states in combinations_with_replacement(range(1 << d), w):
                count += 1
                if not mandatory.issubset(states):
                    # Either the empty game has no accessible state,
                    # or some singleton can't raise detection.
                    missing = min(mandatory.difference(states))
                    assert not any((j & missing) == j and (j or not missing)
                                   for j in states)
                    continue
                assert w >= d+1
                s = full
                for j in states:
                    if j.bit_count() > 1:
                        s &= ~(j & -j)
                assert s.bit_count() >= d-(w-d-1)
                assert all(j.bit_count() <= 1 for j in states if j & s == j)
                if w == d+1:
                    assert all(j.bit_count() <= 1 for j in states)
    print("ES5:", count, "unordered support tables")


def maps():
    count = 0
    for d in range(2, 9):
        for e in (F(1, 3), F(1, 10), F(1, 100)):
            eps = e*e/(8*d)
            b = 4*eps/(e*e)
            for s in range(1 << d):
                a = e*eps/2 if s >> (d-1) else 2*eps/e
                addr = [b*((s >> j) & 1) for j in range(d-1)]
                rows = [[1-sum(addr), 0, *addr], [a, 1-a]+[0]*(d-1)]
                assert all(sum(row) == 1 and min(row) >= 0 for row in rows)
                for j in range(d):
                    low, high = (row[1]+(row[2+j] if j < d-1 else row[0]*eps)
                                 for row in rows)
                    assert 0 <= low <= high <= 1
                    if s >> j & 1:
                        change = e*low+(1-e)*high-(1-e)
                    else:
                        change = e-((1-e)*low+e*high)
                    assert change >= e*e*eps/2
                    count += 1
    print("ES6:", count, "exact game/address/error transitions")


if __name__ == "__main__":
    support()
    maps()
