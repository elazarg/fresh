"""Remark [data]: the same question for the TERM MONOID of digraphs with loops / 2-cycles (not Hecke-Kiselman
monoids any more).  L_2 = 2-cycle with a loop at each vertex is 'bad' but its commutative representation is
faithful (Sanov), so the contraction lemma cannot be pushed through triangles.  Here: BFS evidence."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, io, contextlib
from commutative_big import explore_lean, verify
G = {
 "L_2  (0<->1, loops at 0 and 1)": (2, [(0, 0), (0, 1), (1, 1), (1, 0)], 12),
 "B_1  (0<->1, loop at 0)": (2, [(0, 0), (0, 1), (1, 0)], 16),
 "D_2  (0<->1 -> 2<->3 -> 0)": (4, [(0, 1), (1, 0), (1, 2), (2, 3), (3, 2), (3, 0)], 22),
 "N(1,3) (loop at 0, 0->1->2->3->1, 3->0)": (4, [(0, 0), (0, 1), (1, 2), (2, 3), (3, 1), (3, 0)], 22),
}
for name, (n, g, L) in G.items():
    with contextlib.redirect_stdout(io.StringIO()):
        length, pair, size = explore_lean(n, g, L, 40000)
    if pair:
        print(f"{name}: collision at length {length}: {''.join(map(str, pair[0]))} vs {''.join(map(str, pair[1]))}  verified {verify(n, g, *pair)}")
    else:
        print(f"{name}: no collision among {size} elements (word length <= {L} or element limit)")
    sys.stdout.flush()
