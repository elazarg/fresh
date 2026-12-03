"""Review round 4: independent checks of complexity/algorithm-first/swap/NOTES.md.

Nothing here imports Codex's code.  A rule is a set of ordered letter pairs
(top, bottom) that the gate exchanges.  Wires carry tuples: one letter per
input assignment ("run"), so a constant wire is (c, c, ...).

Run:  .venv/bin/python -B complexity/algorithm-first/swap/census/rules.py
"""
import itertools
import random
import sys
from collections import deque

random.seed(4)


def gate(arcs, a, b):
    return (b, a) if (a, b) in arcs else (a, b)


def wire_gate(arcs, x, y):
    """Apply one gate to two tuple-valued wires."""
    out = [gate(arcs, a, b) for a, b in zip(x, y)]
    return tuple(o[0] for o in out), tuple(o[1] for o in out)


# ---------------------------------------------------------------- cotrees
# Recognition by connected components (not by trying all bipartitions).

def _components(vs, linked):
    vs = list(vs)
    seen, comps = set(), []
    for v in vs:
        if v in seen:
            continue
        comp, todo = [v], [v]
        seen.add(v)
        while todo:
            u = todo.pop()
            for w in vs:
                if w not in seen and linked(u, w):
                    seen.add(w)
                    comp.append(w)
                    todo.append(w)
        comps.append(tuple(sorted(comp)))
    return comps


def _order_blocks(vs, arcs):
    """Finest split into blocks B1 < B2 < ... with all arcs forward and none back."""
    vs = list(vs)

    def q(x, y):  # y may not be placed strictly before x
        return not ((y, x) in arcs and (x, y) not in arcs)

    reach = {v: {v} for v in vs}
    changed = True
    while changed:
        changed = False
        for x in vs:
            for y in list(reach[x]):
                for z in vs:
                    if z not in reach[x] and q(y, z):
                        reach[x].add(z)
                        changed = True
    blocks = {}
    for v in vs:
        blocks.setdefault(frozenset(w for w in reach[v] if v in reach[w]), []).append(v)
    return [tuple(sorted(b)) for b in blocks.values()]  # the caller orders and verifies them


def cotree(arcs, vs):
    """('leaf', v) or (kind, [children]) with kind in U (no arcs), S (both), O (forward only).
    Returns None when the induced digraph is not a directed cograph."""
    vs = tuple(vs)
    if len(vs) == 1:
        return ('leaf', vs[0])
    comps = _components(vs, lambda u, w: (u, w) in arcs or (w, u) in arcs)
    kind = 'U'
    if len(comps) == 1:
        comps = _components(vs, lambda u, w: not ((u, w) in arcs and (w, u) in arcs))
        kind = 'S'
    if len(comps) == 1:
        comps = _order_blocks(vs, arcs)
        kind = 'O'
        if len(comps) > 1:
            # put blocks in the order in which arcs point: B_i -> B_j for i < j
            def before(b, c):
                return (b[0], c[0]) in arcs
            comps = sorted(comps, key=lambda b: sum(before(c, b) for c in comps))
            for i, b in enumerate(comps):
                for c in comps[i + 1:]:
                    assert all((x, y) in arcs and (y, x) not in arcs for x in b for y in c)
    if len(comps) == 1:
        return None
    kids = [cotree(arcs, c) for c in comps]
    if any(k is None for k in kids):
        return None
    return (kind, kids)


def height(tree):
    return 0 if tree[0] == 'leaf' else 1 + max(height(k) for k in tree[1])


def paths(tree):
    """Binary branch choices for every letter (multiway nodes split left-deep)."""
    out = {}

    def walk(t, prefix):
        if t[0] == 'leaf':
            out[t[1]] = prefix
            return
        kids = t[1]
        if len(kids) == 2:
            walk(kids[0], prefix + (0,))
            walk(kids[1], prefix + (1,))
        else:
            walk(kids[0], prefix + (0,))
            walk((t[0], kids[1:]), prefix + (1,))

    walk(tree, ())
    return out


def all_rules(n):
    pairs = list(itertools.permutations(range(n), 2))
    for mask in range(1 << len(pairs)):
        yield frozenset(p for i, p in enumerate(pairs) if mask >> i & 1)


def induced(arcs, keep):
    idx = {v: i for i, v in enumerate(keep)}
    return frozenset((idx[a], idx[b]) for a, b in arcs if a in idx and b in idx)


# ---------------------------------------------------------------- A. counts
def check_counts():
    status = {}
    for n in (3, 4):
        for arcs in all_rules(n):
            status[(n, arcs)] = cotree(arcs, range(n)) is not None
        c = sum(v for (m, _), v in status.items() if m == n)
        print(f"A  n={n}: {c} directed cographs of {2 ** (n * (n - 1))}")
    assert sum(v for (m, _), v in status.items() if m == 3) == 38
    assert sum(v for (m, _), v in status.items() if m == 4) == 596
    # minimal non-cographs on 3 and 4 letters, up to relabelling
    def canon(arcs, n):
        return min(tuple(sorted((p[a], p[b]) for a, b in arcs)) for p in itertools.permutations(range(n)))
    minimal = {3: set(), 4: set()}
    for (n, arcs), ok in status.items():
        if ok:
            continue
        if n == 3 or all(status[(3, induced(arcs, keep))] for keep in itertools.combinations(range(4), 3)):
            minimal[n].add(canon(arcs, n))
    print(f"A  minimal non-cographs: {len(minimal[3])} on 3 letters, {len(minimal[4])} on 4 letters")
    assert (len(minimal[3]), len(minimal[4])) == (5, 3)
    # n = 5: is there a minimal non-cograph on five letters?  (the cited theorem says no)
    pairs5 = list(itertools.permutations(range(5), 2))
    subsets = list(itertools.combinations(range(5), 4))
    sub_index = []
    for keep in subsets:
        idx = {v: i for i, v in enumerate(keep)}
        sub_index.append([(i, (idx[a], idx[b])) for i, (a, b) in enumerate(pairs5) if a in idx and b in idx])
    cograph5 = minimal5 = 0
    for mask in range(1 << 20):
        ok4 = True
        for table in sub_index:
            if not status[(4, frozenset(p for i, p in table if mask >> i & 1))]:
                ok4 = False
                break
        if not ok4:
            continue
        arcs = frozenset(p for i, p in enumerate(pairs5) if mask >> i & 1)
        if cotree(arcs, range(5)) is None:
            minimal5 += 1
        else:
            cograph5 += 1
    print(f"A  n=5: {cograph5} directed cographs; minimal non-cographs on five letters: {minimal5}")
    assert minimal5 == 0
    # strict partial orders on 4 letters and which are non-cographs
    orders = [a for a in all_rules(4)
              if all((x, w) in a for x, y in a for z, w in a if y == z) and not any((y, x) in a for x, y in a)]
    bad = [a for a in orders if not status[(4, a)]]
    N = frozenset({(0, 2), (1, 2), (1, 3)})
    print(f"A  strict orders on 4 letters: {len(orders)}, non-cographs among them: {len(bad)}, "
          f"all isomorphic to N: {all(canon(a, 4) == canon(N, 4) for a in bad)}")
    assert len(orders) == 219 and len(bad) == 24
    return status


# ---------------------------------------------------------------- B. universal side
def gadgets(arcs, n):
    """Search for COPY, NOT, AND in one single-letter code, by simulating gates against
    fresh constants.  Returns the code and gate counts, or None."""
    codes = list(itertools.permutations(range(n), 2))

    def moves(w):  # all (other outputs) of one gate with a fresh constant
        k = len(w)
        for c in range(n):
            const = (c,) * k
            for res in (wire_gate(arcs, w, const), wire_gate(arcs, const, w)):
                yield res

    def closure(start):
        dist = {start: 0}
        dq = deque([start])
        while dq:
            w = dq.popleft()
            for res in moves(w):
                for o in res:
                    if len(set(o)) > 1 and o not in dist:
                        dist[o] = dist[w] + 1
                        dq.append(o)
        return dist

    reach = {s: closure(s) for s in codes}
    for s in codes:
        # NOT
        if s[::-1] not in reach[s]:
            continue
        # COPY: some reachable code splits into two live wires, both of which convert back to s
        copy = None
        for u, du in reach[s].items():
            for res in moves(u):
                if all(len(set(o)) > 1 for o in res) and all(s in reach[o] for o in res):
                    cost = du + 1 + reach[res[0]][s] + reach[res[1]][s]
                    copy = cost if copy is None else min(copy, cost)
        if copy is None:
            continue
        # AND on four runs: x = (s0,s0,s1,s1), y = (s0,s1,s0,s1); target (s0,s0,s0,s1)
        x = (s[0], s[0], s[1], s[1])
        y = (s[0], s[1], s[0], s[1])
        target = (s[0], s[0], s[0], s[1])

        def closure4(start):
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

        found = False
        ys = closure4(y)
        for xv in closure4(x):
            for yv in ys:
                for o in wire_gate(arcs, xv, yv) + wire_gate(arcs, yv, xv):
                    if len(set(o)) > 1 and target in closure4(o):
                        found = True
                        break
                if found:
                    break
            if found:
                break
        if found:
            return s, copy, reach[s][s[::-1]]
    return None


def check_universal(status):
    for n in (3, 4):
        yes = no = 0
        for arcs in all_rules(n):
            if status[(n, arcs)]:
                continue
            if gadgets(arcs, n) is None:
                no += 1
            else:
                yes += 1
        print(f"B  n={n}: non-cograph rules with COPY, NOT and AND in one code: {yes}; without: {no}")
        assert no == 0 and yes == (26 if n == 3 else 3500)


# ---------------------------------------------------------------- C. no copy for cographs
def reachable(arcs, start_states, width, cap=2_000_000):
    seen = set()
    dq = deque()
    for st in start_states:
        c = tuple(sorted(st))
        if c not in seen:
            seen.add(c)
            dq.append(c)
    while dq:
        st = dq.popleft()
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
                    if len(seen) > cap:
                        return seen, False
    return seen, True


def check_no_copy(status):
    for n, width in ((3, 7), (4, 6)):
        worst = 0
        for arcs in all_rules(n):
            if not status[(n, arcs)]:
                continue
            for code in itertools.permutations(range(n), 2):
                starts = [(code,) + tuple((c, c) for c in cs)
                          for cs in itertools.combinations_with_replacement(range(n), width - 1)]
                seen, complete = reachable(arcs, starts, width)
                assert complete
                worst = max(worst, len(seen))
                assert all(st.count(code) <= 1 for st in seen), (arcs, code)
        print(f"C  n={n}: no cograph rule copies a single-letter code on {width} wires "
              f"(exhaustive; largest reachable set {worst})")
    # block codes of length two on three letters: 2 input wires + 3 constants
    n, width = 3, 5
    words = list(itertools.product(range(n), repeat=2))
    for arcs in all_rules(n):
        if not status[(n, arcs)]:
            continue
        for w0, w1 in itertools.permutations(words, 2):
            p = [(w0[0], w1[0]), (w0[1], w1[1])]
            starts = [tuple(p) + tuple((c, c) for c in cs)
                      for cs in itertools.combinations_with_replacement(range(n), width - 2)]
            seen, complete = reachable(arcs, starts, width)
            assert complete
            for st in seen:
                if p[0] == p[1]:
                    assert st.count(p[0]) < 4
                else:
                    assert not (st.count(p[0]) >= 2 and st.count(p[1]) >= 2), (arcs, w0, w1, st)
    print("C  n=3: no cograph rule copies a two-letter block code on 5 wires (exhaustive)")


# ---------------------------------------------------------------- D. the distance lemma
def check_lemma(status):
    trials = 0
    pool = {4: [a for a in all_rules(4) if status[(4, a)]]}
    pairs5 = list(itertools.permutations(range(5), 2))
    five = []
    while len(five) < 300:
        arcs = frozenset(p for p in pairs5 if random.random() < 0.5)
        if cotree(arcs, range(5)) is not None:
            five.append(arcs)
    # random digraphs on 5 letters are rarely cographs; also build some from random cotrees
    def random_cograph(vs):
        if len(vs) == 1:
            return set()
        k = random.randrange(1, len(vs))
        left, right = vs[:k], vs[k:]
        arcs = random_cograph(left) | random_cograph(right)
        kind = random.choice('USO')
        if kind in 'SO':
            arcs |= {(a, b) for a in left for b in right}
        if kind == 'S':
            arcs |= {(b, a) for a in left for b in right}
        return arcs
    for _ in range(300):
        vs = list(range(6))
        random.shuffle(vs)
        five.append(frozenset(random_cograph(vs)))
    pool[6] = five
    for n, rules in pool.items():
        for arcs in rules:
            letters = sorted({x for p in arcs for x in p} | set(range(n if n == 4 else 6)))
            tree = cotree(arcs, letters)
            assert tree is not None
            path = paths(tree)
            width = 8
            run0 = [random.choice(letters) for _ in range(width)]
            run1 = list(run0)
            for i in random.sample(range(width), random.randint(1, 3)):
                run1[i] = random.choice(letters)
            if run0 == run1:
                continue
            h = 1
            while all(path[a][:h] == path[b][:h] for a, b in zip(run0, run1)):
                h += 1
            dist = sum(path[a][:h] != path[b][:h] for a, b in zip(run0, run1))
            for _ in range(200):
                i, j = random.sample(range(width), 2)
                run0[i], run0[j] = gate(arcs, run0[i], run0[j])
                run1[i], run1[j] = gate(arcs, run1[i], run1[j])
                assert all(path[a][:h - 1] == path[b][:h - 1] for a, b in zip(run0, run1))
                new = sum(path[a][:h] != path[b][:h] for a, b in zip(run0, run1))
                assert new <= dist, (arcs, new, dist)
                dist = new
            trials += 1
    print(f"D  distance at the first differing depth never grew in {trials} random circuits "
          f"(all 596 four-letter cographs, 600 random six-letter cographs)")


# ---------------------------------------------------------------- E. the explicit N gadgets
def check_N():
    N = frozenset({(0, 2), (1, 2), (1, 3)})
    # NOTES.md: gate (i, j) swaps when the letter on wire i is strictly below the one on wire j.
    def run(gates, start):
        st = list(start)
        trace = [''.join(map(str, st))]
        for i, j in gates:
            st[i], st[j] = gate(N, st[i], st[j])
            trace.append(''.join(map(str, st)))
        return trace
    copy = [(0, 4), (1, 0), (2, 1), (4, 3)]
    neg = [(0, 4), (1, 0), (0, 3), (2, 3)]
    table = {
        ('copy', 1): ['10123', '30121', '30121', '30121', '30112'],
        ('copy', 2): ['20123', '20123', '02123', '01223', '01223'],
        ('neg', 1): ['10123', '30121', '30121', '30121', '30211'],
        ('neg', 2): ['20123', '20123', '02123', '22103', '22103'],
    }
    for (name, x), rows in table.items():
        got = run(copy if name == 'copy' else neg, [x, 0, 1, 2, 3])
        assert got == rows, (name, x, got)
    assert run(copy, [1, 0, 1, 2, 3])[-1][2:4] == '11' and run(copy, [2, 0, 1, 2, 3])[-1][2:4] == '22'
    assert run(neg, [1, 0, 1, 2, 3])[-1][2] == '2' and run(neg, [2, 0, 1, 2, 3])[-1][2] == '1'
    print("E  the printed copy and negation tables for the order 0<2, 1<2, 1<3 are reproduced")
    # minimality: four wires, any constants, any code, any number of gates
    for code in itertools.permutations(range(4), 2):
        starts = [(code,) + tuple((c, c) for c in cs)
                  for cs in itertools.combinations_with_replacement(range(4), 3)]
        seen, complete = reachable(N, starts, 4)
        assert complete
        assert all(st.count(code) <= 1 and code[::-1] not in st for st in seen)
    # fewest gates on five wires for the code (1, 2), by breadth-first search over ordered states
    def fewest(goal):
        best = None
        for cs in itertools.product(range(4), repeat=4):
            start = ((1, 2),) + tuple((c, c) for c in cs)
            dist = {start: 0}
            dq = deque([start])
            while dq:
                st = dq.popleft()
                if goal(st):
                    best = dist[st] if best is None else min(best, dist[st])
                    break
                if dist[st] >= (best if best is not None else 6):
                    continue
                for i, j in itertools.permutations(range(5), 2):
                    a, b = wire_gate(N, st[i], st[j])
                    ns = list(st)
                    ns[i], ns[j] = a, b
                    ns = tuple(ns)
                    if ns not in dist:
                        dist[ns] = dist[st] + 1
                        dq.append(ns)
        return best
    c = fewest(lambda st: st.count((1, 2)) >= 2)
    m = fewest(lambda st: (2, 1) in st)
    print(f"E  four wires never copy or negate under N; on five wires the fewest gates are "
          f"copy {c}, negate {m}")
    assert (c, m) == (4, 4)


# ---------------------------------------------------------------- F. gadgets used in the CC sketch
def check_cc_gadgets():
    """The evaluation sketch needs a comparator and a wire swap that a control bit can
    switch off, built from plain Boolean comparators and fresh copies of the control."""
    def cmp(x, y):
        return x | y, x & y

    def cond_cmp(a, b, off):  # off = 1 disables; uses one copy of off and one of its negation
        u, p = cmp(b, off)
        _, q = cmp(u, 1 - off)
        a2, r = cmp(a, q)
        b2, _ = cmp(r, p)
        return a2, b2

    for a, b, off in itertools.product((0, 1), repeat=3):
        assert cond_cmp(a, b, off) == ((a, b) if off else (a | b, a & b))
        spare = 0
        spare, a1 = cond_cmp(spare, a, off)
        a1, b1 = cond_cmp(a1, b, off)
        b1, spare = cond_cmp(b1, spare, off)
        assert (a1, b1, spare) == ((a, b, 0) if off else (b, a, 0))
    print("F  switchable comparator and switchable wire swap from plain comparators: truth tables correct")


if __name__ == '__main__':
    check_cc_gadgets()
    status = check_counts()
    check_universal(status)
    check_no_copy(status)
    check_lemma(status)
    check_N()
    print("ALL PASS")
