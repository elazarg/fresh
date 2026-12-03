"""run_all.py -- runs the criterion of NOTES.md section 4 on the list of algebras; writes out/results.txt.

    python run_all.py            (about 3 minutes)

For each algebra and arity n it prints |Clo_n(A)|, the values essential at arity n and all
inclusion-minimal n-test domains (exact, brute force over the free algebra).  The UNIFORM answer
(all arities) is computed exactly by Theorem CD when the algebra is lattice-based or has a
majority term, by Lemma I (arity |A|) when |A| <= 3, and otherwise only bounded.
"""
import itertools
import signal
import sys
import time

import numpy as np

from ta import (TooBig, free_algebra, terms_by_size, minimal_domains, min_point_test_set,
                cd_minimal_domains, cd_criterion, congruences, transversal_certificate,
                uniform_by_arity, _close, _meet, DomainTester)
from algebras import *

OUT = open(__import__("pathlib").Path(__file__).resolve().parent / "out" / "out/results.txt", "w")


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    OUT.write(s + "\n")
    OUT.flush()


class Timeout(Exception):
    pass


def _alarm(sig, frm):
    raise Timeout()


signal.signal(signal.SIGALRM, _alarm)


def fmt(A, mins, k=4):
    s = ", ".join(A.lab(m) for m in mins[:k])
    return s + (f", ... ({len(mins)} in all)" if len(mins) > k else "")


def arity_report(A, arities, cap=6000, tlimit=60):
    """Brute-force results per arity; returns {n: (ess, mins)}."""
    res = {}
    for n in arities:
        t = time.time()
        signal.alarm(tlimit)
        try:
            F = free_algebra(A, n, cap=cap)
            ess, mins = minimal_domains(A, F, n)
            signal.alarm(0)
            res[n] = (ess, mins, F)
            P(f"  arity {n}: |Clo_n| = {len(F):5d}; essential {A.lab(ess)}; minimal {n}-test domains: {fmt(A, mins)}"
              f"   [{time.time() - t:.1f}s]")
        except (TooBig, Timeout):
            signal.alarm(0)
            P(f"  arity {n}: Clo_n too large (> {cap} functions or > {tlimit}s)")
            break
    return res


def size_report(A, n, smax, cap=8000):
    """Identities between terms of size <= s (leaves + unary symbols), s = 1..smax."""
    try:
        levels = terms_by_size(A, n, smax, cap=cap)
    except TooBig:
        P(f"  arity {n}, by term size: more than {cap} functions below size {smax}")
        return
    for s in range(2, smax + 1):
        F = np.concatenate(levels[:s])
        ess, mins = minimal_domains(A, F, n)
        P(f"  arity {n}, terms of size <= {s}: {len(F):5d} functions; essential {A.lab(ess)}; "
          f"minimal test domains: {fmt(A, mins, 3)}")


def candidate_report(A, res, cands):
    """Is each candidate (given by labels) an n-test domain at the computed arities?"""
    for labs in cands:
        D = frozenset(A.labels.index(l) for l in labs)
        for n in res:
            ok = DomainTester(A, res[n][2], n).works(D)
            P(f"      candidate {A.lab(D)} is a {n}-test domain (brute force): {ok}")
            assert ok


def uniform_report(A, res, tlimit=120):
    t = time.time()
    if A.cd and A.n > 9:
        P("  UNIFORM: Theorem CD search skipped (more than 9 elements); see the candidates below and NOTES.md")
        return None
    if A.cd:
        signal.alarm(tlimit)
        try:
            ess, mins = cd_minimal_domains(A)
            signal.alarm(0)
        except Timeout:
            P("  UNIFORM: Theorem CD search timed out")
            return None
        P(f"  UNIFORM (exact, Theorem CD): minimum size {min(len(m) for m in mins)} of {A.n}; "
          f"minimal uniform test domains: {fmt(A, mins)}   [{time.time() - t:.1f}s]")
        # cross-check Theorem CD against brute force at the computed arities
        for n in res:
            e2, m2 = cd_minimal_domains(A, arity=n)
            ok = set(m2) == set(res[n][1])
            P(f"      Theorem CD at arity {n} agrees with brute force: {ok}")
            assert ok
        return mins
    if A.n <= 3:
        try:
            S, ess, mins = uniform_by_arity(A)
            P(f"  UNIFORM (exact, Lemma I at arity {A.n}, |Clo| = {S}): minimal uniform test domains: {fmt(A, mins)}")
            return mins
        except TooBig:
            pass
    P("  UNIFORM: not decided by computation (not known to be congruence distributive, arity |A| out of reach)")
    return None


def section(title):
    P("\n" + "=" * 100 + "\n" + title + "\n" + "=" * 100)


def main():
    quick = "--quick" in sys.argv
    section("0. Sanity: sizes of free algebras against known values")
    known = [(chain(2), [1, 4, 18, 166]), (kleene(3), [4, 82]), (lukasiewicz(2), [12, 3888]),
             (boolean2(), [4, 16, 256])]
    for A, sizes in known:
        got = [len(free_algebra(A, n + 1, cap=20000)) for n in range(len(sizes))]
        P(f"  {A.name}: |Clo_n| for n = 1.. : {got}   expected {sizes}   {'OK' if got == sizes else 'MISMATCH'}")
        assert got == sizes

    section("1. Lattice-based algebras and majority algebras (uniform answer exact by Theorem CD)")
    cand = {"int4(min,max,neg[sat])": [["-8", "0", "7"]], "int4(min,max,neg[wrap])": [["-8", "-7", "0", "7"]],
            "int3(min,max,neg[sat])": [["-4", "0", "3"]], "int3(min,max,neg[wrap])": [["-4", "-3", "0", "3"]],
            "intervals[-2,2](min,max,neg,hull)": [["[-2,-2]", "[-2,2]", "[0,0]", "[2,2]"]],
            "intervals[-1,1](min,max,neg,hull)": [["[-1,-1]", "[-1,1]", "[0,0]", "[1,1]"]]}
    todo = [(chain(2), (1, 2, 3)), (chain(3), (1, 2, 3)), (chain(5), (1, 2, 3)),
            (kleene(3), (1, 2)), (kleene(4), (1, 2)), (kleene(6), (1, 2)),
            (lukasiewicz(2), (1, 2)), (lukasiewicz(3), (1,)),
            (sat(1), (1, 2, 3)), (sat(2), (1, 2, 3)), (sat(3), (1, 2)), (sat(4), (1, 2)), (sat(5), (1, 2)),
            (sat(3, sub=True), (1,)),
            (majority2(), (1, 2, 3)), (median3(), (1, 2, 3)), (dual_discriminator3(), (1, 2, 3)),
            (majority3_first(), (1, 2, 3)),
            (signed(2, "sat"), (1, 2)), (signed(3, "sat"), (1, 2)), (signed(4, "sat"), (1, 2)),
            (signed(2, "wrap"), (1, 2)), (signed(3, "wrap"), (1, 2)), (signed(4, "wrap"), (1, 2)),
            (signed(3, "wrap", absop=True), (1,)),
            (signed(3, "sat", consts=(-4, -3, -2, -1, 0, 1, 2, 3)), (1,)),
            (signed(3, "wrap", consts=(-4, -3, -2, -1, 0, 1, 2, 3)), (1,)),
            (intervals(1, hull=False), (1, 2)), (intervals(1), (1, 2)), (intervals(2), (1, 2)),
            (boolean2(), (1, 2, 3))]
    summary = []
    for A, ar in todo:
        P(f"\n{A.name}   ({A.n} elements)")
        res = arity_report(A, ar)
        mins = uniform_report(A, res)
        candidate_report(A, res, cand.get(A.name, []))
        summary.append((A.name, A.n, min(len(m) for m in mins) if mins else None))
        if A.name.startswith("3-element") or A.name.startswith("2-element maj") or A.name.startswith("3-chain"):
            S, ess, m2 = uniform_by_arity(A)
            P(f"      Lemma I (arity {A.n}, |Clo| = {S}) agrees with Theorem CD: {set(m2) == set(mins)}")
            assert set(m2) == set(mins)

    # intervals with every element as a constant: is the 4-point domain still uniform?
    A = intervals(1)
    A6 = Algebra(A.name + "+all constants", A.n, A.ops + [(f"c{i}", np.array(i, dtype=np.uint8)) for i in range(A.n)],
                 labels=A.labels, cd=A.cd)
    ess, mins = cd_minimal_domains(A6)
    P(f"\n{A6.name}: minimal uniform test domains (Theorem CD): {fmt(A6, mins)}")

    section("2. Min-plus (truncated tropical semiring): not lattice-based")
    for m in (2, 3, 4, 5, 6, 7, 8, 9):
        A = minplus(m)
        P(f"\n{A.name}   ({A.n} elements)")
        arity_report(A, (1, 2, 3) if m <= 3 else (1, 2))
        if m == 2:
            uniform_report(A, {})
        lo, hi = (m + 3 + 3) // 4, m // 2      # ceil((m+3)/4) .. floor(m/2)
        P(f"  Proposition M (essential by the explicit pair of terms): values v with 2v <= m <= 4v-3: "
          f"{[v for v in range(1, m) if 2 * v <= m <= 4 * v - 3]}")

    section("3. Owned choice (KFOL) and Fitch parsimony: not lattice-based")
    for A, ar in [(kfol(3), (1, 2)), (kfol(3, consts=True), (1,)), (kfol(3, perms=True), (1,)),
                  (kfol(3, perms=True, consts=True), (1,)),
                  (kfol(4, consts=True), (1,)), (kfol(4, perms=True, consts=True), (1,))]:
        P(f"\n{A.name}   ({A.n} elements)")
        arity_report(A, ar, cap=12000, tlimit=150)
    if not quick:
        for A, smax in [(kfol(3, consts=True), 4), (kfol(3, perms=True, consts=True), 4)]:
            P(f"\n{A.name}")
            size_report(A, 2, smax)
    # transversal certificates from the K views (Lemma T)
    for K in (3, 4):
        A = kfol(K, consts=True)
        views = []
        for k in range(K):
            def view(x):
                S = x + 1
                if (S >> k) & 1:
                    return ("p",)
                if bin(S).count("1") == 1:
                    return ("a", S)
                return ("n",)
            p = list(range(A.n))
            first = {}
            for x in range(A.n):
                p[x] = first.setdefault(view(x), x)
            c = _close(A, list(p))
            assert c == tuple(p), "view is not a congruence"
            views.append(c)
        m = views[0]
        for c in views[1:]:
            m = _meet(m, c)
        assert m == tuple(range(A.n))
        atoms = [(1 << i) - 1 for i in range(K)]
        pairs = [((1 << i) | (1 << j)) - 1 for i in range(K) for j in range(i + 1, K)]
        if K == 3:
            cands = [frozenset(atoms + pairs)]
        else:
            cands = [frozenset(atoms + [pairs[0], pairs[-1]]), frozenset(atoms + [pairs[0], pairs[1]])]
        for D in cands:
            ok = all({c[x] for x in range(A.n)} == {c[d] for d in D} for c in views)
            P(f"\nKFOL K={K} +consts: the {K} views are congruences with trivial intersection; "
              f"D = {A.lab(D)} meets every class of every view: {ok}"
              + ("  => uniform test domain (Lemma T)" if ok else "  (Lemma T does not apply)"))
    A = fitch(3)
    P(f"\n{A.name}   ({A.n} elements)   [studied elsewhere; here only as a test of the tool]")
    arity_report(A, (1, 2, 3), cap=12000, tlimit=150)

    section("4. Minimum test sets of POINTS (not of the form D^n): Theorem CD in point form")
    from math import comb
    for k, n in [(2, 2), (2, 3), (3, 3), (2, 4), (3, 4), (4, 4)]:
        A = chain(k)
        F = free_algebra(A, n)
        ess, chosen, opt = min_point_test_set(F)
        P(f"  chain{k}, n={n}: {len(F)} term functions on {k**n} points; essential points {len(ess)}; "
          f"minimum test set {len(chosen)} (optimal: {opt}); chain-cover number tau(n,k) = {tau(n, k)}")
        assert len(chosen) == tau(n, k)
    for A, n in [(boolean2(), 3), (lukasiewicz(2), 1), (lukasiewicz(2), 2), (kleene(3), 2), (majority2(), 3),
                 (sat(2), 2), (minplus(3), 2)]:
        F = free_algebra(A, n)
        ess, chosen, opt = min_point_test_set(F)
        P(f"  {A.name}, n={n}: {len(F)} term functions on {A.n**n} points; essential points {len(ess)}; "
          f"minimum test set {len(chosen)} (optimal: {opt})")

    section("5. Summary of uniform test domains (exact values)")
    for name, n, k in summary:
        P(f"  {name:55s} |A| = {n:3d}   minimum uniform test domain: {k}")
    import ta
    P(f"\nhash collisions met (resolved by exact comparison of rows): {ta.FuncSet.TOTAL_COLLISIONS}")


def tau(n, k):
    """Minimum number of chains with at most k-1 elements covering the nonempty proper subsets
    of an n-set (exact, by z3)."""
    import z3
    subsets = list(range(1, 2**n - 1))
    # chains of length <= k-1 as increasing sequences of subsets
    chains = []

    def ext(ch):
        chains.append(tuple(ch))
        if len(ch) == k - 1:
            return
        for s in subsets:
            if s != ch[-1] and (s & ch[-1]) == ch[-1]:
                ext(ch + [s])
    for s in subsets:
        ext([s])
    # only maximal chains (by inclusion as sets) are needed, but the count is small enough
    opt = z3.Optimize()
    x = [z3.Bool(f"c{i}") for i in range(len(chains))]
    for s in subsets:
        opt.add(z3.Or([x[i] for i, ch in enumerate(chains) if s in ch]))
    opt.minimize(z3.Sum([z3.If(v, 1, 0) for v in x]))
    assert opt.check() == z3.sat
    mdl = opt.model()
    return sum(1 for v in x if z3.is_true(mdl.eval(v, model_completion=True)))


if __name__ == "__main__":
    main()
