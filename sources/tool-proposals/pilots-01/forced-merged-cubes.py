"""Finite search over merged face labels of planar, vertex-spliced cubes."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random


def cube():
    return {v: [v ^ (1 << a) for a in range(3)] for v in range(8)}


def splice(graph, vertex):
    """Delete a vertex from each sphere graph and join their three ports."""
    offset = max(graph) + 1
    first = graph[vertex]
    second = [offset + (1 << a) for a in range(3)]
    result = {v: neighbors[:] for v, neighbors in graph.items() if v != vertex}
    result.update({offset + v: [offset + w for w in neighbors]
                   for v, neighbors in cube().items() if v})
    for axis, (v, w) in enumerate(zip(first, second)):
        result[v][axis] = w
        result[w][axis] = v
    return result


def face_labels(graph):
    labels = {v: [None] * 3 for v in graph}
    sizes = []
    for axis in range(3):
        count = 0
        for start in graph:
            if labels[start][axis] is not None:
                continue
            todo = [start]
            while todo:
                v = todo.pop()
                if labels[v][axis] is not None:
                    continue
                labels[v][axis] = count
                todo.extend(w for a, w in enumerate(graph[v]) if a != axis)
            count += 1
        sizes.append(count)
    return labels, sizes


def partitions(n):
    if n == 0:
        yield ()
        return
    for previous in partitions(n - 1):
        for label in range(max(previous, default=-1) + 2):
            yield previous + (label,)


def edges_of(graph):
    return [(v, w, a) for v in graph for a, w in enumerate(graph[v]) if v < w]


def candidate(labels, merges, edges):
    points = {v: tuple(merges[a][i] for a, i in enumerate(face))
              for v, face in labels.items()}
    if len(set(points.values())) != len(points):
        return
    for axis in range(3):
        lines = Counter(p[:axis] + p[axis+1:] for p in points.values())
        if set(lines.values()) != {2}:
            return
    for v, w, a in edges:
        assert [b for b in range(3) if points[v][b] != points[w][b]] == [a]
    return points


def collision_rules(points, edges):
    for (v, w, a), (s, t, b) in combinations(edges, 2):
        if a == b or {v, w} & {s, t}:
            continue
        c = 3 - a - b
        if points[v][c] == points[s][c]:
            yield (a, points[v][a], points[s][a], points[w][a],
                   b, points[s][b], points[v][b], points[t][b])


def legal_orders(points, edges):
    sizes = [len({p[a] for p in points.values()}) for a in range(3)]
    # Each order maps label to rank. Normalize the relative order of labels 0 and 1.
    assert min(sizes) >= 2  # Each axis has edges with distinct ends.
    orders = [[p for p in permutations(range(n)) if p[0] < p[1]] for n in sizes]
    rules = list(collision_rules(points, edges))
    for ranks in product(*orders):
        if any(between(ranks[a], i, j, k) and between(ranks[b], l, m, n)
               for a, i, j, k, b, l, m, n in rules):
            continue
        yield ranks


def between(rank, a, b, c):
    return rank[a] < rank[b] < rank[c] or rank[c] < rank[b] < rank[a]


def cycles_of(graph, edges):
    edge_ids = {frozenset((v, w)): i for i, (v, w, _) in enumerate(edges)}

    def walk(start, path, used):
        for w in graph[path[-1]]:
            if w == start and len(path) > 2 and path[1] < path[-1]:
                yield tuple(edge_ids[frozenset((a, b))]
                            for a, b in zip(path, path[1:] + [start]))
            elif w > start and w not in used:
                yield from walk(start, path + [w], used | {w})

    return [cycle for v in graph for cycle in walk(v, [v], {v})]


def subtract(p, q):
    return tuple(a - b for a, b in zip(p, q))


def det(p, q):
    return p[0] * q[1] - p[1] * q[0]


def diagram(points, edges, direction):
    """Return per-edge ordered crossing encounters, or None for a degeneracy."""
    dx, dy, dz = direction
    projected = {v: (dz*x - dx*z, dz*y - dy*z)
                 for v, (x, y, z) in points.items()}
    if len(set(projected.values())) != len(points):
        return
    encounters = [[] for _ in edges]
    for i, j in combinations(range(len(edges)), 2):
        v, w, _ = edges[i]
        s, t, _ = edges[j]
        if {v, w} & {s, t}:
            # Incident edges have different axes and nonparallel projections.
            continue
        u = subtract(projected[w], projected[v])
        q = subtract(projected[t], projected[s])
        delta = subtract(projected[s], projected[v])
        denominator = det(u, q)
        if not denominator:
            if det(u, delta) == 0:
                return
            continue
        x = Fraction(det(delta, q), denominator)
        y = Fraction(det(delta, u), denominator)
        if not (0 <= x <= 1 and 0 <= y <= 1):
            continue
        if x in (0, 1) or y in (0, 1):
            return
        height_i = points[v][2] + x * (points[w][2] - points[v][2])
        height_j = points[s][2] + y * (points[t][2] - points[s][2])
        assert height_i != height_j
        encounters[i].append((x, j, height_i > height_j))
        encounters[j].append((y, i, height_j > height_i))
    for visits in encounters:
        visits.sort()
        if len({x for x, _, _ in visits}) != len(visits):
            return
    return encounters


def knot_word(cycle, edges, encounters):
    members = set(cycle)
    word = []
    for i, j in zip(cycle, cycle[1:] + cycle[:1]):
        forward = edges[i][1] in edges[j][:2]
        visits = encounters[i] if forward else reversed(encounters[i])
        word.extend((tuple(sorted((i, k))), over)
                    for _, k, over in visits if k in members)
    return word


def unknot_certificate(word):
    # Consecutive visits to the same crossing bound a Reidemeister I loop.
    while word:
        for i, (crossing, _) in enumerate(word):
            j = (i + 1) % len(word)
            if word[j][0] == crossing:
                word = [visit for k, visit in enumerate(word) if k not in (i, j)]
                break
        else:
            break
    # A one-component knot diagram with at most two crossings is trivial.
    if len(word) <= 4:
        return True
    # A descending diagram sees each crossing from above on its first visit.
    for orientation in (word, word[::-1]):
        for i in range(len(word)):
            seen = set()
            for crossing, over in orientation[i:] + orientation[:i]:
                if crossing not in seen and not over:
                    break
                seen.add(crossing)
            else:
                return True
    return False


def fox_three_coloring(word):
    """A nonconstant solution certifies a nontrivial knot."""
    count = len(word) // 2
    if count < 3:
        return False
    over_arcs = {}
    under_arcs = {}
    arc = 0
    for crossing, over in word:
        if over:
            over_arcs[crossing] = arc
        else:
            next_arc = (arc + 1) % count
            under_arcs[crossing] = arc, next_arc
            arc = next_arc
    basis = {}
    for crossing, (incoming, outgoing) in under_arcs.items():
        row = [0] * count
        for index in (incoming, outgoing, over_arcs[crossing]):
            row[index] += 1  # -2 is 1 modulo 3.
        for column in range(count):
            coefficient = row[column] % 3
            if not coefficient:
                continue
            if column not in basis:
                basis[column] = [(coefficient * value) % 3 for value in row]
                break
            row = [(left - coefficient * right) % 3
                   for left, right in zip(row, basis[column])]
    return count - len(basis) > 1


def classify(points, ranks, edges, cycles):
    placed = {v: tuple(ranks[a][p[a]] for a in range(3)) for v, p in points.items()}
    remaining = cycles
    knotted = []
    directions = [(7, 11, 17), (13, 23, -31), (3, -5, 13), (-5, 7, 11),
                  (29, -13, 17), (-11, 31, 19), (23, 7, 41), (-19, -7, 23)]
    rng = Random(729)
    directions.extend((rng.choice((-1, 1)) * rng.randrange(3, 64),
                       rng.choice((-1, 1)) * rng.randrange(3, 64),
                       rng.randrange(3, 64)) for _ in range(64))
    for direction in directions:
        encounters = diagram(placed, edges, direction)
        if encounters is None:
            continue
        unresolved = []
        for cycle in remaining:
            word = knot_word(cycle, edges, encounters)
            if unknot_certificate(word):
                continue
            if fox_three_coloring(word):
                knotted.append((cycle, direction, word))
            else:
                unresolved.append(cycle)
        remaining = unresolved
        if not remaining:
            break
    return len(remaining), knotted


def bipartition(graph):
    start = next(iter(graph))
    signs = {start: 1}
    todo = [start]
    while todo:
        v = todo.pop()
        for w in graph[v]:
            if w in signs:
                assert signs[w] == -signs[v]
            else:
                signs[w] = -signs[v]
                todo.append(w)
    assert len(signs) == len(graph)
    return signs


def run(vertices, target=None):
    graph = cube()
    for v in vertices:
        graph = splice(graph, v)
    bipartition(graph)
    labels, sizes = face_labels(graph)
    edges = edges_of(graph)
    cycles = cycles_of(graph, edges)
    summary = Counter()
    patterns = [target] if target else product(*(list(partitions(n)) for n in sizes))
    for merges in patterns:
        if all(len(set(p)) == len(p) for p in merges):
            continue
        points = candidate(labels, merges, edges)
        if points is None:
            continue
        summary['valid'] += 1
        orders = list(legal_orders(points, edges))
        results = [classify(points, order, edges, cycles) for order in orders]
        classification = Counter('knotted cycle' if knots else
                                 'unresolved' if unresolved else 'all cycles unknotted'
                                 for unresolved, knots in results)
        summary['legal patterns'] += bool(orders)
        summary['legal orders'] += len(orders)
        summary.update(classification)
        print(' ', merges, dict(classification), flush=True)
        for order, (unresolved, knots) in zip(orders, results):
            if unresolved and not knots:
                print('   unresolved rank map:', order, 'cycles:', unresolved)
            if knots:
                cycle, direction, word = knots[0]
                print('   first knot witness:', order, direction,
                      [edges[i][:2] for i in cycle], word)
    print(vertices, sizes, len(cycles), dict(summary))
    return summary


if __name__ == '__main__':
    assert fox_three_coloring([(i % 3, i % 2 == 0) for i in range(6)])
    assert not fox_three_coloring([(0, True), (0, False)])
    cases = [((0,), None, 0, 0),
             ((0, 1), None, 0, 0),
             ((0, 3), None, 1, 24),
             ((0, 7), None, 3, 69),
             ((0, 7, 15), ((0, 1, 2, 2, 0), tuple(range(5)), tuple(range(5))), 1, 50)]
    for vertices, target, valid, legal in cases:
        summary = run(vertices, target)
        assert summary['valid'] == valid
        assert summary['legal orders'] == summary['all cycles unknotted'] == legal
