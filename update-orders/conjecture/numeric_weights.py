"""Side question [data]: on GOOD graphs (polynomial representation faithful), is the representation still
faithful after substituting integers for the weights?  BFS over elements (term semantics) carrying
integer matrices; report the first two elements with equal integer matrices, if any."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys
from hk_terms import Sem

def first_numeric_collision(n, arrows, wts, L, limit):
    S = Sem(n, arrows); w = dict(zip(arrows, wts))
    init = tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
    seen = {S.init}; by = {init: ()}; frontier = [(S.init, (), init)]
    for length in range(1, L + 1):
        new = []
        for s, word, mat in frontier:
            for a in range(n):
                t = S.step(s, a)
                if t in seen: continue
                seen.add(t)
                row = tuple(sum(w[(a, b)] * mat[b][k] for b in S.out[a]) for k in range(n))
                m2 = mat[:a] + (row,) + mat[a + 1:]; w2 = word + (a,)
                if m2 in by: return length, by[m2], w2, len(seen)
                by[m2] = w2; new.append((t, w2, m2))
        frontier = new
        if len(seen) > limit: return None, None, None, (length, len(seen))
    return None, None, None, (L, len(seen))

GRAPHS = {
 "C3": (3, [(0, 1), (1, 2), (2, 0)]),
 "triangle + sink read twice": (4, [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3)]),
 "triangle + source reading twice": (4, [(0, 1), (1, 2), (2, 0), (3, 0), (3, 1)]),
 "two triangles joined by an arrow": (6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 3)]),
 "two triangles joined by two arrows": (6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 3), (1, 4)]),
}
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
if __name__ == "__main__":
    for name, (n, arrows) in GRAPHS.items():
        for wname, wts in (("all 1", [1] * len(arrows)), ("all 2", [2] * len(arrows)), ("primes 2,3,5,..", PRIMES[:len(arrows)]),
                           ("2^(2^k)", [2 ** (2 ** k) for k in range(len(arrows))])):
            length, u, v, info = first_numeric_collision(n, arrows, wts, 40, 300000)
            if u is not None:
                print(f"{name:36s} {wname:16s}: COLLISION at length {length}: {''.join(map(str, u))} vs {''.join(map(str, v))}")
            else:
                print(f"{name:36s} {wname:16s}: none up to length {info[0]} ({info[1]} elements)")
            sys.stdout.flush()
