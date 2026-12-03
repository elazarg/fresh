"""Hecke-Kiselman monoids HK_Gamma of acyclic digraphs: exact size (Todd-Coxeter) versus the
size of the 'linear integral representation'  e_i : x_i <- sum_{i->j} x_j  over N and over the
Boolean semiring."""
import itertools, sys
from libsemigroups_pybind11 import Presentation, presentation, ToddCoxeter, congruence_kind, ReportGuard
_rg = ReportGuard(False)

def hk_size(n, arrows):
    """arrows: set of (i,j) meaning i -> j, acyclic, at most one arrow per pair"""
    p = Presentation(list(range(n)))
    p.contains_empty_word(True)
    A = set(arrows)
    for i in range(n):
        presentation.add_rule(p, [i, i], [i])
    for i in range(n):
        for j in range(i + 1, n):
            if (i, j) in A:
                a, b = i, j
            elif (j, i) in A:
                a, b = j, i
            else:
                presentation.add_rule(p, [i, j], [j, i]); continue
            presentation.add_rule(p, [a, b, a], [a, b])
            presentation.add_rule(p, [b, a, b], [a, b])
    tc = ToddCoxeter(congruence_kind.twosided, p)
    return tc.number_of_classes()

def mat_gens(n, arrows, transpose=False):
    gens = []
    for i in range(n):
        M = [[int(r == c) for c in range(n)] for r in range(n)]
        M[i] = [0] * n
        for (a, b) in arrows:
            if a == i: M[i][b] = 1
        if transpose:
            M = [list(r) for r in zip(*M)]
        gens.append(tuple(map(tuple, M)))
    return gens

def mul(A, B, boolean):
    n = len(A)
    C = tuple(tuple(sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)) for i in range(n))
    if boolean:
        C = tuple(tuple(int(x > 0) for x in r) for r in C)
    return C

def closure(gens, boolean, limit=10**6):
    n = len(gens[0])
    I = tuple(tuple(int(r == c) for c in range(n)) for r in range(n))
    seen = {I}; frontier = [I]
    while frontier:
        new = []
        for X in frontier:
            for g in gens:
                Y = mul(X, g, boolean)
                if Y not in seen:
                    seen.add(Y); new.append(Y)
        frontier = new
        if len(seen) > limit: return None
    return len(seen)

def check_relations(n, arrows, gens, boolean=False):
    A = set(arrows)
    for (a, b) in A:
        x = mul(mul(gens[a], gens[b], boolean), gens[a], boolean)
        y = mul(mul(gens[b], gens[a], boolean), gens[b], boolean)
        z = mul(gens[a], gens[b], boolean)
        if not (x == y == z):
            return False
    return True

def canon(n, arrows):
    best = None
    for perm in itertools.permutations(range(n)):
        key = tuple(sorted((perm[a], perm[b]) for a, b in arrows))
        if best is None or key < best: best = key
    return best

if __name__ == "__main__":
    nmax = int(sys.argv[1])
    for n in range(2, nmax + 1):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        seen = set(); bad = 0; total = 0
        for mask in range(1 << len(pairs)):
            arrows = [pairs[t] for t in range(len(pairs)) if (mask >> t) & 1]
            c = canon(n, arrows)
            if c in seen: continue
            seen.add(c); total += 1
            size = hk_size(n, arrows)
            g = mat_gens(n, arrows)
            if not check_relations(n, arrows, g):
                g = mat_gens(n, arrows, transpose=True)
                assert check_relations(n, arrows, g), "neither convention satisfies the relations"
            sN = closure(g, False); sB = closure(g, True)
            flag = "" if size == sN else "  <-- N-rep NOT faithful"
            if size != sN: bad += 1
            if size != sN or size != sB:
                print(f"n={n} arrows={arrows}: |HK|={size} |N-rep|={sN} |Bool-rep|={sB}{flag}", flush=True)
        print(f"n={n}: {total} DAGs up to isomorphism, N-rep unfaithful for {bad}", flush=True)
