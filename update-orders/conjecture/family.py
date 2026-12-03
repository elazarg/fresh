"""Uniform collision family for theta graphs and figure-eights (see NOTES.md in this folder).

theta(s, p, q): shared directed path c_0 -> c_1 -> ... -> c_s =: h   (s >= 0; s = 0 is the figure-eight)
                A-branch  h -> a_1 -> ... -> a_p -> c_0   (p >= 0)
                B-branch  h -> b_1 -> ... -> b_q -> c_0   (q >= 0)
simple oriented graph  <=>  cycle lengths s+p+1, s+q+1 >= 3 and (p, q) != (0, 0) ... (p=0 and q=0 would double the arrow)
Words (applied left to right; a letter reads its out-neighbours):
    A = a_p ... a_1,  B = b_q ... b_1,  C = c_{s-1} ... c_0
    u = A B h . C A h . C B h . C A B
    v = A B h . C B h . C A h . C A B
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys
from hk_terms import Sem
from commutative_big import verify

def theta(s, p, q):
    c = list(range(s + 1)); a = list(range(s + 1, s + 1 + p)); b = list(range(s + 1 + p, s + 1 + p + q))
    h = c[s]
    arrows = [(c[i], c[i + 1]) for i in range(s)]
    for br in (a, b):
        path = [h] + br + [c[0]]
        arrows += [(path[i], path[i + 1]) for i in range(len(path) - 1)]
    n = s + 1 + p + q
    A = a[::-1]; B = b[::-1]; C = c[:s][::-1]
    u = A + B + [h] + C + A + [h] + C + B + [h] + C + A + B
    v = A + B + [h] + C + B + [h] + C + A + [h] + C + A + B
    return n, arrows, u, v

def simple_oriented(n, arrows):
    S = set(arrows)
    return len(S) == len(arrows) and all(a != b and (b, a) not in S for a, b in arrows)

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    ok = bad = 0
    for s in range(0, N + 1):
        for p in range(0, N + 1):
            for q in range(p, N + 1):
                n, arrows, u, v = theta(s, p, q)
                if not simple_oriented(n, arrows): continue
                r = verify(n, arrows, u, v)
                ok += r; bad += (not r)
                if not r: print("FAIL", (s, p, q), arrows, u, v)
    print(f"theta(s,p,q), 0<=s,p,q<={N}: {ok} collisions verified, {bad} failures")
