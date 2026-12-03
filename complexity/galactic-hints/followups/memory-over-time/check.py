"""Checks for complexity/galactic-hints/followups/memory-over-time/README.md.

Run from the workspace root:
    .venv/bin/python -B complexity/galactic-hints/followups/memory-over-time/check.py
Ends with the line ALL PASS.  Sections follow the README:
  1  time cuts: the alternation bound for programs that read variables again
  2  the Ben-Or-Cleve, Clifford (ETH paper, eq. (74)) and Cook-Mertz steps as operator identities
  3  the node bound for clean interpolation rules
  4  exhaustive search over small clean register programs (small cases; long ones in search.py)
  5  programs valid over every commutative ring, verified symbolically
  6  the two-read lemma, exhaustively on short programs
  7  face values: reversible pebbling of a path, and programs started from empty registers
"""
import itertools
import math
import os
import random
import sys
import time

import numpy as np
import sympy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import search as S  # noqa: E402

T0 = time.time()
random.seed(20261203)


def ok(cond, msg):
    if not cond:
        print("FAIL:", msg)
        sys.exit(1)
    print("  ok  ", msg)


def rank_mod(M, p=1_000_003):
    """Rank of an integer matrix over F_p (a lower bound for the rank over Q)."""
    A = [[int(v) % p for v in row] for row in M]
    r = 0
    for c in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [v * inv % p for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [(v - f * w) % p for v, w in zip(A[i], A[r])]
        r += 1
    return r


def rank_Q(M):
    return sympy.Matrix(M).rank()


# ---------------------------------------------------------------------------------------------
print("1. Time cuts")
# A program of width w reads variable seq[t] at step t and applies a map of {0..w-1}.
# For a split (A, B) of the variables, cut the time line wherever the side of the variable read
# changes.  With k blocks, the 0/1 function 'final state is accepting' has rank at most w^(k-1)
# as a matrix (x_A, x_B).  Reading a variable again creates more blocks; nothing else is forced.
worst = 0.0
for trial in range(40):
    n, w = 6, random.choice([2, 3])
    ell = random.randint(6, 12)
    seq = [random.randrange(n) for _ in range(ell)]
    maps = [[[random.randrange(w) for _ in range(w)] for _bit in range(2)] for _ in range(ell)]
    acc = set(random.sample(range(w), random.randint(1, w - 1)))

    def f(x):
        st = 0
        for t in range(ell):
            st = maps[t][x[seq[t]]][st]
        return int(st in acc)

    A = set(random.sample(range(n), 3))
    side = [v in A for v in seq]
    blocks = 1 + sum(side[t] != side[t + 1] for t in range(ell - 1))
    Avars, Bvars = sorted(A), sorted(set(range(n)) - A)
    M = []
    for xa in itertools.product(range(2), repeat=3):
        row = []
        for xb in itertools.product(range(2), repeat=3):
            x = [0] * n
            for v, val in zip(Avars, xa):
                x[v] = val
            for v, val in zip(Bvars, xb):
                x[v] = val
            row.append(f(x))
        M.append(row)
    r = rank_Q(M)
    if r > w ** (blocks - 1):
        ok(False, f"alternation bound violated: rank {r}, w={w}, blocks={blocks}")
    if r > 1:
        worst = max(worst, math.log(r) / ((blocks - 1) * math.log(w)))
ok(True, f"rank across (A,B) <= w^(blocks-1) on 40 random programs (largest ratio of logs {worst:.2f})")
# Proposition 1(b) in general: steps assigned to sides at random; a step that reads a variable of the
# other side is "misread".  Bound: log2 rank <= (changes of side) log2 w + (number of misread steps).
for trial in range(40):
    n, w = 6, random.choice([2, 3])
    ell = random.randint(6, 12)
    seq = [random.randrange(n) for _ in range(ell)]
    maps = [[[random.randrange(w) for _ in range(w)] for _bit in range(2)] for _ in range(ell)]
    acc = set(random.sample(range(w), random.randint(1, w - 1)))
    A = set(random.sample(range(n), 3))
    side = [random.random() < 0.5 for _ in range(ell)]               # True = side A
    changes = sum(side[t] != side[t + 1] for t in range(ell - 1))
    misread = sum(side[t] != (seq[t] in A) for t in range(ell))
    Avars, Bvars = sorted(A), sorted(set(range(n)) - A)
    M = []
    for xa in itertools.product(range(2), repeat=3):
        row = []
        for xb in itertools.product(range(2), repeat=3):
            x = [0] * n
            for v, val in zip(Avars + Bvars, xa + xb):
                x[v] = val
            st = 0
            for t in range(ell):
                st = maps[t][x[seq[t]]][st]
            row.append(int(st in acc))
        M.append(row)
    if rank_Q(M) > w ** changes * 2 ** misread:
        ok(False, "Proposition 1(b) violated")
ok(True, "Proposition 1(b) with random assignments of steps to sides: rank <= w^changes * 2^misread on 40 random programs")
# round robin: with the order (x1..xn) repeated k times every split has at least 2k-1 block changes
for n, k in ((4, 1), (4, 2), (5, 3), (6, 2)):
    seq = list(range(n)) * k
    least = min(
        sum((seq[t] in A) != (seq[t + 1] in A) for t in range(len(seq) - 1))
        for size in range(1, n)
        for A in map(set, itertools.combinations(range(n), size))
    )
    if least != 2 * k - 1:
        ok(False, "round robin")
ok(True, "round-robin order repeated k times: every split is cut at least 2k-1 times")

# ---------------------------------------------------------------------------------------------
print("2. The steps as relations between two orders of a product")
a, b, a2, b2 = sympy.symbols("a b a2 b2")
I3 = sympy.eye(3)


def E(i, j):
    M = sympy.zeros(3, 3)
    M[i, j] = 1
    return M


# registers (i, k, j) = (0, 1, 2):  X_a: r_i += a r_k,   Y_b: r_k += b r_j,   Z_c: r_i += c r_j
X = lambda t: I3 + t * E(0, 1)
Y = lambda t: I3 + t * E(1, 2)
Z = lambda t: I3 + t * E(0, 2)
ok((X(a) * Y(b) - Y(b) * X(a)).expand() == a * b * E(0, 2), "Ben-Or-Cleve, additive:  X_a Y_b - Y_b X_a = ab E_ij")
ok((X(a) * Y(b)).expand() == (Z(a * b) * Y(b) * X(a)).expand(), "exchange relation:  X_a Y_b = Z_ab Y_b X_a")
ok((X(a) * Y(b) * X(-a) * Y(-b)).expand() == Z(a * b), "group form:  X_a Y_b X_a^-1 Y_b^-1 = Z_ab  (4 instructions)")
ok(all((Z(a * b) * G - G * Z(a * b)).expand() == sympy.zeros(3, 3) for G in (X(a2), Y(b2))), "Z_ab commutes with every X and Y (Heisenberg group)")
ok(E(1, 2) * E(0, 1) == sympy.zeros(3, 3), "in the other order the product of the two nilpotent parts is 0: only one order contributes")

# the sign table of the ETH paper (eq. (27)); L_x = left multiplication by e_x in the octonions
B3 = [tuple((n >> k) & 1 for k in range(3)) for n in range(8)]


def phi(p, q):
    s = sum(p[i] * q[j] for i in range(3) for j in range(i, 3))
    return (s + q[0] * p[1] * p[2] + p[0] * q[1] * p[2] + p[0] * p[1] * q[2]) & 1


sg = lambda p, q: -1 if phi(p, q) else 1
xr = lambda p, q: tuple(u ^ v for u, v in zip(p, q))
L = {}
for x in B3:
    M = np.zeros((8, 8), dtype=np.int64)
    for y in B3:
        M[B3.index(xr(x, y)), B3.index(y)] = sg(x, y)
    L[x] = M
I8 = np.eye(8, dtype=np.int64)
ok(all(((L[v].T @ L[x] + L[x].T @ L[v]) == 2 * (x == v) * I8).all() for x in B3 for v in B3), "ETH (74), additive:  L_v^T L_x + L_x^T L_v = 2[x=v] Id")
nz = B3[1:]
ok(all((L[x] @ L[v] == (1 if x == v else -1) * (L[v] @ L[x])).all() for x in nz for v in nz), "exchange relation:  L_x L_v = (-1)^[x!=v] L_v L_x  for x, v != 000")
ok(
    all((np.linalg.inv(L[x]).round().astype(np.int64) @ np.linalg.inv(L[v]).round().astype(np.int64) @ L[x] @ L[v] == (1 if x == v else -1) * I8).all() for x in nz for v in nz),
    "group form:  L_x^-1 L_v^-1 L_x L_v = (2[x=v]-1) Id  for x, v != 000  (reads x, v, x, v on 8 signed states)",
)
ok(all((L[B3[0]] @ L[v] == L[v] @ L[B3[0]]).all() for v in B3), "but L_000 = Id commutes with every L_v: the group form tests equality of 7 symbols, the additive form of 8")
pairs = list(itertools.product(B3, repeat=2))
Rt = {(x, y, u, v): int((L[v].T @ L[x])[B3.index(u), B3.index(y)]) for x, y, u, v in itertools.product(B3, repeat=4)}
row = [[Rt[x, y, u, v] for (u, v) in pairs] for (x, y) in pairs]
col = [[Rt[x, y, u, v] for (y, v) in pairs] for (x, u) in pairs]
ok((rank_mod(row), rank_mod(col)) == (8, 64), "one order of the Clifford pair: rank 8 across its own cut, 64 across the other (3 + 6 = 9 of 12 bits; 11 with the 2 bits naming the term)")

# what one Ben-Or-Cleve step costs when a is read once, then b once (no reading again):
# rows (a, tau), columns (b, tau'), entry [tau' = tau + ab tau_j e_i], registers (i, j) only
for q in (2, 3, 5):
    rows = {}
    for av in range(q):
        for ti in range(q):
            for tj in range(q):
                rows[av, ti, tj] = tuple(((ti + av * bv * tj) % q, tj) for bv in range(q))
    distinct = len(set(rows.values()))
    M = [[int(rows[key][bv] == (ui, uj)) for bv in range(q) for ui in range(q) for uj in range(q)] for key in rows]
    rk = rank_mod(M)
    ok(distinct == q**3 - q**2 + q and rk <= distinct, f"q={q}: one pass over (a, b) needs {distinct} = q^3-q^2+q states (rank {rk}); the 4-step program uses q^3 = {q**3}")

# Cook-Mertz (Lemma 12 of ECCC TR23-174):  sum_j m^-1 p(w^j tau + x) = p(x)  for deg p < m
q, m, w = 7, 6, 3
ok(sorted(pow(w, j, q) for j in range(1, m + 1)) == list(range(1, q)), "3 is a primitive 6th root of unity in F_7")
minv = pow(m, q - 2, q)


def randpoly(nv, deg):
    return {e: random.randrange(q) for e in itertools.product(range(deg + 1), repeat=nv) if sum(e) <= deg}


def ev(p, pt):
    return sum(c * math.prod(pow(v, e, q) for v, e in zip(pt, es)) for es, c in p.items()) % q


good = True
for _ in range(6):
    p = randpoly(2, 5)
    for tau in itertools.product(range(q), repeat=2):
        for x in itertools.product(range(q), repeat=2):
            lhs = sum(minv * ev(p, [(pow(w, j, q) * t + xv) % q for t, xv in zip(tau, x)]) for j in range(1, m + 1)) % q
            good &= lhs == ev(p, x)
ok(good, "Cook-Mertz rule over F_7 with m = 6 nodes: exact on random polynomials of degree 5 in 2 variables, all tau, x")
p6 = {(6, 0): 1}
ok(any(sum(minv * ev(p6, [(pow(w, j, q) * t) % q, 0]) for j in range(1, m + 1)) % q != 0 for t in range(1, q)), "and not exact in degree 6 = m (the monomial tau^6)")
# the same as a product of operators on (R1, R2, O):  prod_j  D^-j T_x^-1 A T_x D^j,  A: O += m^-1 p(R)
good = True
p = randpoly(2, 5)
for _ in range(200):
    tau = [random.randrange(q) for _ in range(2)]
    x = [random.randrange(q) for _ in range(2)]
    R, O, o0 = list(tau), random.randrange(q), None
    o0 = O
    for j in range(1, m + 1):
        R = [pow(w, j, q) * v % q for v in R]          # D^j
        R = [(v + xv) % q for v, xv in zip(R, x)]       # T_x   (the clean child programs)
        O = (O + minv * ev(p, R)) % q                   # A
        R = [(v - xv) % q for v, xv in zip(R, x)]       # T_x^-1
        R = [pow(w, -j % m, q) * v % q for v in R]      # D^-j
    good &= R == tau and O == (o0 + ev(p, x)) % q
ok(good, "as a register program: m rounds of (scale, add x, O += p(R)/m, subtract x, unscale) leave R and add p(x) to O")

# ---------------------------------------------------------------------------------------------
print("3. Node bound for clean interpolation rules (at least d+1 nodes for degree d)")
# evaluations at d+1 distinct points are independent on polynomials of degree <= d
q = 5
for nv, d in ((1, 3), (2, 2)):
    pts_all = list(itertools.product(range(q), repeat=nv))
    mons = [e for e in itertools.product(range(d + 1), repeat=nv) if sum(e) <= d]
    full = all(
        rank_mod([[math.prod(pow(v, e, q) for v, e in zip(pt, es)) for es in mons] for pt in pts], q) == d + 1
        for pts in itertools.combinations(pts_all, d + 1)
    )
    ok(full, f"F_5, {nv} variable(s): every {d+1} distinct points give independent evaluations in degree <= {d}")
# so a rule  sum_j c_j p(g_j) = p(x)  with nodes g_j != x needs d+1 nodes; exhaustive for scalings in F_7, d = 2
q = 7
two = [(b1, b2, c1) for b1 in range(1, q) for b2 in range(1, q) for c1 in range(q)
       if (c1 * b1 + (1 - c1) * b2) % q == 0 and (c1 * b1 * b1 + (1 - c1) * b2 * b2) % q == 0]
ok(two == [], "F_7, d = 2: no rule with 2 nodes  c1 p(b1 tau + x) + c2 p(b2 tau + x) = p(x)")
cube = [2, 4, 1]
ok(all(sum(pow(bv, k, q) for bv in cube) % q == 0 for k in (1, 2)) and (3 * pow(3, q - 2, q)) % q == 1, "F_7, d = 2: 3 nodes suffice (cube roots of unity, weights 1/3)")

# ---------------------------------------------------------------------------------------------
print("4. Exhaustive search, small cases (least length of a clean program)")
EXPECT = [
    ("x1x2", S.MONO2, 2, 2, 2, 4), ("x1x2", S.MONO2, 2, 3, 2, 4), ("x1x2", S.MONO2, 2, 2, 3, 4), ("x1x2", S.MONO2, 2, 3, 3, 4),
    ("x1x2x3", S.MONO3, 3, 2, 2, 8), ("x1x2x3", S.MONO3, 3, 3, 2, 8), ("x1x2x3", S.MONO3, 3, 2, 3, 8),
    ("x1x2+x3x4", S.IP2, 4, 2, 2, 8), ("(x1+x2)(x3+x4)", S.PS, 4, 2, 2, 8),
]
for name, f, n, q, s, want in EXPECT:
    spc = S.Space(q, s, n)
    Lmin, prog = S.clean_length(spc, f, want + 1)
    ok(Lmin == want and S.is_clean(q, s, n, prog, f), f"{name:15s} F_{q}, {s} registers: least length {Lmin}")
# one register: only translations exist, so only affine-linear f
spc = S.Space(2, 1, 2)
ok(S.clean_length(spc, S.MONO2, 8)[0] is None and len(spc.gens) == 2, "x1x2 with 1 register: impossible (the group is abelian, 4 states)")
# lower bounds for more registers on the Boolean points only (a weaker requirement, so still a lower bound)
spc = S.Space(3, 3, 3, points=list(itertools.product(range(2), repeat=3)))
ok(S.distance(spc, spc.identity(), spc.translation(S.MONO3), 6) is None, "x1x2x3 over F_3, 3 registers: no program of length <= 6 (length 7 excluded in search.py)")
# the streamed last layer used by the long run in search.py gives the same answers as the stored one
spc = S.Space(2, 2, 3)
ok(S.clean_length(spc, S.MONO3, 7, stream=True)[0] is None and S.clean_length(spc, S.MONO3, 8, stream=True)[0] == 8
   and S.clean_length(S.Space(2, 3, 2), S.MONO2, 3, stream=True)[0] is None and S.clean_length(S.Space(2, 3, 2), S.MONO2, 4, stream=True)[0] == 4,
   "streamed last layer (as in search.py x1x2x3x4/F2/s3): same least lengths 8 and 4, nothing shorter")
# programs recorded from search.py (found there by exhaustive search; verified here on all inputs and contents)
REC14 = "t0 2;l1 0 3;l0 1 4;l1 0 1;l0 1 4;l1 0 3;t0 2;l1 0 3;t0 2;l0 1 4;l1 0 1;l0 1 4;t0 2;l1 0 3"


def parse(txt):
    prog = []
    for tok in txt.split(";"):
        parts = tok.split()
        if parts[0][0] == "t":
            prog.append(("t", int(parts[0][1:]), -1, int(parts[1]) - 1, 1))
        else:
            prog.append(("l", int(parts[0][1:]), int(parts[1]), int(parts[2]) - 1, 1))
    return prog


ok(S.is_clean(2, 2, 4, parse(REC14), S.MONO4), "the 14-instruction program for x1x2x3x4 with 2 registers over F_2 (search.py: 14 is least)")
# census of all 127 functions of 3 variables over F_2 with f(0) = 0, two registers (the 3-register half is in search.py)
r2, pts3, _, ncls, sp23, _ = S.all_lengths(2, 2, 3, 6)
hist = sorted((v, list(r2.values()).count(v)) for v in set(r2.values()) if v is not None)
ok(ncls == 39 and hist == [(1, 3), (2, 3), (3, 1), (4, 3), (5, 9), (6, 12), (7, 12), (8, 17), (9, 16), (10, 19), (11, 21), (12, 10)]
   and [S.anf(b, pts3) for b in r2 if r2[b] is None] == ["x1 + x2 + x3 + x1x2 + x1x3 + x2x3 + x1x2x3"],
   "3 variables, 2 registers over F_2: histogram of least lengths 1..12 as in the README; only OR(x1,x2,x3) needs more than 12")
OR3 = lambda x: int(any(x))
Lor, progor = S.clean_length(sp23, OR3, 13)
ok(Lor == 13 and S.is_clean(2, 2, 3, progor, OR3), "OR(x1,x2,x3) with 2 registers over F_2: least length 13")
# what crosses a time cut of a clean program is a permutation of the contents, not a content:
# count the distinct affine maps (over the 8 inputs) after each instruction of a least program for x1x2x3
spc = S.Space(2, 2, 3)
prog8 = parse("l1 0 3;t0 2;l1 0 3;l0 1 1;l1 0 3;t0 2;l1 0 3;l0 1 1")
st, twists = spc.identity(), []
for g in prog8:
    st = spc.apply(st, g)
    twists.append(len({st[0, xi].tobytes() for xi in range(spc.X)}))
ok(S.is_clean(2, 2, 3, prog8, S.MONO3) and twists == [2, 4, 3, 6, 8, 5, 3, 2], f"x1x2x3, 2 one-bit registers (4 states): distinct maps of the contents after each step {twists}; all 8 inputs are told apart at step 5")

# ---------------------------------------------------------------------------------------------
print("5. Programs valid over every commutative ring")


def inverse(prog):
    return [(k, i, j, v, -c) for (k, i, j, v, c) in reversed(prog)]


def two_reg_clean(vars_, a=0, b=1, sign=1):
    """r_a += sign * prod(vars_), r_b restored; uses only registers a, b."""
    if len(vars_) == 1:
        return [("t", a, -1, vars_[0], sign)]
    half = two_reg_half(vars_[1:], b, a)                      # r_b += prod(vars_[1:]), r_a shifted
    return half + [("l", a, b, vars_[0], sign)] + inverse(half) + [("l", a, b, vars_[0], -sign)]


def two_reg_half(vars_, a, b):
    """r_a += prod(vars_); r_b is shifted by a polynomial in x that does not depend on the contents."""
    if len(vars_) == 1:
        return [("t", a, -1, vars_[0], 1)]
    return [("l", a, b, vars_[0], -1)] + two_reg_clean(vars_[1:], b, a) + [("l", a, b, vars_[0], 1)]


def chain_clean(d):
    """x1...xd into r_0 with d-1 registers and 4d-4 instructions (d >= 2)."""
    def hc(j):          # translation by (x1, x1x2, ..., x1...x_{j+1}) of r_0..r_j
        if j == 0:
            return [("t", 0, -1, 0, 1)]
        return [("l", j, j - 1, j, -1)] + hc(j - 1) + [("l", j, j - 1, j, 1)]
    if d == 2:
        return two_reg_clean([0, 1])
    h = hc(d - 2)
    return h + [("l", 0, d - 2, d - 1, 1)] + inverse(h) + [("l", 0, d - 2, d - 1, -1)]


def symbolic_effect(prog, s, n):
    xs = sympy.symbols(f"x1:{n+1}")
    taus = sympy.symbols(f"t0:{s}")
    r = list(taus)
    for kind, i, j, k, c in prog:
        r[i] = sympy.expand(r[i] + c * xs[k] * (1 if kind == "t" else r[j]))
    return [sympy.expand(r[i] - taus[i]) for i in range(s)], xs


lens2, lensc = [], []
for d in range(2, 8):
    prog = two_reg_clean(list(range(d)))
    eff, xs = symbolic_effect(prog, 2, d)
    if eff != [sympy.prod(xs), 0]:
        ok(False, f"two-register program, d={d}")
    lens2.append(len(prog))
    prog = chain_clean(d)
    s = max(2, d - 1)
    eff, xs = symbolic_effect(prog, s, d)
    if eff != [sympy.prod(xs)] + [0] * (s - 1):
        ok(False, f"chain program, d={d}")
    lensc.append(len(prog))
shown = [("l", 1, 0, 2, -1), ("t", 0, -1, 1, 1), ("l", 1, 0, 2, 1), ("l", 0, 1, 0, 1),
         ("l", 1, 0, 2, -1), ("t", 0, -1, 1, -1), ("l", 1, 0, 2, 1), ("l", 0, 1, 0, -1)]
eff, xs = symbolic_effect(shown, 2, 3)
ok(eff == [sympy.prod(xs), 0], "the 8-step program displayed in the README computes x1x2x3 cleanly over Z[x, tau]")
ok(lens2 == [4, 8, 14, 22, 34, 50], f"2 registers, x1...xd for d = 2..7: lengths {lens2}  (T_d = 2 T_(d-2) + 6), identities over Z[x, tau]")
ok(lensc == [4 * d - 4 for d in range(2, 8)], f"d-1 registers: lengths {lensc} = 4d-4, identities over Z[x, tau]")
ok(S.is_clean(3, 2, 4, [(k, i, j, v, c % 3) for (k, i, j, v, c) in two_reg_clean([0, 1, 2, 3])], S.MONO4)
   and S.is_clean(5, 3, 4, [(k, i, j, v, c % 5) for (k, i, j, v, c) in chain_clean(4)], S.MONO4),
   "the same programs run over F_3 (2 registers, 14 steps) and F_5 (3 registers, 12 steps) for x1x2x3x4")

# ---------------------------------------------------------------------------------------------
print("6. Two-read lemma, exhaustively on short programs")
# If a clean program reads x_i once, then f(x_i=1) - f(x_i=0) has no zero or is identically 0.
viol = 0
count = 0
for q, s, n, maxlen in ((2, 2, 2, 6), (3, 2, 2, 3), (2, 2, 3, 4), (2, 3, 2, 4)):
    spc = S.Space(q, s, n)
    ident = spc.identity()
    states = [(ident, ())]
    for length in range(1, maxlen + 1):
        new = []
        for st, word in states:
            for gi, g in enumerate(spc.gens):
                new.append((spc.apply(st, g), word + (gi,)))
        states = new
        for st, word in states:
            A, bcol = st[0, :, :, :s], st[0, :, :, s]
            if not (A == ident[0, :, :, :s]).all() or bcol[:, 1:].any():
                continue                      # not a clean computation into r_0
            fvals = {tuple(int(v) for v in pt): int(val) for pt, val in zip(spc.pts, bcol[:, 0])}
            count += 1
            for i in range(n):
                reads = sum(1 for gi in word if spc.gens[gi][3] == i)
                if reads != 1:
                    continue
                delta = [(fvals[pt[:i] + (1,) + pt[i + 1:]] - fvals[pt[:i] + (0,) + pt[i + 1:]]) % q for pt in fvals if pt[i] == 0]
                if any(v == 0 for v in delta) and any(v != 0 for v in delta):
                    viol += 1
        if length == maxlen:
            break
ok(viol == 0, f"no violation among {count} clean programs (all words up to the stated lengths over F_2, F_3)")

# ---------------------------------------------------------------------------------------------
print("7. Face values")


def rev_pebble(d):
    """(least number of pebbles, least number of moves with that many) to reach 'only node d pebbled' on the
    path 1 -> 2 -> ... -> d, where a pebble may be placed on or removed from node i only if i = 1 or node
    i-1 is pebbled (reversible pebbling)."""
    goal = 1 << (d - 1)
    for cap in range(1, d + 1):
        seen, frontier, moves = {0}, [0], 0
        while frontier:
            if goal in frontier:
                return cap, moves
            nxt = []
            for c in frontier:
                for i in range(d):
                    if i == 0 or (c >> (i - 1)) & 1:
                        c2 = c ^ (1 << i)
                        if bin(c2).count("1") <= cap and c2 not in seen:
                            seen.add(c2)
                            nxt.append(c2)
            frontier, moves = nxt, moves + 1
    raise AssertionError


peb = [rev_pebble(d) for d in range(1, 10)]
ok([p for p, _ in peb] == [1 + math.ceil(math.log2(d)) for d in range(1, 10)], f"reversible pebbling of a path of d = 1..9 nodes: pebbles {[p for p, _ in peb]} = 1 + ceil(log2 d); moves {[mv for _, mv in peb]}")
z2 = S.zero_start_length(S.Space(2, 2, 2), S.MONO2, 5)
z3 = S.zero_start_length(S.Space(2, 3, 3), S.MONO3, 6)
z3b = S.zero_start_length(S.Space(2, 2, 3), S.MONO3, 8)
zip_ = S.zero_start_length(S.Space(2, 2, 4), S.IP2, 7)
ok((z2, z3, zip_) == (3, 5, 6), f"from empty registers (F_2): x1x2 in {z2} steps with 2 registers, x1x2x3 in {z3} with 3, x1x2+x3x4 in {zip_} with 2 (the pebbling programs are optimal)")
ok(z3b == 6, f"from empty registers, x1x2x3 with 2 registers: {z3b} steps (the pebbling discipline needs 3 registers; clean needs 8 steps)")
# degree 3 in two variables: x1^2 x2 over F_3 (a chain of 3 nodes, so 3 reversible pebbles)
SQ = lambda x: x[0] * x[0] * x[1]
Lsq, progsq = S.clean_length(S.Space(3, 2, 2), SQ, 8)
zsq = S.zero_start_length(S.Space(3, 2, 2), SQ, 6)
ok(Lsq == 8 and S.is_clean(3, 2, 2, progsq, SQ) and zsq == 5 and peb[2][0] == 3,
   f"x1^2 x2 over F_3 with 2 registers: clean in {Lsq} steps, from empty registers in {zsq}; reversible pebbling of its chain needs 3")
# that program is the clean 8-step one without its first and last instruction, which do nothing on empty registers
six = two_reg_clean([0, 1, 2])[1:-1]
eff = [0, 0]
xs = sympy.symbols("x1:4")
for kind, i, j, k, c in six:
    eff[i] = sympy.expand(eff[i] + c * xs[k] * (1 if kind == "t" else eff[j]))
ok(len(six) == 6 and eff == [xs[0] * xs[1] * xs[2], 0], "an explicit 6-step program from empty registers, valid over every commutative ring")

print(f"time {time.time() - T0:.1f}s")
print("ALL PASS")
