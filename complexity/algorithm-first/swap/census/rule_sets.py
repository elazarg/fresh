"""Follow-up lead from review round 4: SETS of swap rules instead of one rule.

Codex's theorem is about circuits built from a single rule.  Here a circuit may mix
gates of several rules.  Question: can rules that are each harmless (directed
cographs, no copying) become universal together?

Run:  .venv/bin/python -B complexity/algorithm-first/swap/census/rule_sets.py
"""
import itertools
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rules import all_rules, cotree, wire_gate


def gadgets(rules, n):
    """COPY, NOT and AND in one single-letter code, gates of any rule in `rules`."""
    codes = list(itertools.permutations(range(n), 2))

    def moves(w):
        k = len(w)
        for arcs in rules:
            for c in range(n):
                const = (c,) * k
                yield wire_gate(arcs, w, const)
                yield wire_gate(arcs, const, w)

    def closure(start):
        seen = {start}
        dq = deque([start])
        while dq:
            w = dq.popleft()
            for res in moves(w):
                for o in res:
                    if len(set(o)) > 1 and o not in seen:
                        seen.add(o)
                        dq.append(o)
        return seen

    reach = {s: closure(s) for s in codes}
    for s in codes:
        if s[::-1] not in reach[s]:
            continue
        copy = any(all(len(set(o)) > 1 and s in reach[o] for o in res)
                   for u in reach[s] for res in moves(u))
        if not copy:
            continue
        x = (s[0], s[0], s[1], s[1])
        y = (s[0], s[1], s[0], s[1])
        target = (s[0], s[0], s[0], s[1])
        cache = {}

        def cl(w):
            if w not in cache:
                cache[w] = closure(w)
            return cache[w]

        ys = cl(y)
        for xv in cl(x):
            for yv in ys:
                for arcs in rules:
                    for o in wire_gate(arcs, xv, yv) + wire_gate(arcs, yv, xv):
                        if len(set(o)) > 1 and target in cl(o):
                            return s
    return None


def can_copy_exhaustive(rules, n, width):
    for code in itertools.permutations(range(n), 2):
        starts = [(code,) + tuple((c, c) for c in cs)
                  for cs in itertools.combinations_with_replacement(range(n), width - 1)]
        seen = set()
        dq = deque()
        for st in starts:
            c = tuple(sorted(st))
            if c not in seen:
                seen.add(c)
                dq.append(c)
        while dq:
            st = dq.popleft()
            if st.count(code) >= 2:
                return True
            for arcs in rules:
                for i in range(width):
                    for j in range(width):
                        if i == j or st[i] == st[j]:
                            continue
                        a, b = wire_gate(arcs, st[i], st[j])
                        ns = list(st)
                        ns[i], ns[j] = a, b
                        c = tuple(sorted(ns))
                        if c not in seen:
                            seen.add(c)
                            dq.append(c)
    return False


def describe(arcs, n):
    out = []
    for a, b in itertools.combinations(range(n), 2):
        f, g = (a, b) in arcs, (b, a) in arcs
        out.append(f"{a}|{b}" if not (f or g) else f"{a}x{b}" if f and g
                   else f"{b}>{a}" if f else f"{a}>{b}")  # arc (top,bottom) exchanged: bottom ends on top
    return " ".join(out)


def main():
    n = 3
    cographs = [a for a in all_rules(n) if cotree(a, range(n)) is not None]
    assert len(cographs) == 38
    universal, quiet = [], []
    for r1, r2 in itertools.combinations(cographs, 2):
        (universal if gadgets([r1, r2], n) else quiet).append((r1, r2))
    print(f"pairs of non-copying rules on 3 letters: {len(universal) + len(quiet)}; "
          f"jointly universal (COPY, NOT, AND in one code): {len(universal)}")
    recheck = sum(can_copy_exhaustive(list(p), n, 5) for p in quiet)
    print(f"of the {len(quiet)} other pairs, pairs that copy on 5 wires (exhaustive): {recheck}")
    # named families
    orders = [a for a in cographs if len(a) == 3 and all((y, x) not in a for x, y in a)
              and all((x, w) in a for x, y in a for z, w in a if y == z)]
    print(f"linear orders (sorting comparators) on 3 letters: {len(orders)}")
    lin_univ = [(r1, r2) for r1, r2 in universal if r1 in orders and r2 in orders]
    print(f"pairs of two sorting comparators with different orders: {len(orders) * (len(orders) - 1) // 2}; "
          f"jointly universal: {len(lin_univ)}")
    for r1, r2 in lin_univ[:6]:
        print("   ", describe(r1, n), "  +  ", describe(r2, n))
    sym_single = [a for a in cographs if len(a) == 2 and all((y, x) in a for x, y in a)]
    print(f"single-pair reversible swaps on 3 letters: {len(sym_single)}; "
          f"all three together universal: {gadgets(sym_single, n) is not None}; "
          f"any two: {[gadgets([p, q], n) is not None for p, q in itertools.combinations(sym_single, 2)]}")
    sym = [a for a in cographs if all((y, x) in a for x, y in a)]
    sym_univ = [(r1, r2) for r1, r2 in universal if r1 in sym and r2 in sym]
    print(f"reversible rules on 3 letters: {len(sym)}; jointly universal pairs among them: {len(sym_univ)}")
    for r1, r2 in sym_univ[:6]:
        print("   ", describe(r1, n), "  +  ", describe(r2, n))
    # the Boolean alphabet for comparison: 4 rules, nothing new can happen
    two = list(all_rules(2))
    print("two letters: any pair universal?",
          any(gadgets([p, q], 2) for p, q in itertools.combinations(two, 2)))


if __name__ == '__main__':
    main()
