"""Referee helper (part C) for rank_r_paired_minors.md and rank_r_cliques.md.

1. Re-verify the 4x4 certificate exactly: Frobenius norm, the six row-pair sums, the value
   405/1568, and the clique number of the position graph by brute force over all vertex subsets
   of size 3 (not by the note's forced-pair table).
2. Numerical sanity check of "exact on every 3x3 mask": for each of the 511 nonempty masks run a
   shifted power iteration on complex unit matrices and compare with 1/3 (perfect matching of
   omitted indices) or 1/4.
3. The same iteration on the 4x4 mask, to see how far above 405/1568 the true maximum is.
Run: .venv/bin/python -B algebra/graph-masked-minors/rank_r_paired_minors_numeric.py   (numpy needed; a few seconds)
"""
from fractions import Fraction
from itertools import combinations, permutations
import numpy as np

A = ((-3, 3, -3, -1), (-3, 1, 3, 3), (-1, -3, -3, 3), (3, 3, -1, 3))
SEL = {(0, 1): [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)], (0, 2): [(0, 1), (1, 2), (2, 3)],
       (0, 3): [(0, 1)], (1, 2): [(2, 3)], (1, 3): [(0, 1), (0, 3), (2, 3)],
       (2, 3): [(0, 1), (0, 3), (1, 2), (1, 3), (2, 3)]}

# --- 1. exact certificate -------------------------------------------------------------------
norm2 = sum(v * v for row in A for v in row)
sums = {rp: sum((A[rp[0]][a] * A[rp[1]][b] - A[rp[0]][b] * A[rp[1]][a]) ** 2 for a, b in cps)
        for rp, cps in SEL.items()}
value = Fraction(sum(sums.values()), norm2 ** 2)
print("norm^2", norm2, "row-pair sums", list(sums.values()), "F_S =", value, float(value))
assert norm2 == 112 and list(sums.values()) == [684, 612, 324, 324, 612, 684]
assert value == Fraction(405, 1568) > Fraction(1, 4)
S = {(rp, cp) for rp, cps in SEL.items() for cp in cps}
pos = [(i, a) for i in range(4) for a in range(4)]
def adjacent(u, v):
    (i, a), (j, b) = u, v
    return i != j and a != b and (tuple(sorted((i, j))), tuple(sorted((a, b)))) in S
triangles = [t for t in combinations(pos, 3) if all(adjacent(u, v) for u, v in combinations(t, 2))]
print("selected paired minors:", len(S), " position-graph edges:",
      sum(adjacent(u, v) for u, v in combinations(pos, 2)), " triangles:", len(triangles))
assert not triangles          # clique number is 2, partial-permutation maximum is 1/4
print("rank of A:", np.linalg.matrix_rank(np.array(A)))

# --- shifted power iteration for F_S on the complex unit sphere ------------------------------
def maximise(n, selections, restarts, iters, rng, real=False):
    """selections: list of lists of (i,j,a,b); returns best value found for each selection."""
    quads = [(i, j, a, b) for i, j in combinations(range(n), 2) for a, b in combinations(range(n), 2)]
    index = {q: t for t, q in enumerate(quads)}
    W = np.zeros((len(selections), 1, len(quads)))
    for s, sel in enumerate(selections):
        for q in sel:
            W[s, 0, index[q]] = 1
    X = rng.normal(size=(len(selections), restarts, n, n))
    if not real:
        X = X + 1j * rng.normal(size=X.shape)
    X /= np.linalg.norm(X, axis=(2, 3), keepdims=True)
    I, J, P, Q = (np.array(c) for c in zip(*quads))
    for _ in range(iters):
        M = (X[..., I, P] * X[..., J, Q] - X[..., I, Q] * X[..., J, P]) * W
        G = np.zeros_like(X)
        # Wirtinger gradient of sum |minor|^2 with respect to conj(X)
        np.add.at(G, (..., I, P), M * np.conj(X[..., J, Q]))
        np.add.at(G, (..., J, Q), M * np.conj(X[..., I, P]))
        np.add.at(G, (..., I, Q), -M * np.conj(X[..., J, P]))
        np.add.at(G, (..., J, P), -M * np.conj(X[..., I, Q]))
        X = G + 0.5 * X
        X /= np.linalg.norm(X, axis=(2, 3), keepdims=True)
    M = (X[..., I, P] * X[..., J, Q] - X[..., I, Q] * X[..., J, P]) * W
    return (abs(M) ** 2).sum(axis=-1).max(axis=1)

rng = np.random.default_rng(20261126)

# --- 2. all 3x3 masks -------------------------------------------------------------------------
quads3 = [(i, j, a, b) for i, j in combinations(range(3), 2) for a, b in combinations(range(3), 2)]
masks = [[q for t, q in enumerate(quads3) if m >> t & 1] for m in range(1, 512)]
def has_perfect_matching(sel):
    omitted = {(3 - i - j, 3 - a - b) for i, j, a, b in sel}
    return any(all((r, p[r]) in omitted for r in range(3)) for p in permutations(range(3)))
bound = np.array([1 / 3 if has_perfect_matching(sel) else 1 / 4 for sel in masks])
found = maximise(3, masks, restarts=24, iters=600, rng=rng)
print("3x3 masks: %d with bound 1/3, %d with bound 1/4" % ((bound > 0.3).sum(), (bound < 0.3).sum()))
print("3x3 masks: max (found - bound) = %.3e, min (found - bound) = %.3e"
      % ((found - bound).max(), (found - bound).min()))
assert (found <= bound + 1e-9).all()

# --- 3. the 4x4 mask ---------------------------------------------------------------------------
sel4 = [[(i, j, a, b) for (i, j), cps in SEL.items() for a, b in cps]]
best_c = maximise(4, sel4, restarts=400, iters=1500, rng=rng)[0]
best_r = maximise(4, sel4, restarts=400, iters=1500, rng=rng, real=True)[0]
print("4x4 mask: best complex %.6f, best real %.6f, certificate %.6f, permutation bound 0.25"
      % (best_c, best_r, float(value)))
