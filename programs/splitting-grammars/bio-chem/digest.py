"""Digestion grammars: core engine.

A cut system is a finite set of rules (l, r), l and r words (possibly empty).
A site i (0 < i < len(w)) of a fragment w is ENABLED iff some rule has
w[:i].endswith(l) and w[i:].startswith(r).  Cutting replaces w by w[:i], w[i:].
A world is a multiset of strings; we track one input string w and the set S of
cuts made so far (positions in w), so fragments are the intervals between cuts.
"""
from functools import lru_cache
from itertools import product, combinations
from collections import Counter


def words(alphabet, lo, hi):
    for n in range(lo, hi + 1):
        for t in product(alphabet, repeat=n):
            yield "".join(t)


def radius(rules):
    return max(max(len(l), len(r)) for l, r in rules)


def enabled_sites(w, rules):
    """Sites enabled in the fragment w (no cuts yet)."""
    out = []
    for i in range(1, len(w)):
        for l, r in rules:
            if i - len(l) >= 0 and i + len(r) <= len(w) and w[i - len(l):i] == l and w[i:i + len(r)] == r:
                out.append(i)
                break
    return out


def windows(w, rules):
    """For each site i, the list of windows (a, b) = (i-|l|, i+|r|) of rules matching at i in w."""
    W = {}
    for i in range(1, len(w)):
        ws = set()
        for l, r in rules:
            a, b = i - len(l), i + len(r)
            if a >= 0 and b <= len(w) and w[a:i] == l and w[i:b] == r:
                ws.add((a, b))
        if ws:
            # keep inclusion-minimal windows only
            mins = [x for x in ws if not any(y != x and x[0] <= y[0] and y[1] <= x[1] for y in ws)]
            W[i] = mins
    return W


def enabled_given(i, S, Wi):
    """Is site i (not in S) enabled when the cuts S have been made?  A cut j kills window (a,b) iff a<j<b."""
    for a, b in Wi:
        if not any(a < j < b for j in S):
            return True
    return False


def final_cutsets(w, rules):
    """All final cut sets reachable from the uncut string w (exhaustive over orders)."""
    W = windows(w, rules)
    sites = sorted(W)
    seen = set()
    finals = set()
    stack = [frozenset()]
    seen.add(frozenset())
    while stack:
        S = stack.pop()
        en = [i for i in sites if i not in S and enabled_given(i, S, W[i])]
        if not en:
            finals.add(S)
        for i in en:
            T = S | {i}
            if T not in seen:
                seen.add(T)
                stack.append(T)
    return finals


def reachable_cutsets(w, rules):
    W = windows(w, rules)
    sites = sorted(W)
    seen = {frozenset()}
    stack = [frozenset()]
    while stack:
        S = stack.pop()
        for i in sites:
            if i not in S and enabled_given(i, S, W[i]):
                T = S | {i}
                if T not in seen:
                    seen.add(T)
                    stack.append(T)
    return seen


def fragments(w, S):
    cuts = [0] + sorted(S) + [len(w)]
    return [w[cuts[t]:cuts[t + 1]] for t in range(len(cuts) - 1)]


def digest(w, S):
    """The multiset of fragments, as a sorted tuple."""
    return tuple(sorted(fragments(w, S)))


def final_digests(w, rules):
    return {digest(w, S) for S in final_cutsets(w, rules)}


# ---------------------------------------------------------------- persistence (Theorem A)

def conflict_in(w, rules):
    """A pair (i, j): both enabled in w, and cutting j disables i.  None if there is none."""
    W = windows(w, rules)
    for i in W:
        for j in W:
            if i != j and not enabled_given(i, {j}, W[i]):
                return (i, j)
    return None


def critical_overlaps(rules):
    """Yield (c, i, j): the minimal string c on which rule1 matches at i, rule2 at j, and j lies strictly
    inside the window of rule1 (so cutting j kills that window)."""
    assert all(l and r for l, r in rules), "normalise() the rules first"
    for (l1, r1) in rules:
        for (l2, r2) in rules:
            # place rule1's site at 0; rule2's site at d, with -|l1| < d < |r1|, d != 0
            for d in range(-len(l1) + 1, len(r1)):
                if d == 0:
                    continue
                lo = min(-len(l1), d - len(l2))
                hi = max(len(r1), d + len(r2))
                c = [None] * (hi - lo)
                ok = True
                for start, s in ((-len(l1), l1 + r1), (d - len(l2), l2 + r2)):
                    for t, ch in enumerate(s):
                        p = start + t - lo
                        if c[p] is None:
                            c[p] = ch
                        elif c[p] != ch:
                            ok = False
                if ok:
                    assert None not in c  # the two windows overlap, so their union is an interval
                    yield "".join(c), -lo, d - lo


def persistent(rules):
    """Theorem A criterion: no critical overlap without a rescue.  Returns (True, None) or (False, witness)."""
    for c, i, j in critical_overlaps(rules):
        W = windows(c, rules)
        if not enabled_given(i, {j}, W[i]):
            return False, (c, i, j)
    return True, None


def persistent_bruteforce(rules, alphabet, maxlen):
    for w in words(alphabet, 2, maxlen):
        x = conflict_in(w, rules)
        if x:
            return False, (w,) + x
    return True, None


def normalise(rules, alphabet):
    """Remove empty contexts.  A site needs a non-empty piece on each side, and a cut elsewhere never removes
    the letter adjacent to a site from that site's fragment, so (ε, r) is equivalent to {(x, r) : x a letter}."""
    out = set()
    for l, r in rules:
        for l2 in ([l] if l else list(alphabet)):
            for r2 in ([r] if r else list(alphabet)):
                out.add((l2, r2))
    return sorted(out)


def all_rules(alphabet, maxl, maxr):
    """All rules with non-empty contexts of the given maximal lengths."""
    L = list(words(alphabet, 1, maxl))
    R = list(words(alphabet, 1, maxr))
    return [(l, r) for l in L for r in R]


def show(rules):
    return "{" + ", ".join(f"{l or 'ε'}|{r or 'ε'}" for l, r in rules) + "}"
