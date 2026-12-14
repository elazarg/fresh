"""Simultaneous monitoring bounds. Inputs are the minimized automaton and its live states."""
from collections import defaultdict, deque


def delay_analysis(rows, final, live, reach, component):
    # In the synchronous square, mark pairs admitting a common word which
    # shows different answers somewhere and ends in (p,p), for each fixed p.
    reverse = defaultdict(list)
    for i in live:
        for j in live:
            for x, y in zip(rows[i], rows[j]):
                reverse[x, y].append((i, j))
    edges = defaultdict(dict)
    for q in live:
        for p in rows[q]:
            if component[q] != component[p]:
                edges[component[q]][component[p]] = 0
    project = defaultdict(set)
    for p in live:
        todo = [(p, p, False)]
        seen = set(todo)
        while todo:
            i, j, diff = todo.pop()
            if j == p:
                project[i].add(p)
            if diff and j == p:
                assert component[i] != component[p]  # requires no forward collisions
                edges[component[i]][component[p]] = 1
            for x, y in reverse[i, j]:
                v = (x, y, diff or ((x in final) != (y in final)))
                if v not in seen:
                    todo.append(v)
                    seen.add(v)
    height = {}
    for c in sorted({component[i] for i in live}, key=lambda i: len(reach[i] | {i})):
        height[c] = max((height[t]+cost for t, cost in edges[c].items()), default=0)
    return max(height.values()), project


def separable(rows, final, component, vertices, project=None):
    """Place–Zeitoun, Theorem 8 for two final sets from each common start."""
    # Positive labels 1,...,l. Negative labels are their formal inverses.
    out = defaultdict(lambda: defaultdict(list))
    inc = defaultdict(lambda: defaultdict(list))
    def add(i, a, j):
        out[i][a].append(j)
        inc[j][a].append(i)
        if component[i] == component[j]:
            out[j][-a].append(i)
            inc[i][-a].append(j)

    extra = len(rows[0])
    for i in vertices:
        for a, j in enumerate(rows[i], 1):
            if j not in vertices:
                continue
            if project is None or component[i] == component[j]:
                add(i, a, j)
                continue
            # An announced crossing is possible at the true edge, or on
            # an internal edge with both ends consistent with the sketch.
            extra += 1
            add(i, extra, j)
            for u in project[i] & vertices:
                v = rows[u][a-1]
                if v in vertices and v in project[j] and component[u] == component[v]:
                    add(u, extra, v)

    # Epsilon paths are closed under concatenation and inverse wrapping.
    eps = defaultdict(set)
    prev = defaultdict(set)
    todo = deque((i, i) for i in vertices)
    while todo:
        i, j = todo.popleft()
        if j in eps[i]:
            continue
        eps[i].add(j)
        prev[j].add(i)
        todo.extend((h, j) for h in prev[i] if j not in eps[h])
        todo.extend((i, h) for h in eps[j] if h not in eps[i])
        for a, tails in inc[i].items():
            todo.extend((x, y) for x in tails for y in out[j].get(-a, ()) if y not in eps[x])

    # Explore the synchronized product with independent epsilon moves.
    todo = deque((i, i) for i in vertices)
    seen = set()
    while todo:
        i, j = todo.popleft()
        if (i, j) in seen:
            continue
        if (i in final) != (j in final):
            return False
        seen.add((i, j))
        todo.extend((h, j) for h in eps[i])
        todo.extend((i, h) for h in eps[j])
        for a, tails in out[i].items():
            todo.extend((x, y) for x in tails for y in out[j].get(a, ()))
    return True


def group_height(rows, final, live, reach, component, project=None):
    """Smallest nonincreasing height whose level sets pass group separation."""
    levels = {}
    for c in sorted({component[i] for i in live}, key=lambda i: len(reach[i] | {i})):
        current = {i for i in live if component[i] == c}
        later = reach[c] - current
        h = max((levels[i] for i in later), default=0)
        layer = current | {i for i in later if levels[i] == h}
        if not separable(rows, final, component, layer, project):
            h += 1
        for i in current:
            levels[i] = h
    return max(levels.values())


def closing_fork(rows, final, live):
    """ER118 with an idle, two-letter launches and a one-letter failure."""
    letters = range(len(rows[0]))
    idle = next((a for a in letters if all(rows[i][a] == i for i in live)), None)
    if idle is None:
        return None
    for start in sorted(live):
        for close in letters:
            arms = defaultdict(list)
            for opener, mid in enumerate(rows[start]):
                end = rows[mid][close]
                steady = rows[end][opener]
                if rows[steady][close] == end:
                    arms[steady in final].append((opener, end))
            for x, p in arms[False]:
                for y, q in arms[True]:
                    if p == q or (p in final) != (q in final):
                        continue
                    for v in letters:
                        s, t = rows[p][v], rows[q][v]
                        if (rows[s][v] == s and rows[t][v] == t
                                and (s in final) == (t in final) != (p in final)):
                            return dict(start=start, idle=idle, openers=[x, y], close=close,
                                        endpoints=[p, q], failure=v)
    return None
