"""Independent exhaustive check of the two genus-four traces via SL(2,27)."""
from collections import Counter
from itertools import product

import numpy as np
from flint import nmod_mat


C = np.array([[0, 0, -1], [1, 0, 1], [0, 1, 0]])
I = np.eye(3, dtype=int)
J = np.block([[C, I], [np.zeros_like(C), C]])


def moment(k):
    return np.trace(np.linalg.matrix_power(C, k)) % 3


# The two forms on E² come from Tr(det) and Tr(theta det).
OMEGA = [np.array([[moment(i+j+h) for j in range(3)] for i in range(3)]) for h in (0, 1)]


def contraction(w):
    a, b, c = w[:3]
    x, y = w[3:6], w[6:]
    mat = np.zeros((9, 9), dtype=int)
    mat[0, 1], mat[0, 2], mat[1, 2] = c, -b, a
    for i in range(2):
        mat[i, 3:6] = y @ OMEGA[i]
        mat[i, 6:] = -(x @ OMEGA[i])
    mat[3:6, 6:] = a*OMEGA[0] + b*OMEGA[1]
    return mat - mat.T


def rank(mat):
    return nmod_mat((mat % 3).tolist(), 3).rank()


def main():
    field = list(product(range(3), repeat=3))
    zero, one = field[0], (1, 0, 0)
    # Zero pair, 28 ratios including infinity, 26 nonzero determinant values.
    reps = [(zero+zero, zero+zero, 1), (zero+zero, one+zero, 728)]
    reps.extend((one+zero, d+zero, 728) for d in field)
    reps.extend((one+zero, zero+d, 27*728) for d in field if d != zero)
    assert len(reps) == 55 and sum(size for _, _, size in reps) == 27**4

    left = {a+x: np.kron(I, contraction(a+x)) for a in field for x in {r[0] for r in reps}}
    right = {a+y: np.kron(C, contraction(a+y)) for a in field for y in {r[1] for r in reps}}
    full_left = {u: np.kron(np.eye(6, dtype=int), contraction(u)) for u in left}
    full_right = {v: np.kron(J, contraction(v)) for v in right}
    hist = Counter()
    for a, b in product(field, repeat=2):
        for x, y, size in reps:
            u, v = a+x, b+y
            split = 2*rank(left[u] + right[v])
            nonsplit = rank(full_left[u] + full_right[v])
            hist[split, nonsplit] += size
    assert sum(hist.values()) == 3**18
    traces = []
    for col in (0, 1):
        trace, rem = divmod(sum(w*3**(108-rr[col]) for rr, w in hist.items()), 3**14)
        assert not rem
        traces.append(trace)
    assert traces == [706987663878650236093878794627037288349810401,
                      706987663743665257750539543830167924951995729]
    print(len(field)**2 * len(reps), 'orbits,', sum(hist.values()), 'terms', hist)
    print('Split and nonsplit traces:', traces)


if __name__ == '__main__':
    main()
