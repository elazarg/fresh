"""(c) The inverse problem: which multisets of fragments are the complete digest of some string?

Radius-1 systems (a rule is a pair of letters; always order-independent).  digest(w) = cut at every site whose
two adjacent letters form a rule.  M is a digest iff every fragment is irreducible and the fragments can be
ordered so that every junction (last letter, next first letter) is a rule.

1. DP over type-count vectors (type = (first letter, last letter)); polynomial for a fixed alphabet.
   Checked against brute force over all strings.
2. The trypsin-like system  {K|x : x != P}: closed-form criterion, checked.
3. Hardness when the alphabet is part of the input: Hamiltonian path <=> inverse digest. Checked on random digraphs.
4. Ambiguity: how many strings share a digest.
"""
import sys, random
from itertools import permutations, product
from functools import lru_cache
from collections import Counter
from digest import *


def digest1(w, C):
    S = [i for i in range(1, len(w)) if (w[i - 1], w[i]) in C]
    return digest(w, S)


def irreducible1(f, C):
    return all((f[i - 1], f[i]) not in C for i in range(1, len(f)))


def is_digest_dp(M, C):
    """M: iterable of fragments.  Returns the number of valid type sequences > 0 ?  (DP on type counts)."""
    M = list(M)
    if not all(irreducible1(f, C) for f in M):
        return False
    types = Counter((f[0], f[-1]) for f in M)
    T = sorted(types)
    start = tuple(types[t] for t in T)

    @lru_cache(None)
    def go(cnt, last):          # can the remaining fragments be appended after a fragment ending in `last`?
        if not any(cnt):
            return True
        for t, (a, b) in enumerate(T):
            if cnt[t] and (last is None or (last, a) in C):
                c2 = cnt[:t] + (cnt[t] - 1,) + cnt[t + 1:]
                if go(c2, b):
                    return True
        return False
    return go(start, None)


def multisets_of_irreducibles(A, C, total):
    irr = [w for w in words(A, 1, total) if irreducible1(w, C)]
    out = set()
    def rec(start, left, cur):
        out.add(tuple(cur))
        for t in range(start, len(irr)):
            if len(irr[t]) <= left:
                rec(t, left - len(irr[t]), cur + [irr[t]])
    rec(0, total, [])
    out.discard(())
    return [tuple(sorted(m)) for m in out]


if __name__ == "__main__":
    rnd = random.Random(2)
    # 1. DP vs brute force
    tot = bad = 0
    for trial in range(40):
        A = "abc"
        C = {p for p in product(A, repeat=2) if rnd.random() < 0.45}
        N = 7
        real = Counter(digest1(w, C) for w in words(A, 1, N))
        for M in multisets_of_irreducibles(A, C, N):
            tot += 1
            if is_digest_dp(M, C) != (M in real):
                bad += 1
    print(f"1. DP on type counts vs all strings of length <= 7 over abc, 40 random radius-1 systems: {tot} multisets, mismatches {bad}")

    # 2. trypsin-like: alphabet K (cut after), P (blocks), x (anything else)
    A = "KPx"; C = {("K", "K"), ("K", "x")}
    def closed_form(M):
        if not all(irreducible1(f, C) for f in M): return False
        nonK = sum(1 for f in M if f[-1] != "K"); startP = sum(1 for f in M if f[0] == "P")
        if nonK > 1 or startP > 1: return False
        if len(M) > 1 and any(f[-1] != "K" and f[0] == "P" for f in M): return False
        return True
    N = 8
    real = Counter(digest1(w, C) for w in words(A, 1, N))
    Ms = multisets_of_irreducibles(A, C, N)
    bad = sum(1 for M in Ms if closed_form(M) != (M in real))
    amb = max(real.values()); worst = max(real, key=real.get)
    print(f"2. trypsin-like K|not-P: {len(Ms)} multisets of irreducible fragments of total length <= {N}; {len(real)} are digests; "
          f"closed form wrong on {bad}; most ambiguous digest {worst} comes from {amb} strings")

    # 3. Hamiltonian path reduction
    import networkx as nx
    bad = n = 0
    for trial in range(300):
        m = rnd.randint(2, 6)
        G = nx.gnp_random_graph(m, rnd.uniform(0.2, 0.6), directed=True, seed=rnd.randint(0, 10**9))
        ham = any(all(G.has_edge(p[t], p[t + 1]) for t in range(m - 1)) for p in permutations(range(m)))
        X = [chr(ord("a") + v) for v in range(m)]; Y = [chr(ord("A") + v) for v in range(m)]
        C = {(Y[u], X[v]) for u, v in G.edges()}
        M = [X[v] + Y[v] for v in range(m)]
        # brute force: is M the digest of some string?  any such string is a concatenation of the fragments
        brute = any(digest1("".join(p), C) == tuple(sorted(M)) for p in permutations(M))
        n += 1
        if not (ham == brute == is_digest_dp(M, C)): bad += 1
    print(f"3. Hamiltonian path <=> inverse digest on {n} random digraphs with <= 6 vertices: disagreements {bad}")

    # 4. ambiguity for a generic radius-1 system on {a,b}
    for C in [{("a", "b")}, {("a", "a"), ("b", "b")}, {("a", "b"), ("b", "a")}]:
        row = []
        for N in range(2, 15):
            real = Counter(digest1(w, C) for w in words("ab", N, N))
            row.append(max(real.values()))
        print(f"4. rules {sorted(''.join(p[0]+'|'+p[1]) for p in C)}: max number of strings of length n=2..14 with the same digest: {row}")
