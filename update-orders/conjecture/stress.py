"""Stress tests of collide.collision (every output re-verified from scratch by commutative_big.verify,
and for a subset by an independent sympy computation in certify.py).

  1. EVERY labelled oriented graph on 4 and 5 vertices that is bad            (exhaustive)
  2. EVERY labelled strongly connected non-cycle oriented graph on 6 vertices with <= 8 arrows (exhaustive)
  3. random subdivisions / decorations of necklaces N_2..N_5 and of the six small base graphs
  4. sparse random graphs on 10..24 vertices
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, itertools, random
from commutative_big import verify
from collide import collision, is_bad, necklace, BASE, random_graph

def labelled(n, max_arrows=None):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for choice in itertools.product((0, 1, 2), repeat=len(pairs)):
        if max_arrows is not None and sum(1 for c in choice if c) > max_arrows: continue
        yield [(a, b) if c == 1 else (b, a) for (a, b), c in zip(pairs, choice) if c]

def subdivide(n, arrows, rng, times):
    arrows = list(arrows)
    for _ in range(times):
        a, b = arrows.pop(rng.randrange(len(arrows)))
        arrows += [(a, n), (n, b)]; n += 1
    return n, arrows

def decorate(n, arrows, rng, extra):
    """add `extra` new vertices, each with random arrows to/from old vertices (keeps the graph bad)"""
    arrows = list(arrows)
    for _ in range(extra):
        for x in range(n):
            r = rng.random()
            if r < 0.2: arrows.append((x, n))
            elif r < 0.4: arrows.append((n, x))
        n += 1
    perm = list(range(n)); rng.shuffle(perm)
    return n, [(perm[a], perm[b]) for a, b in arrows]

def run(name, graphs):
    tot = ok = 0; kinds = {}; maxlen = 0
    for n, g in graphs:
        if not is_bad(n, g): continue
        tot += 1; tr = []
        u, v = collision(n, g, tr)
        r = verify(n, g, u, v); ok += r; maxlen = max(maxlen, len(u))
        kinds[tr[-1]] = kinds.get(tr[-1], 0) + 1
        if not r: print("FAIL", n, g, u, v)
    print(f"{name}: {ok}/{tot} bad graphs, collision verified; longest word {maxlen}; base cases {dict(sorted(kinds.items(), key=str))}", flush=True)

if __name__ == "__main__":
    rng = random.Random(7)
    run("all labelled graphs, 4 vertices", ((4, g) for g in labelled(4)))
    run("all labelled graphs, 5 vertices", ((5, g) for g in labelled(5)))
    run("all labelled graphs, 6 vertices, <= 8 arrows", ((6, g) for g in labelled(6, 8)))
    def gen3():
        for k in (2, 3, 4, 5):
            n0, a0, _, _ = necklace(k)
            for t in range(40):
                n, a = subdivide(n0, a0, rng, rng.randrange(0, 5))
                yield decorate(n, a, rng, rng.randrange(0, 3))
        for n0, a0, _, _ in BASE:
            for t in range(40):
                n, a = subdivide(n0, a0, rng, rng.randrange(0, 6))
                yield decorate(n, a, rng, rng.randrange(0, 3))
    run("subdivided/decorated necklaces and base graphs", gen3())
    def gen4():
        for n in (10, 14, 18, 24):
            for t in range(150):
                yield n, random_graph(n, rng, rng.uniform(1.0, 2.5) / n)
    run("sparse random graphs, 10..24 vertices", gen4())
