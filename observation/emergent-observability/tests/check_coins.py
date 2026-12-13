"""Check the rank, laws and readouts by direct exact tensor contraction."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
from pathlib import Path
import sys

import numpy as np
from sympy import Matrix, eye

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from coins import attainable, chains, dyadic_readout


def check_chain(rows, p):
    n = len(rows)
    assert all(min(r) > 0 and sum(r) == 1 for r in rows)
    if F(1, 4) <= p <= F(3, 4):
        assert min(map(min, rows)) >= F(1, 32)
    mat = Matrix(rows)
    assert mat.rank() == 2 and mat.trace() == 1 + F(1, 24)
    v, = (mat - eye(n)/24).nullspace()
    assert len(set(v)) == 3


def check_readout(rows, p, k):
    n = len(rows)
    scale = lcm(*(x.denominator for r in rows for x in r))
    matrix = np.array([[int(x*scale) for x in r] for r in rows], dtype=object)
    table = [dyadic_readout(w, p, n == 5) for w in product(range(n), repeat=k)]
    a = np.array(table, dtype=object).reshape((n,)*k)
    for _ in range(k):
        a = np.tensordot(matrix, a, axes=(1, -1))
    assert np.all(a == int(p*scale**k)) and (p*scale**k).denominator == 1


def dyadic_laws():
    for k in range(1, 8):
        d = 2**k
        for h in range(1, d, 2):
            p = F(h, d)
            four, five, pi = chains(p)
            assert all(pi[i]*five[i][j] == pi[j]*five[j][i]
                       for i, j in product(range(5), repeat=2))
            for rows in (four, five):
                check_chain(rows, p)
                if k <= 4 or (k <= 6 and h == d//2-1):
                    check_readout(rows, p, k)
            # Testing the whole grid includes every smaller dyadic denominator.
            assert {t for j in range(1, d) if attainable((-h, d), t := F(j, d))} == {p, 1-p}
    print("Both families: rank, spectrum, balance and dyadic tests through denominator 128.")


def other_parameters():
    for b in range(2, 25):
        for a in range(1, b):
            p = F(a, b)
            assert attainable((-p.numerator, p.denominator)) == (p.denominator % 2 == 0)
    assert attainable((-1, 0, 2), F(1, 2))
    assert not attainable((-1, 1, 1))
    assert not attainable((-1, 0, 2), F(1, 3))
    # At 1/6, endpoint modulus five forbids a fair bit at any power.
    assert not attainable((-1, 6), F(1, 2))
    # 5/8 works on three letters. Check each possible number of biased flips.
    for count in range(4):
        options = {0}
        for weights in product(*([(1, 5)]*count + [(1, 1)]*(3-count))):
            options |= {s + prod(weights) for s in options}
        assert 5 * 3**count in options
    assert attainable((-1, 6), F(5, 8))
    print("Rational parity test and algebraic endpoint examples passed.")


if __name__ == '__main__':
    dyadic_laws()
    other_parameters()
