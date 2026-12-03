"""Follow-up lead (continued): a criterion for SETS of swap rules.

Conjecture tested here.  Call a set of rules *jointly tree-like* when the alphabet can
be split into two blocks such that EVERY rule in the set treats all cross pairs alike
(never / always / first-over-second / second-over-first, possibly a different one of
the four for different rules), and recursively inside both blocks.  For one rule this
is "directed cograph".  For two sorting comparators with orders related by a
permutation p it is "p is separable" (p avoids 2413 and 3142).

  jointly tree-like      =>  no copying  (Codex's distance argument applies verbatim)
  not jointly tree-like  =>  COPY, NOT, AND exist?   <- the open half, tested below

Run:  .venv/bin/python -B complexity/algorithm-first/swap/census/sets_criterion.py
"""
import itertools
import os
import random
import sys
from functools import lru_cache

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules import all_rules
from rule_sets import can_copy_exhaustive, gadgets

random.seed(11)


def tree_like(rules, letters):
    rules = tuple(rules)

    @lru_cache(None)
    def rec(block):
        if len(block) < 2:
            return True
        first = block[0]
        rest = block[1:]
        for k in range(len(rest)):
            for extra in itertools.combinations(rest, k):
                left = (first,) + extra
                right = tuple(v for v in rest if v not in extra)
                if all(len({((a, b) in r, (b, a) in r) for a in left for b in right}) == 1 for r in rules) \
                        and rec(left) and rec(right):
                    return True
        return False

    return rec(tuple(letters))


def comparator(order):
    """Sorting comparator for a linear order given as a list from smallest to largest:
    exchange when the top wire holds the smaller letter."""
    pos = {v: i for i, v in enumerate(order)}
    return frozenset((a, b) for a in order for b in order if pos[a] < pos[b])


def contains(perm, pattern):
    k = len(pattern)
    for idx in itertools.combinations(range(len(perm)), k):
        vals = [perm[i] for i in idx]
        if all((vals[i] < vals[j]) == (pattern[i] < pattern[j]) for i in range(k) for j in range(i + 1, k)):
            return True
    return False


def main():
    # T1: every pair of rules on three letters
    rules3 = list(all_rules(3))
    agree = clash = 0
    bad = []
    for pair in itertools.combinations(rules3, 2):
        t = tree_like(pair, range(3))
        u = gadgets(list(pair), 3) is not None
        if t == (not u):
            agree += 1
        else:
            clash += 1
            bad.append(pair)
    print(f"T1  three letters, all {agree + clash} pairs of rules: universal exactly when not jointly tree-like "
          f"in {agree}; disagreements: {clash}")
    for pair in bad[:5]:
        print("     ", [sorted(r) for r in pair], "tree-like:", tree_like(pair, range(3)),
              "copies on 5 wires:", can_copy_exhaustive(list(pair), 3, 5))
    # T2: two sorting comparators on four and five letters
    for n in (4, 5):
        base = comparator(list(range(n)))
        match = 0
        uni = []
        for perm in itertools.permutations(range(n)):
            if perm == tuple(range(n)):
                continue
            other = comparator(list(perm))
            separable = not (contains(perm, (1, 3, 0, 2)) or contains(perm, (2, 0, 3, 1)))
            assert separable == tree_like((base, other), range(n))
            u = gadgets([base, other], n) is not None
            match += (u == (not separable))
            if u:
                uni.append(''.join(str(v + 1) for v in perm))
        total = len(list(itertools.permutations(range(n)))) - 1
        print(f"T2  two sorting comparators on {n} letters, second order = permutation p of the first: "
              f"universal exactly when p is not separable in {match} of {total} cases; "
              f"universal p: {uni if n == 4 else len(uni)}")
    # T3: random pairs and triples on four letters
    pairs4 = list(itertools.permutations(range(4), 2))
    def rand_rule():
        p = random.choice((0.2, 0.5, 0.8))
        return frozenset(q for q in pairs4 if random.random() < p)
    agree = clash = treelike = 0
    for _ in range(4000):
        k = random.choice((2, 2, 3))
        rs = [rand_rule() for _ in range(k)]
        t = tree_like(tuple(rs), range(4))
        u = gadgets(rs, 4) is not None
        treelike += t
        if t == (not u):
            agree += 1
        else:
            clash += 1
            if clash <= 5:
                print("     clash:", [sorted(r) for r in rs], "tree-like:", t)
    print(f"T3  4000 random pairs/triples on four letters ({treelike} tree-like): agreement {agree}, disagreements {clash}")
    # T3b: pairs of tree-like single rules on four letters, biased toward jointly tree-like ones
    def random_cograph(vs):
        if len(vs) == 1:
            return set()
        k = random.randrange(1, len(vs))
        left, right = vs[:k], vs[k:]
        arcs = random_cograph(left) | random_cograph(right)
        kind = random.choice('USOR')
        if kind in 'SO':
            arcs |= {(a, b) for a in left for b in right}
        if kind in 'SR':
            arcs |= {(b, a) for a in left for b in right}
        return arcs
    agree = clash = treelike = 0
    for _ in range(4000):
        n = random.choice((4, 4, 5))
        rs = []
        for _ in range(2):
            vs = list(range(n))
            random.shuffle(vs)
            rs.append(frozenset(random_cograph(vs)))
        t = tree_like(tuple(rs), range(n))
        u = gadgets(rs, n) is not None
        treelike += t
        if t == (not u):
            agree += 1
        else:
            clash += 1
            if clash <= 5:
                print("     clash:", [sorted(r) for r in rs], "tree-like:", t)
    print(f"T3b 4000 random pairs of individually non-copying rules on 4-5 letters ({treelike} jointly tree-like): "
          f"agreement {agree}, disagreements {clash}")


if __name__ == '__main__':
    main()
