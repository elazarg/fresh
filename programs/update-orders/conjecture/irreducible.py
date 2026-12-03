"""Among the minimal bad graphs, which are irreducible for the contraction lemma
(= every vertex lies on a directed triangle)?"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import pickle, sys
def on_triangle(arrows, v):
    S = set(arrows)
    I = [a for a, b in arrows if b == v]; O = [b for a, b in arrows if a == v]
    return any((w, u) in S for u in I for w in O)
def feedback_vertices(n, arrows):
    from minimal_bad import closure
    res = []
    for h in range(n):
        out = [0] * n
        for a, b in arrows:
            if a != h and b != h: out[a] |= 1 << b
        # acyclic iff no vertex reaches itself through an arrow
        reach = closure(n, out, (1 << n) - 1)
        if not any(any((out[i] >> j) & 1 and (reach[j] >> i) & 1 for j in range(n)) for i in range(n)): res.append(h)
    return res
if __name__ == "__main__":
    for n in map(int, sys.argv[1:]):
        for g in pickle.load(open(pathlib.Path(__file__).resolve().parent / "data" / f"minimal_bad_{n}.pkl", "rb")):
            nt = [v for v in range(n) if not on_triangle(g, v)]
            print(n, len(g), list(g), "not on triangle:", nt, "feedback vertices:", feedback_vertices(n, g), "IRREDUCIBLE" if not nt else "")
