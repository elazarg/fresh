"""A collision of the commutative weighted representation for EVERY bad oriented graph, built
exactly along the proof in NOTES.md (this folder):

  bad graph --R1--> minimal bad induced subgraph H
     H has a vertex v on no directed triangle and H/v is bad  --R3-->  recurse on H/v, lift
     otherwise H is one of six small base graphs (table of explicit words) or a necklace N_k (uniform family)

`collision(n, arrows)` returns two words (lists of vertices, applied left to right).  Nothing here is
trusted: every output is re-checked by commutative_big.verify (different HK elements, equal matrices).

Run:  collide.py            -> all tests (about 2 minutes)
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import sys, itertools, pickle, random
from commutative_big import verify
from minimal_bad import good, closure
from family import theta

# ---------------------------------------------------------------- necklaces
def necklace(k):
    """N_k: triangles y_i -> m_i -> x_i -> y_i (i = 1..k) and arrows x_i -> y_{i+1} (cyclically).
    Returns n, arrows, u, v (labels y_i = 3(i-1), m_i = 3(i-1)+1, x_i = 3(i-1)+2)."""
    y = lambda i: 3 * ((i - 1) % k); m = lambda i: y(i) + 1; x = lambda i: y(i) + 2
    arrows = []
    for i in range(1, k + 1):
        arrows += [(y(i), m(i)), (m(i), x(i)), (x(i), y(i)), (x(i), y(i + 1))]
    D = lambda i: [m(i), y(i)]
    pipe = []
    for j in range(k - 1, 1, -1):
        pipe += [y(j + 1), x(j), m(j)] + D(j + 1) + [x(j)]
    u = [x(1)] + D(1) + [x(1)] + [x(k), m(k)] + D(1) + [x(k)] + pipe \
        + [y(2), x(1)] + D(1) + [x(1)] + D(1) + D(2)
    v = [x(k), m(k)] + [x(1)] + D(1) + [x(1)] + D(1) + [x(k)] + pipe \
        + [y(2), x(1)] + D(1) + D(2) + [x(1)] + D(1)
    return 3 * k, arrows, u, v

# ---------------------------------------------------------------- base table (found by base_search.py)
W = lambda s: [int(c) for c in s]
BASE = [
    (4, [(0, 1), (0, 2), (1, 2), (2, 3), (3, 0)], W("103203210321"), W("103210320321")),            # theta(2,0,1)
    (4, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 0)], W("120310320312"), W("120320310312")),            # theta(1,1,1)
    (4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (3, 0)], W("102130231201"), W("120130231021")),    # T4
    (5, [(0, 1), (0, 2), (1, 3), (2, 4), (3, 0), (4, 0)], W("314203104203142"), W("314204203103142")),          # theta(0,2,2)
    (5, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 0), (4, 1)], W("1021301341241201"), W("1201301341241021")),  # I5a
    (5, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 4), (3, 0), (4, 1), (4, 3)], W("10213042341201"), W("12013042341021")),  # I5b
]

def match(n, arrows, n0, arrows0):
    """a bijection p with p(arrows0) = arrows, or None"""
    if n != n0 or len(arrows) != len(arrows0): return None
    S = set(arrows)
    for p in itertools.permutations(range(n)):
        if all((p[a], p[b]) in S for a, b in arrows0): return p
    return None

# ---------------------------------------------------------------- graph helpers
def masks(n, arrows):
    out = [0] * n
    for a, b in arrows: out[a] |= 1 << b
    return out

def is_bad(n, arrows):
    return not good(n, masks(n, arrows), (1 << n) - 1)

def minimal_bad_subgraph(n, arrows):
    """vertex list of an induced subgraph that is bad while all its vertex-deleted subgraphs are good"""
    out = masks(n, arrows); alive = (1 << n) - 1
    assert not good(n, out, alive)
    changed = True
    while changed:
        changed = False
        for v in range(n):
            if (alive >> v) & 1 and not good(n, out, alive & ~(1 << v)):
                alive &= ~(1 << v); changed = True
    return [v for v in range(n) if (alive >> v) & 1]

def on_triangle(arrows, v):
    S = set(arrows)
    I = [a for a, b in arrows if b == v]; O = [b for a, b in arrows if a == v]
    return any((w, u) in S for u in I for w in O)

def contract(n, arrows, v):
    """Gamma/v: delete v, add In(v) x Out(v).  Returns arrows on the old labels (v unused) and In(v)."""
    I = [a for a, b in arrows if b == v]; O = [b for a, b in arrows if a == v]
    new = {(a, b) for a, b in arrows if v not in (a, b)} | {(u, w) for u in I for w in O}
    assert all(a != b and (b, a) not in new for a, b in new), "contraction is not a simple oriented graph"
    return sorted(new), I

def relabel(vertices, arrows):
    idx = {v: i for i, v in enumerate(vertices)}
    return [(idx[a], idx[b]) for a, b in arrows if a in idx and b in idx]

# ---------------------------------------------------------------- the construction
def collision(n, arrows, trace=None):
    arrows = list(arrows)
    H = minimal_bad_subgraph(n, arrows)                       # R1
    hn = len(H); harrows = relabel(H, arrows)
    back = lambda word: [H[a] for a in word]
    free = [v for v in range(hn) if not on_triangle(harrows, v)]
    for v in free:                                            # R3
        carrows, I = contract(hn, harrows, v)
        rest = [x for x in range(hn) if x != v]
        sub = relabel(rest, carrows)
        if is_bad(hn - 1, sub):
            if trace is not None: trace.append(("contract", hn))
            u0, v0 = collision(hn - 1, sub, trace)
            lift = lambda word: [c for a in word for c in ([v, rest[a]] if rest[a] in I else [rest[a]])] + [v]
            return back(lift(u0)), back(lift(v0))
    for n0, arrows0, u0, v0 in BASE:                          # small base graphs
        p = match(hn, harrows, n0, arrows0)
        if p is not None:
            if trace is not None: trace.append(("base", n0, len(arrows0)))
            return back([p[a] for a in u0]), back([p[a] for a in v0])
    assert not free and hn % 3 == 0 and hn >= 6, ("classification violated", hn, harrows)
    k = hn // 3                                               # must be the necklace N_k
    n0, arrows0, u0, v0 = necklace(k)
    S = set(harrows); assert len(S) == 4 * k, ("classification violated", hn, harrows)
    outdeg = [sum(1 for a, b in harrows if a == x) for x in range(hn)]
    x1 = outdeg.index(2); p = {}
    cur = x1
    for i in range(k):                                        # walk x_i -> y_{i+1} -> m_{i+1} -> x_{i+1}
        ys = [b for a, b in harrows if a == cur]
        # the out-neighbour of cur whose 2-step successor is cur lies in cur's own triangle
        def own(yv):
            mm = [b for a, b in harrows if a == yv]
            return len(mm) == 1 and (mm[0], cur) in S
        nxt = [yv for yv in ys if not own(yv)]; assert len(nxt) == 1, ("classification violated", harrows)
        yv = nxt[0]; mv = [b for a, b in harrows if a == yv][0]; xv = [b for a, b in harrows if a == mv][0]
        j = (i + 1) % k
        p[3 * j] = yv; p[3 * j + 1] = mv; p[3 * j + 2] = xv
        cur = xv
    assert all((p[a], p[b]) in S for a, b in arrows0), ("classification violated", harrows)
    if trace is not None: trace.append(("necklace", k))
    return back([p[a] for a in u0]), back([p[a] for a in v0])

# ---------------------------------------------------------------- tests
def random_graph(n, rng, dens):
    arrows = []
    for i in range(n):
        for j in range(i + 1, n):
            r = rng.random()
            if r < dens: arrows.append((i, j) if rng.random() < 0.5 else (j, i))
    return arrows

if __name__ == "__main__":
    rng = random.Random(2026)
    # 1. the two uniform families
    bad = 0; cnt = 0
    for k in range(2, 13):
        n, arrows, u, v = necklace(k); cnt += 1
        if not verify(n, arrows, u, v): bad += 1; print("FAIL necklace", k)
    print(f"necklaces N_2..N_12 (word length 6k+6): {cnt} verified, {bad} failures", flush=True)
    # 2. every minimal bad graph on <= 6 vertices
    for n in (4, 5, 6):
        res = pickle.load(open(pathlib.Path(__file__).resolve().parent / "data" / f"minimal_bad_{n}.pkl", "rb")); okc = 0; kinds = {}
        for g in res:
            tr = []
            u, v = collision(n, list(g), tr)
            okc += verify(n, list(g), u, v); kinds[tr[-1]] = kinds.get(tr[-1], 0) + 1
        print(f"minimal bad graphs on {n} vertices: {okc}/{len(res)} collisions verified; base cases reached: {kinds}", flush=True)
    # 3. random bad graphs
    for n, trials in ((6, 400), (7, 400), (8, 300), (9, 200), (10, 100), (12, 60)):
        okc = tot = 0; kinds = {}; maxlen = 0
        while tot < trials:
            g = random_graph(n, rng, rng.uniform(0.15, 0.9))
            if not is_bad(n, g): continue
            tot += 1; tr = []
            u, v = collision(n, g, tr)
            r = verify(n, g, u, v); okc += r; maxlen = max(maxlen, len(u), len(v))
            kinds[tr[-1]] = kinds.get(tr[-1], 0) + 1
            if not r: print("FAIL", n, g, u, v)
        print(f"random bad graphs on {n} vertices: {okc}/{tot} verified; longest word {maxlen}; base cases reached: {kinds}", flush=True)
