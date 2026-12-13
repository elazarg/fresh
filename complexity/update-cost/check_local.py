"""Finite examples and proof checks for RU11–RU14. Standard library only."""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def check_lists():
    # Four columns, one probe per list. Enumerate guesses and all disjoint
    # ordered lists, then every possible location and value of the mark.
    counts = {}
    for guess, i, j in product(range(2), range(4), range(4)):
        if i == j:
            continue
        for col, h in product(range(4), range(2)):
            if guess != h and col not in (i, j):
                continue
            counts[col, h] = counts.get((col, h), 0) + 1
            for t, p in product(range(2), repeat=2):
                local = int(col == (i, j)[t] and h != guess)
                stored = p ^ (t & guess) ^ local
                assert stored == p ^ (t & h) ^ int(col == i and h != guess)
                for requested in range(4):
                    out = stored ^ int(requested == i and h != guess) if requested == col else 0
                    assert out == ((p ^ (t & h)) if requested == col else 0)
    assert counts == {(col, h): 18 for col in range(4) for h in range(2)}
    print("RU11: 18/24 programs cover each marked row, both offset paths decoded")


def check_trees():
    # An acceptance mask records every input table on which a given tree
    # predicts its own row correctly. Delete only dominated alternatives.
    tables = list(product(product(range(3), range(2)), repeat=2))
    full = (1 << len(tables)) - 1
    probes = []
    for i, j in product(range(2), range(3)):
        probes.append([sum(1 << k for k, table in enumerate(tables)
                           if (table[i][1] if table[i][0] == j else 2) == value)
                       for value in range(3)])

    def maximal(masks):
        result = []
        for mask in sorted(masks, key=int.bit_count, reverse=True):
            if not any(mask & other == mask for other in result):
                result.append(mask)
        return result

    def feasible(target):
        yes = sum(1 << k for k, table in enumerate(tables) if table[target][1])
        masks = [yes, full ^ yes]
        for _ in range(2):
            masks = maximal({x | y | z for probe in probes for x, y, z in product(
                *[maximal({mask & b for mask in masks}) for b in probe])})
        return masks

    left, right = feasible(0), feasible(1)
    best = max((a & b).bit_count() for a in left for b in right)
    assert best == 25
    print(f"RU12: optimal joint score {best}/36 for two depth-two trees on a 2 by 3 table")


def check_replay():
    # A fixed adaptive forest with both own-row and cross-row queries.
    labels = range(3)
    traces = set()
    examined = 0

    def address(i, j, replies):
        if j == 0:
            return (i+1) % 3, i
        if j == 1:
            return (i if replies[0] == -1 else (i+2) % 3), (i+replies[0]) % 3
        return (i+replies[1]) % 3, (2*i+1) % 3

    def run(i, query):
        replies = []
        for j in labels:
            row, col = address(i, j, replies)
            replies.append(query(row, col, j))

    for signs, cols in product(product(range(2), repeat=3), product(labels, repeat=3)):
        for k in (2, 3):
            for group in combinations(labels, k):
                for reverse in (False, True):
                    order = sorted(group, reverse=reverse)
                    marked = {}
                    for pos, i in enumerate(order):
                        def actual(row, col, j):
                            if cols[row] != col:
                                return -1
                            if row in group:
                                marked.setdefault(row, (pos, j))
                            return signs[row]
                        run(i, actual)
                    if len(marked) != k:
                        continue
                    roots = {i for pos, i in enumerate(order) if marked[i][0] >= pos}
                    if len(roots) == k:
                        continue
                    slots = set(marked.values())
                    adverse = 0
                    for fresh in product(labels, repeat=k):
                        temp = list(cols)
                        for row, val in zip(group, fresh):
                            temp[row] = val
                        discovered = {}
                        queue = set(roots)
                        done = []
                        broken = False
                        while queue:
                            i = max(queue) if reverse else min(queue)
                            queue.remove(i)
                            pos = len(done)
                            done.append(i)

                            def replay(row, col, j):
                                nonlocal broken
                                if (pos, j) in slots:
                                    discovered[row] = col
                                    if row not in done:
                                        queue.add(row)
                                elif row in group and row not in discovered and temp[row] == col:
                                    broken = True
                                return signs[row] if discovered.get(row, temp[row]) == col else -1

                            run(i, replay)
                        if broken:
                            adverse += 1
                            continue
                        assert done == order and discovered == {r: cols[r] for r in group}
                        traces.add((k, len(roots)))
                        examined += 1
                    # Replacing all k positions simultaneously by the originals
                    # cannot spoil replay.
                    assert adverse < 3**k
    assert traces == {(2, 1), (3, 1), (3, 2)}
    print(f"RU12: {examined} successful record replays, including two omitted row indices")


def check_pool():
    # For stopping at first overshoot, the tilted likelihood identity reduces
    # to a finite sum. Test exact probabilities of the pooled score separately.
    for n in range(2, 10):
        counts = {0: 1}
        gain = Fraction(1)
        for k in range(1, n+1):
            counts = {s: sum(counts.get(s-j, 0) for j in range(1, n+1))
                      for s in range(k, n+1)}
            assert sum(counts.values()) == comb(n, k)
            gain += Fraction((2**(k-1))*sum(counts.values()), n**k)
        assert gain == (1+Fraction(1, 2)*((1+Fraction(2, n))**n-1))
        assert gain > (1+Fraction(1, n))**n
    # Certified root bracket via alternating Taylor bounds on exp(-x).
    for x, sign in [(Fraction(159362426, 10**8), 1), (Fraction(159362427, 10**8), -1)]:
        term = total = Fraction(1)
        for i in range(1, 22):
            term *= -x/i
            total += term
        assert sign * (2*(1-total) - x) > 2*abs(term)
    print("RU13: exact pooled gains for q=1, 1.59362426 < lambda < 1.59362427")


def check_numbering():
    # All tables on three address bits. Four names, or six with slack.
    for d in (0, 1, 2, 3, 4):
        copies = d+1
        m = 4//copies
        for w in range(m+1):
            for unknown in product((False, True), repeat=m-w):
                answers = [False]*w + [True] + list(unknown)
                for t in range(m+1):
                    weight = w*copies + 4-copies*t
                    assert weight == 4 if t == w else (weight > 4+d if t < w else weight < 4)
                assert answers.index(True) == w

    def threshold(bits, k):
        if len(bits) == 1:
            return bits[0] >= k
        h = len(bits)//2
        return any(threshold(bits[:h], a) and threshold(bits[h:], k-a)
                   for a in range(max(0, k-h), min(h, k)+1))

    for selected in combinations(range(8), 4):
        bits = [int(i in selected) for i in range(8)]
        for end in range(9):
            masked = bits[:end]+[0]*(8-end)
            for k in range(9):
                assert threshold(masked, k) == (sum(masked) >= k)
        # Shift within each of four slots and give each bucket 3 names.
        shifts = next(g for g in product(range(2), repeat=4)
                      if 1 <= sum((i//4)^g[i%4] for i in selected) <= 3)
        buckets = [[i for i in selected if ((i//4)^shifts[i%4]) == b] for b in range(2)]
        for i in selected:
            b = (i//4)^shifts[i%4]
            code = 3*b + buckets[b].index(i)
            assert buckets[code//3][code % 3] == i
    print("RU14: threshold recursion and shifted buckets for all 70 balanced sets")


if __name__ == "__main__":
    check_lists()
    check_trees()
    check_replay()
    check_pool()
    check_numbering()
