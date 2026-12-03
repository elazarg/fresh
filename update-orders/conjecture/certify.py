"""Independent certificate for the explicit collisions (no code shared with commutative_big.verify):

  * matrices: sympy product  M(a_1...a_n) = E_{a_n} ... E_{a_1},  E_a = identity with row a replaced by
    sum_{a->b} w_ab e_b  (one sympy symbol per arrow), compared after expansion;
  * distinctness in HK: Aragona-D'Andrea normal forms (hk_terms.Sem.reduce + trace_key), not the term semantics.

Also checks the duality  M_Gamma(w)^T = K^T M_{Gamma^op}(reversed w) K^{-T},  K = 1 - W   (NOTES.md, remark R2)
on random words.
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, random
import sympy as sp
from hk_terms import Sem
from collide import BASE, necklace
from family import theta, simple_oriented

def weights(arrows, tag="w"):
    return {e: sp.Symbol(f"{tag}_{e[0]}_{e[1]}") for e in arrows}

def matrix(n, arrows, word, w=None):
    w = w or weights(arrows)
    M = sp.eye(n)
    for a in word:
        row = sp.zeros(1, n)
        for (x, y), s in w.items():
            if x == a: row += s * M.row(y)
        M[a, :] = row.applyfunc(sp.expand)
    return M

def certified(n, arrows, u, v):
    S = Sem(n, arrows)
    distinct = S.trace_key(S.reduce(u)) != S.trace_key(S.reduce(v))
    same = (matrix(n, arrows, u) - matrix(n, arrows, v)).applyfunc(sp.expand) == sp.zeros(n, n)
    return distinct and same

if __name__ == "__main__":
    names = ["theta(2,0,1)", "theta(1,1,1)", "T4", "theta(0,2,2)", "I5a", "I5b"]
    for name, (n, arrows, u, v) in zip(names, BASE):
        print(f"{name:13s} {''.join(map(str, u))} vs {''.join(map(str, v))}: certified = {certified(n, arrows, u, v)}", flush=True)
    ok = tot = 0
    for s in range(0, 4):
        for p in range(0, 4):
            for q in range(p, 4):
                n, arrows, u, v = theta(s, p, q)
                if not simple_oriented(n, arrows): continue
                tot += 1; ok += certified(n, arrows, u, v)
    print(f"theta(s,p,q), s,p,q <= 3: {ok}/{tot} certified", flush=True)
    for k in (2, 3, 4):
        n, arrows, u, v = necklace(k)
        print(f"necklace N_{k}: certified = {certified(n, arrows, u, v)}", flush=True)
    # duality
    rng = random.Random(1); good = 0
    for trial in range(20):
        n = rng.randrange(3, 6)
        arrows = [(i, j) if rng.random() < 0.5 else (j, i) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.7]
        if not arrows: continue
        w = weights(arrows); wop = {(b, a): s for (a, b), s in w.items()}
        word = [rng.randrange(n) for _ in range(rng.randrange(1, 9))]
        Wm = sp.zeros(n, n)
        for (a, b), s in w.items(): Wm[a, b] = s
        K = sp.eye(n) - Wm
        lhs = K.T * matrix(n, [(b, a) for a, b in arrows], word[::-1], wop)
        rhs = matrix(n, arrows, word, w).T * K.T
        assert (lhs - rhs).applyfunc(sp.expand) == sp.zeros(n, n), (arrows, word)
        good += 1
    print(f"duality M(w)^T K^T = K^T M_op(reversed w): {good} random cases ok")
