"""Follow-up lead (continued): the four-letter cases needed for a proof of the
set-of-rules criterion.

A set of rules is jointly tree-like on a block of letters exactly when some binary
hierarchy on the block has every split uniform for every rule.  There are 15 binary
hierarchies on four letters and 3 on three letters, so each rule has a mask of
compatible hierarchies, and a set is tree-like when the masks have a common member.

By the clan decomposition theorem and hereditary primitivity (Ehrenfeucht-Rozenberg),
a set that is not tree-like is already not tree-like on some three or four letters.
Three letters are settled in census3.py.  What is left is every MINIMAL set of
rules on four letters that is not tree-like there but is tree-like on each of the four
triples.  This script lists those sets (up to renaming letters; a rule and its
transpose are the same gate) and searches each for COPY, NOT and AND in one code.

Run:  .venv/bin/python -B complexity/algorithm-first/swap/census/census4.py
"""
import itertools
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules import all_rules
from rule_sets import gadgets
from sets_criterion import tree_like

random.seed(4)


def hierarchies(block):
    """All binary hierarchies on `block`, each as a frozenset of (left, right) splits."""
    block = tuple(block)
    if len(block) == 1:
        return [frozenset()]
    out = []
    first, rest = block[0], block[1:]
    for k in range(len(rest)):
        for extra in itertools.combinations(rest, k):
            left = (first,) + extra
            right = tuple(v for v in rest if v not in extra)
            for hl in hierarchies(left):
                for hr in hierarchies(right):
                    out.append(frozenset({(left, right)}) | hl | hr)
    return out


def uniform(rule, left, right):
    return len({((a, b) in rule, (b, a) in rule) for a in left for b in right}) == 1


def mask(rule, hs):
    return sum(1 << i for i, h in enumerate(hs) if all(uniform(rule, l, r) for l, r in h))


def transpose(rule):
    return frozenset((b, a) for a, b in rule)


def key(rule):
    return tuple(sorted(rule))


def canon_rule(rule):
    return min(key(rule), key(transpose(rule)))


def canon_set(rules, n=4):
    best = None
    for p in itertools.permutations(range(n)):
        img = tuple(sorted(canon_rule(frozenset((p[a], p[b]) for a, b in r)) for r in rules))
        if best is None or img < best:
            best = img
    return best


def main():
    n = 4
    h4 = hierarchies(range(n))
    assert len(h4) == 15
    triples = list(itertools.combinations(range(n), 3))
    h3 = {t: hierarchies(t) for t in triples}
    assert all(len(v) == 3 for v in h3.values())
    # one representative of each rule up to transpose
    reps = sorted({canon_rule(r) for r in all_rules(n)})
    rules = [frozenset(r) for r in reps]
    m4 = [mask(r, h4) for r in rules]
    m3 = [tuple(mask(r, h3[t]) for t in triples) for r in rules]
    cog = [i for i in range(len(rules)) if m4[i]]
    n_cog_all = sum(1 for r in all_rules(n) if mask(r, h4))
    print(f"rules on four letters: 4096; up to transpose {len(rules)}; tree-like singly: {n_cog_all} "
          f"(up to transpose {len(cog)}); distinct hierarchy masks among them: {len({m4[i] for i in cog})}")
    assert n_cog_all == 596
    # sanity: mask test agrees with the recursive definition on random sets
    for _ in range(3000):
        s = random.sample(range(len(rules)), random.choice((1, 2, 2, 3)))
        common = (1 << 15) - 1
        for i in s:
            common &= m4[i]
        assert bool(common) == tree_like(tuple(rules[i] for i in s), range(n))
    # depth-first search over irredundant families (each member excludes a hierarchy
    # that all the others allow), tree-like on every triple.
    full4 = (1 << 15) - 1
    minimal = []

    def irredundant(members):
        for i in members:
            others = full4
            for j in members:
                if j != i:
                    others &= m4[j]
            if not others & ~m4[i]:
                return False
        return True

    stats = {}

    def grow(members, start, common4, common3):
        for idx in range(start, len(cog)):
            i = cog[idx]
            c3 = tuple(a & b for a, b in zip(common3, m3[i]))
            if not all(c3):
                continue
            new = members + [i]
            c4 = common4 & m4[i]
            if not irredundant(new):
                continue
            if c4 == 0:
                # minimal: irredundant with empty intersection means every proper subfamily still meets
                minimal.append(tuple(new))
                stats[len(new)] = stats.get(len(new), 0) + 1
                continue
            grow(new, idx + 1, c4, c3)

    grow([], 0, full4, (7, 7, 7, 7))
    print("minimal sets, not tree-like on four letters but tree-like on every triple, by size "
          "(tree-like single rules only, up to transpose):", dict(sorted(stats.items())))
    for fam in minimal[:2000]:
        for i in fam:
            rest = full4
            for j in fam:
                if j != i:
                    rest &= m4[j]
            assert rest  # proper subfamilies are tree-like
    classes = {}
    for fam in minimal:
        classes.setdefault(canon_set([rules[i] for i in fam]), fam)
    print(f"up to renaming letters: {len(classes)} sets")
    fails = []
    done = 0
    for c, fam in sorted(classes.items()):
        rs = [rules[i] for i in fam]
        if gadgets(rs, n) is None:
            fails.append(fam)
        done += 1
        if done % 500 == 0:
            print(f"   searched {done} of {len(classes)}; without gadgets so far: {len(fails)}", flush=True)
    print(f"COPY, NOT and AND in one code found for {len(classes) - len(fails)} of {len(classes)} sets")
    for fam in fails[:10]:
        print("   no gadgets:", [sorted(rules[i]) for i in fam])
    # sanity for the reduction: on five letters, not tree-like => not tree-like on some 3 or 4 letters
    pairs5 = list(itertools.permutations(range(5), 2))
    checked = nontree = 0
    for _ in range(3000):
        k = random.choice((1, 2, 2, 3))
        rs = []
        for _ in range(k):
            # random tree-like-ish rules so that tree-like sets are not vanishingly rare
            vs = list(range(5))
            random.shuffle(vs)
            arcs = set()
            def build(block):
                if len(block) < 2:
                    return
                cut = random.randrange(1, len(block))
                l, r = block[:cut], block[cut:]
                kind = random.choice('USOR')
                if kind in 'SO':
                    arcs.update((a, b) for a in l for b in r)
                if kind in 'SR':
                    arcs.update((b, a) for a in l for b in r)
                build(l)
                build(r)
            build(vs)
            if random.random() < 0.3:
                e = random.choice(pairs5)
                arcs ^= {e}
            rs.append(frozenset(arcs))
        t5 = tree_like(tuple(rs), range(5))
        small = all(tree_like(tuple(frozenset(e for e in r if e[0] in sub and e[1] in sub) for r in rs), sub)
                    for size in (3, 4) for sub in itertools.combinations(range(5), size))
        assert t5 == small, rs
        checked += 1
        nontree += not t5
    print(f"five letters: 'tree-like' equals 'tree-like on every 3 and 4 letters' in {checked} random sets "
          f"({nontree} not tree-like)")
    print("ALL PASS" if not fails else "FAIL")


if __name__ == '__main__':
    main()
