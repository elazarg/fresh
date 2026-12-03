"""coNP-hardness reduction of NOTES.md, Theorem 10: monotone CNF  ->  Fitch identity  L = R  such that
     phi unsatisfiable  =>  L = R holds in every F_k,      phi satisfiable  =>  L = R fails in F_2.
Brute-force test on random monotone CNFs (each clause all-positive or all-negative), in F_2 and F_3."""
import itertools, random, sys
from fitchlib import fitch, ev, leaves

def fold(ts):
    t = ts[0]
    for u in ts[1:]: t = (t, u)
    return t
def pos_lit(y):  # (alpha, beta): equal whenever y, f are disjoint
    return ((((y, "g"), ("g", ("f", (y, "g")))), "f"), (("g", ("g", y)), "f"))
def neg_lit(y):  # (alpha, beta): equal whenever y meets f
    return (("g", ("f", ("f", y))), ("g", ("f", y)))
def clause_pair(sign, ys):
    if sign > 0:
        ps = [pos_lit(y) for y in ys]
        return fold([p[0] for p in ps]), fold([p[1] for p in ps])
    ns = [neg_lit(y) for y in ys]
    return (fold([p[0] for p in ns]), "f"), (fold([p[1] for p in ns]), "f")
def combine(c1, c2):
    (L1, R1), (L2, R2) = c1, c2
    Q = lambda u, w: (u, (w, (w, "g")))            # u * (w o g)
    return (Q(L1, L2), Q(R1, R2)), (Q(L1, R2), Q(R1, L2))
def identity(cnf):
    pairs = [clause_pair(s, ys) for s, ys in cnf]
    while len(pairs) > 1:                          # balanced tree
        pairs = [combine(pairs[i], pairs[i + 1]) if i + 1 < len(pairs) else pairs[i] for i in range(0, len(pairs), 2)]
    return pairs[0]
def satisfiable(cnf, vs):
    for bits in itertools.product((False, True), repeat=len(vs)):
        a = dict(zip(vs, bits))
        if all(any(a[y] == (s > 0) for y in ys) for s, ys in cnf): return a
    return None

if __name__ == "__main__":
    random.seed(7)
    stats = {True: 0, False: 0}
    for trial in range(400):
        m = random.randint(1, 4); vs = "pqrs"[:m]
        cnf = [(random.choice((1, -1)), random.sample(vs, random.randint(1, min(3, m)))) for _ in range(random.randint(1, 6))]
        L, R = identity(cnf)
        sat = satisfiable(cnf, vs)
        allv = ["f", "g"] + list(vs)
        for k in ((2, 3) if m <= 3 else (2,)):
            vals = range(1, 1 << k)
            fails = any(ev(L, dict(zip(allv, tup))) != ev(R, dict(zip(allv, tup))) for tup in itertools.product(vals, repeat=len(allv)))
            assert fails == (sat is not None), (cnf, k)
        if sat:   # the intended valuation: f = {0}, g = {1}, y = f if true else g
            e = {"f": 1, "g": 2, **{y: 1 if sat[y] else 2 for y in vs}}
            assert ev(L, e) != ev(R, e)
        stats[sat is not None] += 1
    print("400 random monotone CNFs: identity fails in F_2 (and F_3) iff satisfiable:", stats)
    for q in (1, 2, 4, 8, 16, 32, 64):
        cnf = [(1, ["p", "q", "r"])] * q; L, R = identity(cnf)
        print(f"   {q} clauses of 3 literals: {leaves(L) + leaves(R)} leaves")
