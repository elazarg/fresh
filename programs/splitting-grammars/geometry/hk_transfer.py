"""Transfer test: Hecke-Kiselman monoids HK_Gamma (see ../../update-orders/NOTES.md) as multiverses.

World after a schedule w = the tuple of record trees T(w) (their theorem: w = w' in HK_Gamma iff
T(w) = T(w')).  So the right Cayley graph is the graph of reachable term-tuples and can be explored
without a presentation.  Convention as there: an arrow a -> b means "a reads b";  letter a does
s_a <- N_a(s_b : a -> b).

For a list of small graphs with cycles this script computes
  * sphere sizes of the Cayley graph (number of elements whose shortest schedule has length n),
  * for a directed cycle C_n: the injection  element -> vector l in N^n; reachable vectors satisfy
    l_a <= l_{a+1} + 1 (so max - min <= n-1: a one-counter graph), checked to the given length.
    The exact image is {0} + the NON-CONSTANT vectors satisfying the inequalities (pointed out in
    Codex's review; checked here for all vectors of bounded sum),
  * a search for a free commutative submonoid N^2: commuting x,y of infinite order (words of length
    <= L) with x^i y^j pairwise distinct for 0 <= i,j <= E   [range-verified only].

Usage: python hk_transfer.py [maxlen=11] [pairlen=6]
"""
import sys, itertools, time


class Sem:
    def __init__(self, n, arrows):
        self.n = n
        self.out = [[b for (a, b) in sorted(arrows) if a == v] for v in range(n)]
        self.tab = {}
        self.init = tuple(self.intern(('X', v)) for v in range(n))

    def intern(self, key):
        t = self.tab.get(key)
        if t is None:
            t = len(self.tab); self.tab[key] = t
        return t

    def step(self, st, a):
        t = self.intern((a,) + tuple(st[b] for b in self.out[a]))
        if st[a] == t: return st
        return st[:a] + (t,) + st[a + 1:]

    def run(self, word, st=None):
        st = self.init if st is None else st
        for a in word: st = self.step(st, a)
        return st


def explore(sem, maxlen, cap=400000):
    """BFS by word length; returns sphere sizes and dict state -> shortest word"""
    rep = {sem.init: ()}
    level = [sem.init]; sizes = [1]
    for L in range(1, maxlen + 1):
        nxt = []
        for st in level:
            w = rep[st]
            for a in range(sem.n):
                s2 = sem.step(st, a)
                if s2 not in rep:
                    rep[s2] = w + (a,); nxt.append(s2)
        level = nxt; sizes.append(len(level))
        if len(rep) > cap or not level: break
    return sizes, rep


def cycle_vector_check(n, maxlen):
    """HK_{C_n}: elements <-> reachable vectors under l_a <- l_{a+1} + 1; invariant l_a <= l_{a+1} + 1"""
    arrows = {(i, (i + 1) % n) for i in range(n)}
    sem = Sem(n, arrows)
    start = (sem.init, (0,) * n)
    seen = {sem.init: (0,) * n}; vecs = {(0,) * n}
    level = [start]; sizes = [1]; ok = True; spread = 0
    for L in range(1, maxlen + 1):
        nxt = []
        for st, v in level:
            for a in range(n):
                s2 = sem.step(st, a)
                v2 = v[:a] + (v[(a + 1) % n] + 1,) + v[a + 1:]
                if s2 in seen:
                    ok &= (seen[s2] == v2)
                else:
                    ok &= (v2 not in vecs)          # injectivity: a new element must give a new vector
                    seen[s2] = v2; vecs.add(v2); nxt.append((s2, v2))
                    ok &= all(v2[i] <= v2[(i + 1) % n] + 1 for i in range(n))
                    spread = max(spread, max(v2) - min(v2))
        level = nxt; sizes.append(len(level))
    return ok, spread, sizes


def cycle_image_check(n, maxsum):
    """reachable vectors of sum <= maxsum (sums never decrease) versus the predicted image"""
    start = (0,) * n; seen = {start}; fr = [start]
    while fr:
        nx = []
        for v in fr:
            for a in range(n):
                w = v[:a] + (v[(a + 1) % n] + 1,) + v[a + 1:]
                if sum(w) <= maxsum and w not in seen:
                    seen.add(w); nx.append(w)
        fr = nx
    pred = {v for v in itertools.product(range(maxsum + 1), repeat=n)
            if sum(v) <= maxsum and all(v[i] <= v[(i + 1) % n] + 1 for i in range(n))
            and (len(set(v)) > 1 or v[0] == 0)}
    return seen == pred, len(seen)


def n2_search(sem, rep, pairlen, E=6, budget=120.0):
    t0 = time.time()
    elems = [w for st, w in rep.items() if 0 < len(w) <= pairlen]

    def power_distinct(w):
        st = sem.init; seen = set()
        for _ in range(E + 2):
            st = sem.run(w, st)
            if st in seen: return False
            seen.add(st)
        return True
    inf = [w for w in elems if power_distinct(w)]
    inf.sort(key=len)
    st_of = {w: sem.run(w) for w in inf}
    for i, x in enumerate(inf):
        if time.time() - t0 > budget:
            return ('timeout', len(inf), i)
        for y in inf[:i]:
            if sem.run(y, st_of[x]) != sem.run(x, st_of[y]):
                continue
            pts = set()
            sx = sem.init
            good = True
            for a in range(E + 1):
                s = sx
                for b in range(E + 1):
                    if s in pts: good = False; break
                    pts.add(s)
                    s = sem.run(y, s)
                if not good: break
                sx = sem.run(x, sx)
            if good:
                return ('N2', y, x, len(inf))
    return ('none', len(inf))


GRAPHS = [
    ('C3', 3, {(0, 1), (1, 2), (2, 0)}),
    ('C4', 4, {(0, 1), (1, 2), (2, 3), (3, 0)}),
    ('C3 + tail that reads the cycle (3->0)', 4, {(0, 1), (1, 2), (2, 0), (3, 0)}),
    ('C3 + tail read by the cycle (0->3)', 4, {(0, 1), (1, 2), (2, 0), (0, 3)}),
    ('two triangles sharing vertex 0', 5, {(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)}),
    ('two triangles sharing arrow 0->1', 4, {(0, 1), (1, 2), (2, 0), (1, 3), (3, 0)}),
    ('two triangles joined by an arrow 0->3', 6, {(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3)}),
    ('two triangles joined by a path 0->6->3', 7, {(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 6), (6, 3)}),
    ('two disjoint triangles', 6, {(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)}),
]


def main():
    maxlen = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    pairlen = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    for n in (3, 4, 5):
        ok, spread, sizes = cycle_vector_check(n, 22)
        print('C%d: vector model faithful and invariant holds to length 22: %s; max-min <= %d; spheres %s'
              % (n, ok, spread, sizes))
    for n, ms in ((3, 24), (4, 22), (5, 20)):
        ok, cnt = cycle_image_check(n, ms)
        print('C%d: image = {0} + non-constant vectors with l_a <= l_{a+1}+1, for all %d vectors of sum <= %d: %s'
              % (n, cnt, ms, ok))
    print()
    for name, n, arrows in GRAPHS:
        sem = Sem(n, arrows)
        sizes, rep = explore(sem, maxlen)
        res = n2_search(sem, rep, pairlen if n <= 5 else min(pairlen, 6))
        print('%-42s spheres %s' % (name, sizes))
        print('%-42s N^2 search (words <= %d): %s' % ('', pairlen, res))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
