"""Verify one connected signed xyz embedding and a nontrivial knot in it."""

from collections import defaultdict
from itertools import combinations, product


def vertices():
    marks = {}
    for i in range(5):
        for j in (i, (i + 2) % 5):
            for sx, sy in product((1, -1), repeat=2):
                levels = (10 - 2*i + (sx < 0), 20 + 2*j + (sy < 0))
                for high, z in enumerate(levels):
                    p = (sx*(j+1), sy*(i+1), z)
                    assert p not in marks
                    marks[p] = (-1)**((j != i) + high + (sx < 0) + (sy < 0))
    return marks


def verify_graph(marks):
    edges = set()
    graph = defaultdict(set)
    for axis in range(3):
        lines = defaultdict(list)
        for p in marks:
            lines[p[:axis] + p[axis+1:]].append(p)
        for endpoints in lines.values():
            assert len(endpoints) == 2
            p, q = sorted(endpoints)
            assert marks[p] == -marks[q]
            edges.add((p, q))
            graph[p].add(q)
            graph[q].add(p)

    def overlap(e, f, axis):
        a, b = sorted(p[axis] for p in e)
        c, d = sorted(p[axis] for p in f)
        return max(a, c) <= min(b, d)

    for e, f in combinations(edges, 2):
        if not set(e) & set(f):
            assert not all(overlap(e, f, axis) for axis in range(3))
        # Two distinct edges sharing a vertex use distinct axes.
    assert all(len(neighbors) == 3 for neighbors in graph.values())
    queue = [next(iter(marks))]
    seen = set(queue)
    for v in queue:
        new = graph[v] - seen
        seen.update(new)
        queue.extend(new)
    assert seen == set(marks)
    return edges, graph


def between(a, b):
    step = 1 if b > a else -1
    return range(a + step, b, step)


def verify_knot(graph):
    positive = {p for p in graph if p[0] > 0 and p[1] > 0}
    walk = []
    i = 0
    for _ in range(5):
        j = (i + 2) % 5
        walk.extend([(i+1, i+1, 10-2*i), (j+1, i+1, 10-2*i),
                     (j+1, i+1, 20+2*j), (j+1, j+1, 20+2*j)])
        i = j
    assert set(walk) == positive and len(walk) == len(positive)
    assert all(b in graph[a] for a, b in zip(walk, walk[1:]+walk[:1]))
    crossings = sorted((j, i) for i, j in product(range(5), repeat=2)
                       if j in between(i, (i+2) % 5) and i in between((j-2) % 5, j))
    i = 0
    sequence = []
    for _ in range(5):
        j = (i + 2) % 5
        sequence.extend((crossings.index((k, i)), 'u') for k in between(i, j)
                        if (k, i) in crossings)
        sequence.extend((crossings.index((j, k)), 'o') for k in between(i, j)
                        if (j, k) in crossings)
        i = j
    assert len(crossings) == 3 and len(sequence) == 6

    # A Fox coloring puts a color on each arc between consecutive
    # undercrossings, with 2*over = incoming+outgoing mod 3.
    start = next(i for i, (_, kind) in enumerate(sequence) if kind == 'u')
    sequence = sequence[start+1:] + sequence[:start+1]
    over = {}
    under = {}
    arc = 0
    for crossing, kind in sequence:
        if kind == 'o':
            over[crossing] = arc
        else:
            under[crossing] = (arc, (arc+1) % 3)
            arc += 1
    assert all((2*over[k] - sum(under[k])) % 3 == 0 for k in range(3))
    assert all(over[k] not in under[k] for k in range(3))
    return len(crossings)


def main():
    marks = vertices()
    edges, graph = verify_graph(marks)
    crossings = verify_knot(graph)
    print(f'{len(marks)} points, {len(edges)} segments, connected and balanced.')
    print(f'A cycle has a {crossings}-crossing projection with a nonconstant Fox 3-coloring.')


if __name__ == '__main__':
    main()
