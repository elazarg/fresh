"""Numerical checks for README.md in this folder (candidate 7: distances allowed by LOCC monotones).

Run from the workspace root:
    .venv/bin/python -B complexity/galactic-hints/followups/locc-spectrum-wires/check.py

Everything is computed from the definitions with numpy only; nothing is read from disk.
Sections (the README refers to them by number):
  1  cut functionals Tr(rho_S^alpha) on networks of pairs and GHZ states, q = 2, 3; flat marginals
  2  the Jensen-Vrana monotonicity criterion for cut functionals and their geometric means
  3  Schur-Weyl distribution of a pair (brute force, small n) and the finite-n singleton functional
  4  SLOCC-orbit check of sum_b theta(b) H(rho_b) (lower functionals, alpha = 0)
  5  Bugar-Vrana geometric-mean observable for two crossing cuts, n = 3, and its two bounds
  6  metrics: triangle inequality, label on a triple = half perimeter, four-point inequality
  7  octonion crossing identity, the three LOCC conversions of README B3 with their probabilities,
     and the resulting four-site inequality with its thresholds
  8  projection of a triangle and of a 4-cycle of pairs onto a GHZ state (progression-free sets)
  9  small arithmetic facts quoted in the README
"""
import itertools
import math
import os
import sys
import time

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "2")          # the machine is shared

import numpy as np  # noqa: E402

T0 = time.time()
TSEC = [T0]


def section(title):
    now = time.time()
    if len(TSEC) > 1:
        print(f"   [{now - TSEC[-1]:.1f} s]")
    TSEC.append(now)
    print(title)
NCHECK = 0
rng = np.random.default_rng(20261203)


def ok(cond, msg):
    global NCHECK
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    NCHECK += 1


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# ----------------------------------------------------------------------------------------------
# states: a network is a list of components (sites, q); a component is a GHZ state of dimension q
# on its sites (a "wire" when it has two sites, a "label" when it has more).
# ----------------------------------------------------------------------------------------------
def component(nsites, q, normalized=True):
    g = np.zeros((q,) * nsites)
    for i in range(q):
        g[(i,) * nsites] = 1.0
    return g / math.sqrt(q) if normalized else g


def network(comps, normalized=True):
    """Tensor with one axis per (component, site) and the list of sites owning the axes."""
    T, owner = np.ones(()), []
    for S, q in comps:
        T = np.multiply.outer(T, component(len(S), q, normalized))
        owner += list(S)
    return T, owner


def marginal_spectrum(T, owner, S):
    """Nonzero eigenvalues of Tr_{S^c} |T><T| for the set of sites S."""
    A = [i for i, o in enumerate(owner) if o in S]
    B = [i for i, o in enumerate(owner) if o not in S]
    da = int(np.prod([T.shape[i] for i in A])) if A else 1
    M = np.transpose(T, A + B).reshape(da, -1)
    G = M @ M.conj().T if M.shape[0] <= M.shape[1] else M.conj().T @ M
    ev = np.linalg.eigvalsh(G)
    return ev[ev > 1e-12 * max(1.0, ev.max())]


def bipartitions(k):
    """All bipartitions of {0..k-1}, each given by the side that contains site 0."""
    return [frozenset(S) for r in range(1, k) for S in itertools.combinations(range(k), r) if 0 in S]


def splits(S, sites):
    n = sum(1 for s in sites if s in S)
    return 0 < n < len(sites)


def metric(k, theta):
    d = np.zeros((k, k))
    for S, w in theta.items():
        for u in range(k):
            for v in range(k):
                if (u in S) != (v in S):
                    d[u, v] += w
    return d


def label_cost(theta, sites):
    return sum(w for S, w in theta.items() if splits(S, sites))


def entropy_bits(p):
    p = np.asarray(p, dtype=float)
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def networks(k):
    if k == 3:
        return {
            "pair 01": [((0, 1), None)],
            "pair 12": [((1, 2), None)],
            "path 01,12": [((0, 1), None), ((1, 2), None)],
            "triangle": [((0, 1), None), ((1, 2), None), ((0, 2), None)],
            "GHZ 012": [((0, 1, 2), None)],
            "GHZ 012 x pair 01": [((0, 1, 2), None), ((0, 1), None)],
        }
    return {
        "pair 01": [((0, 1), None)],
        "pair 02": [((0, 2), None)],
        "pair 13": [((1, 3), None)],
        "cycle 01,12,23,30": [((0, 1), None), ((1, 2), None), ((2, 3), None), ((0, 3), None)],
        "diagonals 02,13": [((0, 2), None), ((1, 3), None)],
        "star 01,02,03": [((0, 1), None), ((0, 2), None), ((0, 3), None)],
        "K4": [(e, None) for e in itertools.combinations(range(4), 2)],
        "GHZ 012": [((0, 1, 2), None)],
        "GHZ 123": [((1, 2, 3), None)],
        "GHZ 0123": [((0, 1, 2, 3), None)],
        "GHZ 012 x pair 23": [((0, 1, 2), None), ((2, 3), None)],
    }


# ----------------------------------------------------------------------------------------------
section("1  cut functionals on networks (direct computation of Tr rho_S^alpha)")
ALPHAS = [0.0, 0.25, 0.5, 0.75, 1.0]
nstates = 0
for k in (3, 4):
    for name, comps0 in networks(k).items():
        for q in (2, 3):
            comps = [(S, q) for S, _ in comps0]
            T, owner = network(comps)
            nstates += 1
            for S in bipartitions(k):
                ev = marginal_spectrum(T, owner, S)
                ncross = sum(1 for sites, _ in comps if splits(S, sites))
                ok(len(ev) == q ** ncross, f"rank {name} q={q} cut {sorted(S)}")
                ok(np.allclose(ev, 1.0 / len(ev), atol=1e-10), f"flat marginal {name} q={q} cut {sorted(S)}")
                for a in ALPHAS:
                    val = float(len(ev)) if a == 0 else float((ev ** a).sum())
                    ok(close(val, q ** ((1 - a) * ncross)), f"cut functional {name} q={q} alpha={a}")
print(f"   {nstates} states (3 and 4 sites, q = 2, 3), all cuts, alpha in {ALPHAS}:")
print("   Tr rho_S^alpha = q^((1-alpha) * number of components split by the cut); every marginal is flat")

# normalisation: an unnormalised wire has exponent alpha + (1-alpha)[cut separates]
for q in (2, 3):
    T, owner = network([((0, 1), q)], normalized=False)
    for a in (0.25, 0.5, 0.75):
        for S, sep in ((frozenset({0}), 1), (frozenset({0, 1}), 0)):
            ev = marginal_spectrum(np.multiply.outer(T, np.ones(1)), owner + [2], S)
            ok(close(float((ev ** a).sum()), q ** (a + (1 - a) * sep)), "unnormalised wire")
print("   unnormalised wire: exponent alpha + (1-alpha)[separated]  (the additive alpha is the norm)")

# normalised GHZ on all k sites: q^(1-alpha) for every cut functional, as forced by additivity + scaling
for k in (3, 4):
    for q in (2, 3):
        T, owner = network([(tuple(range(k)), q)])
        for S in bipartitions(k):
            for a in (0.25, 0.5, 0.75):
                ok(close(float((marginal_spectrum(T, owner, S) ** a).sum()), q ** (1 - a)), "GHZ all sites")

# ----------------------------------------------------------------------------------------------
section("2  monotonicity criterion f(psi)^(1/a) >= f(P psi)^(1/a) + f((1-P) psi)^(1/a)  (random states)")


def cut_f(T, owner, S, a):
    ev = marginal_spectrum(T, owner, S)
    return float((ev ** a).sum())


def geo_f(T, owner, theta, a):
    return math.prod(cut_f(T, owner, S, a) ** w for S, w in theta.items())


ntest = 0
for trial in range(60):
    k = 3 if trial % 2 else 4
    dims = [int(rng.integers(2, 4)) for _ in range(k)]
    T = rng.normal(size=dims) + 1j * rng.normal(size=dims)
    T /= np.linalg.norm(T)
    owner = list(range(k))
    j = int(rng.integers(0, k))
    v = rng.normal(size=dims[j]) + 1j * rng.normal(size=dims[j])
    P = np.outer(v, v.conj()) / np.vdot(v, v)
    T1 = np.moveaxis(np.tensordot(P, T, axes=(1, j)), 0, j)
    T2 = T - T1
    bs = bipartitions(k)
    w = rng.dirichlet(np.ones(len(bs)))
    theta = dict(zip(bs, w))
    for a in (0.3, 0.5, 0.8, 1.0):
        for S in bs:
            lhs = cut_f(T, owner, S, a) ** (1 / a)
            rhs = cut_f(T1, owner, S, a) ** (1 / a) + cut_f(T2, owner, S, a) ** (1 / a)
            ok(lhs >= rhs - 1e-9, "criterion for a single cut")
        lhs = geo_f(T, owner, theta, a) ** (1 / a)
        rhs = geo_f(T1, owner, theta, a) ** (1 / a) + geo_f(T2, owner, theta, a) ** (1 / a)
        ok(lhs >= rhs - 1e-9, "criterion for a geometric mean of cut functionals (crossing weights)")
        ntest += 1
print(f"   holds in {ntest} random instances for every cut and for prod_b f_b^theta(b) with theta on ALL cuts")

# ----------------------------------------------------------------------------------------------
section("3  Schur-Weyl distribution of a maximally entangled pair, and the singleton-weight functional")


def partitions(n, maxparts, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    if maxparts == 0:
        return
    for first in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - first, maxparts - 1, first):
            yield (first,) + rest


def log2_dim_sn(lam):
    """log2 of the dimension of the S_n representation [lam] (hook length formula)."""
    r, n = len(lam), sum(lam)
    l = [lam[i] + r - 1 - i for i in range(r)]
    x = math.lgamma(n + 1) - sum(math.lgamma(v + 1) for v in l)
    x += sum(math.log(l[i] - l[j]) for i in range(r) for j in range(i + 1, r))
    return x / math.log(2)


def dim_gl(lam, d):
    lam = list(lam) + [0] * (d - len(lam))
    num = den = 1
    for i in range(d):
        for j in range(i + 1, d):
            num *= lam[i] - lam[j] + j - i
            den *= j - i
    return num // den


def content(lam):
    return sum(c - r for r, row in enumerate(lam) for c in range(row))


def isotypic_projectors(d, n):
    """Isotypic projectors of S_n on (C^d)^{(x) n}: eigenprojectors of the sum of all transpositions
    (its eigenvalue on the component lam is the content of lam; contents are distinct for n <= 5)."""
    N = d ** n
    idx = np.arange(N).reshape((d,) * n)
    J = np.zeros((N, N))
    for a in range(n):
        for b in range(a + 1, n):
            J[np.swapaxes(idx, a, b).ravel(), np.arange(N)] += 1.0
    ev, U = np.linalg.eigh(J)
    out = {}
    for lam in partitions(n, d):
        sel = np.abs(ev - content(lam)) < 1e-8
        out[lam] = U[:, sel] @ U[:, sel].T
    ok(np.allclose(sum(out.values()), np.eye(N), atol=1e-9), "isotypic projectors sum to 1")
    return out


for d, n in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (4, 3)):
    Ps = isotypic_projectors(d, n)
    lams = list(Ps)
    for lam in lams:
        tr = np.trace(Ps[lam])
        ok(close(tr, dim_gl(lam, d) * 2 ** log2_dim_sn(lam), 1e-8), "trace of isotypic projector")
    # pair of dimension d between two sites (third site trivial): psi^{(x) n} = vec(identity) / d^{n/2}
    for lam in lams:
        for mu in lams:
            p = float(np.sum(Ps[lam] * Ps[mu])) / d ** n      # || (P_lam (x) P_mu) psi^{(x) n} ||^2
            want = dim_gl(lam, d) * 2 ** log2_dim_sn(lam) / d ** n if lam == mu else 0.0
            ok(abs(p - want) < 1e-9, "joint Schur-Weyl distribution of the pair")
print("   brute force (d^n <= 81): P(lam, mu) = [lam = mu] dim S_lam(C^d) dim[lam] / d^n")


def log2_sw(lam, d):
    return math.log2(dim_gl(lam, d)) + log2_dim_sn(lam) - sum(lam) * math.log2(d)


SW_CACHE = {}


def sw_table(d, n):
    """Entropies H(lam/n) (bits) and log2 p_n(lam) for the flat spectrum of rank d, all lam with <= d rows."""
    if (d, n) not in SW_CACHE:
        hs, lps = [], []
        for lam in partitions(n, d):
            hs.append(-sum(v / n * math.log2(v / n) for v in lam))
            lps.append(log2_sw(lam, d))
        SW_CACHE[d, n] = (np.array(hs), np.array(lps))
    return SW_CACHE[d, n]


def tilted(d, n, t):
    """(1/n) log2 sum_lam 2^{n t H(lam/n)} p_n(lam) for the flat spectrum of rank d."""
    hs, lps = sw_table(d, n)
    xs = n * t * hs + lps
    m = xs.max()
    return float(m + np.log2(np.exp2(xs - m).sum())) / n


for d in (2, 3, 4):
    for n in (4, 9, 30):
        ok(close(float(np.exp2(sw_table(d, n)[1]).sum()), 1.0), "Schur-Weyl distribution sums to 1")

for d, ns in ((2, (8, 32, 128, 512, 2048)), (3, (6, 24, 96, 288))):
    for a in (0.25, 0.5, 0.75):
        for c in (0.3, 2 / 3, 1.0):          # c = theta_u + theta_v
            s = (1 - a) / a
            vals = [tilted(d, n, s * c) / s for n in ns]       # finite-n value of E (Bugar-Vrana Prop. 4.11 form)
            lim = c * math.log2(d)
            ok(all(v <= lim + 1e-12 for v in vals), "finite-n value below the closed form")
            ok(all(x < y for x, y in zip(vals, vals[1:])), "finite-n values increase")
            ok(lim - vals[-1] < 6.0 / ns[-1] * max(1.0, 1 / s), "finite-n value converges to the closed form")
print("   finite-n singleton functional of a pair increases to (theta_u + theta_v) log q;")
print(f"   e.g. q=2, alpha=1/2, theta_u+theta_v=2/3: n=8: {tilted(2, 8, 2 / 3):.4f}, n=2048: {tilted(2, 2048, 2 / 3):.4f}, limit {2 / 3:.4f}")

# ----------------------------------------------------------------------------------------------
section("4  sum_b theta(b) H(rho_b) over random local invertible maps (lower functionals at alpha = 0)")
ntest = 0
for k, name, q in ((3, "triangle", 2), (3, "triangle", 3), (4, "cycle 01,12,23,30", 2), (4, "diagonals 02,13", 2), (4, "K4", 2)):
    comps = [(S, q) for S, _ in networks(k)[name]]
    T, owner = network(comps)
    bs = bipartitions(k)
    # group the axes of each site into one axis
    order = sorted(range(len(owner)), key=lambda i: owner[i])
    dims = [int(np.prod([T.shape[i] for i in order if owner[i] == s])) for s in range(k)]
    Tg = np.transpose(T, order).reshape(dims)
    og = list(range(k))
    for trial in range(12):
        theta = dict(zip(bs, rng.dirichlet(np.ones(len(bs)))))
        closed = sum(w * math.log2(q) * sum(1 for sites, _ in comps if splits(S, sites)) for S, w in theta.items())
        at_id = sum(w * entropy_bits(marginal_spectrum(Tg, og, S)) for S, w in theta.items())
        ok(close(at_id, closed), "value at the state itself")
        X = Tg.astype(complex)
        for s in range(k):
            A = rng.normal(size=(dims[s], dims[s])) + 1j * rng.normal(size=(dims[s], dims[s]))
            X = np.moveaxis(np.tensordot(A, X, axes=(1, s)), 0, s)
        X /= np.linalg.norm(X)
        val = sum(w * entropy_bits(marginal_spectrum(X, og, S)) for S, w in theta.items())
        ok(val <= closed + 1e-9, "orbit value below the closed form")
        ntest += 1
print(f"   {ntest} random (theta, local maps): value at the network = sum_b theta(b) log rank_b, never exceeded")

# ----------------------------------------------------------------------------------------------
section("5  Bugar-Vrana observables for two crossing cuts on four qubit sites, n = 3 (Sym^3 C^16, dim 816)")
D = 16
cols = []
for i in range(D):
    for j in range(i, D):
        for kk in range(j, D):
            cols.append(sorted(set(itertools.permutations((i, j, kk)))))
M = len(cols)
W = np.zeros((D ** 3, M))
for m, perms in enumerate(cols):
    for (a, b, c) in perms:
        W[(a * D + b) * D + c, m] = 1.0 / math.sqrt(len(perms))
ok(M == 816 and np.allclose(W.T @ W, np.eye(M)), "isometry onto Sym^3")
S3 = list(itertools.permutations(range(3)))
CHI = {(3,): {3: 1, 1: 1, 0: 1}, (2, 1): {3: 2, 1: 0, 0: -1}, (1, 1, 1): {3: 1, 1: -1, 0: 1}}
DIM = {(3,): 1, (2, 1): 2, (1, 1, 1): 1}
H3 = {lam: entropy_bits(np.array(lam) / 3) for lam in CHI}


IDX = np.arange(D ** 3).reshape((2,) * 12)      # axis 4*copy + site


def row_perm(S, tau):
    """Row permutation of (C^16)^{(x)3} that permutes the three copies of the sites in S by tau."""
    axes = list(range(12))
    for s in S:
        for c in range(3):
            axes[4 * c + s] = 4 * tau[c] + s
    return np.transpose(IDX, axes).ravel()


def project(X, S, lam):
    """(P^S_lam (x) 1) X for a 4096 x m matrix X: P_lam = (dim/6) sum_tau chi_lam(tau) tau."""
    out = np.zeros_like(X)
    for tau in S3:
        ch = CHI[lam][sum(1 for c in range(3) if tau[c] == c)]
        if ch:
            out += ch * X[row_perm(S, tau)]
    return out * (DIM[lam] / 6.0)


def Q_of(S):
    """Projections Q_lam = (P^S_lam (x) 1) restricted to Sym^3, as 816 x 816 matrices."""
    out = {}
    for lam in ((3,), (1, 1, 1)):
        out[lam] = W.T @ project(W, S, lam)
    out[(2, 1)] = np.eye(M) - out[(3,)] - out[(1, 1, 1)]
    return out


CUT_A, CUT_B, CUT_L = (0, 1), (0, 3), (0,)        # 01|23 and 03|12 cross; 0|123 is nested in both
QA, QB, QL = Q_of(CUT_A), Q_of(CUT_B), Q_of(CUT_L)
for Q in (QA, QB, QL):
    for lam in CHI:
        ok(np.allclose(Q[lam] @ Q[lam], Q[lam], atol=1e-9) and np.allclose(Q[lam], Q[lam].T, atol=1e-10), "Q_lam is a projection")
# the definition has P^S_lam (x) P^{S^c}_lam; on the symmetric subspace the second factor is redundant
comp = tuple(s for s in range(4) if s not in CUT_A)
both = W.T @ project(project(W, CUT_A, (2, 1)), comp, (2, 1))
ok(np.allclose(both, QA[(2, 1)], atol=1e-9), "P^S (x) P^{S^c} = P^S (x) 1 on Sym^n")


def obs(Q, power):
    return sum(2.0 ** (3 * power * H3[lam]) * Q[lam] for lam in CHI)


A1, B1, L1 = obs(QA, 1.0), obs(QB, 1.0), obs(QL, 1.0)
comm_cross = np.linalg.norm(A1 @ B1 - B1 @ A1)
comm_nest = max(np.linalg.norm(A1 @ L1 - L1 @ A1), np.linalg.norm(B1 @ L1 - L1 @ B1))
ok(comm_nest < 1e-8, "observables of nested cuts commute")
ok(comm_cross > 1e-3, "observables of crossing cuts do not commute")
print(f"   commutator norm: crossing cuts {comm_cross:.3f}, nested cuts {comm_nest:.1e}")

psi4, own4 = network([((0, 2), 2), ((1, 3), 2)])      # the two diagonals; both wires cross both cuts
psi4 = np.transpose(psi4, np.argsort(own4)).reshape(16)
v3 = W.T @ np.kron(np.kron(psi4, psi4), psi4)
ok(close(float(v3 @ v3), 1.0), "psi^{(x)3} is symmetric")
for Q in (QA, QB):
    for lam in CHI:
        ok(abs(float(v3 @ Q[lam] @ v3) - 2 ** log2_sw(lam, 4)) < 1e-9, "distribution across a cut = Schur-Weyl, rank 4")
ok(np.linalg.norm((A1 @ B1 - B1 @ A1) @ v3) > 1e-3, "the commutator does not vanish on psi^{(x)3}")


def cyclic_subspace(vec, ops, tol=1e-8):
    """Orthonormal basis of the smallest subspace containing vec and invariant under all ops."""
    basis = [vec / np.linalg.norm(vec)]
    todo = [basis[0]]
    while todo:
        xv = todo.pop()
        for Qm in ops:
            yv = Qm @ xv
            for _ in range(2):
                for b in basis:
                    yv = yv - (b @ yv) * b
            nrm = np.linalg.norm(yv)
            if nrm > tol:
                basis.append(yv / nrm)
                todo.append(basis[-1])
    return np.array(basis).T


# A # B lies in the algebra generated by A and B, so <v|A # B|v> can be computed inside the cyclic
# subspace K generated from v = psi^{(x)3} by the spectral projections of the two observables.
OPS = [QA[lam] for lam in CHI] + [QB[lam] for lam in CHI]
K = cyclic_subspace(v3, OPS)
for Qm in OPS:
    ok(np.linalg.norm(Qm @ K - K @ (K.T @ Qm @ K)) < 1e-8, "K is invariant")
qa = {lam: K.T @ QA[lam] @ K for lam in CHI}
qb = {lam: K.T @ QB[lam] @ K for lam in CHI}
vk = K.T @ v3
ok(close(float(vk @ vk), 1.0), "v lies in K")
comm_k = np.linalg.norm(obs(qa, 1.0) @ obs(qb, 1.0) - obs(qb, 1.0) @ obs(qa, 1.0))
ok(comm_k > 1e-3, "the two observables do not commute on K")
print(f"   cyclic subspace of psi^(x)3 under the two observables: dimension {K.shape[1]}; commutator norm there {comm_k:.3f}")


def geometric_mean(A, B):
    """Kubo-Ando mean A # B with weight 1/2."""
    ea, Ua = np.linalg.eigh(A)
    Ah, Aih = (Ua * np.sqrt(ea)) @ Ua.T, (Ua / np.sqrt(ea)) @ Ua.T
    em, Um = np.linalg.eigh(Aih @ B @ Aih)
    return Ah @ ((Um * np.sqrt(em)) @ Um.T) @ Ah


rows = []
for a in (0.2, 0.3, 0.5, 0.75, 0.9):
    s = (1 - a) / a
    As, Bs = obs(qa, s), obs(qb, s)
    G = geometric_mean(As, Bs)
    err_sym = np.linalg.norm(G - geometric_mean(Bs, As)) / np.linalg.norm(G)
    err_ric = np.linalg.norm(G @ np.linalg.solve(As, G) - Bs) / np.linalg.norm(Bs)
    ok(err_sym < 1e-6 and err_ric < 1e-6, "A # B = B # A and G A^-1 G = B (Riccati equation)")
    val = math.log2(float(vk @ G @ vk)) / (3 * s)
    up = 0.5 * (math.log2(float(vk @ As @ vk)) + math.log2(float(vk @ Bs @ vk))) / (3 * s)
    lo = -0.5 * (math.log2(float(vk @ obs(qa, -s) @ vk)) + math.log2(float(vk @ obs(qb, -s) @ vk))) / (3 * s)
    ok(lo - 1e-9 <= val <= up + 1e-9 <= 2.0 + 1e-9, "finite-n sandwich (Prop. 5.1 and Prop. 5.3 before the limit)")
    ok(val < up - 1e-6, "strict inequality: the non-commutativity is felt on psi^{(x)3}")
    rows.append((a, lo, val, up))
for a, lo, val, up in rows:
    print(f"   alpha={a}: n=3 lower {lo:.4f} <= E_3 {val:.4f} <= upper {up:.4f}")
print("   (n = 3 is far from the limit 2 = (1/2) log 4 + (1/2) log 4; the point is the exact operator sandwich)")

# the two bounds for large n, from the exact distribution across one cut (flat, rank 4)
NS = (12, 48, 120)
for a in (0.5, 0.6, 0.75, 0.9):
    s = (1 - a) / a
    ups = [tilted(4, n, s) / s for n in NS]
    los = [-tilted(4, n, -s) / s for n in NS]
    ok(all(l <= u + 1e-12 <= 2 + 1e-12 for l, u in zip(los, ups)), "bounds ordered")
    ok(all(x < y for x, y in zip(ups, ups[1:])) and all(x < y for x, y in zip(los, los[1:])), "bounds increase with n")
    ok(2 - ups[-1] < 0.08 and 2 - los[-1] < 0.3, "both bounds approach log rank = 2 for alpha >= 1/2")
a = 0.25
s = (1 - a) / a
lo25, up25 = -tilted(4, 120, -s) / s, tilted(4, 120, s) / s
ok(abs(lo25 - 2 / s) < 0.1 and 2 - up25 < 0.08, "for alpha < 1/2 the lower bound tends to (log rank)/s, not log rank")
print(f"   n=120: alpha=0.75: lower {-tilted(4, 120, -1 / 3) * 3:.3f}, upper {tilted(4, 120, 1 / 3) * 3:.3f};"
      f"  alpha=0.25: lower {lo25:.3f} (-> 2/3), upper {up25:.3f}: the bounds meet only for alpha >= 1/2")

# ----------------------------------------------------------------------------------------------
section("6  metrics d(u,v) = sum_b theta(b) [b separates u,v]")


def four_point_defect(d, quad):
    """max over the three matchings of (sum of squared 'diagonals') - (sum of the other four squares)."""
    a, b, c, e = quad
    worst = -1e9
    for (p, q), (r, s2) in (((a, b), (c, e)), ((a, c), (b, e)), ((a, e), (b, c))):
        diag = d[p, q] ** 2 + d[r, s2] ** 2
        total = sum(d[x, y] ** 2 for x, y in itertools.combinations(quad, 2))
        worst = max(worst, diag - (total - diag))
    return worst


def laminar_family(k):
    """A random maximal laminar family of bipartitions of k sites (edges of a random tree with k leaves)."""
    blocks = [frozenset({i}) for i in range(k)]
    fam = set()
    while len(blocks) > 1:
        i, j = sorted(rng.choice(len(blocks), size=2, replace=False))
        new = blocks[i] | blocks[j]
        for blk in (blocks[i], blocks[j], new):
            if 0 < len(blk) < k:
                fam.add(blk if 0 in blk else frozenset(range(k)) - blk)
        blocks = [b for t, b in enumerate(blocks) if t not in (i, j)] + [new]
    return sorted(fam, key=sorted)


for k in (3, 4, 5, 6):
    bs = bipartitions(k)
    for trial in range(200):
        theta = dict(zip(bs, rng.dirichlet(np.ones(len(bs)) * 0.5)))
        d = metric(k, theta)
        for u, v, w in itertools.permutations(range(k), 3):
            ok(d[u, v] <= d[u, w] + d[w, v] + 1e-12, "triangle inequality")
        ok(d.max() <= 1 + 1e-12, "d <= 1")
        for tri in itertools.combinations(range(k), 3):
            per = d[tri[0], tri[1]] + d[tri[1], tri[2]] + d[tri[0], tri[2]]
            ok(close(per, 2 * label_cost(theta, tri)), "label on a triple = half the perimeter")
        for r in range(2, k + 1):
            for S in itertools.combinations(range(k), r):   # label on S = half perimeter of the l1 bounding box
                box = sum(w for b, w in theta.items() if len({(x in b) for x in S}) == 2)
                ok(close(box, label_cost(theta, S)), "bounding box")
print("   triangle inequality, d <= 1, and label(triple) = perimeter/2: 800 random theta on all cuts, k = 3..6")
if True:
    k = 3
    for trial in range(100):
        theta = dict(zip(bipartitions(3), rng.dirichlet(np.ones(3))))
        d = metric(3, theta)
        ok(close(d[0, 1] + d[1, 2] + d[0, 2], 2.0), "three sites: perimeter = 2 for every normalised theta")
# four sites: the seven cut metrics are affinely independent; values on the 4-cycle, K4 and a three-site label
B4 = bipartitions(4)
PAIRS4 = list(itertools.combinations(range(4), 2))
cutmat = np.array([[1.0] + [metric(4, {b: 1.0})[u, v] for u, v in PAIRS4] for b in B4])
ok(np.linalg.matrix_rank(cutmat) == 7, "seven cut metrics of four sites are affinely independent")
for trial in range(200):
    theta = dict(zip(B4, rng.dirichlet(np.ones(7))))
    d = metric(4, theta)
    c13 = theta[frozenset({0, 2})]                       # the pair cut that separates every side of the cycle 0-1-2-3
    csum = sum(w for b, w in theta.items() if len(b) == 2)
    th3 = theta[frozenset({0, 1, 2})]                    # weight of the single-site cut of site 3
    ok(close(d[0, 1] + d[1, 2] + d[2, 3] + d[0, 3], 2 + 2 * c13), "4-cycle: 2 + 2 c")
    ok(close(sum(d[u, v] for u, v in PAIRS4), 3 + csum), "K4: 3 + sum of pair-cut weights")
    ok(close(label_cost(theta, (0, 1, 2)), 1 - th3), "label on three of four sites")
    ok(close(label_cost(theta, (0, 1, 2, 3)), 1.0), "label on all sites")
nlam = 0
for k in (4, 5, 6):
    for trial in range(300):
        fam = laminar_family(k)
        theta = dict(zip(fam, rng.dirichlet(np.ones(len(fam)) * 0.5)))
        d = metric(k, theta)
        for quad in itertools.combinations(range(k), 4):
            ok(four_point_defect(d, quad) <= 1e-12, "four-point inequality for tree metrics")
        nlam += 1
print(f"   four-point inequality (squared diagonals <= squared sides, all three matchings): holds for {nlam} random laminar theta")
SQ = {frozenset({0, 1}): 0.5, frozenset({0, 3}): 0.5}           # sites 0,1,2,3 in cyclic order
dsq = metric(4, SQ)
ok(np.allclose([dsq[0, 1], dsq[1, 2], dsq[2, 3], dsq[0, 3]], 0.5) and np.allclose([dsq[0, 2], dsq[1, 3]], 1.0), "crossing square")
ok(close(four_point_defect(dsq, (0, 1, 2, 3)), 2 * 1.0 - 4 * 0.25), "crossing square violates the four-point inequality")
print("   crossing square theta = (1/2)[01|23] + (1/2)[03|12]: sides 1/2, diagonals 1; 1+1 > 4*(1/4): four-point inequality FAILS")
TET = {frozenset({0, 1}): 1 / 3, frozenset({0, 2}): 1 / 3, frozenset({0, 3}): 1 / 3}
ok(four_point_defect(metric(4, TET), (0, 1, 2, 3)) <= 1e-12, "three equal 2|2 cuts satisfy it")
nviol = 0
for trial in range(2000):
    bs = bipartitions(4)
    theta = dict(zip(bs, rng.dirichlet(np.ones(7) * 0.4)))
    c = sorted(theta[b] for b in bs if len(b) == 2)
    viol = four_point_defect(metric(4, theta), (0, 1, 2, 3)) > 1e-12
    nviol += viol
    if not any(theta[b] > 0 for b in bs if len(b) != 2):
        ok(viol == ((c[1] + c[2]) ** 2 > (c[0] + c[1]) ** 2 + (c[0] + c[2]) ** 2), "pure 2|2 criterion")
for trial in range(2000):
    c = rng.dirichlet(np.ones(3) * 0.5)
    theta = dict(zip([frozenset({0, 1}), frozenset({0, 2}), frozenset({0, 3})], c))
    cs = sorted(c)
    viol = four_point_defect(metric(4, theta), (0, 1, 2, 3)) > 1e-12
    ok(viol == ((cs[1] + cs[2]) ** 2 > (cs[0] + cs[1]) ** 2 + (cs[0] + cs[2]) ** 2 + 1e-12) or
       abs((cs[1] + cs[2]) ** 2 - (cs[0] + cs[1]) ** 2 - (cs[0] + cs[2]) ** 2) < 1e-9, "pure 2|2 criterion")
print(f"   random theta on all 7 cuts of 4 sites: four-point inequality fails in {nviol} of 2000 samples")

# ----------------------------------------------------------------------------------------------
section("7  crossing identity (octonion signs) and the inequalities derived from it")
BITS = [tuple((n >> i) & 1 for i in range(3)) for n in range(8)]


def phi(p, q):
    s = sum(p[i] * q[j] for i in range(3) for j in range(i, 3))
    s += q[0] * p[1] * p[2] + p[0] * q[1] * p[2] + p[0] * p[1] * q[2]
    return s & 1


SIG = np.array([[(-1) ** phi(BITS[p], BITS[q]) for q in range(8)] for p in range(8)])
x, y, u, v = np.meshgrid(*([np.arange(8)] * 4), indexing="ij")
PAR = ((x ^ y ^ u ^ v) == 0).astype(int)
C = ((x == v) & (y == u)).astype(int)                 # wires X-V and Y-U of dimension 8
T1 = PAR * SIG[x, y] * SIG[v, u]
T2 = PAR * SIG[x, u] * SIG[v, y]
ok(np.array_equal(2 * C, T1 + T2), "2C = T1 + T2 at all 4096 entries")
for sub, nm in ((4, "quaternion"), (2, "complex")):
    sl = (slice(0, sub),) * 4
    ok(np.array_equal(2 * C[sl], T1[sl] + T2[sl]), f"{nm} sub-identity")


def flat_rank(T, rows):
    colsax = [a for a in range(4) if a not in rows]
    Mx = np.transpose(T, list(rows) + colsax).reshape(8 ** len(rows), -1)
    return int(np.linalg.matrix_rank(Mx))


rk = {nm: [flat_rank(T, r) for r in ((0, 1), (0, 2), (0, 3))] for nm, T in (("C", C), ("T1", T1), ("T2", T2))}
ok(rk["C"] == [64, 64, 1] and rk["T1"][0] == 8 and rk["T2"][1] == 8, "flattening ranks")
ok(all(flat_rank(T, (s,)) == 8 for T in (C, T1, T2) for s in range(4)), "single-site ranks")
print(f"   2C = T1 + T2 (8-, 4- and 2-dimensional blocks); ranks across XY|UV, XU|YV, XV|YU: C {rk['C']}, T1 {rk['T1']}, T2 {rk['T2']}")

# T1 = (N_X (x) 1 (x) N_U (x) 1) W1 with W1 = wire(X,Y) (x) wire(U,V) (x) wire(X,U): X and U also hold the label s
NX = np.zeros((8, 8, 8))          # N[out, i, s]
NU = np.zeros((8, 8, 8))
for i in range(8):
    for s in range(8):
        NX[i ^ s, i, s] = SIG[i ^ s, i]
        NU[i ^ s, i, s] = SIG[i, i ^ s]
eye = np.eye(8)
# W1[i,s | i' | j,s' | j'] = [i=i'][j=j'][s=s'];  axes X=(i,s), Y=i', U=(j,s'), V=j'
ok(np.array_equal(np.einsum("xis,yi,ujs,vj->xyuv", NX, eye, NU, eye), T1), "T1 = (N_X (x) 1 (x) N_U (x) 1) W1")
# T2 = (N_X (x) N_Y (x) 1 (x) 1) W2 with W2 = wire(X,U) (x) wire(V,Y) (x) wire(X,Y): X and Y hold the label
ok(np.array_equal(np.einsum("xis,ui,yjs,vj->xyuv", NX, eye, NU, eye), T2), "T2 = (N_X (x) N_Y (x) 1 (x) 1) W2")
ok(int((T1 ** 2).sum()) == 512 == int((T2 ** 2).sum()) and int((C ** 2).sum()) == 64, "norms: |T_i|^2 = |W_i|^2 = 512, |C|^2 = 64")

# The same conversion as a deterministic LOCC protocol.  Each holder of the label measures it in the Fourier
# basis of Z_2^3: Kraus operators K_k = N diag((-1)^(k.s)) / sqrt 8.  With kappa = k xor k', the branch is T1 with
# the sign (-1)^(kappa.s) on its s-th term; since s = x xor y, the signs (-1)^(kappa.x) at X and (-1)^(kappa.y)
# at Y remove it.  All 64 branches give T1/8, and their squared norms add up to |W1|^2.
CHR = np.array([[(-1) ** bin(a & b).count("1") for b in range(8)] for a in range(8)])
KX = np.einsum("xis,ks->kxis", NX, CHR) / math.sqrt(8)
KU = np.einsum("ujs,ks->kujs", NU, CHR) / math.sqrt(8)
for KK in (KX, KU):
    ok(np.allclose(np.einsum("kxis,kxjt->isjt", KK, KK).reshape(64, 64), np.eye(64)), "Kraus operators are complete")
tot1 = tot2 = 0.0
for k1 in range(8):
    for k2 in range(8):
        sg = CHR[k1 ^ k2]
        br = np.einsum("xis,yi,ujs,vj->xyuv", KX[k1], eye, KU[k2], eye)
        br = br * sg[:, None, None, None] * sg[None, :, None, None]             # correction at X and Y
        ok(np.allclose(br, T1 / 8), "every branch of W1 -> T1 is T1/8 after the correction")
        tot1 += float((br ** 2).sum())
        br = np.einsum("xis,ui,yjs,vj->xyuv", KX[k1], eye, KU[k2], eye)
        br = br * sg[:, None, None, None] * sg[None, None, :, None]             # correction at X and U
        ok(np.allclose(br, T2 / 8), "every branch of W2 -> T2 is T2/8 after the correction")
        tot2 += float((br ** 2).sum())
ok(close(tot1, 512.0) and close(tot2, 512.0), "W_i -> T_i with probability 1")

# T1 (+) T2 -> C: each site measures which summand it holds in the basis (|1> +- |2>)/sqrt 2.
DS = np.zeros((16,) * 4)
DS[:8, :8, :8, :8] = T1
DS[8:, 8:, 8:, 8:] = T2
KP = {1: np.hstack([eye, eye]) / math.sqrt(2), -1: np.hstack([eye, -eye]) / math.sqrt(2)}
ok(np.allclose(KP[1].T @ KP[1] + KP[-1].T @ KP[-1], np.eye(16)), "Kraus operators are complete")
good = total = 0.0
for sg in itertools.product((1, -1), repeat=4):
    br = np.einsum("ax,by,cu,dv,xyuv->abcd", KP[sg[0]], KP[sg[1]], KP[sg[2]], KP[sg[3]], DS, optimize=True)
    total += float((br ** 2).sum())
    if math.prod(sg) == 1:
        ok(np.allclose(br, C / 2), "even branches give C/2")
        good += float((br ** 2).sum())
    else:
        ok(np.allclose(br, (T1 - T2) / 4), "odd branches give (T1 - T2)/4")
ok(close(total, 1024.0) and close(good, 128.0) and close(good / total, 1 / 8), "T1 (+) T2 -> C with probability 1/8")
print("   W_i -> T_i (three wires -> one term) is a deterministic LOCC conversion (64 branches, all corrected);")
print("   T1 (+) T2 -> C succeeds in 8 of 16 branches, total probability 1/8, i.e. T1 (+) T2 >= sqrt(2) C")


# The same chain evaluated directly on the tensors for functionals that ARE spectral points (all 7 cuts of the
# four sites): 2^alpha f(C) <= f(T1) + f(T2) and f(T_i) <= f(W_i).
W1 = np.einsum("ia,jb,st->isajtb", eye, eye, eye)        # axes X=(i,s), Y=a, U=(j,t), V=b
W2 = np.einsum("ia,jb,st->isjtab", eye, eye, eye)        # axes X=(i,s), Y=(j,t), U=a, V=b   (wires X-U, Y-V, label X-Y)
OWN = {"C": [0, 1, 2, 3], "T1": [0, 1, 2, 3], "T2": [0, 1, 2, 3], "W1": [0, 0, 1, 2, 2, 3], "W2": [0, 0, 1, 1, 2, 3]}
TEN = {"C": C.astype(float), "T1": T1.astype(float), "T2": T2.astype(float), "W1": W1, "W2": W2}
for S in bipartitions(4):
    spec = {nm: marginal_spectrum(TEN[nm], OWN[nm], S) for nm in TEN}
    for al in (0.0, 0.3, 0.6, 1.0):
        fv = {nm: (float(len(ev)) if al == 0 else float((ev ** al).sum())) for nm, ev in spec.items()}
        ok(2 ** al * fv["C"] <= (fv["T1"] + fv["T2"]) * (1 + 1e-9), "2^alpha f(C) <= f(T1) + f(T2) for cut functionals")
        ok(fv["T1"] <= fv["W1"] * (1 + 1e-9) and fv["T2"] <= fv["W2"] * (1 + 1e-9), "f(T_i) <= f(W_i) for cut functionals")
print("   the chain 2^alpha f(C) <= f(T1) + f(T2) <= f(W1) + f(W2) holds for all 7 cut functionals, alpha = 0, 0.3, 0.6, 1")


def crossing_ok(d, quad, base=8, alpha=0.0):
    """base^D <= (base/2)^alpha (base^(S1+m1) + base^(S2+m2)) for every choice of the matching D
    (d = distances of normalised wires; the factor is 4^alpha for base 8, see README section B3)."""
    pref = (base / 2.0) ** alpha
    X_, Y_, U_, V_ = quad
    for (X, V, Y, U) in ((X_, V_, Y_, U_), (X_, Y_, U_, V_), (X_, U_, Y_, V_)):
        Dm = d[X, V] + d[Y, U]
        s1 = d[X, Y] + d[U, V] + min(d[X, U], d[X, V], d[Y, U], d[Y, V])
        s2 = d[X, U] + d[Y, V] + min(d[X, Y], d[X, V], d[U, Y], d[U, V])
        if base ** Dm > pref * (base ** s1 + base ** s2) * (1 + 1e-12):
            return False
    return True


def binor_ok(d, quad):
    a, b, c, e = quad
    sums = [d[a, b] + d[c, e], d[a, c] + d[b, e], d[a, e] + d[b, c]]
    return all(2 ** sums[i] <= (2 ** sums[(i + 1) % 3] + 2 ** sums[(i + 2) % 3]) * (1 + 1e-12) for i in range(3))


# consistency with the spectral points that are known: tree metrics at alpha = 0 ...
for k in (4, 5):
    for trial in range(400):
        fam = laminar_family(k)
        d = metric(k, dict(zip(fam, rng.dirichlet(np.ones(len(fam)) * 0.5))))
        for quad in itertools.combinations(range(k), 4):
            ok(crossing_ok(d, quad) and binor_ok(d, quad), "tree metrics satisfy the crossing inequalities")
# ... and (1-alpha) x any cut metric for alpha in [1/2, 1)
for trial in range(1500):
    al = float(rng.uniform(0.5, 1.0))
    d = (1 - al) * metric(4, dict(zip(bipartitions(4), rng.dirichlet(np.ones(7) * 0.4))))
    ok(crossing_ok(d, (0, 1, 2, 3), alpha=al), "cut metrics at alpha >= 1/2 satisfy the alpha-version")
print("   consistency: 800 random tree metrics (alpha = 0) and 1500 random cut metrics (alpha >= 1/2) satisfy them")
# every normalised cut metric satisfies the binor inequality; the crossing square with equality
for trial in range(2000):
    d = metric(4, dict(zip(bipartitions(4), rng.dirichlet(np.ones(7) * 0.4))))
    ok(binor_ok(d, (0, 1, 2, 3)), "binor inequality for normalised cut metrics")
ok(close(2 ** (dsq[0, 2] + dsq[1, 3]), 2 ** (dsq[0, 1] + dsq[2, 3]) + 2 ** (dsq[0, 3] + dsq[1, 2])), "binor: equality on the square")
# the crossing square at alpha = 0: sides t, diagonals 2t; Vrana-Christandl on the 4-cycle forces 4t >= 2
for base, tmax in ((2, 1.0), (4, 0.5), (8, 1 / 3)):
    for t in np.linspace(0.05, 1.2, 116):
        ok(crossing_ok(2 * t * dsq, (0, 1, 2, 3), base=base) == (t <= tmax + 1e-9), f"threshold for blocks of dimension {base}")
ok(not crossing_ok(dsq, (0, 1, 2, 3)) and 8 ** 2 > 2 * 8 ** 1.5, "crossing square excluded at alpha = 0")
ok(crossing_ok(dsq, (0, 1, 2, 3), base=4) and crossing_ok(dsq, (0, 1, 2, 3), base=2), "quaternion and complex blocks do not exclude it")
print(f"   crossing square (t = 1/2): 8^2 = 64 > 2 * 8^1.5 = {2 * 8 ** 1.5:.2f}  -> not an alpha = 0 price;")
print("   allowed scale t <= 1/log2(N) for blocks of dimension N = 2, 4, 8, while the 4-cycle needs t >= 1/2: only N = 8 excludes it")
# alpha-version: the (1-alpha)-scaled square (the one realised for alpha >= 1/2) violates it exactly for alpha < 1/7
for al in np.linspace(0.0, 0.99, 100):
    ok(crossing_ok((1 - al) * dsq, (0, 1, 2, 3), alpha=al) == (al >= 1 / 7 - 1e-9), "alpha threshold 1/7")
for nb in (1, 2):
    for al in np.linspace(0.0, 0.99, 100):
        ok(crossing_ok((1 - al) * dsq, (0, 1, 2, 3), base=2 ** nb, alpha=al), "smaller blocks never exclude the scaled square")
print("   alpha-version 8^D <= 4^alpha (8^(S1+m1) + 8^(S2+m2)): the (1-alpha)-scaled square violates it iff alpha < 1/7")
# a square of any scale (sides t, diagonals 2t) at exponent alpha: the crossing inequality gives t <= (1+2 alpha)/3,
# the projection of the 4-cycle onto a GHZ state (section 8) gives 4t >= 2 - 4 alpha, spanning trees give 3t >= 1 - alpha
for al in np.linspace(0.0, 0.99, 100):
    t_lo = max((1 - al) / 3, 0.5 - al)
    t_hi = min((1 - al) / 2, (1 + 2 * al) / 3)
    ok((t_lo > t_hi + 1e-12) == (al < 0.1 - 1e-9), "square of any scale excluded iff alpha < 1/10")
    for t in np.linspace(t_lo, (1 - al) / 2, 25):
        ok(crossing_ok(2 * t * dsq, (0, 1, 2, 3), alpha=al) == (t <= (1 + 2 * al) / 3 + 1e-9), "t <= (1 + 2 alpha)/3")
print("   square of any scale: needs 1/2 - alpha <= t <= (1 + 2 alpha)/3, impossible iff alpha < 1/10")
# pure 2|2 weights (c1, c2, c3), c3 smallest: excluded at alpha = 0 iff min(c1, c2) > 3 c3 + 1/3 (sufficient region)
nex = 0
for trial in range(3000):
    c = np.sort(rng.dirichlet(np.ones(3) * 0.6))
    theta = {frozenset({0, 1}): c[2], frozenset({0, 3}): c[1], frozenset({0, 2}): c[0]}
    bad = not crossing_ok(metric(4, theta), (0, 1, 2, 3))
    nex += bad
    crit = 8 ** (3 * c[0] - c[1]) + 8 ** (3 * c[0] - c[2])
    ok(bad == (crit < 1) or abs(crit - 1) < 1e-9, "excluded region for pure 2|2 weights")
print(f"   pure 2|2 weights c1 >= c2 >= c3 (sum 1): excluded at alpha = 0 iff 8^(3 c3 - c1) + 8^(3 c3 - c2) < 1  ({nex} of 3000 samples)")

# ----------------------------------------------------------------------------------------------
section("8  projection of a cycle of pairs of dimension N onto a GHZ state (progression-free set S)")


def best_ap_free(N):
    best = ()
    for mask in range(1, 1 << N):
        S = [i for i in range(N) if mask >> i & 1]
        if len(S) <= len(best):
            continue
        Sset = set(S)
        if all(((a + b) * ((N + 1) // 2)) % N not in Sset for a in S for b in S if a != b):
            best = tuple(S)
    return best


for N in (5, 7, 9, 11, 13):
    S = best_ap_free(N)
    Sset = set(S)
    half = (N + 1) // 2
    surv = [(i, j, kk) for i in range(N) for j in range(N) for kk in range(N)
            if (j - i) % N in Sset and (kk - j) % N in Sset and ((kk - i) * half) % N in Sset]
    ok(sorted(surv) == sorted((i, (i + s) % N, (i + 2 * s) % N) for i in range(N) for s in S), "surviving triples")
    for proj in (lambda t: (t[0], t[1]), lambda t: (t[1], t[2]), lambda t: (t[2], t[0])):
        ok(len({proj(t) for t in surv}) == len(surv) == N * len(S), "the surviving triples form a matching")
    if N <= 7:
        T = np.zeros((N * N,) * 3)
        for (i, j, kk) in surv:
            T[i * N + j, j * N + kk, kk * N + i] = N ** -1.5
        for site in range(3):
            ev = marginal_spectrum(T, [0, 1, 2], {site})
            ok(len(ev) == N * len(S) and np.allclose(ev, 1 / N ** 3), "projected state = sqrt(p) GHZ")
        ok(close(float((T ** 2).sum()), len(S) / N ** 2), "success probability |S| / N^2")
    print(f"   triangle, N={N:2d}: |S|={len(S)}, GHZ dimension {N * len(S):3d} = N^{math.log(N * len(S)) / math.log(N):.3f}, probability |S|/N^2 = N^-{2 - math.log(len(S)) / math.log(N):.3f}")



def best_free3(N):
    """Largest S in Z_N without solutions of a + b + c = 3 d other than a = b = c = d (N coprime to 6)."""
    inv3 = pow(3, -1, N)
    best = ()
    for mask in range(1, 1 << N):
        S = [i for i in range(N) if mask >> i & 1]
        if len(S) <= len(best):
            continue
        Sset = set(S)
        if all(((a + b + c) * inv3) % N not in Sset
               for a in S for b in S for c in S if not (a == b == c)):
            best = tuple(S)
    return best


for N in (5, 7, 11):
    S = best_free3(N)
    Sset, inv3 = set(S), pow(3, -1, N)
    # 4-cycle 0-1-2-3-0 with indices i, j, k, l on its edges; site 0 holds (l, i), site 1 (i, j), ...
    surv = [(i, j, kk, l) for i in range(N) for j in range(N) for kk in range(N) for l in range(N)
            if (j - i) % N in Sset and (kk - j) % N in Sset and (l - kk) % N in Sset and ((l - i) * inv3) % N in Sset]
    ok(sorted(surv) == sorted((a, (a + sv) % N, (a + 2 * sv) % N, (a + 3 * sv) % N) for a in range(N) for sv in S), "surviving 4-tuples")
    for proj in (lambda t: (t[3], t[0]), lambda t: (t[0], t[1]), lambda t: (t[1], t[2]), lambda t: (t[2], t[3])):
        ok(len({proj(t) for t in surv}) == len(surv) == N * len(S), "the surviving 4-tuples form a matching")
    print(f"   4-cycle, N={N:2d}: |S|={len(S)}, GHZ on four sites of dimension {N * len(S)}, probability |S|/N^3")

# ----------------------------------------------------------------------------------------------
section("9  arithmetic quoted in the README")
# star metric: (sum of squared sides) - (sum of squared diagonals) for d(u,v) = th_u + th_v on a 4-cycle 0-1-2-3
for trial in range(500):
    th = rng.dirichlet(np.ones(4))
    lhs = (th[0] + th[1]) ** 2 + (th[1] + th[2]) ** 2 + (th[2] + th[3]) ** 2 + (th[3] + th[0]) ** 2
    lhs -= (th[0] + th[2]) ** 2 + (th[1] + th[3]) ** 2
    ok(close(lhs, (th[0] - th[2]) ** 2 + (th[1] - th[3]) ** 2 + 2 * (th[0] + th[2]) * (th[1] + th[3])), "star identity")
# three sites: lower bounds on the perimeter P of any LOCC price with exponent alpha
for al in np.linspace(0, 1, 101):
    lo = max(1.5 * (1 - al), 2 - 3 * al)
    ok(lo <= 2 * (1 - al) + 1e-12 <= 3 * (1 - al) + 1e-12, "known value 2(1-alpha) lies in the allowed band")
    ok((2 - 3 * al > 1.5 * (1 - al) + 1e-12) == (al < 1 / 3 - 1e-12) or abs(al - 1 / 3) < 1e-9, "the two lower bounds cross at 1/3")
# the band implies, through the rate formula, E*(r) >= 3/2 + x/2 for x = r / log q in [0, 1]
for xr in (0.0, 0.25, 0.5, 1.0):
    vals = [(xr * al + max(1.5 * (1 - al), 2 - 3 * al)) / (1 - al) for al in np.linspace(0, 0.999, 1000)]
    ok(abs(min(vals) - (1.5 + xr / 2)) < 2e-3, "lower bound on the triangle -> GHZ rate from the band")
# rate bounds from cut-type functionals: triangle -> GHZ: inf_alpha (r alpha + 2(1-alpha)) / (1-alpha) = 2
for r in (0.0, 0.5, 1.0, 3.0):
    vals = [(r * al + 2 * (1 - al)) / (1 - al) for al in np.linspace(0, 0.99, 100)]
    ok(close(min(vals), 2.0), "triangle -> GHZ: known functionals give exactly 2")
    vals = [(r * al + (1 - al)) / (2 * (1 - al)) for al in np.linspace(0, 0.99, 100)]
    ok(close(min(vals), 0.5), "GHZ -> triangle: known functionals give exactly 1/2")
# Vrana-Christandl 2019, Theorem 1 on the qubit triangle: H(P) = 3, constraints x_i >= 0, x_i + x_j >= 1
grid = [i / 4 for i in range(0, 9)]
best = min(a + b + c for a in grid for b in grid for c in grid if a + b >= 1 and b + c >= 1 and a + c >= 1)
ok(close(3 - best, 1.5), "combing bound for the triangle is 3/2")
print("   star identity; band max(3/2 (1-a), 2-3a) <= P <= 3(1-a) contains the known value 2(1-a);")
print("   cut-type functionals give rate exactly 2 (triangle -> GHZ) and 1/2 (GHZ -> triangle) at every exponent r;")
print("   the combing bound of Vrana-Christandl 2019 on the triangle evaluates to 3/2")

print(f"   [{time.time() - TSEC[-1]:.1f} s]")
print(f"{NCHECK} checks, {time.time() - T0:.1f} s")
print("ALL PASS")
