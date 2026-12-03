"""Term (universal update system) semantics for Hecke-Kiselman monoids of acyclic digraphs.

A word is applied left to right; letter i replaces the state of vertex i by the term
    i( state of j : i -> j ).
States are hash-consed, so `run` costs O(1 + out-degree) per letter and comparing two words costs
O(|V| + sum over letters of (1 + outdeg)).  THEOREM (NOTES.md): for every simple oriented graph,
two words are equal in HK_Gamma iff they produce the same state.  This file checks the acyclic
case against Todd-Coxeter enumeration; cyclic_test.py and commutative_cycles.py cover cycles.
"""
import itertools, random, sys

class Sem:
    def __init__(self, n, arrows):
        self.n = n
        self.out = [[] for _ in range(n)]            # one pass over the arrows (Codex's review:
        self.inn = [[] for _ in range(n)]            # the per-vertex scans cost |V|*|E|)
        for a, b in arrows:
            self.out[a].append(b); self.inn[b].append(a)
        for l in self.out + self.inn:
            l.sort()
        self.tab = {}
        self.init = tuple(self._id(('init', i)) for i in range(n))

    def _id(self, key):
        return self.tab.setdefault(key, len(self.tab))

    def step(self, state, i):
        s = list(state)
        s[i] = self._id((i, tuple(state[j] for j in self.out[i])))
        return tuple(s)

    def run(self, word, state=None):
        """O(1 + outdeg) per letter: mutable state, frozen once at the end (Codex's review)"""
        s = list(state or self.init)
        tab, out = self.tab, self.out
        for i in word:
            key = (i, tuple([s[j] for j in out[i]]))
            v = tab.get(key)
            if v is None:
                v = tab[key] = len(tab)
            s[i] = v
        return tuple(s)

    def equal(self, w1, w2):
        return self.run(w1) == self.run(w2)

    def size(self, limit=10**7):
        seen = {self.init}; frontier = [self.init]
        while frontier:
            new = []
            for s in frontier:
                for i in range(self.n):
                    t = self.step(s, i)
                    if t not in seen:
                        seen.add(t); new.append(t)
            frontier = new
            if len(seen) > limit: return None
        return len(seen)

    # ---- Aragona-D'Andrea local normal form (cancellations), for cross-checking
    def reduce(self, word):
        w = list(word)
        changed = True
        while changed:
            changed = False
            last = {}
            for p, a in enumerate(w):
                if a in last:
                    q = last[a]
                    between = w[q + 1:p]
                    if not any(b in self.out[a] for b in between):   # nothing a reads changed: drop the later a
                        del w[p]; changed = True; break
                    if not any(b in self.inn[a] for b in between):   # nobody read the earlier a: drop it
                        del w[q]; changed = True; break
                last[a] = p
        return w

    def trace_key(self, word):
        """canonical form of a word modulo commutation of non-adjacent letters (Foata-like: lexicographically
        least representative by repeatedly emitting the smallest minimal letter)"""
        w = list(word); out = []
        dep = lambda a, b: a == b or b in self.out[a] or b in self.inn[a]
        while w:
            best = None
            for p, a in enumerate(w):
                if all(not dep(a, b) for b in w[:p]):
                    if best is None or a < w[best]: best = p
            out.append(w.pop(best))
        return tuple(out)


if __name__ == "__main__":
    from hk import hk_size, canon
    random.seed(11)
    nmax = int(sys.argv[1]); sample6 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    for n in range(2, nmax + 1):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        seen = set(); total = bad = 0
        for mask in range(1 << len(pairs)):
            arrows = [pairs[t] for t in range(len(pairs)) if (mask >> t) & 1]
            c = canon(n, arrows)
            if c in seen: continue
            seen.add(c); total += 1
            S = Sem(n, arrows)
            if S.size() != hk_size(n, arrows):
                bad += 1; print("MISMATCH", n, arrows)
        print(f"n={n}: {total} DAGs, term semantics size != |HK| for {bad}", flush=True)
    if sample6:
        n = 6
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        bad = 0; biggest = 0
        for t in range(sample6):
            dens = random.random()
            arrows = [p for p in pairs if random.random() < dens]
            if t == 0: arrows = pairs[:]            # Kiselman K_6
            S = Sem(n, arrows); s = S.size(); h = hk_size(n, arrows)
            biggest = max(biggest, h)
            if s != h: bad += 1; print("MISMATCH", n, arrows, s, h)
        print(f"n=6: {sample6} random DAGs (incl. K_6), mismatches {bad}, largest monoid {biggest}", flush=True)
    # normal-form cross-check on random words: equal semantics <=> equal reduced trace
    for trial in range(300):
        n = random.randrange(3, 8)
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        arrows = [p for p in pairs if random.random() < 0.5]
        S = Sem(n, arrows)
        words = [[random.randrange(n) for _ in range(random.randrange(0, 14))] for _ in range(40)]
        keys = [S.trace_key(S.reduce(w)) for w in words]
        sts = [S.run(w) for w in words]
        for i in range(len(words)):
            assert S.run(S.reduce(words[i])) == sts[i]
            for j in range(i):
                assert (keys[i] == keys[j]) == (sts[i] == sts[j]), (arrows, words[i], words[j])
    print("random words: same state <=> same reduced trace (Aragona-D'Andrea normal form): ok")
