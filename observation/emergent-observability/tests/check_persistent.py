"""Exact cross-checks for the eight-state onset construction."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from persistent import LETTERS, assignment, chain, modes, onset, readout


def direct(m):
    """Evaluate P^tensor m f on every starting word, with integer arithmetic."""
    p = chain(m)
    scale = lcm(*(x.denominator for row in p for x in row))
    mat = np.array([[int(scale*x) for x in row] for row in p], dtype=object)
    truth = [readout(w) for w in product(range(8), repeat=m)]
    assert sum(truth)*2 == 8**m
    signs = np.array([2*b-1 for b in truth], dtype=object).reshape((8,)*m)
    values = signs
    for _ in range(m):
        values = np.tensordot(mat, values, axes=(1, -1))
    beta = F(2*m+1, 2*m+2)**(m % 2) / 67**m
    assert np.all(values * beta.denominator == signs * (scale**m * beta.numerator))
    print(f"m={m}, all {8**m} starting words, gap {beta}")


def spectrum(m):
    p = chain(m)
    assert all(sum(row) == 1 and min(row) >= F(1, 16) for row in p)
    assert p == tuple(zip(*p))
    basis = list(modes(m))
    assert len(basis) == 8
    for i, (_, eigenvalue, v) in enumerate(basis):
        assert F(1, 134 if m.denominator == 1 else 160) <= eigenvalue <= (1 if i == 0 else F(1, 16))
        assert all(sum(x*y for x, y in zip(row, v)) == eigenvalue*z for row, z in zip(p, v))
        assert all(sum(a*b for a, b in zip(v, w)) == 0 for _, _, w in basis[:i])
        assert sum(x*x for x in v) in (8, 584, 292, 4)
    for _, _, v in basis[3:]:
        for xy in (-1, 1):
            assert sum(v[i] for i, (tag, x, y) in enumerate(LETTERS)
                       if tag == "A" and x*y == xy) == 0


def common_costs(m, d, unit=1):
    # Independent dynamic programming over all counts of B. No threshold formula.
    by_b = [{0}]
    for length in range(1, d+1):
        new = [{s+c for s in choices for c in (0, unit)} for choices in by_b]
        new.append({s+c for s in by_b[-1] for c in (-unit, -2*unit, m)})
        by_b = new
    return set.intersection(*by_b)


def patterns(m):
    data = {name: (lam, v) for name, lam, v in modes(m)}
    for tags in product("AB", repeat=m):
        factors = assignment(tags)
        assert prod(data[name][0] for name in factors) == F(2*m+1, 2*m+2)**(m % 2) / 67**m
        for tag, name in zip(tags, factors):
            assert all(abs(a) == (t == tag) for a, (t, _, _) in zip(data[name][1], LETTERS))


def separated():
    params = {F(a, b) for b in range(2, 9) for a in range(b+1, 3*b) if a != 2*b}
    for t in sorted(params):
        spectrum(t)
        data = {name: lam for name, lam, _ in modes(t)}
        assert len(set(data.values())) == 8
        d = onset(t)
        a, b = t.as_integer_ratio()
        for r in range(d+1):
            tags = "B"*r + "A"*(d-r)
            factors = assignment(tags, t)
            assert "".join(name[0] for name in factors) == tags
            assert prod(data[name] for name in factors) == F(1, 67**d)
        if b <= 4:
            assert all(not common_costs(a, k, b) for k in range(1, d))
            assert 0 in common_costs(a, d, b)
    print(f"Separated spectrum: {len(params)} nonintegral parameters passed.")


if __name__ == "__main__":
    separated()
    for m in range(1, 6):
        direct(m)
    for m in range(1, 11):
        patterns(m)
    for m in range(1, 23):
        spectrum(m)
        for d in range(1, m):
            assert not common_costs(m, d)
        assert m % 2 in common_costs(m, m)
    for m in (50, 101):
        spectrum(m)
    print("Eight-state spectra, tag patterns and common costs passed.")
