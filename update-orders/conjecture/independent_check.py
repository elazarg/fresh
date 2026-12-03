"""Independent check of conjecture/collide.py: my own verifier (written here, not theirs)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, random, itertools
sys.dont_write_bytecode = True
import networkx as nx
from fractions import Fraction
from collide import collision, necklace
from family import theta

def is_good(n, arrows):
    G = nx.DiGraph(); G.add_nodes_from(range(n)); G.add_edges_from(arrows)
    return all(len(c) == 1 or G.subgraph(c).number_of_edges() == len(c) for c in nx.strongly_connected_components(G))

def terms(n, arrows, word):
    out = [[b for (a, b) in arrows if a == i] for i in range(n)]
    s = [('X', i) for i in range(n)]
    for a in word:
        s[a] = ('N', a, tuple(s[b] for b in out[a]))
    return tuple(s)

def matrix_at(n, arrows, word, weights, p):
    """numeric evaluation of the commutative matrix at random weights mod a prime (Schwartz-Zippel)"""
    M = [[int(i == j) for j in range(n)] for i in range(n)]
    out = [[(b, weights[(a, b)]) for (a, b) in arrows if a == i] for i in range(n)]
    for a in word:
        row = [0] * n
        for b, w in out[a]:
            rb = M[b]
            for j in range(n):
                row[j] = (row[j] + w * rb[j]) % p
        M[a] = row
    return M

def check(n, arrows, u, v, rng):
    assert terms(n, arrows, u) != terms(n, arrows, v), "words are equal in HK"
    for _ in range(3):
        p = (1 << 61) - 1
        w = {e: rng.randrange(1, p) for e in arrows}
        assert matrix_at(n, arrows, u, w, p) == matrix_at(n, arrows, v, w, p), "matrices differ"

rng = random.Random(2026)
cnt = 0
for k in range(2, 15):
    n, arrows, u, v = necklace(k); check(n, arrows, u, v, rng); cnt += 1
print("necklaces N_2..N_14 ok")
for s in range(0, 8):
    for p_ in range(0, 8):
        for q in range(0, 8):
            n, arrows, u, v = theta(s, p_, q)
            S = set(arrows)
            if len(S) != len(arrows) or any(a == b or (b, a) in S for a, b in arrows): continue
            if is_good(n, arrows): continue
            check(n, arrows, u, v, rng); cnt += 1
print("theta family ok,", cnt, "graphs so far")
bad = good = 0
for trial in range(4000):
    n = rng.randrange(4, 15)
    dens = rng.choice([0.15, 0.25, 0.4, 0.6, 0.9])
    arrows = []
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < dens:
                arrows.append((i, j) if rng.random() < 0.5 else (j, i))
    if is_good(n, arrows):
        good += 1; continue
    u, v = collision(n, arrows)
    check(n, arrows, u, v, rng); bad += 1
print(f"random graphs n=4..14: {bad} bad graphs, constructor output verified on all; {good} good graphs skipped")
