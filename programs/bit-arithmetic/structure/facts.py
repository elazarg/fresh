"""Machine checks of the structural statements in NOTES.md (all exact F_2 algebra on the certified
transfer matrices).  usage: facts.py d"""
import sys
import numpy as np
from core import *
import f2

d = int(sys.argv[1]) if len(sys.argv) > 1 else 16
B = Basis(2, d)
nk = [B.n(k) for k in range(d + 1)]
I = np.eye(B.N, dtype=np.uint8)

def profile(rows):
    tot = f2.rank(rows)
    cum = [tot - f2.rank(rows[:, nk[k]:]) if nk[k] < B.N else tot for k in range(d + 1)]
    pr = [cum[0]] + [cum[i] - cum[i - 1] for i in range(1, d + 1)]
    while pr and pr[-1] == 0:
        pr.pop()
    return pr

# F1  rank of T_c on V_k and the quasi-polynomial round((k+2)^2/6)
R = [[f2.rank(B.M[c][:nk[k]]) for k in range(d + 1)] for c in range(3)]
assert R[0] == R[1] == R[2]
pred = [((k + 2) ** 2 + 2) // 6 if ((k + 2) ** 2) % 6 != 3 else ((k + 2) ** 2) // 6 for k in range(d + 1)]
print("F1 rank T_c|V_k        :", R[0])
print("F1 nearest int (k+2)^2/6:", pred, "MATCH" if pred == R[0] else "MISMATCH")

# F2  kappa(k) = least j with T_c V_k inside V_j ; generic value floor(2k/3)
kap = []
profs = []
for k in range(d + 1):
    rows = B.M[0][:nk[k]]
    mx = np.nonzero(rows.any(axis=0))[0].max()
    kap.append(B.degs[mx])
    profs.append(profile(rows))
print("F2 kappa(k)   :", kap)
print("F2 floor(2k/3):", [2 * k // 3 for k in range(d + 1)])
print("F2 k where kappa(k) != floor(2k/3):", [k for k in range(d + 1) if kap[k] != 2 * k // 3])

# F3  degree profile of T_0 V_k versus the generic one
def generic(k):
    m = k // 2
    pr = list(range(1, m + 2))
    i = 1
    while True:
        v = (m + 1 - 3 * i) if k % 2 == 0 else (m + 3 - 3 * i)
        if v <= 0:
            break
        pr.append(v); i += 1
    return pr
bad = [k for k in range(d + 1) if profs[k] != generic(k)]
print("F3 degrees k where the profile of T_0 V_k is not the generic one:", bad)
for k in bad[:6]:
    print(f"     k={k}: actual {profs[k]}\n          generic {generic(k)}")

# F4  functions of degree <= k supported on one class:  V_k ∩ ker T_0 ∩ ker T_1 = chi_2 . V_{k-1}
ok = True
for k in range(1, d + 1):
    W = I[:nk[k]]
    for c in (0, 1):
        K = f2.kernel(f2.mul(W, B.M[c]))
        W = f2.mul(K, W)
    A = f2.rref(f2.mul(W, B.M[2]))[0]
    Bm = f2.rref(B.M[2][:nk[k - 1]])[0]
    same = A.shape == Bm.shape and (A == Bm).all()
    ok &= same
print("F4 T_2(V_k ∩ ker T_0 ∩ ker T_1) == T_2(V_{k-1}) for all k <=", d, ":", ok)

# F5  shift doubling
A = np.concatenate([B.M[0] ^ B.M[1], B.M[0] ^ B.M[2]], axis=1)
Sh = f2.kernel(A)                       # psi in V_d with T_0 psi = T_1 psi = T_2 psi (= phi), psi = phi o shift
res = []
for k in range(d // 2 + 1):
    need = None
    for D in range(d + 1):
        S2 = f2.intersect(Sh, I[:nk[D]])
        if len(S2) and f2.rank(f2.intersect(f2.rref(f2.mul(S2, B.M[0]))[0], I[:nk[k]])) == nk[k]:
            need = D; break
    res.append(need)
print("F5 least D with shift(V_k) inside V_D, k=0..d/2:", res, "== 2k:", res == [2 * k for k in range(d // 2 + 1)])

# F6  degrees of rho o shift^j, rho = rainbow indicator (level 3, degree 3)
#     rho: the element of V_3 that is 1 exactly on strings starting with a permutation of 0,1,2
from itertools import permutations
P3 = B.P[:nk[3]]
target = np.array([1 if to_string(p, 3)[:3] in {"".join(q) for q in permutations("012")} else 0 for p in P3], dtype=np.uint8)
x = f2.mul(target.reshape(1, -1), inv2(B.parP[:nk[3], :nk[3]]).T)   # coefficients of rho in b_0..b_9
rho = np.zeros((1, B.N), dtype=np.uint8); rho[0, :nk[3]] = x
# verify rho on all 3-digit strings
for p in all_points(2, 4):
    val = int((rho[0].astype(np.int64) @ B.sig(p).astype(np.int64)) & 1)
    assert val == (len(set(to_string(p, 4)[:3])) == 3)
degs = [3]
cur = rho
for j in range(1, 6):
    # psi with psi M_c = cur for all c
    Astack = np.concatenate([B.M[0], B.M[1], B.M[2]], axis=1)
    tgt = np.concatenate([cur, cur, cur], axis=1)
    # solve x Astack = tgt
    K = f2.kernel(np.concatenate([tgt, Astack], axis=0))
    sol = [r for r in K if r[0] == 1]
    if not sol:
        break
    cur = sol[0][1:].reshape(1, -1)
    degs.append(B.degs[np.nonzero(cur[0])[0].max()])
print("F6 degree of rho o shift^j, j=0,1,..:", degs)
