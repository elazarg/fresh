"""Accumulate (inflationary) schedules versus overwrite schedules.

Convention (same as ../NOTES.md): words are applied left to right; an arrow a -> b means
"a reads b".  Four free models are implemented, each as a transformation of a generic seed.

  Sem        (imported)  overwrite, free terms:        s_a <- N_a(s_b : a->b)
  AccSup     accumulate, free JOIN-PRESERVING maps:    s_a <- s_a U  U_{a->b} (ab).s_b     (sets of walks)
  AccMon     accumulate, free MONOTONE maps:           s_a <- s_a v  V_{a->b} T_ab(s_b)    (antichains of atoms)
  BellSup    overwrite with a seed, join-preserving:   s_a <- {L_a} U U_{a->b} (ab).s_b
  EdgeRelax  multitubes' `relaxEdge` (letters = EDGES e : s -> t of a multigraph G, data flows
             source -> target):                         x_t <- x_t U x_s.e

Claims checked (see BRIDGE.md, section 2):
  (V)  vertex letters:  monoid(AccSup) = monoid(AccMon) = HK of Gamma with its non-reading
       vertices (out-degree 0) deleted;  monoid(BellSup) = HK_Gamma.
  (E)  edge letters:    monoid(EdgeRelax on G) = HK of the line digraph L(G)
       (vertices = edges of G, f reads e iff target e = source f).
  (S)  subword criterion: w = w' in HK_Gamma iff the same walks u_0 -> ... -> u_m of Gamma have
       their reversal u_m ... u_0 as a scattered subword.

usage:  accumulate.py dag 5      all DAGs with <= 5 vertices (341 classes), claim (V), exact sizes
        accumulate.py cyc        cyclic graphs, claim (V) on all words up to a length bound
        accumulate.py edge       claim (E)
        accumulate.py sub        claim (S)
        accumulate.py table      size / growth table used in BRIDGE.md
        accumulate.py extra      monotone-only edge maps; multitubes' two-loop labels; a non-monotone failure
"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import itertools, os, random, sys
from hk_terms import Sem
from hk import hk_size, canon


# ---------------------------------------------------------------- free models, vertex letters
class AccSup:
    """state[a] = frozenset of walks (tuples of vertices) starting at a"""
    def __init__(self, n, arrows):
        self.n = n
        self.out = [sorted(b for (a, b) in arrows if a == i) for i in range(n)]
        self.init = tuple(frozenset([(v,)]) for v in range(n))

    def step(self, state, a):
        new = set(state[a])
        for b in self.out[a]:
            new.update((a,) + p for p in state[b])
        s = list(state); s[a] = frozenset(new)
        return tuple(s)


class BellSup(AccSup):
    """overwrite with a seed: s_a <- {L_a} U U (ab).s_b ; the seed L_a is the walk ('L', a)"""
    def step(self, state, a):
        new = {(('L', a),)}
        for b in self.out[a]:
            new.update((a,) + p for p in state[b])
        s = list(state); s[a] = frozenset(new)
        return tuple(s)


class IncSup(AccSup):
    """overwrite by the bare incoming join (one coordinate of multitubes' `incomingSup`):
    s_a <- U (ab).s_b, the empty set at a non-reading vertex"""
    def step(self, state, a):
        new = set()
        for b in self.out[a]:
            new.update((a,) + p for p in state[b])
        s = list(state); s[a] = frozenset(new)
        return tuple(s)


class AccMon:
    """Free join-semilattice with monotone unary operators T_ab.
    element = frozenset of atoms forming an antichain; atom = ('X', v) or ('T', a, b, element).
    atom order: X_v <= X_v ; T_ab(u) <= T_ab(u') iff u <= u' ; element order: every atom below some atom."""
    def __init__(self, n, arrows):
        self.n = n
        self.out = [sorted(b for (a, b) in arrows if a == i) for i in range(n)]
        self.init = tuple(frozenset([('X', v)]) for v in range(n))
        self._leq = {}

    def atom_leq(self, x, y):
        if x == y: return True
        if x[0] == 'X' or y[0] == 'X': return False
        return x[1] == y[1] and x[2] == y[2] and self.leq(x[3], y[3])

    def leq(self, u, v):
        key = (u, v)
        r = self._leq.get(key)
        if r is None:
            r = self._leq[key] = all(any(self.atom_leq(x, y) for y in v) for x in u)
        return r

    def join(self, u, v):
        atoms = set(u) | set(v)
        keep = [x for x in atoms if not any(y != x and self.atom_leq(x, y) for y in atoms)]
        return frozenset(keep)

    def step(self, state, a):
        cur = state[a]
        for b in self.out[a]:
            cur = self.join(cur, frozenset([('T', a, b, state[b])]))
        s = list(state); s[a] = cur
        return tuple(s)


def orbit(model, letters, limit=None, maxlen=None):
    """BFS over words; returns list of (state, word) for distinct states, optionally to a length bound"""
    seen = {model.init: ()}
    frontier = [model.init]; depth = 0
    while frontier and (maxlen is None or depth < maxlen):
        new = []
        for s in frontier:
            for a in letters:
                t = model.step(s, a)
                if t not in seen:
                    seen[t] = seen[s] + (a,); new.append(t)
        frontier = new; depth += 1
        if limit and len(seen) > limit: return None
    return seen


def same_partition(models, letters, maxlen=None, limit=None):
    """BFS on the product of several models. Returns (#product states, [#states of each model]).
    The models induce the same partition of words (up to the bound) iff all numbers agree."""
    init = tuple(m.init for m in models)
    seen = {init}; frontier = [init]; depth = 0
    while frontier and (maxlen is None or depth < maxlen):
        new = []
        for s in frontier:
            for a in letters:
                t = tuple(m.step(x, a) for m, x in zip(models, s))
                if t not in seen:
                    seen.add(t); new.append(t)
        frontier = new; depth += 1
        if limit and len(seen) > limit: return None
    return len(seen), [len({s[i] for s in seen}) for i in range(len(models))]


def drop_sinks(n, arrows):
    """induced subgraph on the vertices that read something; returns (n', arrows', kept vertices)"""
    keep = [v for v in range(n) if any(a == v for (a, b) in arrows)]
    idx = {v: i for i, v in enumerate(keep)}
    return len(keep), [(idx[a], idx[b]) for (a, b) in arrows if a in idx and b in idx], keep


class Restricted:
    """model on the sink-free subgraph, driven by the letters of the big graph"""
    def __init__(self, model, keep):
        self.m = model; self.idx = {v: i for i, v in enumerate(keep)}; self.init = model.init
    def step(self, state, a):
        return self.m.step(state, self.idx[a]) if a in self.idx else state


def hk_size_safe(n, arrows):
    return 1 if n == 0 else hk_size(n, arrows)


def all_dags(n):
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    seen = set()
    for mask in range(1 << len(pairs)):
        arrows = [pairs[t] for t in range(len(pairs)) if (mask >> t) & 1]
        c = canon(n, arrows)
        if c in seen: continue
        seen.add(c)
        yield arrows


# ---------------------------------------------------------------- multitubes edge relaxation
class EdgeRelax:
    """G: vertices 0..n-1, edges = list of (source, target); letter = edge index.
    x_v = frozenset of walks ending at v, a walk being (('X', start), e1, e2, ...)."""
    def __init__(self, n, edges):
        self.n = n; self.edges = edges
        self.init = tuple(frozenset([(('X', v),)]) for v in range(n))

    def step(self, state, e):
        s, t = self.edges[e]
        new = set(state[t]); new.update(p + (e,) for p in state[s])
        x = list(state); x[t] = frozenset(new)
        return tuple(x)


class EdgeRelaxMon:
    """relaxEdge in the free join-semilattice with MONOTONE unary operators T_e (cf. AccMon)"""
    def __init__(self, n, edges):
        self.n = n; self.edges = edges
        self.alg = AccMon(0, [])
        self.init = tuple(frozenset([('X', v)]) for v in range(n))

    def step(self, state, e):
        s, t = self.edges[e]
        x = list(state); x[t] = self.alg.join(state[t], frozenset([('T', e, e, state[s])]))
        return tuple(x)


def sweep_numeric(n, edges, maps, word, seed):
    """relaxEdge with numeric fibers (max as join) and arbitrary edge maps"""
    x = list(seed)
    for e in word:
        s, t = edges[e]
        x[t] = max(x[t], maps[e](x[s]))
    return tuple(x)


def line_digraph(edges):
    """arrows (f, e): f reads e, i.e. target e = source f"""
    return [(f, e) for f in range(len(edges)) for e in range(len(edges))
            if edges[e][1] == edges[f][0]]


# ---------------------------------------------------------------- subword criterion
def reversed_walks(n, arrows, word):
    """all walks u_0 -> ... -> u_m (m >= 0) of Gamma with u_m ... u_0 a scattered subword of word,
    by greedy leftmost matching (independent of the models above)"""
    inn = [[a for (a, b) in arrows if b == v] for v in range(n)]
    first = {}
    nxt = [dict() for _ in range(len(word) + 1)]          # nxt[p][v] = least q >= p with word[q] = v
    for p in range(len(word) - 1, -1, -1):
        nxt[p] = dict(nxt[p + 1]); nxt[p][word[p]] = p
    res = set()
    stack = [((v,), nxt[0][v]) for v in nxt[0]] if word else []
    while stack:
        walk, pos = stack.pop()                           # walk = (u_j, ..., u_m), matched up to pos
        res.add(walk)
        for u in inn[walk[0]]:
            q = nxt[pos + 1].get(u)
            if q is not None:
                stack.append(((u,) + walk, q))
    return frozenset(res)


CYCLIC = {
    "C3": (3, [(0, 1), (1, 2), (2, 0)]),
    "C4": (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
    "C3 + tail out (2 reads 3)": (4, [(0, 1), (1, 2), (2, 0), (2, 3)]),
    "C3 + tail in (3 reads 2)": (4, [(0, 1), (1, 2), (2, 0), (3, 2)]),
    "two triangles sharing arrow 0->1": (4, [(0, 1), (1, 2), (2, 0), (1, 3), (3, 0)]),
    "two triangles sharing vertex 0": (5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]),
    "C3 feeding C3": (6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (2, 3)]),
}


def main():
    mode = sys.argv[1]
    if mode == "dag":
        nmax = int(sys.argv[2]); tot = bad = 0
        for n in range(2, nmax + 1):
            for arrows in all_dags(n):
                tot += 1
                n2, arrows2, keep = drop_sinks(n, arrows)
                letters = list(range(n))
                models = [AccSup(n, arrows), AccMon(n, arrows), Restricted(Sem(n2, arrows2), keep)]
                prod, each = same_partition(models, letters)
                tc = hk_size_safe(n2, arrows2)
                bell = same_partition([BellSup(n, arrows), Sem(n, arrows)], letters)
                ok = (prod == each[0] == each[1] == each[2] == tc) and (bell[0] == bell[1][0] == bell[1][1])
                if not ok:
                    bad += 1; print("MISMATCH", n, arrows, prod, each, tc, bell)
            print(f"n<={n}: {tot} DAGs; accumulate(sup) = accumulate(mon) = HK(no sinks) [Todd-Coxeter] "
                  f"and Bellman-overwrite = HK fails for {bad}", flush=True)
    elif mode == "cyc":
        for name, (n, arrows) in CYCLIC.items():
            n2, arrows2, keep = drop_sinks(n, arrows)
            letters = list(range(n))
            L = 1
            while True:                                   # largest length with a manageable number of elements
                r = same_partition([Restricted(Sem(n2, arrows2), keep)], letters, maxlen=L + 1, limit=60000)
                if r is None or L >= 14: break
                L += 1
            models = [AccSup(n, arrows), AccMon(n, arrows), Restricted(Sem(n2, arrows2), keep)]
            prod, each = same_partition(models, letters, maxlen=L)
            bell = same_partition([BellSup(n, arrows), Sem(n, arrows)], letters, maxlen=L)
            ok = (prod == each[0] == each[1] == each[2]) and (bell[0] == bell[1][0] == bell[1][1])
            print(f"{name}: words of length <= {L}: {each[2]} elements of HK(no sinks), "
                  f"{each[0]} accumulate(sup), {each[1]} accumulate(mon), {prod} joint; "
                  f"Bellman-overwrite {bell[1][0]} vs HK {bell[1][1]}: {'ok' if ok else 'MISMATCH'}", flush=True)
    elif mode == "edge":
        tot = bad = 0
        for n in range(2, 5):
            for arrows in all_dags(n):
                if not arrows: continue
                edges = list(arrows)                       # multitubes graph G: one edge per arrow
                lam = line_digraph(edges)
                m = len(edges)
                prod, each = same_partition([EdgeRelax(n, edges), Sem(m, lam)], list(range(m)))
                tc = hk_size(m, lam)
                tot += 1
                if not (prod == each[0] == each[1] == tc):
                    bad += 1; print("MISMATCH", n, edges, prod, each, tc)
        print(f"simple DAGs with <= 4 vertices: {tot} graphs, edge-relaxation monoid != HK(line digraph) for {bad}")
        extra = {
            "two parallel edges 0=>1, then 1->2": (3, [(0, 1), (0, 1), (1, 2)]),
            "diamond with a doubled edge": (4, [(0, 1), (0, 2), (1, 3), (2, 3), (2, 3)]),
            "path of 5 edges": (6, [(i, i + 1) for i in range(5)]),
        }
        for name, (n, edges) in extra.items():
            lam = line_digraph(edges); m = len(edges)
            prod, each = same_partition([EdgeRelax(n, edges), Sem(m, lam)], list(range(m)))
            print(f"{name}: edge-relaxation {each[0]}, HK(line digraph) terms {each[1]}, "
                  f"Todd-Coxeter {hk_size(m, lam)}, joint {prod}")
        cyc = {
            "directed triangle (line digraph = C3)": (3, [(0, 1), (1, 2), (2, 0)]),
            "figure eight: two triangles at vertex 0": (5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]),
            "antiparallel pair 0<->1 (line digraph has a 2-cycle)": (2, [(0, 1), (1, 0)]),
            "one loop at 0 and an edge 0->1 (loop reads itself)": (2, [(0, 0), (0, 1)]),
        }
        for name, (n, edges) in cyc.items():
            lam = line_digraph(edges); m = len(edges)
            for L in (6, 9):
                prod, each = same_partition([EdgeRelax(n, edges), Sem(m, lam)], list(range(m)), maxlen=L)
                print(f"{name}: length <= {L}: edge-relaxation {each[0]}, line-digraph overwrite terms {each[1]}, "
                      f"joint {prod}: {'ok' if prod == each[0] == each[1] else 'MISMATCH'}")
    elif mode == "extra":
        # (1) monotone-only edge maps give the same monoid as join-preserving ones
        tot = bad = 0
        for n in range(2, 5):
            for arrows in all_dags(n):
                if not arrows: continue
                edges = list(arrows); m = len(edges)
                prod, each = same_partition([EdgeRelax(n, edges), EdgeRelaxMon(n, edges), Sem(m, line_digraph(edges))],
                                            list(range(m)))
                tot += 1
                if not (prod == each[0] == each[1] == each[2]): bad += 1; print("MISMATCH", edges, prod, each)
        print(f"edge relaxation, DAGs <= 4 vertices: {tot} graphs; free monotone, free join-preserving and "
              f"HK(line digraph) models disagree for {bad}")
        for name, (n, edges) in {"directed triangle": (3, [(0, 1), (1, 2), (2, 0)]),
                                 "figure eight": (5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]),
                                 "two loops at one vertex (multitubes loopGraph)": (1, [(0, 0), (0, 0)])}.items():
            m = len(edges)
            prod, each = same_partition([EdgeRelax(n, edges), EdgeRelaxMon(n, edges), Sem(m, line_digraph(edges))],
                                        list(range(m)), maxlen=8)
            print(f"{name}: length <= 8: sup {each[0]}, monotone {each[1]}, line-digraph terms {each[2]}, joint {prod}: "
                  f"{'ok' if prod == each[0] == each[1] == each[2] else 'MISMATCH'}")
        # (2) multitubes' two-loop labels (MaxAffine/Farkas.lean: reset x -> 10, double x -> 2x) separate
        #     the schedules [reset, double] and [double, reset]; no translation labelling does
        loops = [(0, 0), (0, 0)]
        maps = [lambda x: 10, lambda x: 2 * x]
        print("loopGraph, seed 1: [reset, double] ->", sweep_numeric(1, loops, maps, [0, 1], [1]),
              " [double, reset] ->", sweep_numeric(1, loops, maps, [1, 0], [1]))
        random.seed(3); same = True
        for _ in range(2000):
            wa, wb, x0 = random.randint(-9, 9), random.randint(-9, 9), random.randint(-9, 9)
            tm = [lambda x, w=wa: x + w, lambda x, w=wb: x + w]
            same &= sweep_numeric(1, loops, tm, [0, 1], [x0]) == sweep_numeric(1, loops, tm, [1, 0], [x0])
        print("loopGraph, 2000 random translation labellings: [a, b] and [b, a] always agree:", same)
        # (3) the relation f e f = e f needs a monotone T_f: e = (0 -> 1) identity, f = (1 -> 2) antitone
        edges = [(0, 1), (1, 2)]
        maps = [lambda x: x, lambda x: 1 if x == 0 else 0]
        print("non-monotone T_f, seed (1,0,0): f e f ->", sweep_numeric(3, edges, maps, [1, 0, 1], [1, 0, 0]),
              " e f ->", sweep_numeric(3, edges, maps, [0, 1], [1, 0, 0]))
        # (4) overwrite by the bare incoming join (no seed) is also faithful for HK_Gamma
        tot = bad = 0
        for n in range(2, 6):
            for arrows in all_dags(n):
                prod, each = same_partition([IncSup(n, arrows), Sem(n, arrows)], list(range(n)))
                tot += 1; bad += not (prod == each[0] == each[1])
        for name, (n, arrows) in CYCLIC.items():
            prod, each = same_partition([IncSup(n, arrows), Sem(n, arrows)], list(range(n)), maxlen=9)
            tot += 1; bad += not (prod == each[0] == each[1])
        print(f"overwrite by the bare incoming join vs HK: {tot} graphs (341 DAGs exactly, 7 cyclic to length 9), "
              f"different partitions for {bad}")
        # (5) max-plus is weaker than commuting weights with cycles: loop a at 0, loop b at 1, x : 0 -> 1
        edges = [(0, 0), (1, 1), (0, 1)]; A, B, X = 0, 1, 2
        w1 = [X, B, B, A, A, X]; w2 = [X, B, A, X, B, A, X]
        M = EdgeRelax(2, edges)
        s1 = M.init; s2 = M.init
        for e in w1: s1 = M.step(s1, e)
        for e in w2: s2 = M.step(s2, e)
        mult = lambda st: tuple(frozenset((p[0], tuple(p[1:].count(e) for e in range(3))) for p in x) for x in st)
        print("two loops in series: free states equal:", s1 == s2, "; multiplicity-vector sets equal:",
              mult(s1) == mult(s2), "; extra walks:", sorted(mult(s2)[1] - mult(s1)[1]))
        same = True
        for _ in range(20000):
            ws = [random.randint(-9, 9) for _ in range(3)]
            tm = [lambda x, w=w: x + w for w in ws]
            seed = [random.randint(-30, 30), random.randint(-30, 30)]
            same &= sweep_numeric(2, edges, tm, w1, seed) == sweep_numeric(2, edges, tm, w2, seed)
        print("two loops in series, 20000 random integer translation labellings and seeds: always equal:", same)
    elif mode == "sub":
        random.seed(5)
        graphs = dict(CYCLIC)
        graphs["K4 (complete DAG)"] = (4, [(i, j) for i in range(4) for j in range(i + 1, 4)])
        graphs["K5 (complete DAG)"] = (5, [(i, j) for i in range(5) for j in range(i + 1, 5)])
        for name, (n, arrows) in graphs.items():
            S = Sem(n, arrows)
            # exhaustive: one word per element up to a length bound, plus all one-letter extensions
            L = 1
            while L < 12:
                r = orbit(S, range(n), maxlen=L + 1, limit=20000)
                if r is None: break
                L += 1
            reps = orbit(S, range(n), maxlen=L)
            by_state = {}; by_sub = {}
            words = list(reps.values())
            words += [w + (a,) for w in list(reps.values())[:3000] for a in range(n)]
            words += [tuple(random.randrange(n) for _ in range(random.randrange(L, L + 8))) for _ in range(2000)]
            pairs = set()
            for w in words:
                pairs.add((S.run(w), reversed_walks(n, arrows, w)))
            a = len({p[0] for p in pairs}); b = len({p[1] for p in pairs})
            print(f"{name}: {len(words)} words (all elements of length <= {L} and more): {a} HK elements, "
                  f"{b} reversed-walk sets, {len(pairs)} joint: {'ok' if a == b == len(pairs) else 'MISMATCH'}",
                  flush=True)
    elif mode == "table":
        fam = {}
        for n in range(2, 7):
            fam[f"complete DAG K_{n}"] = (n, [(i, j) for i in range(n) for j in range(i + 1, n)])
        for n in range(2, 7):
            fam[f"path P_{n} (i reads i+1)"] = (n, [(i, i + 1) for i in range(n - 1)])
        for n in range(3, 6):
            fam[f"out-star (0 reads 1..{n-1})"] = (n, [(0, j) for j in range(1, n)])
            fam[f"in-star (1..{n-1} read 0)"] = (n, [(j, 0) for j in range(1, n)])
        fam["diamond 0->1,2->3"] = (4, [(0, 1), (0, 2), (1, 3), (2, 3)])
        print("graph | |HK| | accumulate | accumulate with seeds (Bellman) | HK(no sinks) by Todd-Coxeter")
        for name, (n, arrows) in fam.items():
            n2, arrows2, keep = drop_sinks(n, arrows)
            acc = len(orbit(AccSup(n, arrows), range(n)))
            bell = len(orbit(BellSup(n, arrows), range(n)))
            print(f"{name} | {hk_size(n, arrows)} | {acc} | {bell} | {hk_size_safe(n2, arrows2)}", flush=True)
        print("\ngrowth: number of elements reachable by words of length <= L (L = 0..9)")
        for name in ["C3", "C3 + tail out (2 reads 3)", "C3 + tail in (3 reads 2)", "two triangles sharing arrow 0->1"]:
            n, arrows = CYCLIC[name]
            hk = [len(orbit(Sem(n, arrows), range(n), maxlen=L)) for L in range(10)]
            ac = [len(orbit(AccSup(n, arrows), range(n), maxlen=L)) for L in range(10)]
            print(f"{name}\n   HK         {hk}\n   accumulate {ac}", flush=True)


if __name__ == "__main__":
    main()
