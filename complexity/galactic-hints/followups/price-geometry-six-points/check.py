#!/usr/bin/env python3
"""Checks for README.md in this folder (candidate 6 of complexity/galactic-hints/SURVEY.md, section 6).

Run from the workspace root:
    .venv/bin/python -B complexity/galactic-hints/followups/price-geometry-six-points/check.py

Exact unless a line says otherwise: fractions, sympy identities, z3 linear programs whose
optimum is re-verified in fractions.  "arb" = 200-bit ball arithmetic (python-flint), used to
compare sums of square roots or powers of 8 rigorously.  "float" = floating point, used only
for the sampling statements of section 6 (marked there).

Notation.  A finite (pseudo)metric is stored by its SQUARED distances D2[(i, j)], i < j.
    T    triangle inequality
    Q    four-point inequality   d(x,z)^2 + d(y,w)^2 <= d(x,y)^2 + d(y,z)^2 + d(z,w)^2 + d(w,x)^2
    P    Ptolemy                 d(x,z) d(y,w) <= d(x,y) d(z,w) + d(y,z) d(w,x)
    C    Berg-Nikolaev Cauchy-Schwarz   d(x,z)^2 + d(y,w)^2 <= d(x,y)^2 + d(z,w)^2 + 2 d(y,z) d(w,x)
    B    box (Gromov/Sturm):  0 <= (1-s)(1-t) d(x,y)^2 + s(1-t) d(y,z)^2 + st d(z,w)^2
                                   + (1-s)t d(w,x)^2 - s(1-s) d(x,z)^2 - t(1-t) d(y,w)^2,  s,t in [0,1]
each for every labelling.  flags() prints e.g. 'TQP--' (C and B fail).
"""
import itertools
import math
import random
import time
from fractions import Fraction as F
from math import isqrt

import numpy as np
import sympy as sp
import z3
from flint import arb, ctx

ctx.prec = 200
T0 = time.time()
NCHECK = 0
rng = random.Random(20261203)


def ok(label, cond, detail=""):
    global NCHECK
    if not cond:
        raise SystemExit(f"FAIL  {label}  {detail}")
    NCHECK += 1
    print(f"  ok  {label}" + (f"   [{detail}]" if detail else ""))


# --------------------------------------------------------------------------------------
# exact tests on squared distances
# --------------------------------------------------------------------------------------
def box_min(A, B, C, D, P, Q):
    """Exact minimum over [0,1]^2 of the box form (A..D squared sides xy, yz, zw, wx; P, Q
    squared diagonals xz, yw).  A quadratic on a square attains its minimum at a corner, at a
    critical point of an edge, or at an interior critical point (a singular interior critical
    set reaches the boundary at the same value).  Works for Fractions and floats."""
    K = A - B + C - D
    ls, lt = B - A - P, D - A - Q

    def E(s, t):
        return P * s * s + Q * t * t + K * s * t + ls * s + lt * t + A

    z, o = A * 0, A * 0 + 1
    cand = [(z, z), (z, o), (o, z), (o, o)]
    for s in (z, o):
        if Q > 0:
            t = -(lt + K * s) / (2 * Q)
            if 0 < t < 1:
                cand.append((s, t))
    for t in (z, o):
        if P > 0:
            s = -(ls + K * t) / (2 * P)
            if 0 < s < 1:
                cand.append((s, t))
    det = 4 * P * Q - K * K
    if det != 0:
        s = (-2 * Q * ls + K * lt) / det
        t = (-2 * P * lt + K * ls) / det
        if 0 < s < 1 and 0 < t < 1:
            cand.append((s, t))
    return min((E(s, t), s, t) for s, t in cand)


def le_sqrt_sum(X, Y, Z):
    """sqrt(X) <= sqrt(Y) + sqrt(Z), exactly, for rationals >= 0."""
    r = X - Y - Z
    return r <= 0 or r * r <= 4 * Y * Z


def le_plus_2sqrt(L, R, M):
    """L <= R + 2 sqrt(M), exactly."""
    r = L - R
    return r <= 0 or r * r <= 4 * M


def sq(D2, i, j):
    return 0 if i == j else (D2[(i, j)] if i < j else D2[(j, i)])


def pairings(q):
    a, b, c, e = q          # the three cyclic orders x, y, z, w (diagonals xz and yw)
    return [(a, b, c, e), (a, c, b, e), (a, b, e, c)]


def report(D2, n):
    res = dict(triangle=True, quad=True, ptolemy=True, cs=True, box=True)
    for i, j, k in itertools.combinations(range(n), 3):
        for (a, b, c) in ((i, j, k), (j, k, i), (k, i, j)):
            if not le_sqrt_sum(sq(D2, a, b), sq(D2, a, c), sq(D2, c, b)):
                res['triangle'] = False
    worst = None
    for q in itertools.combinations(range(n), 4):
        for (x, y, z, w) in pairings(q):
            A, B, C, D = sq(D2, x, y), sq(D2, y, z), sq(D2, z, w), sq(D2, w, x)
            P, Q = sq(D2, x, z), sq(D2, y, w)
            if P + Q > A + B + C + D:
                res['quad'] = False
            if not le_sqrt_sum(P * Q, A * C, B * D):
                res['ptolemy'] = False
            if not (le_plus_2sqrt(P + Q, A + C, B * D) and le_plus_2sqrt(P + Q, B + D, A * C)):
                res['cs'] = False
            m = box_min(A, B, C, D, P, Q)
            if worst is None or m[0] < worst[0]:
                worst = m + ((x, y, z, w),)
    res['boxmin'] = worst
    res['box'] = worst is None or worst[0] >= 0
    return res


def flags(r):
    return ''.join(k[0].upper() if r[k] else '-' for k in ('triangle', 'quad', 'ptolemy', 'cs', 'box'))


def from_dist(d):
    """d: dict of distances (rationals); returns squared distances with keys i < j."""
    return {(min(i, j), max(i, j)): F(v) ** 2 for (i, j), v in d.items()}


def arb_sqrt(q):
    q = F(q)
    return arb(q.numerator).sqrt() / arb(q.denominator).sqrt()


# --------------------------------------------------------------------------------------
print("1. Four points: triangle + four-point + Ptolemy (+ CS) against the box inequalities")
# --------------------------------------------------------------------------------------
s, t = sp.symbols('s t')
A, B, C, D, P, Q = sp.symbols('A B C D P Q')
BOX = ((1 - s) * (1 - t) * A + s * (1 - t) * B + s * t * C + (1 - s) * t * D
       - s * (1 - s) * P - t * (1 - t) * Q)
half = sp.Rational(1, 2)
ok("box at s = t = 1/2 is one quarter of the four-point slack",
   sp.expand(4 * BOX.subs({s: half, t: half}) - (A + B + C + D - P - Q)) == 0)

# box from two inserted sites m = [x,z]_s, n = [y,w]_t and three uses of (CN)
Dmn, Dmy, Dmw = sp.symbols('Dmn Dmy Dmw')
cn1 = (1 - t) * Dmy + t * Dmw - t * (1 - t) * Q - Dmn        # n on [y,w], seen from m
cn2 = (1 - s) * A + s * B - s * (1 - s) * P - Dmy            # m on [x,z], seen from y
cn3 = (1 - s) * D + s * C - s * (1 - s) * P - Dmw            # m on [x,z], seen from w
ok("box = d(m,n)^2 + CN slack + (1-t) CN slack + t CN slack   (2 inserted sites, 3 uses of CN)",
   sp.expand(BOX - (Dmn + cn1 + (1 - t) * cn2 + t * cn3)) == 0)

E1 = from_dist({(0, 1): 1, (1, 2): 1, (0, 2): 2, (0, 3): 2, (1, 3): 2, (2, 3): 2})
r = report(E1, 4)
ok("E1 = {d01 = d12 = 1, d02 = d03 = d13 = d23 = 2}: T, Q, P, C hold; box fails",
   flags(r) == 'TQPC-', f"min box = {r['boxmin'][0]} at (s,t) = ({r['boxmin'][1]},{r['boxmin'][2]}), cycle {r['boxmin'][3]}")
ok("E1: the violated box value is exactly -1/16", r['boxmin'][0] == F(-1, 16))
ok("E1: site 1 is the midpoint of 0 and 2, and CN there seen from 3 fails: d(3,1)^2 = 4 > (4 + 4)/2 - 1 = 3",
   E1[(0, 1)] == E1[(1, 2)] == E1[(0, 2)] / 4
   and E1[(1, 3)] > (E1[(0, 3)] + E1[(2, 3)]) / 2 - E1[(0, 2)] / 4)
E1s = from_dist({(0, 1): 1, (1, 2): 1, (0, 2): 2, (0, 3): 2, (1, 3): F(9, 5), (2, 3): 2})
r = report(E1s, 4)
ok("E1' (d13 = 9/5): the same flags, box still fails", flags(r) == 'TQPC-' and r['boxmin'][0] == F(-1, 225),
   f"min box = {r['boxmin'][0]}")
E2 = from_dist({(0, 1): 1, (1, 2): 3, (2, 3): 3, (0, 3): 1, (0, 2): 4, (1, 3): 1})
r = report(E2, 4)
ok("E2 = {sides 1,3,3,1; diagonals 4,1}: T, Q, P hold; C and box fail", flags(r) == 'TQP--',
   f"min box = {r['boxmin'][0]}")
E3 = from_dist({(0, 1): 1, (1, 2): 1, (2, 3): 1, (0, 3): 1, (0, 2): 2, (1, 3): 1})
ok("unit 4-cycle with diagonals 2, 1: T and P hold, Q fails (P does not imply Q)", flags(report(E3, 4))[:3] == 'T-P')
E4 = {(0, 1): F(1), (1, 2): F(1), (2, 3): F(1), (0, 3): F(3), (0, 2): F(3), (1, 3): F(3)}
r = report(E4, 4)
ok("Toyoda 2020, Example 1.2 (1,1,1,sqrt3; sqrt3,sqrt3): T and Q hold, P fails (Q does not imply P)",
   flags(r) == 'TQ---', f"min box = {r['boxmin'][0]}")

n_tri = n_box = n_gap = 0
for _ in range(6000):
    D2 = {p: F(rng.randint(1, 12)) ** 2 for p in itertools.combinations(range(4), 2)}
    r = report(D2, 4)
    if not r['triangle']:
        continue
    n_tri += 1
    if r['box']:
        n_box += 1
        assert r['quad'] and r['ptolemy'] and r['cs']
    elif r['quad'] and r['ptolemy'] and r['cs']:
        n_gap += 1
ok("random integer 4-point metrics: box implies Q, P, C in every sample; the gap is not rare",
   n_box > 100 and n_gap > 50, f"{n_tri} metrics, {n_box} satisfy box, {n_gap} satisfy T+Q+P+C but not box")

# --------------------------------------------------------------------------------------
print("2. Five points: Anand's selection inequality  L + r_{e+3} <= 3 S  (arXiv:2611.36285, Thm 1.1)")
# --------------------------------------------------------------------------------------
ORDERS5 = [(0,) + p for p in itertools.permutations(range(1, 5)) if p[0] < p[3]]   # 12 cyclic orders


def selection_slacks(dist, key, pts=range(5)):
    """For every cyclic labelling z_0..z_4 of pts and every e with s_e a longest side, yield
    3S - L - r_{e+3}.  dist(i,j): distance (any number type); key(i,j): exact quantity ordering
    the sides (e.g. the squared distance)."""
    pts = list(pts)
    for o0 in ORDERS5:
        o = [pts[i] for i in o0]
        side = [dist(o[i], o[(i + 1) % 5]) for i in range(5)]
        diag = [dist(o[i], o[(i + 2) % 5]) for i in range(5)]
        keys = [key(o[i], o[(i + 1) % 5]) for i in range(5)]
        S, L = sum(side[1:], side[0]), sum(diag[1:], diag[0])
        for e in range(5):
            if keys[e] == max(keys):
                vtx = o[(e + 3) % 5]
                rr = [dist(vtx, w) for w in o if w != vtx]
                yield 3 * S - L - sum(rr[1:], rr[0]), o, e


line = [0, 0, 2, 2, 1]
d_line = lambda i, j: F(abs(line[i] - line[j]))
ok("points 0,0,2,2,1 on a line: equality (Anand, Thm 1.1, sharpness)",
   min(x[0] for x in selection_slacks(d_line, d_line)) == 0)
worst = None
for _ in range(300):
    pts = [(rng.randint(-9, 9), rng.randint(-9, 9)) for _ in range(5)]
    d2 = lambda i, j: (pts[i][0] - pts[j][0]) ** 2 + (pts[i][1] - pts[j][1]) ** 2
    sl = min(x[0] for x in selection_slacks(lambda i, j: arb(d2(i, j)).sqrt(), d2))
    assert not (sl < 0), pts
    worst = sl if worst is None or sl.mid() < worst.mid() else worst
ok("300 random planar integer 5-point sets, all labellings: never violated (arb)", True,
   f"least slack {float(worst.mid()):.4f}")


def pseudo5(OA, AB, BC, CO, OB, AC, delta=0):
    """z = (O, A, A', B, C).  delta = 0: A' = A (five labels on four points).  delta > 0: A' is a
    distinct point with d(A, A') = delta and d(A', X) = d(A, X) + delta (a hair at A)."""
    lab = ['O', 'A', "A'", 'B', 'C']
    dd = {('O', 'A'): OA, ('A', 'B'): AB, ('B', 'C'): BC, ('C', 'O'): CO, ('O', 'B'): OB, ('A', 'C'): AC}

    def d(i, j):
        a, b = lab[i], lab[j]
        if a == b:
            return F(0)
        if {a, b} == {'A', "A'"}:
            return F(delta)
        off = delta if "A'" in (a, b) else 0
        a, b = a.rstrip("'"), b.rstrip("'")
        return F(dd[(a, b)] if (a, b) in dd else dd[(b, a)]) + off
    return d


for name, vals, want in (("F1 = (OA,AB,BC,CO,OB,AC) = (15,15,3,3,5,18)", (15, 15, 3, 3, 5, 18), 'TQP--'),
                         ("F2 = (480,448,64,32,88,505)", (480, 448, 64, 32, 88, 505), 'TQPC-')):
    for delta in (0, F(1, 10)):
        d = pseudo5(*vals, delta=delta)
        D2 = {(i, j): d(i, j) ** 2 for i in range(5) for j in range(i + 1, 5)}
        r = report(D2, 5)
        m = min(selection_slacks(d, d), key=lambda x: x[0])
        where = "z = (O,A,A,B,C)" if delta == 0 else "A' split off at distance 1/10 (five distinct points)"
        ok(f"{name}, {where}: flags {want}, selection inequality violated",
           flags(r) == want and m[0] < 0, f"3S - L - r = {m[0]} at order {m[1]}, e = {m[2]}")

# exhaustive small integer pseudometrics (numpy, integers stored exactly in floats)
pairs5 = list(itertools.combinations(range(5), 2))
I5 = {p: k for k, p in enumerate(pairs5)}
ix = lambda i, j: I5[(min(i, j), max(i, j))]
base = 4
nn = np.arange(base ** 10, dtype=np.int64)
X = np.empty((len(nn), 10))
for k in range(10):
    X[:, k] = nn % base
    nn = nn // base
keep = np.ones(len(X), bool)
for i, j, k in itertools.combinations(range(5), 3):
    a_, b_, c_ = X[:, ix(i, j)], X[:, ix(j, k)], X[:, ix(i, k)]
    keep &= (a_ <= b_ + c_) & (b_ <= a_ + c_) & (c_ <= a_ + b_)
X = X[keep]
qd = np.ones(len(X), bool)
pt = np.ones(len(X), bool)
for q in itertools.combinations(range(5), 4):
    for (x, y, z, w) in pairings(q):
        A_, B_, C_, D_ = X[:, ix(x, y)], X[:, ix(y, z)], X[:, ix(z, w)], X[:, ix(w, x)]
        P_, Q_ = X[:, ix(x, z)], X[:, ix(y, w)]
        qd &= P_ * P_ + Q_ * Q_ <= A_ * A_ + B_ * B_ + C_ * C_ + D_ * D_
        pt &= P_ * Q_ <= A_ * C_ + B_ * D_
tot = X.sum(axis=1)
bad = np.zeros(len(X), bool)
for o in ORDERS5:
    sides = np.stack([X[:, ix(o[i], o[(i + 1) % 5])] for i in range(5)], axis=1)
    S_ = sides.sum(axis=1)
    mx = sides.max(axis=1)
    for e in range(5):
        vtx = o[(e + 3) % 5]
        rr = sum(X[:, ix(vtx, w)] for w in range(5) if w != vtx)
        bad |= (sides[:, e] == mx) & (tot + rr > 4 * S_)       # L + r > 3S  <=>  total + r > 4S
ok("all 5-label pseudometrics with entries 0..3: T alone allows violations, T+Q or T+P none",
   int(bad.sum()) > 0 and int((bad & qd).sum()) == 0 and int((bad & pt).sum()) == 0,
   f"{len(X)} pseudometrics, {int(bad.sum())} violate; {int(qd.sum())} satisfy Q, {int(pt.sum())} satisfy P")

# --------------------------------------------------------------------------------------
print("3. Lebedeva's six-point space (Toyoda, arXiv:2411.13877, section 2, Theorem 2.4)")
# --------------------------------------------------------------------------------------
NAMES = ['x0', 'x1', 'y0', 'y1', 'z0', 'z1']
PTS = {'x0': (-4, 0, 0), 'x1': (4, 0, 0), 'y0': (0, -4, 0), 'y1': (0, 4, 0), 'z0': (1, 1, -2), 'z1': (1, 1, 2)}


def lebedeva(eps):
    D2 = {}
    for i in range(6):
        for j in range(i + 1, 6):
            p, q = PTS[NAMES[i]], PTS[NAMES[j]]
            D2[(i, j)] = F(sum((a - b) ** 2 for a, b in zip(p, q)))
    D2[(4, 5)] = (F(4) + eps) ** 2
    return D2


def six_point_slack(g, a, b, c, s, t):
    """Right side minus left side of Toyoda's six-point inequality (arXiv:2411.13877,
    Theorem 1.3); g(u, v) = squared distance, a, b, c, s, t in [0,1], a <= s."""
    lhs = (s * t * a * ((1 - t) * (1 - a) + (1 - s) * t * b) * g('x0', 'x1')
           + s * (1 - t) * t * (1 - b) * b * g('y0', 'y1') + a * b * (1 - c) * c * g('z0', 'z1'))
    rhs = ((1 - s) * t * a * b * (1 - c) * g('x0', 'z0') + s * t * a * b * (1 - c) * g('x1', 'z0')
           + (1 - t) * a * b * (1 - c) * g('y1', 'z0')
           + (1 - s) * t * a * b * c * g('x0', 'z1') + s * t * a * b * c * g('x1', 'z1')
           + (1 - t) * a * b * c * g('y1', 'z1')
           + s * (1 - t) * t * (1 - a) * (1 - b) * g('x0', 'y0') + s * (1 - t) * t * a * (1 - b) * g('x1', 'y0')
           + (1 - t) * t * (s - a) * b * g('x0', 'y1'))
    return rhs - lhs


def g_of(D2):
    return lambda p, q: sq(D2, NAMES.index(p), NAMES.index(q))


# hypotheses (2.5) of Toyoda: the open diagonals x0x1, y0y1 meet in one point (the origin); the
# open segment z0z1 meets the closed quadrilateral |x| + |y| <= 4, z = 0, in (1,1,0), which lies
# on no diagonal (axis) and no side.
ok("configuration satisfies Toyoda's (2.5): diagonals cross at the origin; z0z1 pierces the quadrilateral at (1,1,0)",
   PTS['z0'][:2] == PTS['z1'][:2] == (1, 1) and PTS['z0'][2] < 0 < PTS['z1'][2] and 1 + 1 < 4 and 1 != 0)
EPS = F(1, 4)
r0, r1, r2 = report(lebedeva(F(0)), 6), report(lebedeva(EPS), 6), report(lebedeva(F(47, 100)), 6)
ok("eps = 0 (Euclidean): everything holds", flags(r0) == 'TQPCB')
ok("eps = 1/4: T, Q, P, C and all 45 box forms hold (exact minimisation)",
   flags(r1) == 'TQPCB', f"least box minimum {r1['boxmin'][0]}")
ok("eps = 47/100: the same, hence for all 0 <= eps <= 47/100 (each box minimum is concave in d(z0,z1)^2; "
   "T, P, C are monotone in it)", flags(r2) == 'TQPCB')
ok("box fails at eps = 0.47214 and holds at 0.47213 (threshold sqrt(20) - 4 = 0.472136)",
   report(lebedeva(F(47214, 100000)), 6)['box'] is False and report(lebedeva(F(47213, 100000)), 6)['box'] is True)

D2L = lebedeva(EPS)
worst, count = None, 0
for five in itertools.combinations(range(6), 5):
    dist = lambda i, j: arb_sqrt(sq(D2L, i, j))
    key = lambda i, j: sq(D2L, i, j)
    for sl, o, e in selection_slacks(dist, key, five):
        count += 1
        assert sl > 0, (five, o, e)      # arb: certainly positive
        worst = sl if worst is None or sl.mid() < worst.mid() else worst
ok("eps = 1/4: the selection inequality holds on all six 5-subsets, all labellings (arb)", True,
   f"{count} instances, least slack {float(worst.mid()):.4f}")

h = F(1, 2)
par = (h, h, h, F(2, 3), F(3, 4))                      # a, b, c, s, t
ok("eps = 0: equality in the six-point inequality at (a,b,c,s,t) = (1/2,1/2,1/2,2/3,3/4)",
   six_point_slack(g_of(lebedeva(F(0))), *par) == 0)
for eps in (F(1, 1000), EPS, F(47, 100)):
    val = six_point_slack(g_of(lebedeva(eps)), *par)
    ok(f"eps = {eps}: six-point inequality violated, slack = -(8 eps + eps^2)/16", val == -(8 * eps + eps * eps) / 16 < 0,
       f"slack = {val}")


# normalisation constraints: Zhou (Anand Thm 2.2): 4 sum a_i a_j P_ij <= (sum a)^2, and the
# cut-packing bound P >= convex combination of cut metrics (locc-spectrum-wires, section D).
def solve(M, rhs):
    """Gauss-Jordan over the rationals; returns None if singular."""
    n = len(M)
    Aug = [list(M[i]) + [rhs[i]] for i in range(n)]
    for col in range(n):
        piv = next((r_ for r_ in range(col, n) if Aug[r_][col] != 0), None)
        if piv is None:
            return None
        Aug[col], Aug[piv] = Aug[piv], Aug[col]
        pv = Aug[col][col]
        Aug[col] = [x / pv for x in Aug[col]]
        for r_ in range(n):
            if r_ != col and Aug[r_][col] != 0:
                f = Aug[r_][col]
                Aug[r_] = [x - f * y for x, y in zip(Aug[r_], Aug[col])]
    return [Aug[i][n] for i in range(n)]


def Z_exact(d, n):
    """max over the simplex of 4 sum_{i<j} a_i a_j d_ij, exactly (critical points of all faces
    with a nonsingular system d_II x = 1; a singular critical face passes its value to a smaller face)."""
    best = F(0)
    for r_ in range(2, n + 1):
        for I in itertools.combinations(range(n), r_):
            x = solve([[d[i][j] for j in I] for i in I], [F(1)] * r_)
            if x is None or sum(x) <= 0 or min(x) <= 0:
                continue
            best = max(best, 2 / sum(x))
    return best


def U_packing(d, n):
    """Largest total weight of cuts with sum_c lambda_c delta_c <= d.  z3 solves the LP exactly;
    the packing is re-verified in fractions, so the value is a certified lower bound on U."""
    cuts = [frozenset(i for i in range(n - 1) if (m >> i) & 1) for m in range(1, 2 ** (n - 1))]
    opt = z3.Optimize()
    lam = [z3.Real(f"l{k}") for k in range(len(cuts))]
    for l in lam:
        opt.add(l >= 0)
    for i in range(n):
        for j in range(i + 1, n):
            opt.add(z3.Sum([lam[k] for k, S_ in enumerate(cuts) if (i in S_) != (j in S_)])
                    <= z3.Q(d[i][j].numerator, d[i][j].denominator))
    opt.maximize(z3.Sum(lam))
    assert opt.check() == z3.sat
    mdl = opt.model()
    val = [F(str(mdl.eval(l, model_completion=True))) for l in lam]
    assert min(val) >= 0
    for i in range(n):
        for j in range(i + 1, n):
            assert sum(val[k] for k, S_ in enumerate(cuts) if (i in S_) != (j in S_)) <= d[i][j]
    return sum(val)


def bracket(D2, n, den=10 ** 9):
    lo = [[F(0)] * n for _ in range(n)]
    hi = [[F(0)] * n for _ in range(n)]
    for (i, j), v in D2.items():
        fl = F(isqrt(v.numerator * den * den // v.denominator), den)
        assert fl * fl <= v < (fl + F(1, den)) ** 2
        lo[i][j] = lo[j][i] = fl
        hi[i][j] = hi[j][i] = fl + F(1, den)
    return lo, hi


def b3_min_slack(D2, n, c):
    """Octonion four-site inequality of locc-spectrum-wires (B3) at alpha = 0, for the wire
    metric c * d:  8^(d(X,V)+d(Y,U)) <= 8^(d(X,Y)+d(U,V)+m1) + 8^(d(X,U)+d(Y,V)+m2).
    Returns the least (right - left) over all ordered quadruples (arb)."""
    dd = lambda i, j: arb(c.numerator) / arb(c.denominator) * arb_sqrt(sq(D2, i, j))
    eight = arb(8)
    least = None
    for quad in itertools.permutations(range(n), 4):
        Xs, Ys, Us, Vs = quad
        m1 = min((dd(Xs, Us), dd(Xs, Vs), dd(Ys, Us), dd(Ys, Vs)), key=lambda v: v.mid())
        m2 = min((dd(Xs, Ys), dd(Xs, Vs), dd(Us, Ys), dd(Us, Vs)), key=lambda v: v.mid())
        lhs = eight ** (dd(Xs, Vs) + dd(Ys, Us))
        rhs = eight ** (dd(Xs, Ys) + dd(Us, Vs) + m1) + eight ** (dd(Xs, Us) + dd(Ys, Vs) + m2)
        sl = rhs - lhs
        least = sl if least is None or sl.mid() < least.mid() else least
    return least


def scale_window(D2, n):
    lo, hi = bracket(D2, n)
    return Z_exact(hi, n), U_packing(lo, n)


Zl, Ul = scale_window(D2L, 6)
ok("Lebedeva, eps = 1/4: Z(d) < U(d), so some scale c in [1/U, 1/Z] meets Zhou's bound and the cut bound",
   Zl < Ul, f"Z <= {float(Zl):.5f}, U >= {float(Ul):.5f}")
b3 = b3_min_slack(D2L, 6, 1 / Ul)
ok("... and at c = 1/U the octonion four-site inequality B3 holds for all 360 ordered quadruples (arb)",
   b3 > 0, f"least slack {float(b3.mid()):.4f}")

# --------------------------------------------------------------------------------------
print("4. Toyoda's six-point inequality from four inserted sites, seven uses of CN, one triangle inequality")
# --------------------------------------------------------------------------------------
a, b, c = sp.symbols('a b c')
names12 = ['x0x1', 'y0y1', 'z0z1', 'x0z0', 'x1z0', 'y1z0', 'x0z1', 'x1z1', 'y1z1', 'x0y0', 'x1y0', 'x0y1']
G = {n_: sp.Symbol('D_' + n_) for n_ in names12}
g_sym = lambda p, q: G[p + q] if p + q in G else G[q + p]
SIX = six_point_slack(g_sym, a, b, c, s, t)
# inserted sites: xs = [x0,x1]_s, xa = [x0,x1]_a = [x0,xs]_{a/s}, z = [z0,z1]_c, w = [y1,xs]_t
Dwz, Dzxs, Dzy1, Dzx0, Dzx1, Dy1xs, Dy0xa, Dy1xa = sp.symbols('Dwz Dzxs Dzy1 Dzx0 Dzx1 Dy1xs Dy0xa Dy1xa')
X_, Y_, Z_ = G['x0x1'], G['y0y1'], G['z0z1']
k1 = (1 - t) * Dzy1 + t * Dzxs - t * (1 - t) * Dy1xs - Dwz                     # w on [y1,xs], from z
k2 = (1 - s) * Dzx0 + s * Dzx1 - s * (1 - s) * X_ - Dzxs                       # xs on [x0,x1], from z
k3 = (1 - c) * G['y1z0'] + c * G['y1z1'] - c * (1 - c) * Z_ - Dzy1             # z on [z0,z1], from y1
k4 = (1 - c) * G['x0z0'] + c * G['x0z1'] - c * (1 - c) * Z_ - Dzx0             # z on [z0,z1], from x0
k5 = (1 - c) * G['x1z0'] + c * G['x1z1'] - c * (1 - c) * Z_ - Dzx1             # z on [z0,z1], from x1
k6 = (1 - a) * G['x0y0'] + a * G['x1y0'] - a * (1 - a) * X_ - Dy0xa            # xa on [x0,x1], from y0
k7s = (s - a) * G['x0y1'] + a * Dy1xs - a * (s - a) * s * X_ - s * Dy1xa       # s * (xa on [x0,xs], from y1)
tri = (1 - b) * Dy0xa + b * Dy1xa - b * (1 - b) * Y_                           # >= 0 by the triangle inequality
cert = (a * b * Dwz + a * b * k1 + a * b * t * k2
        + a * b * ((1 - t) * k3 + t * (1 - s) * k4 + t * s * k5)
        + t * (1 - t) * (s * (1 - b) * k6 + b * k7s + s * tri))
ok("identity: RHS - LHS = ab d(w,z)^2 + (nonnegative multiples of 7 CN slacks) + st(1-t) (triangle slack)",
   sp.expand(SIX - cert) == 0)
u, v = sp.symbols('u v')
ok("triangle slack: (1-b)u^2 + b v^2 - b(1-b)(u+v)^2 = ((1-b)u - b v)^2",
   sp.expand((1 - b) * u**2 + b * v**2 - b * (1 - b) * (u + v)**2 - ((1 - b) * u - b * v)**2) == 0)
co = {n_: sp.Matrix(sp.symbols(f'{n_}_1 {n_}_2')) for n_ in NAMES}
g_euc = lambda p, q: (co[p] - co[q]).dot(co[p] - co[q])
xs_ = (1 - s) * co['x0'] + s * co['x1']
w_ = (1 - t) * co['y1'] + t * xs_
z_ = (1 - c) * co['z0'] + c * co['z1']
xa_ = (1 - a) * co['x0'] + a * co['x1']
yb_ = (1 - b) * co['y0'] + b * co['y1']
ok("Euclidean closed form (checks the transcription of Thm 1.3): RHS - LHS = ab |w - z|^2 + st(1-t) |x_a - y_b|^2",
   sp.expand(six_point_slack(g_euc, a, b, c, s, t)
             - a * b * (w_ - z_).dot(w_ - z_) - s * t * (1 - t) * (xa_ - yb_).dot(xa_ - yb_)) == 0)

# --------------------------------------------------------------------------------------
print("5. Known price geometries against the CAT(0) criteria")
# --------------------------------------------------------------------------------------
c3 = {n_: sp.Matrix(sp.symbols(f'{n_}_1 {n_}_2 {n_}_3')) for n_ in 'xyzw'}
n2 = lambda p: p.dot(p)
box_euc = BOX.subs({A: n2(c3['x'] - c3['y']), B: n2(c3['y'] - c3['z']), C: n2(c3['z'] - c3['w']),
                    D: n2(c3['w'] - c3['x']), P: n2(c3['x'] - c3['z']), Q: n2(c3['y'] - c3['w'])})
mm = (1 - s) * c3['x'] + s * c3['z'] - (1 - t) * c3['y'] - t * c3['w']
ok("Euclidean sets (a single cut metric is two points on a line): box = |(1-s)x + sz - (1-t)y - tw|^2",
   sp.expand(box_euc - n2(mm)) == 0)
tx, ty, tz, tw = sp.symbols('theta_x theta_y theta_z theta_w')
box_star = BOX.subs({A: (tx + ty)**2, B: (ty + tz)**2, C: (tz + tw)**2, D: (tw + tx)**2, P: (tx + tz)**2, Q: (ty + tw)**2})
a_, c_, b_, e_ = (1 - s) * tx, s * tz, (1 - t) * ty, t * tw
ok("star metrics theta_u + theta_v: box = (a-c)^2 + (b-e)^2 + 2(a+c)(b+e), a,c,b,e >= 0",
   sp.expand(box_star - ((a_ - c_)**2 + (b_ - e_)**2 + 2 * (a_ + c_) * (b_ + e_))) == 0)


def tree_metric(nv):
    par_ = [None] + [rng.randrange(i) for i in range(1, nv)]
    ln = [F(0)] + [F(rng.randint(1, 9), rng.randint(1, 4)) for _ in range(1, nv)]
    depth = [F(0)] * nv
    anc = [[0] for _ in range(nv)]
    for i in range(1, nv):
        depth[i] = depth[par_[i]] + ln[i]
        anc[i] = anc[par_[i]] + [i]

    def d(i, j):
        k = 0
        while k < len(anc[i]) and k < len(anc[j]) and anc[i][k] == anc[j][k]:
            k += 1
        return depth[i] + depth[j] - 2 * depth[anc[i][k - 1]]
    return d


def rand_par():
    s_ = F(rng.randint(1, 12), 12)
    return (F(rng.randint(0, 12), 12) * s_, F(rng.randint(0, 12), 12), F(rng.randint(0, 12), 12), s_, F(rng.randint(0, 12), 12))


bad_box = bad_six = nsix = 0
for _ in range(20):
    d = tree_metric(8)
    D2 = {(i, j): d(i, j) ** 2 for i in range(8) for j in range(i + 1, 8)}
    bad_box += not report(D2, 8)['box']
    for _ in range(40):
        lab = rng.sample(range(8), 6)
        g = lambda p, q: sq(D2, lab[NAMES.index(p)], lab[NAMES.index(q)])
        nsix += 1
        bad_six += six_point_slack(g, *rand_par()) < 0
ok(f"20 random rational tree metrics on 8 nodes: all box forms, and the six-point inequality at {nsix} random "
   "labellings/parameters (exact)", bad_box == 0 and bad_six == 0)
bad_six = 0
for _ in range(1500):
    pts = [tuple(rng.randint(-6, 6) for _ in range(3)) for _ in range(6)]
    g = lambda p, q: F(sum((x - y) ** 2 for x, y in zip(pts[NAMES.index(p)], pts[NAMES.index(q)])))
    bad_six += six_point_slack(g, *rand_par()) < 0
ok("1500 random integer sextuples in R^3: six-point inequality at random rational parameters", bad_six == 0)
ham = from_dist({(0, 1): 1, (1, 2): 1, (2, 3): 1, (0, 3): 1, (0, 2): 2, (1, 3): 2})
r = report(ham, 4)
ok("sum of two crossing cuts (unit square with the l1 metric): Q fails", flags(r) == 'T----', f"min box = {r['boxmin'][0]}")
mu = sp.symbols('mu', positive=True)
sqr = {(0, 1): 1, (1, 2): 1 + mu, (2, 3): 1, (0, 3): 1 + mu, (0, 2): sp.sqrt(2) + mu, (1, 3): sp.sqrt(2) + mu}
qslack = sqr[(0, 1)]**2 + sqr[(1, 2)]**2 + sqr[(2, 3)]**2 + sqr[(0, 3)]**2 - sqr[(0, 2)]**2 - sqr[(1, 3)]**2
ok("unit square + mu * (cut 01|23): Q slack = 4 mu (1 - sqrt 2) < 0 for every mu > 0",
   sp.simplify(qslack - 4 * mu * (1 - sp.sqrt(2))) == 0)

# --------------------------------------------------------------------------------------
print("6. The converse: four points are covered by known prices, five points are not")
# --------------------------------------------------------------------------------------
# 6a. T_r: equilateral triangle p1 p2 p3 of side 2, p4 the midpoint of p2 p3, d(p1, p4) = r.
r_ = sp.sqrt(2)
Tr = {(1, 2): 2, (1, 3): 2, (2, 3): 2, (2, 4): 1, (3, 4): 1, (1, 4): r_}
# embedding in tripod x R: p2, p3 on arms 2, 3 at radius 1, height 0; p4 = (centre, 0);
# p1 on arm 1 at radius u = (3 - r^2)/2, height h with h^2 = r^2 - u^2.
uu = (3 - r_**2) / 2
hh2 = r_**2 - uu**2
tripod = lambda arm1, rad1, arm2, rad2: abs(rad1 - rad2) if (arm1 == arm2 or rad1 == 0 or rad2 == 0) else rad1 + rad2
emb = {1: (1, uu, sp.sqrt(hh2)), 2: (2, 1, 0), 3: (3, 1, 0), 4: (0, 0, 0)}
dist_emb = lambda p, q: sp.sqrt(tripod(emb[p][0], emb[p][1], emb[q][0], emb[q][1])**2 + (emb[p][2] - emb[q][2])**2)
ok("T_r (r = sqrt 2) is a subset of tripod x R, hence CAT(0)",
   all(sp.simplify(dist_emb(p, q) - v) == 0 for (p, q), v in Tr.items()) and hh2 >= 0)
TrD2 = {(i - 1, j - 1): sp.nsimplify(v**2) for (i, j), v in Tr.items()}
TrD2 = {k: F(int(sp.numer(v)), int(sp.denom(v))) for k, v in TrD2.items()}
gram = sp.Matrix(3, 3, lambda i, j: (sq(TrD2, 0, i + 1) + sq(TrD2, 0, j + 1) - sq(TrD2, i + 1, j + 1)) / 2)
four = sorted([Tr[(1, 2)] + Tr[(3, 4)], Tr[(1, 3)] + Tr[(2, 4)], Tr[(1, 4)] + Tr[(2, 3)]], key=lambda e: float(e))
ok("T_r is not Euclidean (Gram determinant < 0) and not a tree metric (two largest of the three sums differ)",
   gram.det() < 0 and sp.simplify(four[2] - four[1]) != 0, f"det = {gram.det()}")
muT = (3 - r_**2) / (4 - 2 * r_)
Eu = {(1, 2): 2 - muT, (1, 3): 2 - muT, (2, 3): 2, (2, 4): 1, (3, 4): 1, (1, 4): r_ - muT}
plane = {1: (0, r_ - muT), 2: (-1, 0), 3: (1, 0), 4: (0, 0)}
pd = lambda p, q: sp.sqrt((plane[p][0] - plane[q][0])**2 + (plane[p][1] - plane[q][1])**2)
ok("T_r = E + mu * star(p1) with E planar Euclidean and mu = (3 - r^2)/(4 - 2r) = (2 + sqrt 2)/4 > 0",
   all(sp.simplify(pd(p, q) - Eu[(p, q)]) == 0 for (p, q) in Tr)
   and all(sp.simplify(Eu[(p, q)] + (muT if 1 in (p, q) else 0) - Tr[(p, q)]) == 0 for (p, q) in Tr)
   and muT > 0 and r_ - muT > 0)


# 6b. random non-Euclidean CAT(0) quadruples have a vertex with comparison angles < pi summing
# to >= 2 pi; by the Lemma of README section F they are Euclidean + star.
def angle(p, q, rr):
    return math.acos(max(-1.0, min(1.0, (p * p + q * q - rr * rr) / (2 * p * q))))


def tau_star(dd, vtx):
    """bisection for the Lemma: shrink all distances at the three other vertices by tau."""
    o = [w for w in range(4) if w != vtx]
    faces = [(o[0], o[1]), (o[1], o[2]), (o[2], o[0])]

    def S(tau):
        return sum(angle(dd[vtx][x] - tau, dd[vtx][y] - tau, dd[x][y] - 2 * tau) for x, y in faces)
    hi = min((dd[x][y] - abs(dd[vtx][x] - dd[vtx][y])) / 2 for x, y in faces)
    lo = 0.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if S(mid) > 2 * math.pi else (lo, mid)
    return lo


def gram_eigs(dd):
    Gm = np.array([[(dd[0][i]**2 + dd[0][j]**2 - dd[i][j]**2) / 2 for j in range(1, 4)] for i in range(1, 4)])
    return np.linalg.eigvalsh(Gm)


def excess_decomposition(dd):
    """(has a generic excess vertex, the Lemma's e is a planar Euclidean metric) -- float."""
    for vtx in range(4):
        o = [w for w in range(4) if w != vtx]
        angs = [angle(dd[vtx][x], dd[vtx][y], dd[x][y]) for x, y in ((o[0], o[1]), (o[1], o[2]), (o[2], o[0]))]
        if max(angs) < math.pi - 1e-9 and sum(angs) >= 2 * math.pi + 1e-9:
            tau = tau_star(dd, vtx)
            e = [[0.0 if i == j else dd[i][j] - (0 if vtx == i else tau) - (0 if vtx == j else tau)
                  for j in range(4)] for i in range(4)]
            ev = gram_eigs(e)
            return True, bool(min(min(row) for row in e) >= 0 and ev.min() > -1e-7 * ev.max()
                              and abs(ev).min() < 1e-7 * ev.max())
    return False, False


nsamp = nexc = nverified = 0
nprng = np.random.default_rng(7)
while nsamp < 400:
    D2 = {p: F(int(nprng.integers(1, 400))) for p in itertools.combinations(range(4), 2)}
    dd = [[0.0 if i == j else math.sqrt(sq(D2, i, j)) for j in range(4)] for i in range(4)]
    if any(dd[i][j] > dd[i][k] + dd[k][j] for i, j, k in itertools.permutations(range(4), 3)):
        continue
    if gram_eigs(dd).min() >= -1e-9:
        continue                                    # Euclidean (float pre-filter)
    if report(D2, 4)['boxmin'][0] < 0:
        continue                                    # not CAT(0) (exact)
    nsamp += 1
    found, verified = excess_decomposition(dd)
    nexc += found
    nverified += verified
ok("400 random non-Euclidean CAT(0) quadruples (integer squared distances, box exact): each has a generic "
   "excess vertex, and tau* makes it planar Euclidean (float)", nexc == nsamp == nverified,
   f"{nexc} with excess vertex, {nverified} decompositions verified")

# by Lebedeva-Petrunin-Zolotov (arXiv:2512.03353, section 4) every 4-point CAT(0) space lies in Y x R^3
nsamp = nexc = nverified = 0
while nsamp < 400:
    pts = [(int(nprng.integers(3)), float(nprng.exponential(1.0)), nprng.normal(0, 1, 3) * nprng.uniform(0, 1.5))
           for _ in range(4)]
    dY = lambda p, q: abs(p[1] - q[1]) if p[0] == q[0] else p[1] + q[1]
    dd = [[math.sqrt(dY(p, q) ** 2 + float(np.sum((p[2] - q[2]) ** 2))) for q in pts] for p in pts]
    ev = gram_eigs(dd)
    if ev.min() >= -1e-6 * ev.max():
        continue                                    # (numerically) Euclidean
    nsamp += 1
    found, verified = excess_decomposition(dd)
    nexc += found
    nverified += verified
ok("400 random non-Euclidean quadruples in tripod x R^3: the same", nexc == nsamp == nverified,
   f"{nexc} with excess vertex, {nverified} decompositions verified")

# 6c. B*: three points on three pages of a 3-page book (tripod x R), two points on the spine.
#     x_i = (arm i, radius sqrt2, height 0), y_+- = (centre, height +-1/2).
Bpts = {0: (1, 2, F(0)), 1: (2, 2, F(0)), 2: (3, 2, F(0)), 3: (0, 0, F(1, 2)), 4: (0, 0, F(-1, 2))}   # (arm, radius^2, height)


def book_d2(p, q):
    (a1, r1, z1), (a2, r2, z2) = Bpts[p], Bpts[q]
    rad = (arb_sqrt(r1) + arb_sqrt(r2)) if (a1 != a2 and r1 and r2) else abs(arb_sqrt(r1) - arb_sqrt(r2))
    return rad, (z1 - z2)


BS = {}
for i in range(5):
    for j in range(i + 1, 5):
        if i < 3 and j < 3:
            BS[(i, j)] = F(8)            # (sqrt2 + sqrt2)^2
        elif i >= 3 and j >= 3:
            BS[(i, j)] = F(1)
        else:
            BS[(i, j)] = F(2) + F(1, 4)  # sqrt2^2 + (1/2)^2
okemb = True
for (i, j), v in BS.items():
    rad, dz = book_d2(i, j)
    okemb &= abs((rad * rad + arb(dz.numerator) ** 2 / arb(dz.denominator) ** 2 - arb(v.numerator) / arb(v.denominator)).mid()) < 1e-50
ok("B*: squared distances 8 (pages), 1 (spine), 9/4 (across) are those of the book points, hence CAT(0)", okemb)
rB = report(BS, 5)
ok("B*: T, Q, P, C and all box forms hold (exact; Toyoda: a 5-point space with box embeds in CAT(0))",
   flags(rB) == 'TQPCB', f"least box minimum {rB['boxmin'][0]}")
selB = min(x[0] for x in selection_slacks(lambda i, j: arb_sqrt(sq(BS, i, j)), lambda i, j: sq(BS, i, j)))
ok("B*: Anand's selection inequality holds in every labelling (arb)", selB > 0, f"least slack {float(selB.mid()):.4f}")
# pentagonal inequality with +1 on x0,x1,x2 and -1 on y+,y-:  (sum within) - (sum across) <= 0 for l1 metrics
ok("B* violates the pentagonal inequality: 3*2sqrt2 + 1 - 6*(3/2) = 6 sqrt2 - 8 > 0 (72 > 64), so B* is not l1",
   6 * 6 * 2 > 8 * 8)
ok("pentagonal ratio of B* = (1 + 6 sqrt2)/9", True, f"{(1 + 6 * math.sqrt(2)) / 9:.6f}")
# every cut metric on 5 points satisfies all 10 pentagonal inequalities (so l1 metrics do)
pent_ok = True
for m in range(1, 16):
    S_ = {i for i in range(4) if (m >> i) & 1}
    dcut = lambda i, j: int((i in S_) != (j in S_))
    for neg in itertools.combinations(range(5), 2):
        bvec = [-1 if i in neg else 1 for i in range(5)]
        pent_ok &= sum(bvec[i] * bvec[j] * dcut(i, j) for i in range(5) for j in range(i + 1, 5)) <= 0
ok("all 15 cut metrics on 5 points satisfy all 10 pentagonal inequalities (hence every l1 metric does; "
   "the cut {x0} attains ratio 1)", pent_ok)
# random elements of the known class: Euclidean + star satisfy the pentagonal inequality (arb)
worstp = None
for _ in range(300):
    pts = [tuple(rng.randint(-5, 5) for _ in range(3)) for _ in range(5)]
    th = [rng.randint(0, 8) for _ in range(5)]
    dE = lambda i, j: arb(sum((x - y) ** 2 for x, y in zip(pts[i], pts[j]))).sqrt() + (arb(th[i] + th[j]) if i != j else 0)
    for neg in itertools.combinations(range(5), 2):
        bvec = [-1 if i in neg else 1 for i in range(5)]
        val = sum((bvec[i] * bvec[j] * dE(i, j) for i in range(5) for j in range(i + 1, 5)), arb(0))
        assert not (val > 0)
        worstp = val if worstp is None or val.mid() > worstp.mid() else worstp
ok("300 random Euclidean + star metrics on 5 points: no pentagonal inequality violated (arb)", True,
   f"largest value {float(worstp.mid()):.4f}")
ZB, UB = scale_window(BS, 5)
ok("B*: Z(d) <= U(d), so Zhou's bound and the cut bound leave a scale window", ZB <= UB,
   f"Z <= {float(ZB):.5f}, U >= {float(UB):.5f}")
b3B = b3_min_slack(BS, 5, 1 / UB)
ok("... and at c = 1/U the octonion inequality B3 holds for all 120 ordered quadruples (arb)", b3B > 0,
   f"least slack {float(b3B.mid()):.4f}")


# local optimality of B* for the pentagonal ratio among CAT(0) 5-point metrics (float)
def box_ok_float(dm):
    for q in itertools.combinations(range(5), 4):
        for (x, y, z, w) in pairings(q):
            if box_min(dm[x][y]**2, dm[y][z]**2, dm[z][w]**2, dm[w][x]**2, dm[x][z]**2, dm[y][w]**2)[0] < -1e-12:
                return False
    return all(dm[i][j] <= dm[i][k] + dm[k][j] + 1e-12 for i, j, k in itertools.permutations(range(5), 3))


def pent_ratio(dm):
    return (dm[0][1] + dm[0][2] + dm[1][2] + dm[3][4]) / sum(dm[i][j] for i in range(3) for j in (3, 4))


dB = [[0.0 if i == j else math.sqrt(float(sq(BS, i, j))) for j in range(5)] for i in range(5)]
rbase, better, tried = pent_ratio(dB), 0, 0
for _ in range(1500):
    dm = [row[:] for row in dB]
    for i in range(5):
        for j in range(i + 1, 5):
            dm[i][j] = dm[j][i] = dm[i][j] * (1 + nprng.normal(0, 0.01))
    if box_ok_float(dm):
        tried += 1
        better += pent_ratio(dm) > rbase + 1e-12
ok("B* is a local maximum of the pentagonal ratio among CAT(0) 5-point metrics: no random CAT(0) "
   "perturbation does better (float)", tried > 20 and better == 0, f"{tried} CAT(0) perturbations tested")

print(f"{NCHECK} checks, {time.time() - T0:.1f} s")
print("ALL PASS")
