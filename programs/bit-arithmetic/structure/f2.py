"""small F_2 subspace toolkit on 0/1 numpy matrices (rows = vectors)"""
import numpy as np

def rref(M):
    """row-reduced basis (numpy uint8) of the row space, and pivot columns"""
    A = (np.array(M, dtype=np.uint8) & 1).copy()
    if A.size == 0:
        return A.reshape(0, A.shape[1] if A.ndim == 2 else 0), []
    rows, cols = A.shape
    piv = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        p = r + nz[0]
        if p != r:
            A[[r, p]] = A[[p, r]]
        others = np.nonzero(A[:, c])[0]
        others = others[others != r]
        A[others] ^= A[r]
        piv.append(c)
        r += 1
    return A[:r], piv

def rank(M):
    return len(rref(M)[1])

def kernel(M):
    """basis of {x : x @ M = 0} (left kernel), rows"""
    M = np.array(M, dtype=np.uint8) & 1
    n = M.shape[0]
    A = np.concatenate([M, np.eye(n, dtype=np.uint8)], axis=1)
    R, piv = rref(A)
    m = M.shape[1]
    out = [R[i, m:] for i, p in enumerate(piv) if p >= m]
    return np.array(out, dtype=np.uint8).reshape(len(out), n)

def mul(A, B):
    return ((np.asarray(A, dtype=np.int64) @ np.asarray(B, dtype=np.int64)) & 1).astype(np.uint8)

def intersect(A, B):
    """basis of rowspace(A) ∩ rowspace(B)"""
    if len(A) == 0 or len(B) == 0:
        return np.zeros((0, A.shape[1]), dtype=np.uint8)
    K = kernel(np.concatenate([A, B], axis=0))
    return rref(mul(K[:, :len(A)], A))[0]
