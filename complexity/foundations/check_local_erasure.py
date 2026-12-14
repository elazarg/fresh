"""Direct row-quotient checks for prefix forests and optimal-time erasure."""
from collections import Counter, defaultdict
from itertools import combinations, product


class Apparatus:
    def __init__(self):
        self.rows = {}

    def objects(self, n):
        group = tuple(range(len(self.rows), len(self.rows)+n))
        self.rows.update(dict.fromkeys(group))
        return group

    def branch(self, state, size):
        a, b = state
        z, *xs = self.objects(size+1)
        self.rows[a] = set(xs)
        self.rows[b] = {z} if size == 1 else {z, *xs}
        return z, xs

    def split(self, state, size):
        z, xs = self.branch(state, size)
        children = [self.objects(2) for _ in xs]
        self.rows[z] = {a for a, _ in children}
        for x, (a, b) in zip(xs, children, strict=True):
            self.rows[x] = self.rows[z]-{a} | {b}
        return children

    def last_two(self, state, q):
        z, xs = self.branch(state, q)
        ys, ws = self.objects(q), self.objects(q)
        self.rows[z] = set(ys)
        for x, w in zip(xs, ws, strict=True):
            self.rows[x] = set(ys) | {w}
        return list(product(ws, ys))

    def complete(self, q):
        pending = [x for x, row in self.rows.items() if row is None]
        marks = self.objects(max(3, len(pending)))
        for i, x in enumerate(pending):
            self.rows[x] = {marks[i]}
        for i, v in enumerate(marks):
            self.rows[v] = {v, marks[(i+1) % len(marks)]}
        assert max(map(len, self.rows.values())) <= q+1
        assert len(set(map(frozenset, self.rows.values()))) == len(self.rows)

    def run(self, state, ticks):
        loss = 0
        for _ in range(ticks):
            a, b = state
            by_row = defaultdict(list)
            for obj, row in self.rows.items():
                # Replace b with a everywhere, then actually count the duplicates.
                seen = frozenset((row-{b}) | {a} if b in row else row)
                loss += len(row)-len(seen)
                by_row[seen].append(obj)
            state, = [tuple(group) for group in by_row.values() if len(group) > 1]
            assert len(state) == 2
        return frozenset(state), loss


def erase(q, h):
    net = Apparatus()
    output = net.objects(2)
    level = [output]
    for _ in range(h-2):
        level = [child for p in level for child in net.split(p, q)]
    if h == 1:
        z, xs = net.branch(output, q)
        level = [(z, x) for x in xs]
    elif h >= 2:
        level = [child for p in level for child in net.last_two(p, q)]
    assert len(set(level)) == q**h
    net.complete(q)
    ticks = max(h, 2*h-2)
    for p in level:
        assert net.run(p, ticks) == (frozenset(output), h)


def codes(q, lengths):
    used = 0
    words = []
    for depth in sorted(lengths):
        n = q**depth
        if used >= q**max(lengths):
            return None
        step = q**(max(lengths)-depth)
        assert used % step == 0
        index = used//step
        words.append(tuple((index//q**j) % q for j in reversed(range(depth))))
        assert index < n
        used += step
    return words


def forest(q, examples):
    net = Apparatus()
    tests = []
    depth = max(map(max, examples))
    for lengths in examples:
        output = net.objects(2)
        words = codes(q, lengths)
        level = [(output, [w+(0,)*(depth-len(w)) for w in words], 0)]
        for _ in range(depth):
            nxt = []
            for state, suffixes, cost in level:
                groups = defaultdict(list)
                for w in suffixes:
                    groups[w[0]].append(w[1:])
                for child, group in zip(net.split(state, len(groups)), groups.values(), strict=True):
                    nxt.append((child, group, cost+(len(groups) > 1)))
            level = nxt
        assert len(level) == len(words)
        for (p, suffixes, cost), length in zip(level, sorted(lengths), strict=True):
            assert suffixes == [()] and cost <= length
            tests.append((p, frozenset(output), cost))
    net.complete(q)
    for state, target, loss in tests:
        assert net.run(state, 2*depth) == (target, loss)


def cycle_audit(m, q):
    """All four-row restrictions on m names, up to ordering the four rows."""
    rows = [x for x in range(1 << m) if x.bit_count() <= q+1]
    # For every possible identified pair, form all row classes directly.
    equality = defaultdict(list)
    for i, j in combinations(range(m), 2):
        pair = (1 << i) | (1 << j)
        groups = defaultdict(list)
        for x in rows:
            groups[x & ~pair, bool(x & pair)].append(x)
        for members in groups.values():
            for x, y in combinations(members, 2):
                equality[x, y].append(pair)
    audits = Counter()
    for four in combinations(rows, 4):
        children = defaultdict(list)
        outcomes = defaultdict(list)
        for edge in combinations(four, 2):
            for pair in equality[edge]:
                outcomes[pair].append(edge)
        for pair, edges in outcomes.items():
            if len(edges) == 1:
                lost = sum(x & pair == pair for x in four)
                children[edges[0], lost].append(pair)
        if len(children) < 4:
            continue
        for j in (1, 2, 3):  # the three undirected cyclic orders
            k, l = [i for i in (1, 2, 3) if i != j]
            order = [0, k, j, l, 0]
            options = []
            for i in range(4):
                edge = tuple(sorted((four[order[i]], four[order[i+1]])))
                free = children.get((edge, 0), [])
                branch = children.get((edge, 1), [])
                if len(free) == 1:
                    options.append(free)
                elif len(branch) == q:
                    options.append(branch)
                else:
                    break
            if len(options) < 4:
                continue
            count = sum(len(o) == q for o in options)
            assert count in (0, 2)
            # Four distinct 2-subsets with XOR zero form a simple four-cycle.
            assert any(len({a, b, c, d}) == 4 and a ^ b ^ c ^ d == 0
                       for a, b, c, d in product(*options))
            audits[count] += 1
    assert audits[0] and audits[2]
    return sum(audits.values())


if __name__ == "__main__":
    for q, height in ((2, 6), (3, 4), (4, 3)):
        for h in range(height+1):
            erase(q, h)
    forest(2, [[0], [1, 2, 3, 3], [2, 3, 3], [2]*4])
    forest(3, [[1, 1, 2, 2, 2], [1, 2, 3, 3], [2]*9])
    count = cycle_audit(5, 2)+cycle_audit(6, 3)
    print(f"Local erasure: two prefix forests, uniform trees, {count} eligible four-cycles")
