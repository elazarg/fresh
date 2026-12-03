"""Near-symmetries of finite Markov chains: averaging, dressed charges, selection rules.

Conventions (see ../NOTES.md):
  * P acts on functions (column vectors) by (Pf)(x) = sum_y P[x,y] f(y) and on measures
    (row vectors) by mu -> mu P.
  * norm(M) = max_x sum_y |M[x,y]|  (= ||M||_{inf->inf} on functions = ||.||_{1->1} on rows).
  * Pbar = exactly invariant chain, E = P - Pbar, Q = E / eps with eps = norm(E) (so norm(Q)=1).
  * K = ker(I - Pbar) = exact charges, Pi = spectral projection onto K (Cesaro limit of Pbar^t),
    R = group inverse of I - Pbar  (R(I-Pbar) = (I-Pbar)R = I - Pi, R Pi = Pi R = 0).
"""
from __future__ import annotations

import numpy as np

TOL = 1e-10


def norm(M) -> float:
    M = np.atleast_2d(np.asarray(M, dtype=complex))
    if M.shape[1] == 1:                      # a column vector: sup norm
        return float(np.max(np.abs(M)))
    return float(np.max(np.abs(M).sum(axis=1)))


def vnorm(f) -> float:
    return float(np.max(np.abs(f)))


def perm_matrix(p):
    """U with (U f)(x) = f(p[x]); conjugation U P U^{-1} relabels states by p."""
    n = len(p)
    U = np.zeros((n, n))
    U[np.arange(n), p] = 1.0
    return U


def group_average(P, perms):
    """Pbar = |G|^{-1} sum_g U_g P U_g^{-1}: stochastic, G-invariant, norm(P-Pbar) <= max_g norm(P - U_g P U_g^{-1})."""
    Us = [perm_matrix(p) for p in perms]
    return sum(U @ P @ U.T for U in Us) / len(Us)


def asymmetry(P, perms):
    return max(norm(perm_matrix(p) @ P @ perm_matrix(p).T - P) for p in perms)


def _null(A, tol=1e-9):
    u, s, vh = np.linalg.svd(A)
    r = int((s > tol).sum())
    return vh[r:].conj().T


def charge_projection(Pbar):
    """(Pi, R): spectral projection onto ker(I-Pbar) and group inverse of I-Pbar."""
    n = Pbar.shape[0]
    I = np.eye(n)
    V = _null(I - Pbar)            # right null vectors (charges), n x m
    W = _null((I - Pbar).T).T      # left null vectors (invariant measures), m x n
    Pi = V @ np.linalg.solve(W @ V, W)
    R = np.linalg.inv(I - Pbar + Pi) - Pi
    return Pi.real, R.real, V.real


def effective_coeffs(Pi, R, Q, V, kmax):
    """L_j = Pi Q (R Q)^{j-1} restricted to K = span(V); returns list of norms ||L_j V||."""
    out = []
    M = Q.copy()
    for _ in range(kmax):
        out.append(norm(Pi @ M @ V) / max(norm(V), 1e-300))
        M = Q @ R @ M
    return out


def first_order(Pi, R, Q, V, kmax, tol=1e-9):
    for j, c in enumerate(effective_coeffs(Pi, R, Q, V, kmax), start=1):
        if c > tol:
            return j
    return None


def dressed(f, R, Q, eps, k):
    """F_k = sum_{j<k} eps^j (RQ)^j f   (the order-k normal-form dressing of a charge f)."""
    F = f.astype(float).copy()
    term = f.astype(float).copy()
    for _ in range(1, k):
        term = eps * (R @ (Q @ term))
        F = F + term
    return F


def drift_curve(P, h, T):
    """d(t) = ||P^t h - h||_inf for t = 0..T."""
    out = np.empty(T + 1)
    g = h.copy()
    out[0] = 0.0
    for t in range(1, T + 1):
        g = P @ g
        out[t] = vnorm(g - h)
    return out


def lifetime(P, h, eta, tmax):
    """first t with ||P^t h - h|| > eta (tmax+1 if none up to tmax); uses repeated squaring-free stepping."""
    g = h.copy()
    for t in range(1, tmax + 1):
        g = P @ g
        if vnorm(g - h) > eta:
            return t
    return tmax + 1


def dobrushin(M):
    """delta(M) = (1/2) max_{x,y} ||M[x]-M[y]||_1 = sup over mass-zero nu of ||nu M||_1/||nu||_1."""
    n = M.shape[0]
    best = 0.0
    for x in range(n):
        best = max(best, 0.5 * np.abs(M - M[x]).sum(axis=1).max())
    return best


def dobrushin_sum(Pbar, tol=1e-14, amax=100000):
    """S = sum_{a>=0} delta(Pbar^a)  (finite iff Pbar is ergodic)."""
    S, M = 0.0, np.eye(Pbar.shape[0])
    for _ in range(amax):
        d = dobrushin(M)
        S += d
        if d < tol:
            return S
        M = M @ Pbar
    return float("inf")


# ---------------------------------------------------------------- examples
def _stochastic_from(Pbar, Qoff):
    """Q with given off-diagonal nonnegative rates and zero row sums."""
    Q = Qoff.copy().astype(float)
    np.fill_diagonal(Q, 0.0)
    np.fill_diagonal(Q, -Q.sum(axis=1))
    return Q / norm(Q)


def two_class(m=3):
    """Two lazy m-cycles A, B (Pbar), perturbation = direct leak a0<->b0. Charge 1_A. Order k=1."""
    n = 2 * m
    Pbar = np.zeros((n, n))
    for c in range(2):
        for i in range(m):
            x, y = c * m + i, c * m + (i + 1) % m
            Pbar[x, x] += 0.5
            Pbar[x, y] += 0.5
    Qoff = np.zeros((n, n))
    Qoff[0, m] = Qoff[m, 0] = 1.0
    f = np.r_[np.ones(m), np.zeros(m)]
    return Pbar, _stochastic_from(Pbar, Qoff), f


def ladder(h, m=3):
    """A (lazy m-cycle) - rungs c_1..c_{2h} - B (lazy m-cycle).

    Pbar: rungs 1..h drain toward A, rungs h+1..2h drain toward B (prob 1/2 per step, lazy 1/2).
    Q: pushes against the drain (a0->c1, c_i->c_{i+1} for i<=h; mirror on the B side).
    Crossing from A to B needs h+1 perturbation steps, so the predicted order is k = h+1."""
    nr = 2 * h
    n = 2 * m + nr
    A = list(range(m)); B = list(range(m, 2 * m)); C = list(range(2 * m, 2 * m + nr))
    Pbar = np.zeros((n, n))
    for cyc in (A, B):
        for i in range(m):
            Pbar[cyc[i], cyc[i]] += 0.5
            Pbar[cyc[i], cyc[(i + 1) % m]] += 0.5
    chain = [A[0]] + C + [B[0]]          # positions 0..2h+1
    Qoff = np.zeros((n, n))
    for pos in range(1, nr + 1):
        x = chain[pos]
        down = chain[pos - 1] if pos <= h else chain[pos + 1]
        Pbar[x, x] += 0.5
        Pbar[x, down] += 0.5
        up = chain[pos + 1] if pos <= h else chain[pos - 1]
        Qoff[x, up] = 1.0
    Qoff[A[0], chain[1]] = 1.0
    Qoff[B[0], chain[nr]] = 1.0
    f = np.zeros(n); f[A] = 1.0
    f[C[:h]] = 1.0                       # harmonic extension: left rungs drain to A
    return Pbar, _stochastic_from(Pbar, Qoff), f


def biased_cycle(N, eps, mode=1):
    """Lazy SRW on Z_N (rotation-invariant) plus drift eps*cos(2 pi mode x/N) (breaks Z_N).

    E(x,x+1) = +eps c(x)/2, E(x,x-1) = -eps c(x)/2, so norm(E) = eps*max|c| = eps.
    Fourier support of E under conjugation by rotations: {+mode, -mode}."""
    x = np.arange(N)
    Pbar = np.zeros((N, N))
    Pbar[x, x] = 0.5
    Pbar[x, (x + 1) % N] += 0.25
    Pbar[x, (x - 1) % N] += 0.25
    c = np.cos(2 * np.pi * mode * x / N)
    E = np.zeros((N, N))
    E[x, (x + 1) % N] += eps * c / 2
    E[x, (x - 1) % N] -= eps * c / 2
    return Pbar, E


def rotation_perms(N):
    return [np.roll(np.arange(N), -g) for g in range(N)]
