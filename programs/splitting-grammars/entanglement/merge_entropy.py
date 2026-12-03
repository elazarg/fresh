"""Entanglement between two merging histories.

Merge_K(M) = { u # v^rev : |u| = |v| = K, u = v in M }   (the Duncan-Gilman word problem, see
../geometry/NOTES.md).  Across the cut at '#', the support of the uniform superposition |Merge_K> is a
disjoint union of rectangles, one per element g reached by words of length K, of size N_K(g) x N_K(g).
Hence (NOTES.md, Lemma R)

    S(K) = I_cl(K) = Shannon entropy of  q(g) = N_K(g)^2 / sum_h N_K(h)^2 ,   Schmidt rank = #{g}.

This script computes N_K(g) by dynamic programming over the right Cayley graph for
  * free commutative monoids N^d and free monoids (sanity: closed forms),
  * Hecke-Kiselman monoids HK_Gamma for a few graphs with cycles, using the term semantics of
    ../../update-orders/NOTES.md (class Sem is copied from ../geometry/hk_transfer.py so that this
    folder is self-contained).

Run:  ../../../.venv/bin/python merge_entropy.py [Kmax=18] [cap=600000]
"""
import math
import sys


class Sem:
    """HK_Gamma acting on tuples of hash-consed terms; arrow (a,b) means 'a reads b'."""

    def __init__(self, n, arrows):
        self.n = n
        self.out = [[b for (a, b) in sorted(arrows) if a == v] for v in range(n)]
        self.tab = {}
        self.init = tuple(self.intern(("X", v)) for v in range(n))

    def intern(self, key):
        t = self.tab.get(key)
        if t is None:
            t = len(self.tab)
            self.tab[key] = t
        return t

    def step(self, st, a):
        t = self.intern((a,) + tuple(st[b] for b in self.out[a]))
        if st[a] == t:
            return st
        return st[:a] + (t,) + st[a + 1:]


def entropy_sq(counts):
    """Shannon entropy (bits) of q(g) = N(g)^2 / sum N^2, with big-integer counts."""
    tot = sum(c * c for c in counts)
    lt = math.log2(tot)
    S = 0.0
    for c in counts:
        lw = 2 * math.log2(c)
        S -= 2.0 ** (lw - lt) * (lw - lt)
    return S


def run(name, init, step, nletters, Kmax, cap, note=""):
    cur = {init: 1}
    rows = []
    for K in range(1, Kmax + 1):
        nxt = {}
        for st, c in cur.items():
            for a in range(nletters):
                s2 = step(st, a)
                nxt[s2] = nxt.get(s2, 0) + c
        cur = nxt
        rows.append((K, len(cur), entropy_sq(cur.values())))
        if len(cur) > cap:
            break
    print(f"\n{name}   {note}")
    print("   K   #elements(rank)   S(K) bits    S/log2(K)    S/K     S(K)-S(K/2)")
    byK = {K: S for K, _, S in rows}
    for K, ne, S in rows:
        if K >= 2 and (K % 2 == 0 or K == rows[-1][0]):
            d = f"{S - byK[K // 2]:8.3f}" if K % 2 == 0 else "        "
            print(f"  {K:2d}   {ne:14d}   {S:9.3f}    {S / math.log2(K):8.3f}  {S / K:7.3f}    {d}")
    return rows


def main():
    Kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    cap = int(sys.argv[2]) if len(sys.argv) > 2 else 600000

    def nd(d):
        return (tuple([0] * d), lambda st, a: st[:a] + (st[a] + 1,) + st[a + 1:], d)
    i, s, k = nd(1)
    run("N^1 (one letter)", i, s, k, Kmax, cap, "one word per length: product state")
    i, s, k = nd(2)
    run("N^2 = <a,b | ab=ba>", i, s, k, Kmax, cap, "commutative: (1/2) log K expected")
    i, s, k = nd(3)
    run("N^3", i, s, k, Kmax, cap, "commutative: log K expected")
    run("free monoid on 2 letters", (), lambda st, a: st + (a,), 2, min(Kmax, 16), cap,
        "Merge = palindromes u#u^rev: S = K exactly")

    graphs = [
        ("HK: C3 (one directed cycle)", 3, {(0, 1), (1, 2), (2, 0)}, "commutative summary faithful"),
        ("HK: two disjoint triangles", 6, {(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)},
         "commutative summary faithful"),
        ("HK: two triangles joined by an arrow 0->3", 6,
         {(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3)}, "commutative summary faithful"),
        ("HK: two triangles sharing the arrow 0->1", 4, {(0, 1), (1, 2), (2, 0), (1, 3), (3, 0)},
         "commutative summary NOT faithful"),
        ("HK: two triangles sharing vertex 0", 5, {(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)},
         "commutative summary NOT faithful"),
    ]
    for name, n, arrows, note in graphs:
        sem = Sem(n, arrows)
        run(name, sem.init, sem.step, n, Kmax, cap, note)


if __name__ == "__main__":
    main()
