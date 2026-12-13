"""Exact examples for the two four-state obstructions."""
from itertools import combinations_with_replacement, permutations, product
from math import gcd

import numpy as np

H = np.array([[1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]], dtype=np.int64)


def reflection_frames():
    # Start with rotations on the three Hadamard axes via integral quaternions.
    checked = 0
    for a, b, c, d in product(range(5), repeat=4):
        if gcd(a, b, c, d) != 1:
            continue
        matrix = np.array([
            [a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)],
            [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)],
            [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]])
        vectors = H.T @ matrix
        vectors //= np.gcd.reduce(abs(vectors), axis=0)
        gram = vectors.T @ vectors
        assert np.array_equal(gram, np.diag(np.diag(gram)))
        assert np.all(vectors % 2)
        basis = (H @ vectors)//4
        assert np.all((basis % 2).sum(axis=0) == 1)
        assert np.all((basis % 2).sum(axis=1) == 1)
        for v, coeff in zip(vectors.T, basis.T):
            n = int(v @ v)//4
            assert n % 4 == 1
            axis = H[np.argmax(coeff % 2)]
            swap = (axis[:, None] == axis[None, :]).astype(int) - np.eye(4, dtype=int)
            scaled = (n + np.outer(v, v))//2 - n*np.eye(4, dtype=int)
            assert np.array_equal(scaled % 2, swap)
            assert np.array_equal(scaled @ scaled, n*n*np.eye(4, dtype=int))
        checked += 1
    print("Primitive integral frames checked:", checked)


def slice_types():
    rows = {tuple(row) for row in product((-1, 1), repeat=4) if sum(row) == 0}
    assert rows == {tuple(sign*h) for sign in (1, -1) for h in H}
    # Every balanced 4x4 sign array is a possible two-coordinate slice.
    arrays = 0
    for candidate in product(sorted(rows), repeat=4):
        f = np.array(candidate)
        if np.any(f.sum(axis=0)):
            continue
        gram = f @ f.T
        diag = H @ gram @ H.T
        assert np.array_equal(diag, np.diag(np.diag(diag)))
        assert len(set(diag.diagonal())) > 1
        arrays += 1
    assert arrays == 90


def latin_squares():
    # One accepted word per line at k=3. Check the variance identity as a
    # matrix identity in the four arbitrary diagonal entries.
    choices = list(permutations(range(4)))
    squares = 0
    for rows in product(choices, repeat=4):
        if any(len(set(col)) < 4 for col in zip(*rows)):
            continue
        counts = np.array([np.bincount([i, j, rows[i][j]], minlength=4)
                           for i, j in product(range(4), repeat=2)])
        centered = 4*counts-3
        assert np.array_equal(centered.T @ centered,
                              48*(4*np.eye(4, dtype=int)-1))
        squares += 1
    assert squares == 576
    print("90 balanced sign arrays and 576 Latin squares passed.")


def local_groups():
    sizes = [parts for length in (2, 3) for parts in combinations_with_replacement(range(2, 6), length)
             if sum(parts) < 8 and gcd(*parts) > 1]
    assert sizes == [(2, 2), (2, 4), (3, 3), (2, 2, 2)]
    for permutation in permutations(range(3)):
        centered = 3*np.eye(3, dtype=int)[list(permutation)] - 1
        assert np.array_equal(centered.T @ centered, 9*np.eye(3, dtype=int)-3)
    print("All small group sizes and six ternary permutation slices passed.")


if __name__ == "__main__":
    local_groups()
    slice_types()
    latin_squares()
    reflection_frames()
