"""Independent brute-force check (written from scratch) of Theorems A and B of
programs/splitting-grammars/bio-chem/NOTES.md on small cut systems.
A: unique final CUT SET for every string  <=>  no conflict in any string of length <= 3k-1.
B: unique final DIGEST (multiset of fragments) for every string  <=>  the same criterion;
   a non-persistent system has a string of length <= 6k-4 with two different digests."""
import itertools, random
from functools import lru_cache

def make(rules):
    rules = tuple(rules)
    def enabled(w):
        return [i for i in range(1, len(w)) if any(w[:i].endswith(l) and w[i:].startswith(r) for l, r in rules)]
    @lru_cache(maxsize=None)
    def digests(w):
        en = enabled(w)
        if not en: return frozenset([(w,)])
        out = set()
        for i in en:
            for a in digests(w[:i]):
                for b in digests(w[i:]):
                    out.add(tuple(sorted(a + b)))
        return frozenset(out)
    @lru_cache(maxsize=None)
    def cutsets(w):
        en = enabled(w)
        if not en: return frozenset([frozenset()])
        out = set()
        for i in en:
            for a in cutsets(w[:i]):
                for b in cutsets(w[i:]):
                    out.add(frozenset(a | {i} | {i + x for x in b}))
        return frozenset(out)
    def has_conflict(w):
        en = enabled(w)
        for j in en:
            left, right = w[:j], w[j:]
            el, er = set(enabled(left)), {j + x for x in enabled(right)}
            for i in en:
                if i != j and i not in el and i not in er: return True
        return False
    return enabled, digests, cutsets, has_conflict

def words(maxlen, alphabet="ab"):
    for n in range(1, maxlen + 1):
        for t in itertools.product(alphabet, repeat=n):
            yield "".join(t)

rng = random.Random(8)
stats = {"persistent": 0, "non-persistent": 0}
maxwit = 0
for trial in range(400):
    k = rng.choice([1, 2, 2, 2, 3])
    nr = rng.choice([1, 1, 2, 3])
    rules = set()
    while len(rules) < nr:
        l = "".join(rng.choice("ab") for _ in range(rng.randint(1, k)))
        r = "".join(rng.choice("ab") for _ in range(rng.randint(1, k)))
        rules.add((l, r))
    k = max(max(len(l), len(r)) for l, r in rules)
    enabled, digests, cutsets, has_conflict = make(rules)
    persistent = not any(has_conflict(w) for w in words(3 * k - 1))
    L = max(6 * k - 4, 3 * k - 1)
    L = min(L, 13)
    uniq_cut = True; uniq_dig = True; wit = None
    for w in words(L):
        if uniq_cut and len(cutsets(w)) > 1: uniq_cut = False
        if len(digests(w)) > 1:
            uniq_dig = False; wit = len(w); break
    # also: conflicts in longer strings must not appear for persistent systems
    if persistent:
        assert not any(has_conflict(w) for w in words(min(3 * k + 3, 11))), rules
        assert uniq_cut and uniq_dig, ("persistent but not unique", rules)
        stats["persistent"] += 1
    else:
        assert not uniq_cut, ("non-persistent but unique cut sets up to length", L, rules)
        if 6 * k - 4 <= 13:
            assert not uniq_dig, ("Theorem B witness bound violated?", rules, k, L)
            maxwit = max(maxwit, wit - 0)
        stats["non-persistent"] += 1
print(stats, "| all agree with Theorems A and B on the tested range; longest shortest-witness for B found at length", maxwit)
