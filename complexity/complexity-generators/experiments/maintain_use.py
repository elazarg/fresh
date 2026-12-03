"""Maintaining against using, in linear representations: exact frontiers for small sizes.

A representation keeps m stored values, each a combination of the inputs: s = M x.  An update to
x_j rewrites the stored values that involve x_j (column weight of M: the work of maintaining,
t_u).  Query i is answered from stored values alone: q_i = sum_k A_ik s_k (row weight of A: the
work of using, t_q).  Every such representation preserves what the queries need, and Q = A M.

Three ways of combining:
  gf2      sums modulo 2 (subtraction is free)
  plain    sums of nonnegative integers, no subtraction: every query must be a disjoint union of
           the supports of the stored values it reads (a commutative semigroup such as +)
Checked here:
  1. Transposition: if Q = A M with costs (t_u, t_q) then Q^T = M^T A^T with costs (t_q, t_u).
     So the frontier of a query family is the mirror image of the frontier of the transposed family.
  2. Exact frontiers (least t_q for each t_u, by z3) for prefix sums and for "all but one"
     (query i = sum of every input except x_i), n = 4..8, in both models.
  3. With --two N: the least t_q at t_u = 2 for n = 6..N (a longer run).  Recorded for N = 12:
         n               6  7  8  9 10 11 12
         prefix, mod 2   2  3  3  3  3  3  3
         prefix, plain   3  3  3  3  4  4  4
         all but one, mod 2   2 at every n (store the total and each input; read two, subtract)
         all but one, plain   3  3  4  4  5  5  5

Run:  .venv/bin/python -B complexity/complexity-generators/experiments/maintain_use.py           (about 20 s)
      .venv/bin/python -B complexity/complexity-generators/experiments/maintain_use.py --two 12  (about 4 min)
"""
import itertools
import sys
import time

import numpy as np
from z3 import And, Bool, If, Not, Or, PbEq, PbLe, Solver, Sum, Xor, sat, unsat, BoolVal


def prefix(n):
    return np.array([[1 if j <= i else 0 for j in range(n)] for i in range(n)], dtype=int)


def all_but_one(n):
    return np.ones((n, n), dtype=int) - np.eye(n, dtype=int)


def xor_all(terms):
    if not terms:
        return BoolVal(False)
    acc = terms[0]
    for t in terms[1:]:
        acc = Xor(acc, t)
    return acc


def factor(Q, tu, tq, model, m=None, timeout_ms=60000):
    """A 0/1 factorisation Q = A M with column weights of M <= tu and row weights of A <= tq,
    or None if there is none (or 'unknown' on timeout)."""
    n_q, n_x = Q.shape
    m = m or min(n_x * tu, n_q * tq)
    M = [[Bool(f"M{k}_{j}") for j in range(n_x)] for k in range(m)]
    A = [[Bool(f"A{i}_{k}") for k in range(m)] for i in range(n_q)]
    s = Solver()
    s.set("timeout", timeout_ms)
    for j in range(n_x):
        s.add(PbLe([(M[k][j], 1) for k in range(m)], tu))
    for i in range(n_q):
        s.add(PbLe([(A[i][k], 1) for k in range(m)], tq))
    for i in range(n_q):
        for j in range(n_x):
            prods = [And(A[i][k], M[k][j]) for k in range(m)]
            if model == "gf2":
                s.add(xor_all(prods) == bool(Q[i, j]))
            else:
                s.add(PbEq([(p, 1) for p in prods], int(Q[i, j])))
    # symmetry: stored values in decreasing order of their support read as a binary number
    def key(k):
        return Sum([If(M[k][j], 2 ** (n_x - 1 - j), 0) for j in range(n_x)])
    for k in range(m - 1):
        s.add(key(k) >= key(k + 1))
    r = s.check()
    if r == unsat:
        return None
    if r != sat:
        return "unknown"
    mod = s.model()
    Mv = np.array([[1 if mod.evaluate(M[k][j], model_completion=True) else 0 for j in range(n_x)] for k in range(m)])
    Av = np.array([[1 if mod.evaluate(A[i][k], model_completion=True) else 0 for k in range(m)] for i in range(n_q)])
    return Av, Mv


def verify(Q, A, M, model, tu, tq):
    P = A @ M
    assert ((P % 2) == Q).all() if model == "gf2" else (P == Q).all()
    assert M.sum(axis=0).max() <= tu and A.sum(axis=1).max() <= tq


def frontier(Q, model):
    n = Q.shape[1]
    out = {}
    for tu in range(1, n + 1):
        best = None
        for tq in range(1, n + 1):
            r = factor(Q, tu, tq, model)
            if r == "unknown":
                best = ("?", tq)
                break
            if r is not None:
                verify(Q, *r, model, tu, tq)
                # the transposed representation serves Q^T with the costs exchanged
                A, M = r
                verify(Q.T, M.T, A.T, model, tq, tu)
                best = tq
                break
        out[tu] = best
    return out


if __name__ == "__main__":
    start = time.time()
    if len(sys.argv) == 3 and sys.argv[1] == "--two":
        for n in range(6, int(sys.argv[2]) + 1):
            res = {}
            for name, fam in (("prefix", prefix), ("all but one", all_but_one)):
                for model in ("gf2", "plain"):
                    for tq in range(1, n + 1):
                        r = factor(fam(n), 2, tq, model, timeout_ms=300000)
                        if r == "unknown" or r is not None:
                            res[f"{name}, {model}"] = tq if r != "unknown" else f">={tq}?"
                            break
            print(n, res, flush=True)
        sys.exit(0)
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    expected = {}
    for name, fam in (("prefix sums", prefix), ("all but one", all_but_one)):
        for n in range(4, nmax + 1):
            Q = fam(n)
            row = {}
            for model in ("gf2", "plain"):
                row[model] = frontier(Q, model)
            line = "  ".join(f"t_u={tu}: " + "/".join(str(row[mo][tu]) for mo in ("gf2", "plain")) for tu in range(1, n + 1))
            print(f"{name:12} n={n}  least t_q (mod 2 / no subtraction):  {line}", flush=True)
            expected[(name, n)] = row
    # what the checks assert: with subtraction 'all but one' costs (2, 2) or less at every n;
    # without it the frontier is that of prefix sums or worse
    for n in range(4, nmax + 1):
        g = expected[("all but one", n)]["gf2"]
        assert g[1] <= n - 1 and g[2] <= 2
        p = expected[("all but one", n)]["plain"]
        assert p[2] > 2 or n <= 5
    # prefix sums are their own transpose after reversing both orders, so their frontier is symmetric
    for n in range(4, nmax + 1):
        for model in ("gf2", "plain"):
            f = expected[("prefix sums", n)][model]
            pts = {(tu, tq) for tu, tq in f.items() if isinstance(tq, int)}
            for tu, tq in pts:
                assert any(a <= tq and b <= tu for a, b in pts), (n, model, tu, tq)
    print(f"({time.time() - start:.0f} s)")
    print("ALL PASS")
