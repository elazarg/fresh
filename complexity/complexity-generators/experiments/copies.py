"""What many independent copies cost, per copy.

`A x B` says the two parts are chosen independently.  Whether a demand on `A x B` costs the sum
(or product) of the costs of the parts is a separate fact about the demand.  Four cases:

  a  name [3]: a lone copy needs 2 answers, m copies together need ceil(m log2 3).  The gap is
     rounding and vanishes like 1/m, but only if one question may concern several copies at
     once.  With questions about one copy at a time the cost is exactly 2m (checked by search
     for m <= 3): gaining from copies needs steps that act across them.
  b  name of a coin with p = 0.9, on average: 1 answer for a lone copy, h(0.9) = 0.469 per copy
     for many.  The gap is a constant factor and comes from uneven weights.
  c  multiplying 2 x 2 matrices, cost = number of products: 8 for the definition, 7 for one copy
     done cleverly, and the products for 2^k x 2^k (k copies) grow like 2^(w k) with w < log2 7.
     The gap is in the exponent and comes from cancellation.  Checked here: the seven-product
     identity, as an identity between arrays; the three ranks of the array across its three
     2-against-1 splits, which every method must respect (4 each, so w >= 2).
  d  for comparison: name and visit of plain generators are exact, so nothing is gained there.

Run:  .venv/bin/python -B complexity/complexity-generators/experiments/copies.py      (about 2 s)
"""
import heapq
import itertools
import math

import numpy as np


def huffman_mean_length(probs):
    heap = [(p, i) for i, p in enumerate(probs)]
    heapq.heapify(heap)
    total, tick = 0.0, len(probs)
    while len(heap) > 1:
        a, _ = heapq.heappop(heap)
        b, _ = heapq.heappop(heap)
        total += a + b
        heapq.heappush(heap, (a + b, tick))
        tick += 1
    return total


def matmul_tensor(n):
    """T[(i,j), (j,k), (i,k)] = 1: the product C = A B of two n x n matrices as an array."""
    T = np.zeros((n * n, n * n, n * n), dtype=int)
    for i, j, k in itertools.product(range(n), repeat=3):
        T[i * n + j, j * n + k, i * n + k] = 1
    return T


def strassen_terms():
    # entries in the order 11, 12, 21, 22
    A = [[1, 0, 0, 1], [0, 0, 1, 1], [1, 0, 0, 0], [0, 0, 0, 1], [1, 1, 0, 0], [-1, 0, 1, 0], [0, 1, 0, -1]]
    B = [[1, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, -1], [-1, 0, 1, 0], [0, 0, 0, 1], [1, 1, 0, 0], [0, 0, 1, 1]]
    C = [[1, 0, 0, 1], [0, 0, 1, -1], [0, 1, 0, 1], [1, 0, 1, 0], [-1, 1, 0, 0], [0, 0, 0, 1], [1, 0, 0, 0]]
    return np.array(A), np.array(B), np.array(C)


if __name__ == "__main__":
    print("a  name [3], m copies named together: answers per copy")
    line = []
    for m in (1, 2, 3, 5, 12, 53, 1000):
        cost = math.ceil(m * math.log2(3) - 1e-12) / m
        assert math.log2(3) <= cost < math.log2(3) + 1 / m
        line.append(f"{m}: {cost:.4f}")
    print("     " + ",  ".join(line) + f",  limit log2 3 = {math.log2(3):.4f}")

    # questions confined to one copy: state = how many cases remain in each copy; a question
    # splits the cases of one copy in two; the answer least favourable to us is given
    from functools import lru_cache

    @lru_cache(None)
    def depth(state):
        if all(c == 1 for c in state):
            return 0
        best = 10 ** 9
        for i, c in enumerate(state):
            for part in range(1, c // 2 + 1):
                worst = max(depth(tuple(sorted(state[:i] + (x,) + state[i + 1:]))) for x in (part, c - part))
                best = min(best, 1 + worst)
        return best

    confined = [depth((3,) * m) for m in (1, 2, 3)]
    assert confined == [2, 4, 6] and [math.ceil(m * math.log2(3)) for m in (1, 2, 3)] == [2, 4, 5]
    print(f"     questions about one copy at a time: {confined} answers for 1, 2, 3 copies; about all copies at once: [2, 4, 5]")

    print("b  name of a coin with p = 0.9, on average (best code for m copies together): answers per copy")
    probs, line, costs = np.array([1.0]), [], {}
    for m in range(1, 17):
        probs = np.outer(probs, [0.9, 0.1]).ravel()
        costs[m] = huffman_mean_length(probs.tolist()) / m
        if m in (1, 2, 3, 5, 8, 16):
            line.append(f"{m}: {costs[m]:.4f}")
    entropy = -(0.9 * math.log2(0.9) + 0.1 * math.log2(0.1))
    assert costs[1] == 1.0 and all(entropy <= c <= entropy + 1 / m + 1e-12 for m, c in costs.items())
    print("     " + ",  ".join(line) + f",  limit h(0.9) = {entropy:.4f}")

    print("c  multiplying 2 x 2 matrices: log2(products) per copy")
    T = matmul_tensor(2)
    A, B, C = strassen_terms()
    assert (np.einsum("ra,rb,rc->abc", A, B, C) == T).all()
    ranks = [np.linalg.matrix_rank(np.moveaxis(T, axis, 0).reshape(4, 16)) for axis in range(3)]
    assert ranks == [4, 4, 4]
    # two copies are the 4 x 4 product: the square of the array, with indices regrouped
    T2 = np.einsum("abc,def->adbecf", T, T).reshape(16, 16, 16)
    T4 = matmul_tensor(4)
    regroup = [((i // 2) * 2 + (j // 2)) * 4 + (i % 2) * 2 + (j % 2) for i in range(4) for j in range(4)]
    assert (T2[np.ix_(regroup, regroup, regroup)] == T4).all()
    ranks2 = [np.linalg.matrix_rank(np.moveaxis(T4, axis, 0).reshape(16, 256)) for axis in range(3)]
    assert ranks2 == [16, 16, 16]
    print(f"     by definition 3;  seven products {math.log2(7):.4f} (identity checked as an identity of arrays);")
    print("     two copies are the 4 x 4 product (checked), 49 products by using the identity twice;")
    print("     rank across each split 4, and 16 for two copies, so no method goes below 2 per copy;")
    print("     published record 2.3713 (recalled), claimed 2.25 in the autumn 2026 preprints (not verified here)")

    print("d  plain generators: name (A x B) = name A + name B and visit (A x B) = visit A * visit B exactly,")
    print("     so the cost of m copies is m times, or the m-th power of, the cost of one")
    print("ALL PASS")
