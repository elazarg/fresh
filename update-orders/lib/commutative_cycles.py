"""On graphs with directed cycles: is the COMMUTATIVE weighted representation
     x_a <- sum_{a->b} w_ab * x_b     (one commuting indeterminate per arrow)
still faithful?  Entries are then generating functions of walks by edge-multiplicity vector
("flow"), which forgets the order in which a walk goes round different cycles.

Elements are enumerated through the term semantics (faithful for every simple oriented graph,
NOTES.md), breadth-first by word length; each element also carries its matrix of commutative
polynomials.  A collision = two different elements with the same matrix.
"""
import sys
from hk_terms import Sem

def explore(n, arrows, L, limit=400000):
    S = Sem(n, arrows)
    E = {e: i for i, e in enumerate(arrows)}
    ne = len(arrows)
    unit = lambda k: ((k, (0,) * ne),)                       # polynomial vector: sorted tuple of (basis vertex, exponent) -> coeff 1, multiplicity kept in dict
    def row_init(a):
        return {(a, (0,) * ne): 1}
    def freeze(mat):
        return tuple(tuple(sorted(r.items())) for r in mat)
    init_mat = [row_init(a) for a in range(n)]
    seen = {S.init: ((), init_mat)}
    by_mat = {freeze(init_mat): [()]}
    frontier = [S.init]
    collisions = []
    for length in range(1, L + 1):
        new = []
        for s in frontier:
            w, mat = seen[s]
            for a in range(n):
                t = S.step(s, a)
                if t in seen: continue
                row = {}
                for b in S.out[a]:
                    ei = E[(a, b)]
                    for (k, ex), c in mat[b].items():
                        ex2 = ex[:ei] + (ex[ei] + 1,) + ex[ei + 1:]
                        row[(k, ex2)] = row.get((k, ex2), 0) + c
                m2 = mat[:a] + [row] + mat[a + 1:]
                seen[t] = (w + (a,), m2); new.append(t)
                key = freeze(m2)
                by_mat.setdefault(key, []).append(w + (a,))
                if len(by_mat[key]) == 2:
                    collisions.append(tuple(by_mat[key]))
        frontier = new
        print(f"  length {length}: {len(seen)} elements, {len(by_mat)} commutative matrices, {len(collisions)} collisions", flush=True)
        if collisions or len(seen) > limit: break
    return collisions

if __name__ == "__main__":
    tests = {
        "C3": (3, [(0, 1), (1, 2), (2, 0)], 14),
        "C4": (4, [(0, 1), (1, 2), (2, 3), (3, 0)], 12),
        "two triangles sharing vertex 0": (5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)], 12),
        "two triangles sharing edge 0->1": (4, [(0, 1), (1, 2), (2, 0), (1, 3), (3, 0)], 12),
        "C3 with a tail in and out": (5, [(3, 0), (0, 1), (1, 2), (2, 0), (1, 4)], 11),
    }
    for name, (n, arrows, L) in tests.items():
        print(name)
        col = explore(n, arrows, L)
        for u, v in col[:2]:
            print("   COLLISION:", "".join(map(str, u)), "vs", "".join(map(str, v)))
