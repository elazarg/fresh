"""TM36–38. Exact serialized counter polynomials and deadline checks."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
from collections import defaultdict


def transition(m, x):
    if abs(x) == 2*m:
        return {x: F(1)}, {}
    return ({x: F(1, 2), x-1: F(1, 4), x+1: F(1, 4)},
            {x-1: F(-1, 4), x+1: F(1, 4)})


def expand(m, serial):
    # Keep the full monomial. Two slots at one step must never multiply.
    a = {(0, ()): F(1)}
    for t in range(m*m):
        b = defaultdict(F)
        for (x, term), prob in a.items():
            fair, signed = transition(m, x)
            for y, value in fair.items():
                b[y, term] += prob * value
            for y, value in signed.items():
                slot = (t, x if serial else 0)
                b[y, term+(slot,)] += prob * value
        a = b
    poly = defaultdict(F)
    for (x, term), prob in a.items():
        poly[term] += x*prob/(2*m)
    assert poly[()] == 0
    assert all(len(term) == len(set(t for t, x in term)) for term in poly)
    assert all(val >= 0 for term, val in poly.items() if len(term) == 1)
    return poly


def stream(m, means):
    row = {0: F(1)}
    for t in range(m*m):
        done = defaultdict(F)
        for x in range(-2*m, 2*m+1):
            mass = row.pop(x, F(0))
            fair, signed = transition(m, x)
            for y, value in fair.items():
                done[y] += mass * value
            for y, value in signed.items():
                done[y] += mass * value * means[t, x]
        assert not row and min(done.values()) >= 0 and sum(done.values()) == 1
        row = done
    return sum(x*p for x, p in row.items())/(2*m)


def gain(m):
    row = {0: F(1)}
    result = F(0)
    for _ in range(m*m):
        nxt = defaultdict(F)
        for x, mass in row.items():
            if abs(x) < 2*m:
                result += mass/(4*m)
            for y, val in transition(m, x)[0].items():
                nxt[y] += mass * val
        row = nxt
    return result


def main():
    m = 2
    poly = expand(m, True)
    merged = defaultdict(F)
    for term, val in poly.items():
        merged[tuple((t, 0) for t, x in term)] += val
    assert merged == expand(m, False)
    assert sum(v for term, v in poly.items() if len(term) == 1) == gain(m)
    for signs in product((-1, 1), repeat=m*m):
        means = {(t, x): F(signs[t]*(x+1), 2*m)
                 for t in range(m*m) for x in range(-2*m+1, 2*m)}
        predicted = F(0)
        for term, val in poly.items():
            for slot in term:
                val *= means[slot]
            predicted += val
        assert predicted == stream(m, means)
    for m in (2, 3, 4, 6, 16):
        assert 3*m <= 16*gain(m) <= 4*m
    print("TM36–37: exact counter expansions, 16 changing profiles and 5 gains")

    # Use perfect powers so that the ceiling in the cubic construction is exact.
    for k in range(9, 60):
        B = 1024**k
        a = 2**(2*k)
        q = B*a**k
        m = 6*a
        assert B**2*(4*m**3)**k <= q**3
        assert 3**k*B*m**k >= 16**k*q
        assert k <= 2*isqrt(q.bit_length())
    for j in range(1, 16):
        # a=j/16 and q=2^(16k); all powers integral
        k = (15+j)//j
        B, m = 2**(j*k), 2**(15-j)
        assert B**2*(4*m**3)**k <= 2**((48-j)*k)
        assert B*(2*m)**k == 2**(16*k) and m <= B
    print("TM38: 51 cubic and 15 subcubic allocations")


if __name__ == "__main__":
    main()
