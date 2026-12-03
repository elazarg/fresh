"""(b) How many final digests, and the local certificate behind regularity.

1. Certificate: F is a reachable final cut set of w  <=>  every fragment is irreducible and one can pick, for
   every cut i in F, a window W_i of a rule matching at i such that the digraph  i -> j  (j in F strictly inside
   W_i) is acyclic.  Checked against exhaustive search over cut orders.
2. Counts: number of final cut sets / final digests (multisets) maximised over strings of length n.
3. Closed form for the unary rule a|aa: number of final cut sets of a^n is Fibonacci.
"""
import sys, random
from itertools import combinations, product
from digest import *
import networkx as nx


def certificate_finals(w, rules):
    W = windows(w, rules)
    # all windows, not only minimal ones, are allowed; minimal ones suffice (a smaller window has fewer constraints)
    sites = sorted(W)
    out = set()
    for r in range(len(sites) + 1):
        for F in combinations(sites, r):
            Fs = set(F)
            # (i) fragments irreducible: no site outside F enabled given F
            if any(i not in Fs and enabled_given(i, Fs, W[i]) for i in sites):
                continue
            # (ii) acyclic choice of windows
            ok = False
            for choice in product(*[W[i] for i in F]):
                G = nx.DiGraph()
                G.add_nodes_from(F)
                for i, (a, b) in zip(F, choice):
                    for j in F:
                        if j != i and a < j < b:
                            G.add_edge(i, j)
                if nx.is_directed_acyclic_graph(G):
                    ok = True
                    break
            if ok:
                out.add(frozenset(F))
    return out


if __name__ == "__main__":
    rnd = random.Random(3)
    R = all_rules("ab", 3, 3)
    bad = tested = 0
    for t in range(300):
        rules = rnd.sample(R, rnd.randint(1, 5))
        for w in rnd.sample(list(words("ab", 2, 9)), 12):
            tested += 1
            if certificate_finals(w, rules) != final_cutsets(w, rules):
                bad += 1
    print(f"certificate vs exhaustive orders: {tested} (system, string) pairs, radius<=3, length<=9: mismatches {bad}")

    fib = [1, 1]
    while len(fib) < 30: fib.append(fib[-1] + fib[-2])
    got = [len(final_cutsets("a" * n, [("a", "aa")])) for n in range(2, 19)]
    print("rule a|aa on a^n, n=2..18, number of final cut sets:", got)
    print("   equals Fibonacci F(n-1) (F(1)=F(2)=1):", got == [fib[n - 2] for n in range(2, 19)])
    got2 = [len(final_digests("a" * n, [("a", "aa")])) for n in range(2, 19)]
    print("   number of distinct final digests (multisets):", got2)

    print("\nmax over strings of length n of #final cut sets / #final digests (multisets):")
    systems = {
        "a|aa": [("a", "aa")],
        "aa|aa": [("aa", "aa")],
        "ab|a, a|ba": [("ab", "a"), ("a", "ba")],
        "a|ab, ba|b": [("a", "ab"), ("ba", "b")],
        "aa|b, a|bb, b|a": [("aa", "b"), ("a", "bb"), ("b", "a")],
    }
    for name, rules in systems.items():
        rowc, rowm = [], []
        for n in range(2, 15):
            mc = mm = 0
            for w in words("ab", n, n):
                F = final_cutsets(w, rules)
                if len(F) > mc: mc = len(F)
                d = len({digest(w, S) for S in F})
                if d > mm: mm = d
            rowc.append(mc); rowm.append(mm)
        print(f"  {name:18s} cut sets {rowc}")
        print(f"  {'':18s} digests  {rowm}")

    # exhaustive: the largest count at length 12 over all systems with <= 2 rules of radius <= 2
    best = (0, None, None)
    R2 = all_rules("ab", 2, 2)
    cand = [w for w in words("ab", 12, 12)]
    rs = random.Random(1)
    sample = rs.sample(cand, 300) + ["a" * 12, "ab" * 6, "aab" * 4, "abb" * 4, "aabb" * 3]
    for size in (1, 2):
        for rules in combinations(R2, size):
            if persistent(rules)[0]: continue
            for w in sample[-5:] + sample[:40]:
                c = len(final_cutsets(w, rules))
                if c > best[0]: best = (c, rules, w)
    print(f"\nlargest number of final cut sets found at length 12 (radius<=2, <=2 rules, sampled strings): {best[0]} for {show(best[1])} on {best[2]}; 2^11 = 2048")
