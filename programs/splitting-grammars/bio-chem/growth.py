"""(d) Growth plus digestion.

World: a set of fragments.  One time step: every letter of every fragment is rewritten by a propagating D0L
morphism h (cells divide, context-free), then every site whose two adjacent letters form a rule of C is cut
(radius-1 cuts: always order-independent, so "cut everything enabled" is well defined).

Claim checked here: the fragments at time t are exactly the pieces of the J-system (Rozenberg-Ruohonen-Salomaa
fragmentation) obtained by planting, inside every right-hand side, between adjacent letters x y, a countdown
marker q_n with n = the first time the pair (last-lineage of x, first-lineage of y) is a rule; q_n -> q_{n-1},
q_0 is the break symbol, and the markers q_n (n > 0) are erased at the end.
"""
import random
from itertools import product


def pieces(w, C):
    out, cur = [], w[0]
    for ch in w[1:]:
        if (cur[-1], ch) in C:
            out.append(cur); cur = ch
        else:
            cur += ch
    out.append(cur)
    return out


def direct(axiom, h, C, T):
    F = set(pieces(axiom, C)); hist = [set(F)]
    for t in range(T):
        G = set()
        for f in F:
            G.update(pieces("".join(h[c] for c in f), C))
        F = G; hist.append(set(F))
    return hist


def marker_system(axiom, h, C, T):
    A = sorted(h)
    def delay(x, y):
        seen = set(); n = 0
        while (x, y) not in seen:
            if (x, y) in C: return n
            seen.add((x, y)); x, y = h[x][-1], h[y][0]; n += 1
        return None
    def plant(w):
        out = [w[0]]
        for a, b in zip(w, w[1:]):
            d = delay(a, b)
            if d is not None: out.append(("q", d))
            out.append(b)
        return out
    H = {x: plant(h[x]) for x in A}
    w = plant(axiom); hist = []
    for t in range(T + 1):
        frs, cur = set(), ""
        for s in w:
            if s == ("q", 0):
                frs.add(cur); cur = ""
            elif isinstance(s, str):
                cur += s
        frs.add(cur); hist.append(frs)
        nw = []
        for s in w:
            if isinstance(s, str): nw.extend(H[s])
            else: nw.append(("q", max(s[1] - 1, 0)))
        w = nw
    return hist


if __name__ == "__main__":
    rnd = random.Random(4); bad = n = 0
    for trial in range(400):
        A = "abc"[:rnd.randint(2, 3)]
        h = {x: "".join(rnd.choice(A) for _ in range(rnd.randint(1, 3))) for x in A}
        C = {p for p in product(A, repeat=2) if rnd.random() < 0.3}
        ax = "".join(rnd.choice(A) for _ in range(rnd.randint(1, 3)))
        T = 6
        n += 1
        if direct(ax, h, C, T) != marker_system(ax, h, C, T): bad += 1
    print(f"direct simulation vs countdown-marker J-system, {n} random PD0L systems with radius-1 cuts, 6 steps: mismatches {bad}")

    h = {"a": "ab", "b": "a"}; C = {("b", "a")}
    hist = direct("a", h, C, 12)
    print("Fibonacci growth a->ab, b->a with cut b|a: fragments at times 0..6:", [sorted(x) for x in hist[:7]])
    h = {"a": "aa", "b": "bab"}; C = {("a", "b")}
    hist = direct("b", h, C, 7)
    allf = set().union(*hist)
    print("a->aa, b->bab with cut a|b from b: fragment lengths seen up to time 7:", sorted({len(f) for f in allf}))
    print("   fragments:", sorted(allf, key=lambda s: (len(s), s))[:8])
