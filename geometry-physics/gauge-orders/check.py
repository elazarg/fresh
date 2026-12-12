"""Exact tests of the cubic family, independent of any 3-manifold software."""

from functools import cache
from itertools import product
from random import Random

import numpy as np
from flint import nmod_mat, nmod_poly

P = 3
F = nmod_poly([1, -1, 0, 1], P)  # t^3 - t + 1, no root in F_3
M = F.degree()


def rank(a):
    return nmod_mat((a % P).tolist(), P).rank()


@cache
def block(k):
    """Multiplication by t mod f^k, on column vectors."""
    poly = F**k
    d = poly.degree()
    c = np.eye(d, k=-1, dtype=int)
    c[:, -1] = [-int(poly[i]) for i in range(d)]
    return c % P


def alt(c):
    z = np.zeros_like(c)
    return np.block([[z, c], [-c.T, z]])


def witness(k):
    c = block(k)
    n = 3 + 2 * len(c)
    t = np.zeros((n, n, n), dtype=int)
    t[0, 1, 2] = 1
    t[0, 2, 1] = -1
    t[0, 3:, 3:] = alt(np.eye(len(c), dtype=int))
    t[1, 3:, 3:] = alt(c)
    return (t + t.transpose(1, 2, 0) + t.transpose(2, 0, 1)) % P


def blowup(a, b, j):
    c = block(j)
    return np.kron(a, np.eye(len(c), dtype=int)) + np.kron(b, c)


def h(parts, k):
    return sum(min(j, k) for j in parts)


def check_witness(k, bundle=True):
    """Compute the ranks directly over the prime field, without Smith reduction."""
    t = witness(k)
    if not bundle:
        keep = np.delete(np.arange(len(t)), 2)
        t = t[np.ix_(keep, keep, keep)]
    n = len(t)
    rng = Random(960 + k)
    exceptional = 0
    for coords in product(range(P), repeat=4):
        a0, a1, b0, b1 = coords
        # Predict the exceptional directions by a polynomial gcd test.
        a = nmod_poly([a0, a1], P)
        b = nmod_poly([b0, b1], P)
        hit = bool(b) and (-a**3 + a*b**2 + b**3) % F == 0
        exceptional += int(hit)
        cases = ('zero', 'central', 'dense') if bundle else ('zero', 'dense')
        for case in cases:
            u, v = np.zeros((2, n), dtype=int)
            u[:2], v[:2] = (a0, b0), (a1, b1)
            if case == 'central':
                v[2] = 1
            if case == 'dense':
                for x in (u, v):
                    x[2:] = rng.choices(range(P), k=n-2)
            a_mat, b_mat = u @ t.reshape(n, -1), v @ t.reshape(n, -1)
            a_mat, b_mat = a_mat.reshape(n, n), b_mat.reshape(n, n)
            generic = 2*M*k + 2*int(bundle) if any(coords) else {'zero': 0, 'central': 2, 'dense': 4}[case]
            for j in range(1, 5):
                actual = rank(blowup(a_mat, b_mat, j))
                expected = M * (j * generic - 2 * hit * min(j, k))
                if not bundle and hit and case == 'dense':
                    # The extra column can shorten the elementary divisor.
                    # A unit (generic-2)-minor survives in the X block.
                    assert expected <= actual <= M*j*generic
                    assert (M*j*generic-actual) % (2*M) == 0
                else:
                    assert actual == expected, (k, coords, case, j, actual, expected)
    assert exceptional == 6
    print(f'b1 = {n}: {81*len(cases)*4} block ranks verified, {exceptional} exceptional directions.')


def torus():
    """Direct T^3 count: choose all first halves and solve commutation for second halves."""
    c = block(1)
    d = len(c)
    direct = 0
    for flat in product(range(P), repeat=3*d):
        x = np.array(flat).reshape(3, d)
        constraints = np.zeros((6, 3, d), dtype=int)
        for i in range(3):
            j = (i+1) % 3
            constraints[i, j] = x[i]
            constraints[i, i] = -x[j]
        constraints[3:] = constraints[:3] @ c
        direct += P**(3*d - rank(constraints.reshape(6, 3*d)))
    # The six central coordinates are free. Compare to all 729 dual terms.
    fourier = 0
    for flat in product(range(P), repeat=6):
        a, b = (np.array([[0, z, -y], [-z, 0, x], [y, -x, 0]])
                for x, y, z in (flat[:3], flat[3:]))
        fourier += P**(6*d - rank(blowup(a, b, 1)))
    assert direct * P**6 == fourier
    print('Commuting triples, direct and dual:', fourier)


def trace(parts, k):
    """Evaluate the full sum using the proven orbit counts for the cubic."""
    d = M * sum(parts)
    n = 2*M*k + 3
    free = P**(2*n-4)
    counts = {(0, 0): 1, (2, 0): P**2-1, (4, 0): free-P**2,
              (n-1, 0): (P**4-1-6)*free, (n-1, k): 6*free}
    assert sum(counts.values()) == P**(2*n)
    mass = sum(c * P**(d*(2*n-r) + 2*M*h(parts, e)) for (r, e), c in counts.items())
    z, remainder = divmod(mass, P**(2*d+2))
    assert remainder == 0
    return z


def compile_row(row, bound):
    out = []
    for i, value in enumerate(row, 1):
        out.extend([i, i]*value + [i-1, i+1]*(bound-value))
    return sorted(filter(bool, out), reverse=True)


def rankings():
    low, high = trace([2], 1), trace([1, 1], 1)
    assert high - low == 4368 * 3**66
    print('Genus 4 traces:', low, high)
    rows = [(2, 0, 1), (1, 2, 0), (0, 1, 2)]
    base = compile_row([0]*3, 2)
    for row in rows:
        parts = compile_row(row, 2)
        assert sum(parts) == 24
        for k in range(1, 26):
            assert h(parts, k)-h(base, k) == (row[k-1] if k <= 3 else 0)
        print(row, 'from', parts)
    for k in (1, 2, 3):
        assert sorted(range(3), key=lambda i: trace(compile_row(rows[i], 2), k)) == sorted(
            range(3), key=lambda i: rows[i][k-1])


if __name__ == '__main__':
    torus()
    for index in (1, 2, 3):
        check_witness(index)
        check_witness(index, bundle=False)
    rankings()
