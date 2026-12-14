"""Deterministic group and observer decoders for FC51 and FC53.

Names are integers 0,...,n-1. learn_groups sees only degrees and a
matching-size oracle. learn_observers sees n and the live-count oracle.
No oracle is needed to plan the detecting matrix or the short code.
"""
from collections import defaultdict
from functools import cache
from itertools import combinations, product


def edge(a, b):
    return (a, b) if a < b else (b, a)


def colors(names, d):
    """Colorings with pairwise agreement <= 1/(4d^2)."""
    n = len(names)
    palette = 8*d*d
    if n <= palette:
        return [{x: i for i, x in enumerate(names)}]
    weights = [[1]*i for i in range(n)]
    result = []
    largest = 1  # A maximum from an earlier round still constrains the code.
    for t in range(1, 4*palette*(n-1).bit_length()+1):
        coloring = []
        for row in weights:
            cost = [0]*palette
            for c, w in zip(coloring, row, strict=True):
                cost[c] += w
            choice = cost.index(min(cost))
            for j, c in enumerate(coloring):
                if c == choice:
                    row[j] *= 2
                    largest = max(largest, row[j])
            coloring.append(choice)
        result.append(dict(zip(names, coloring, strict=True)))
        if largest <= 1 << (t//(4*d*d)):
            return result
    raise AssertionError("pair weight bound failed")


def parts(names, label):
    result = defaultdict(set)
    for a in names:
        result[label[a]].add(a)
    return list(result.values())


@cache
def design(size, d):
    """Rows and decoding data of a detecting matrix, stored as bit masks."""
    r = 1
    while True:
        slots = []
        for group in range(1, 1 << r):
            power = 1
            while power <= 1 << (group.bit_count()-1):
                slots.append((group, power))
                power *= d+1
        if len(slots) >= size:
            break
        r += 1
    rows = [0]*(1 << r)
    digits = defaultdict(list)
    for i, (group, power) in enumerate(slots[:size]):
        patterns = [p for p in range(group+1)
                    if p & group == p and (group ^ p).bit_count() % 2 == 0]
        selected = set(patterns[:power])
        support = []
        for mask in range(1 << r):
            if mask & group in selected:
                rows[mask] |= 1 << i
                support.append(mask)
        digits[group].append((i, support))
    # Descending numeric order visits every strict superset first.
    return rows, sorted(digits.items(), reverse=True)


def weigh(names, d, ask):
    """Recover entries between zero and d from sums on chosen subsets."""
    rows, digits = design(len(names), d)
    values = [ask({x for i, x in enumerate(names) if row >> i & 1}) if row else 0
              for row in rows]
    recovered = {}
    for group, positions in digits:
        mask = group
        coeff = 0
        while True:
            coeff += (-1)**((group ^ mask).bit_count()) * values[mask]
            if mask == 0:
                break
            mask = (mask-1) & group
        for i, support in positions:
            coeff, value = divmod(coeff, d+1)
            recovered[names[i]] = value
            for mask in support:
                values[mask] -= value
        assert coeff == 0
    assert not any(values)
    return recovered


def learn_groups(degrees, score):
    """Return a dictionary of nonzero group edge multiplicities."""
    n = len(degrees)
    d = max(degrees, default=0)
    if not d:
        return {}
    assert n >= 8
    left = dict(enumerate(degrees))
    result = {}

    @cache
    def read(subset):
        assert len(subset) <= n-4
        return score(subset) if len(subset) > 1 else 0

    def h(names):
        return read(frozenset(names))

    while left:
        # Zero residual degree already certifies the absence of edges.
        left = {x: deg for x, deg in left.items() if deg}
        if not left:
            break
        names = sorted(left)
        code = colors(names, d)
        classes = []
        for x in names:
            for group in classes:
                if len(group) < n//4 and h(group | {x}) == 0:
                    group.add(x)
                    break
            else:
                classes.append({x})
        # At most d+1 non-full classes: a new class needs a witness of
        # adjacency in each earlier class that is still non-full.
        def weight(groups):
            return sum(h(a | b) for a, b in combinations(groups, 2))

        best = weight(classes)
        chosen = classes
        for label in code:
            # A measured certificate suffices even before the full list.
            if sum(left.values())-2*best <= len(names)//2:
                break
            candidate = [p for group in classes for p in parts(group, label)]
            value = weight(candidate)
            if value > best:
                best, chosen = value, candidate
        good = {a for group in chosen for a in group
                if sum(h({a} | b) for b in chosen if b is not group) == left[a]}
        assert 2*len(good) >= len(names)
        found = {}
        for group in chosen:
            sources = group & good
            if not sources:
                continue
            pools = {frozenset(p) for label in code for p in parts(sources, label)}
            for target in chosen:
                if target is group:
                    continue
                possible = {b: sources.copy() for b in target}
                for pool in sorted(pools, key=sorted):
                    readings = weigh(sorted(target), d, lambda y: h(pool | y))
                    for b, value in readings.items():
                        if not value:
                            possible[b].difference_update(pool)
                for b, neighbors in possible.items():
                    for a in neighbors:
                        w = h({a, b})
                        assert w
                        found[edge(a, b)] = w
        for (a, b), w in found.items():
            left[a] -= w
            left[b] -= w
        assert all(left[a] == 0 for a in good)
        result.update(found)
    return result


def orient(n, weights, h):
    """FC44–45. Use triples and reciprocal paths, then solve XOR constraints."""
    single = [set() for _ in range(n)]
    double = [set() for _ in range(n)]
    relation = {}
    for (x, y), mult in weights.items():
        neighbors = single if mult == 1 else double
        neighbors[x].add(y)
        neighbors[y].add(x)
        if mult == 1:
            relation[x, y] = []

    def constrain(x, a, y, b, different):
        # Boolean for each single edge records whether its smaller end emits.
        i, j = edge(x, a), edge(y, b)
        parity = different ^ (x > a) ^ (y > b)
        relation[i].append((j, parity))
        relation[j].append((i, parity))

    for x, neighbors in enumerate(single):
        if not neighbors:
            continue
        first, *rest = sorted(neighbors)
        if len(neighbors) == 2:
            constrain(x, first, x, rest[0], True)
            continue
        # Try every local orientation, fixing the first edge outwards.
        pairs = list(combinations(sorted(neighbors), 2))
        table = {p: h({x, *p}) for p in pairs}
        inner = [p for p in pairs if weights.get(p) == 1]
        solutions = set()
        for other in rest:
            out = {first, other}
            for bits in product((0, 1), repeat=len(inner)):
                directed = {p if val else p[::-1] for p, val in zip(inner, bits, strict=True)}
                directed.update((x, a) if a in out else (a, x) for a in neighbors)
                if any(max(sum(i == a for i, _ in directed),
                           sum(j == a for _, j in directed)) + len(double[a]) > 2
                       for a in neighbors):
                    continue
                for a, b in pairs:
                    if (a, b) in inner:
                        cycle = ((a in out and b not in out and (a, b) in directed)
                                 or (b in out and a not in out and (b, a) in directed))
                        score = 2 + cycle
                    else:
                        score = 1 + (b in double[a]) + ((a in out) != (b in out))
                    if score != table[a, b]:
                        break
                else:
                    solutions.add(other)
        other, = solutions
        for a in rest:
            constrain(x, first, x, a, a != other)

    def connected(start):
        seen, todo = {start}, [start]
        while todo:
            a = todo.pop()
            for b in single[a]-seen:
                seen.add(b)
                todo.append(b)
        return seen

    for x in range(n):
        if len(single[x]) != 2:
            continue
        y, = double[x]
        path = [x, y]
        while not single[y]:
            y, = double[y]-{path[-2]}
            path.append(y)
        if x >= y or y in connected(x) or len(path)+2 > n-4:
            continue
        a, b = next((a, b) for a in single[x] for b in single[y] if edge(a, b) not in weights)
        same_string = h({*path, a, b}) == 2*(len(path)//2)+1
        constrain(x, a, y, b, ((len(path)-1) % 2) ^ (not same_string))

    directions = {}
    if relation:
        start = min(relation)
        directions[start] = True
        todo = [start]
        while todo:
            a = todo.pop()
            for b, flip in relation[a]:
                direction = directions[a] ^ flip
                if b in directions:
                    assert directions[b] == direction
                else:
                    directions[b] = direction
                    todo.append(b)
        assert len(directions) == len(relation)
    arcs = {(a, b) for a in range(n) for b in double[a]}
    arcs.update(key if val else key[::-1] for key, val in directions.items())
    return arcs


def learn_observers(n, live_count):
    """The only access to the hidden word is via counts on live sets."""
    universe = frozenset(range(n))

    @cache
    def score(deleted):
        assert len(deleted) <= n-4
        return live_count(universe-deleted) + 2*len(deleted) - n

    graph = learn_groups([4]*n, score)
    return orient(n, graph, lambda group: score(frozenset(group)))
