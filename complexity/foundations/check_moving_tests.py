"""FC72–74. Exact matching oracles, two message protocols and the rectangle witness."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations
from random import Random


def mask(xs):
    return sum(1 << x for x in xs)


def score(edges, test):
    seen = [x for x in edges if x & test == x]
    return int(bool(seen)) + int(any(not a & b for a, b in combinations(seen, 2)))


@cache
def colors(n):
    if n <= 4:
        return (tuple(range(n)),)
    rng = Random(n)
    uncovered = set(combinations(range(n), 4))
    family = []
    while uncovered:
        row = tuple(rng.randrange(4) for _ in range(n))
        left = {s for s in uncovered if len({row[x] for x in s}) < 4}
        if len(left) < len(uncovered):
            family.append(row)
            uncovered = left
    return tuple(family)


def sweeps(edges, blocks):
    active = []
    q = prev = 0
    for block in blocks*2:
        q ^= block
        curr = score(edges, q)
        active.extend([blocks.index(block)]*abs(curr-prev))
        prev = curr
    assert q == 0 and len(active) == 4
    return active


def fine(n, edges, bits):
    active = sweeps(edges, [1 << x for x in range(n)])
    if len(set(active)) < 4:
        return True
    family = colors(n)
    idx = next(i for i, row in enumerate(family) if len({row[x] for x in active}) == 4)
    batch_size = (len(family)+(1 << bits)-1) >> bits
    message, offset = divmod(idx, batch_size)
    assert message < 1 << bits
    reports = []
    for row in family[message*batch_size:(message+1)*batch_size]:
        pairs = [mask(x for x in range(n) if row[x] in p) for p in combinations(range(4), 2)]
        reports.append(sum(score(edges, q) for q in pairs))
    return reports[offset] == 3


@cache
def schedules(groups, repeated, index):
    inside = [x for x, g in enumerate(groups) if g in repeated]
    external = colors(max(groups)+1)[index]
    outside_masks = [mask(i for i, g in enumerate(groups)
                          if g not in repeated and external[g] == j) for j in range(4)]
    rows = []
    for coloring in colors(len(inside)):
        inner_masks = [mask(x for x, c in zip(inside, coloring) if c == j) for j in range(4)]
        rows.append(tuple(outside_masks+inner_masks))
    return rows


def coarse(n, edges, groups, log):
    blocks = [mask(x for x, j in enumerate(groups) if j == i) for i in range(max(groups)+1)]
    counts = Counter(sweeps(edges, blocks))
    repeated = tuple(sorted(i for i in counts if counts[i] > 1))
    single = [i for i in counts if counts[i] == 1]
    idx = next(i for i, row in enumerate(colors(len(blocks)))
               if len({row[x] for x in single}) == len(single))
    log.add((repeated, idx))
    full = (1 << n)-1
    for cells in schedules(groups, repeated, idx):
        # These subtests are all in the fixed list of color unions.
        used = [c for c in cells if score(edges, full ^ c) < 2]
        if len(used) == 4:
            return sum(score(edges, a | b) for a, b in combinations(used, 2)) == 3
    return True


def protocols():
    n = 10
    count = 0
    log = set()
    groups = tuple(i*4//n for i in range(n))
    for u, x, v, y in permutations(range(n), 4):
        base = (mask([u, x]), mask([v, y]))
        for path in (False, True):
            edges = base+(mask([u, v]),) if path else base
            assert fine(n, edges, count % 5) == path
            assert coarse(n, edges, groups, log) == path
            count += 1
    print(count, "ordered cases, both protocols passed,", len(log), "coarse messages")


def rectangle():
    # Horizontal switches are u,x and vertical switches are v,y.
    base = (3, 12)
    path = (3, 12, 5)
    for q in range(16):
        assert score(path, q)-score(base, q) == (q == 5)
    # Exhaustively test the obstruction to first splitting both pairs.
    for state in range(16):
        for i in range(4):
            other = 12 if i < 2 else 3
            if state & other in (0, other):
                nxt = state ^ (1 << i)
                assert not ((nxt & 3) in (1, 2) and (nxt & 12) in (4, 8))

    rng = Random(72)
    n = 96
    trials = 0
    for _ in range(50):
        walk = list(range(n))*2
        rng.shuffle(walk)
        value = 0
        states = [value]
        readings = [[] for _ in range(n)]
        for i in walk:
            readings[i].append(value)
            value ^= 1 << i
            states.append(value)
        def color(u, v):
            return tuple(q >> v & 1 for q in readings[u])+tuple(q >> u & 1 for q in readings[v])
        for u, x in combinations(range(n//2), 2):
            same = {}
            for v in range(n//2, n):
                a = color(u, v)
                if a == color(x, v):
                    if a in same:
                        y = same[a]
                        assert all(not ((q >> u ^ q >> x) & (q >> v ^ q >> y) & 1)
                                   for q in states)
                        trials += 1
                        break
                    same[a] = v
            else:
                continue
            break
    assert trials == 50
    print("Rectangle obstruction verified on", trials, "walks")


if __name__ == "__main__":
    rectangle()
    protocols()
