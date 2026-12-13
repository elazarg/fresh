"""Sharp high-degree gap construction and symmetric degree reduction."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from persistent import readout, tuned


def check_chain(k, cap, loss):
    p, gap = tuned(k, cap, loss)
    assert p == tuple(zip(*p))
    assert all(min(row) > 0 and sum(row) == 1 for row in p)
    tv = max(sum(abs(x-y) for x, y in zip(a, b))/2 for a, b in combinations(p, 2))
    assert tv < cap
    assert (1-loss)*cap**k < gap <= tv**k
    if k <= 4:
        scale = lcm(*(x.denominator for row in p for x in row))
        matrix = np.array([[int(x*scale) for x in row] for row in p], dtype=object)
        bits = [readout(w) for w in product(range(8), repeat=k)]
        f = np.array(bits, dtype=object).reshape((8,)*k)
        values = f
        for _ in range(k):
            values = np.tensordot(matrix, values, axes=(1, -1))
        assert np.all((2*values-scale**k)*gap.denominator ==
                      scale**k * gap.numerator * (2*f-1))
    return gap / cap**k


def minimum_degree(k, alphabet):
    # Each input letter other than the last contributes one indicator.
    # By exchangeability there is one coefficient for each multi-index.
    points = [a for a in product(range(k+1), repeat=alphabet-1) if sum(a) <= k]
    size = len(points)
    assert size <= 16
    differences = np.zeros((size, size), dtype=np.int64)
    for i, a in enumerate(points):
        for j, b in enumerate(points):
            if all(t <= s for s, t in zip(a, b)):
                val = (-1)**(sum(a)-sum(b))
                for s, t in zip(a, b):
                    val *= comb(s, t)
                differences[i, j] = val
    # Fix zero at the constant last-letter word to identify complements.
    laws = np.arange(1, 1 << (size-1))[:, None]
    tables = (laws << 1) >> np.arange(size) & 1
    nonzero = tables @ differences.T != 0
    degrees = (nonzero * np.array(list(map(sum, points)))).max(axis=1)
    return int(degrees.min()), len(tables)


def degree_test():
    delta = 0
    count = 0
    for k in range(1, 16):
        b, _ = minimum_degree(k, 2)
        p = max(n for n in range(2, k+2) if all(n % j for j in range(2, n)))
        assert p-1 <= b <= k
        delta = max(delta, k-b)
        for alphabet in (3, 4, 5):
            if comb(k+alphabet-1, k) > 16:
                continue
            degree, size = minimum_degree(k, alphabet)
            assert k-delta <= degree <= b
            count += size
    print("Symmetric degree bound passed on", count, "nonbinary-alphabet tables up to complement.")


if __name__ == "__main__":
    for k in (1, 2, 3, 4, 12, 100):
        for cap in (F(1, 10), F(1, 2), F(99, 100)):
            ratio = check_chain(k, cap, F(1, 100))
            if k == 100 and cap == F(1, 2):
                print("100 copies, TV cap 1/2, fraction of bound:", float(ratio))
    degree_test()
