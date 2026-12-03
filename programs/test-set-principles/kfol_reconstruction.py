"""kfol_reconstruction.py -- the owned-choice pair test as a RECONSTRUCTION formula (NOTES.md section 3.3).

Claim checked: for every term function f of the owned-choice algebra (with constants and role
permutations) and every valuation (S_1..S_n),

        f(S_1..S_n) = union of f(P_1..P_n) over  P_i = S_i if |S_i| <= 2, else P_i a pair inside S_i.

So the value at any point is a fixed function (a union) of the values at pair/singleton points:
the evaluation at (S_i) factors through the restriction to the test set.  Checked for all unary
term functions (K = 3 and K = 4) and for all binary terms up to a size bound (K = 3).

    python kfol_reconstruction.py        (about a minute)
"""
import itertools
import numpy as np
from ta import free_algebra, terms_by_size, TooBig
from algebras import kfol


def shrinkings(S):
    """S is a bitmask; the pairs inside S if |S| > 2, else S itself."""
    bits = [i for i in range(S.bit_length()) if (S >> i) & 1]
    if len(bits) <= 2:
        return [S]
    return [(1 << i) | (1 << j) for i, j in itertools.combinations(bits, 2)]


def check(A, F, n, what):
    N = A.n
    bad = 0
    big = 0
    for pt in itertools.product(range(N), repeat=n):
        if all(bin(x + 1).count("1") <= 2 for x in pt):
            continue
        big += 1
        col = 0
        for x in pt:
            col = col * N + x
        acc = np.zeros(len(F), dtype=np.int64)
        for sh in itertools.product(*[shrinkings(x + 1) for x in pt]):
            c = 0
            for s in sh:
                c = c * N + (s - 1)
            acc |= F[:, c].astype(np.int64) + 1
        bad += int(((F[:, col].astype(np.int64) + 1) != acc).sum())
    print(f"  {A.name}, {what}: {len(F)} functions x {big} non-test points: union formula fails {bad} times")
    assert bad == 0


if __name__ == "__main__":
    for K, perms in [(3, False), (3, True), (4, False), (4, True)]:
        A = kfol(K, perms=perms, consts=True)
        try:
            F = free_algebra(A, 1, cap=60000 if K == 4 else 20000)
            check(A, F, 1, "all unary term functions")
        except TooBig as e:
            print("  ", e)
    A = kfol(3, perms=True, consts=True)
    lv = terms_by_size(A, 2, 4, cap=30000)
    check(A, np.concatenate(lv), 2, "binary terms of size <= 4")
    import ta
    print(f"  hash collisions met (resolved by exact comparison of rows): {ta.FuncSet.TOTAL_COLLISIONS}")
