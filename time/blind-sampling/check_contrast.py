"""BS9. Integer certificates and direct evaluations at two positive floors."""
from itertools import product

import mpmath as mp
import numpy as np

M = np.array([
    [-50, 0, 0, 15, 0, 0, 15, 20],
    [15, -50, 0, 16, 0, 15, 4, 0],
    [20, 15, -50, 0, 15, 0, 0, 0],
    [0, 4, 15, -50, 16, 0, 0, 15],
    [15, 0, 0, 4, -50, 15, 16, 0],
    [0, 0, 20, 15, 0, -50, 15, 0],
    [0, 16, 15, 0, 4, 0, -50, 15],
    [0, 15, 0, 0, 15, 20, 0, -50],
])
A, B, C = np.array(list(product((-1, 1), repeat=3))).T


def check_integers():
    assert not np.any(M.sum(axis=0)) and not np.any(M.sum(axis=1))
    assert np.min(M+50*np.eye(8, dtype=int)) == 0
    pairs = [(A+C, -B*(A+C)), (-A*B*(A+C), A*B*(A-C)), (B*(A-C), C-A)]
    basis = np.column_stack([v for pair in pairs for v in pair] + [A*C, A*A])
    assert np.array_equal(basis.T@basis, np.diag([16]*6 + [8, 8]))
    for (p, q), (d, j) in zip(pairs, ((50, 20), (70, 30), (50, 12))):
        assert np.array_equal(M@p, -d*p-j*q)
        assert np.array_equal(M@q, j*p-d*q)
    assert np.array_equal(M@(A*C), -60*A*C)
    for j in range(2):
        assert np.array_equal(A*pairs[j][1], pairs[j+1][0])
    assert np.array_equal(pairs[0][0] - pairs[-1][1], 2*A)
    assert np.array_equal(pairs[0][0] + pairs[-1][1], 2*C)
    times = [t for t in range(60) if any(t % p == 0 for p in (15, 10, 6))]
    assert min(b-a for a, b in zip(times, times[3:])) == 8
    assert all(t in times for t in (10, 12, 15, 18))
    print("BS9: integer eigenspaces, sign swaps and minimum pooled span verified")


def check_contrast():
    with mp.workdps(80):
        f = mp.diag(A.tolist())
        ones = mp.ones(8, 1)
        base = mp.pi/60 * mp.matrix(M.tolist())
        for r in (mp.mpf(0), mp.mpf("0.001"), mp.mpf("0.1")):
            q = base + r*(mp.ones(8)-8*mp.eye(8))
            g, h = mp.expm(2*q), mp.expm(3*q)
            diff = (ones.T * f * (g*f*h*f*h - h*f*h*f*g) * f * ones)[0]/8
            exact = mp.sqrt(3)/2*mp.sin(3*mp.pi/5)*mp.exp(-23*mp.pi/3-64*r)
            assert abs(abs(diff)/exact-1) < mp.mpf("1e-52")
            print(f"BS9: r={r}, absolute fourth moment difference {mp.nstr(abs(diff),14)}")


if __name__ == "__main__":
    check_integers()
    check_contrast()
