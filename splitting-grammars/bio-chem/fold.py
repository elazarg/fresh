"""Transfer test (KFOL: set-valued folds that keep every tie-breaking).

(1) The set of final digests is the tree fold  D(w) = { {w} } if w is irreducible, else the union over enabled
    sites i of D(w[:i]) (+) D(w[i:])  -- every cut order is a binary cut tree.  Checked against the engine.
(2) The NUMBER of final cut sets, N(w), is a left-to-right fold through a finite-dimensional linear summary:
    N(w) = alpha . M_{w1} ... M_{wn} . beta.  We learn (alpha, M, beta) from the Hankel matrix of N on short
    words (exact rational arithmetic) and test the prediction on all longer words.
"""
import sys
from functools import lru_cache
from fractions import Fraction
from digest import *
import sympy as sp


def fold_digests(w, rules):
    rules = tuple(rules)
    @lru_cache(None)
    def D(u):
        en = enabled_sites(u, rules)
        if not en:
            return frozenset([(u,)])
        out = set()
        for i in en:
            for x in D(u[:i]):
                for y in D(u[i:]):
                    out.add(tuple(sorted(x + y)))
        return frozenset(out)
    return set(D(w))


def final_cutsets_fold(w, rules):
    """Final cut sets by the tree fold, memoised on factors (far smaller than the space of all reachable states)."""
    rules = tuple(rules)
    @lru_cache(None)
    def F(u):
        en = enabled_sites(u, rules)
        if not en:
            return frozenset([()])
        out = set()
        for i in en:
            for x in F(u[:i]):
                for y in F(u[i:]):
                    out.add(x + (i,) + tuple(i + t for t in y))
        return frozenset(out)
    return F(w)


def learn(rules, A, L):
    """Hankel matrix on words of length <= L; returns rank and a linear representation."""
    cache = {}
    def N(w):
        if w not in cache:
            cache[w] = len(final_cutsets_fold(w, rules)) if len(w) >= 2 else 1
        return cache[w]
    U = list(words(A, 0, L))
    H = sp.Matrix([[N(u + v) for v in U] for u in U])
    cols = list(H.rref()[1])
    rows = list(H.T.rref()[1])
    rank = len(cols)
    P = [U[a] for a in rows]; S = [U[b] for b in cols]
    H0 = sp.Matrix([[N(p + s) for s in S] for p in P])
    H0i = H0.inv()
    Mx = {x: sp.Matrix([[N(p + x + s) for s in S] for p in P]) * H0i for x in A}
    alpha = sp.Matrix([[N(s) for s in S]]) * H0i          # row vector: coordinates of the empty prefix
    beta = sp.Matrix([N(p) for p in P])                    # column: value of each basis prefix
    def predict(w):
        v = alpha
        for ch in w:
            v = v * Mx[ch]
        return (v * beta)[0]
    return rank, P, S, predict, N, Mx


if __name__ == "__main__":
    # (1)
    import random
    rnd = random.Random(5); R = all_rules("ab", 3, 3); bad = n = 0
    for t in range(300):
        rules = rnd.sample(R, rnd.randint(1, 5))
        for w in rnd.sample(list(words("ab", 2, 10)), 10):
            n += 1
            if fold_digests(w, rules) != final_digests(w, rules): bad += 1
            if set(map(frozenset, final_cutsets_fold(w, rules))) != final_cutsets(w, rules): bad += 1
    print(f"(1) tree fold = set of final digests: {n} cases, mismatches {bad}", flush=True)
    # (2)
    for name, A, rules, L, T in [
        ("a|aa", "a", [("a", "aa")], 6, 21),
        ("aa|aa", "a", [("aa", "aa")], 8, 24),
        ("a|aa, aa|a", "a", [("a", "aa"), ("aa", "a")], 8, 20),
        ("ab|a, a|ba", "ab", [("ab", "a"), ("a", "ba")], 4, 12),
        ("aa|b, a|ab", "ab", [("aa", "b"), ("a", "ab")], 4, 12),
        ("aba|b, a|ba, ab|ab", "ab", [("aba", "b"), ("a", "ba"), ("ab", "ab")], 5, 12),
    ]:
        rank, Pfx, Sfx, predict, N, Mx = learn(rules, A, L)
        tests = [w for w in words(A, 2 * L + 1, T)] if len(A) == 1 else [w for w in words(A, 2 * L + 1, T)]
        wrong = sum(1 for w in tests if predict(w) != N(w))
        ev = max(abs(complex(e)) for x in A for e in Mx[x].eigenvals()) if len(A) == 1 else None
        print(f"(2) {name:22s} Hankel rank {rank} on words of length <= {L}; prediction wrong on {wrong} of {len(tests)} "
              f"longer words (length {2*L+1}..{T})" + (f"; growth rate {ev:.4f}" if ev else ""), flush=True)
