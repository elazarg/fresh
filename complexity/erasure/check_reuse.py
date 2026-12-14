"""ER135–138 and ER141–142. Compare the classifier with paths and exact probabilities."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product

from check_regular_classes import binary_tasks, alternating
from regular_classes import classify, graph, minimize, reuse_profile


def two_branches(long, short):
    # 0 is Start. Branch interiors use 1..long-1 and long..long+short-2.
    end = long+short-1
    rows = [(1, 0, long, 0, 0)]
    yes = {end}
    for length, base in ((long, 0), (short, long-1)):
        for i in range(1, length):
            x = i+base
            nxt = end if i+1 == length else x+1
            pair = (nxt, x) if i % 2 == 0 else (x, nxt)
            if base and i % 2:
                yes.add(x)
            rows.append(((end, end)+pair if base else pair+(end, end))+(x,))
    return rows+[(end,)*5], yes


def xor_tasks(first, second):
    a, fa = first
    b, fb = second
    rows, yes = [], set()
    for i, j in product(range(len(a)), range(len(b))):
        if (i in fa) != (j in fb):
            yes.add(len(rows))
        rows.append(tuple(x*len(b)+j for x in a[i])+tuple(i*len(b)+y for y in b[j]))
    return rows, yes


def brute(rows, final, i=0):
    yield 0, 0
    for j in set(rows[i])-{i}:
        visible = int((i in final) != (j in final))
        for v, s in brute(rows, final, j):
            yield v+visible, s+1-visible


def paths():
    tasks = [(t, y) for t, y in set(binary_tasks())]
    tasks = [([row+(i,) for i, row in enumerate(t)], y) for t, y in tasks]
    tasks.extend(two_branches(n, h) for n in range(2, 9) for h in (3, 5, 7))
    checked = 0
    for table, accept in tasks:
        rows, final = minimize(table, accept)
        reach = graph(rows)[0]
        profile = reuse_profile(rows, final, reach)
        if profile is None:
            continue
        observed = set(brute(rows, final))
        for T in range(1, 10):
            for B in range(1, T+1):
                def price(pairs):
                    return max(T**v*B**s for v, s in pairs)
                assert price(profile) == price(observed)
                checked += 1
    first = two_branches(5, 3)
    result = classify(*first)
    assert result["minimal_states"] == 8
    assert result["reuse_visible_silent"] == [(3, 0), (1, 4)]
    both = classify(*xor_tasks(first, (alternating(3), {3})))
    assert both["minimal_states"] == 32
    assert both["reuse_visible_silent"] == [(4, 2), (2, 6)]
    return checked


def audit(T, B, n, rows, final):
    # Propagate the subprobability mass of still-good histories exactly.
    # Check a sparse schedule (one observation) and all ticks at saturation.
    C = 16*(len(rows)+1)**2
    cap = [max((C*T)**v*(C*B)**s for v, s in brute_to(i, rows, final))
           for i in range(len(rows))]
    def size(i, t):
        return cap[i]+(cap[i]*t//n if T == n else 0)
    kernels = {}
    for t, f in product(range(1, n+1), zip(*rows)):
        kernel = {}
        for dest in set(f):
            fiber = [i for i, j in enumerate(f) if j == dest]
            targets = [i for i in fiber if T < n or (i in final) == (dest in final)]
            volume = sum(size(i, t) for i in targets)
            assert volume >= sum(size(i, t-1) for i in fiber)
            for i in fiber:
                kernel[i] = [(j, F(size(j, t), volume)) for j in targets]
        kernels[t, f] = kernel

    def visit(t, true, dist):
        if t == n+1:
            # Union bound from the proof with the actual constants.
            error = 1-sum(dist.values())
            expected = F(len(rows)**2, C*B)
            if T == n:
                expected = 2*expected+F(2*len(rows), C*C*n)
            else:
                expected += F(len(rows), C*T)
            assert error <= expected
            return 1
        checked = 0
        for f in zip(*rows):
            p = f[true]
            out = defaultdict(F)
            for i, mass in dist.items():
                if p != true and i != true:
                    continue
                for j, prob in kernels[t, f][i]:
                    if (T == n or t == n) and ((p in final) != (j in final)):
                        continue
                    out[j] += mass*prob
            assert all(mass*cap[p] <= size(j, t) for j, mass in out.items())
            checked += visit(t+1, p, out)
        return checked
    return visit(1, 0, {0: F(1)})


def brute_to(dest, rows, final, i=0):
    if i == dest:
        yield 0, 0
        return
    for j in set(rows[i])-{i}:
        diff = int((i in final) != (j in final))
        for v, s in brute_to(dest, rows, final, j):
            yield v+diff, s+1-diff


def lists():
    # All automorphisms of the depth-three decision tree. Within a group
    # sharing the first arm, enumerate every list and every failure subset.
    checked = 0
    for g in (2, 3):
        n = 2**g
        for flips in product(range(2), repeat=n-1):
            labels = {}
            for bits in product(range(2), repeat=g):
                node, value = 0, 0
                for bit in bits:
                    value = 2*value+(bit ^ flips[node])
                    node = 2*node+1+bit
                labels[bits] = value
            assert set(labels.values()) == set(range(n))
            for b in range(1, n//2+1):
                # A mask selects failures among first-label-zero words.
                # Also count the all-ones word as a failure.
                groups = [[v for x, v in labels.items() if x[0] == a] for a in (0, 1)]
                batches = [l for group in groups for l in combinations(group, b)]
                for mask in range(1 << (n//2)):
                    failures = {v for v in range(n//2) if mask >> v & 1} | {n-1}
                    bad = sum(any(v in failures for v in l) for l in batches)
                    assert bad*n >= len(batches)*(b+mask.bit_count())
                    checked += 1
                assert b*(n-b) >= n-1
    return checked


if __name__ == "__main__":
    print("Path and price comparisons", paths())
    print("Lists with a common first arm", lists())
    print("Two branches", two_branches(5, 3))
    total = 0
    for T in (4, 5):
        diamond = ([tuple(i | x for x in range(4)) for i in range(4)], {1, 2})
        for rows, final in (diamond, two_branches(5, 3), (alternating(4), {1, 3})):
            total += audit(T, 3, 5, rows, final)
    print("Exact word probabilities checked", total)
