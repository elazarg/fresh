"""Fast regression check for time/near-symmetry/ (under 30 s).

  1. Lemma 0: group averaging of random near-invariant chains (stochastic, invariant, ||E|| <= delta).
  2. Theorem 1 (i)  drift of the dressed charge F_k  <= t * eps*||Q|| * rho^(k-1) * ||f||,
     Theorem 1 (ii) ||P^t f - f - t eps^k L_k f|| <= [(lam t)^2/2 + 3 beta lam t + 2 beta] ||f||,
     on random block chains with transient states (k=1) and on ladders (k=2,3,4).
  3. Ladders: k = h+1 and slope of log(1 - |lambda_2(eps)|) close to k.
  4. Theorem 2: Fourier sectors of a Z_N-broken lazy walk obey both selection-rule bounds.
usage: python tests/check_fast.py
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "lib"))
sys.path.insert(0, str(HERE.parent / "experiments"))
import nearsym as ns  # noqa: E402
import selection_rules as sr  # noqa: E402

rng = np.random.default_rng(20261126)


def random_stochastic(n, density=0.6):
    M = rng.random((n, n)) * (rng.random((n, n)) < density)
    M += np.eye(n) * 1e-3
    return M / M.sum(axis=1, keepdims=True)


# ---- 1. group averaging
for trial in range(20):
    n = 8
    perms = [np.roll(np.arange(n), -g) for g in range(n)]          # Z_8 rotations
    base = ns.group_average(random_stochastic(n), perms)
    P = (1 - 0.05) * base + 0.05 * random_stochastic(n)
    Pbar = ns.group_average(P, perms)
    delta = ns.asymmetry(P, perms)
    assert np.allclose(Pbar.sum(1), 1) and Pbar.min() >= 0
    assert ns.asymmetry(Pbar, perms) < 1e-12
    assert ns.norm(P - Pbar) <= delta + 1e-12
print("1. group averaging: ok")


# ---- 2. Theorem 1 bounds
def block_chain(sizes, ntrans):
    n = sum(sizes) + ntrans
    Pbar = np.zeros((n, n))
    o = 0
    for s in sizes:
        Pbar[o:o + s, o:o + s] = random_stochastic(s, 1.0)
        o += s
    T = rng.random((ntrans, n)); T[:, :sum(sizes)] *= 2
    Pbar[o:] = T / T.sum(1, keepdims=True)
    return Pbar


def check_thm1(Pbar, Q, f, eps, k_expected=None, ts=(1, 3, 10, 30, 100, 300)):
    Pi, R, V = ns.charge_projection(Pbar)
    assert abs(ns.norm(Pi) - 1) < 1e-8
    assert ns.vnorm(Pbar @ f - f) < 1e-10
    k = ns.first_order(Pi, R, Q, V, 8, tol=1e-8)
    if k_expected is not None:
        assert k == k_expected, (k, k_expected)
    nQ, nR, nf = ns.norm(Q), ns.norm(R), ns.vnorm(f)
    rho = eps * nR * nQ
    assert rho < 0.5
    beta = rho / (1 - rho)
    lam = eps * nQ * rho ** (k - 1)
    P = Pbar + eps * Q
    F = ns.dressed(f, R, Q, eps, k)
    assert ns.vnorm(F - f) <= beta * nf + 1e-12
    Lk = Pi @ Q @ np.linalg.matrix_power(R @ Q, k - 1) @ f
    gF, gf, tmax = F.copy(), f.copy(), max(ts)
    for t in range(1, tmax + 1):
        gF, gf = P @ gF, P @ gf
        if t in ts:
            assert ns.vnorm(gF - F) <= t * lam * nf * (1 + 1e-9) + 1e-12
            err = ns.vnorm(gf - f - t * eps ** k * Lk)
            assert err <= ((lam * t) ** 2 / 2 + 3 * beta * lam * t + 2 * beta) * nf * (1 + 1e-9) + 1e-12
    return k


for trial in range(30):
    Pbar = block_chain([3, 2, 4], 3)
    Pi, R, V = ns.charge_projection(Pbar)
    eps0 = 0.02 / max(ns.norm(R), 1)
    E = eps0 * (random_stochastic(Pbar.shape[0]) - Pbar)
    eps = ns.norm(E)
    f = V @ rng.standard_normal(V.shape[1])
    check_thm1(Pbar, E / eps, f, eps, k_expected=1)
for h in (1, 2, 3):
    Pbar, Q, f = ns.ladder(h)
    eps = 0.03 / (h + 1)
    check_thm1(Pbar, Q, f, eps, k_expected=h + 1, ts=(1, 10, 100, 1000))
print("2. Theorem 1 drift and expansion bounds: ok (30 random k=1 chains, ladders k=2,3,4)")

# ---- 3. orders and gap slopes
for h in (1, 2, 3):
    Pbar, Q, f = ns.ladder(h)
    epss = [0.04, 0.02, 0.01]
    gaps = [1 - np.sort(np.abs(np.linalg.eigvals(Pbar + e * Q)))[-2] for e in epss]
    sl = np.polyfit(np.log(epss), np.log(gaps), 1)[0]
    assert abs(sl - (h + 1)) < 0.2, (h, sl)
Pbar, Q, f = ns.two_class()
gaps = [1 - np.sort(np.abs(np.linalg.eigvals(Pbar + e * Q)))[-2] for e in (0.02, 0.01)]
assert abs(np.log(gaps[0] / gaps[1]) / np.log(2) - 1) < 0.05
print("3. gap exponents equal k (two classes: 1; ladders: 2,3,4): ok")

# ---- 4. selection rules
sr.run(24, 1, 0.004, 1000, checkpoints=(10, 100, 1000), verbose=False)
sr.run(24, 4, 0.004, 1000, checkpoints=(10, 100, 1000), verbose=False)
sr.run(15, 2, 0.006, 600, checkpoints=(5, 50, 600), verbose=False)
print("4. selection-rule bounds on Z_N sectors: ok")
print("near-symmetry fast check: all ok")
