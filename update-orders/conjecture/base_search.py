"""Shortest collisions on the small irreducible graphs (search; each hit re-verified from scratch)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, io, contextlib
from commutative_cycles import explore
from commutative_big import verify
BASE = {
 "theta(2,0,1) = 4-cycle with a chord": (4, [(0, 1), (0, 2), (1, 2), (2, 3), (3, 0)]),
 "theta(1,1,1) = two triangles sharing an arrow": (4, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 0)]),
 "T4 = strong tournament on 4 vertices": (4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 0)]),
 "theta(0,2,2) = two triangles sharing a vertex": (5, [(0, 1), (0, 2), (1, 3), (2, 4), (3, 0), (4, 0)]),
 "I5a = two triangles sharing a vertex + one arrow": (5, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 0), (4, 1)]),
 "I5b = two triangles sharing a vertex + two arrows": (5, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 0), (4, 1), (4, 3)]),
}
if __name__ == "__main__":
    for name, (n, g) in BASE.items():
        with contextlib.redirect_stdout(io.StringIO()):
            col = explore(n, g, 17, limit=600000)
        print(name, g, "collisions at shortest length:", len(col))
        for u, v in col[:4]:
            print("    ", "".join(map(str, u)), "".join(map(str, v)), len(u), verify(n, g, u, v), flush=True)
