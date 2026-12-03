"""Find shortest directed walks distinguishing HK update words. Python 3."""

from bisect import bisect_left
from collections import deque
from itertools import combinations, product


def shortest_witness(out, left, right):
    """Return a directed walk whose reverse occurs in exactly one input, or None."""
    starts = (len(left), len(right))
    positions = []
    for word in (left, right):
        by_vertex = [[] for _ in out]
        for i, vertex in enumerate(word):
            by_vertex[vertex].append(i)
        positions.append(by_vertex)

    def previous(indices, limit):
        pos = bisect_left(indices, limit)
        return indices[pos - 1] if pos else -1

    queue = deque([starts])
    parent = {starts: None}
    while queue:
        state = queue.popleft()
        i, j = state
        choices = range(len(out)) if state == starts else out[left[i]]
        for vertex in choices:
            a = previous(positions[0][vertex], i)
            b = previous(positions[1][vertex], j)
            if (a < 0) != (b < 0):
                walk = [vertex]
                while parent[state] is not None:
                    walk.append(left[state[0]])
                    state = parent[state]
                return tuple(reversed(walk))
            if a >= 0 and (a, b) not in parent:
                parent[a, b] = state
                queue.append((a, b))
    return None


def walk_set(out, word):
    """Independent, exhaustive subsequence definition on a short word."""
    result = set()
    for length in range(1, len(word) + 1):
        for subsequence in combinations(reversed(word), length):
            if all(b in out[a] for a, b in zip(subsequence, subsequence[1:])):
                result.add(subsequence)
    return frozenset(result)


def normal_trace(out, word):
    """Apply Aragona–D'Andrea cancellations, then record dependent-letter orders."""
    chars = list(word)
    while True:
        last = {}
        for j, vertex in enumerate(chars):
            if vertex in last:
                i = last[vertex]
                middle = chars[i + 1:j]
                if not any(v in out[vertex] for v in middle):
                    del chars[j]
                    break
                if not any(vertex in out[v] for v in middle):
                    del chars[i]
                    break
            last[vertex] = j
        else:
            break
    counts = tuple(chars.count(v) for v in range(len(out)))
    edge_orders = tuple(tuple(x for x in chars if x == a or x == b)
                        for a, targets in enumerate(out) for b in targets)
    return counts, edge_orders


def check_graph(out, max_length):
    by_walks, by_trace = {}, {}
    previous_word, previous_walks = (), frozenset()
    count = 0
    for length in range(max_length + 1):
        for word in product(range(len(out)), repeat=length):
            walks = walk_set(out, word)
            trace = normal_trace(out, word)
            assert by_walks.setdefault(walks, trace) == trace
            assert by_trace.setdefault(trace, walks) == walks
            witness = shortest_witness(out, previous_word, word)
            difference = previous_walks ^ walks
            if difference:
                assert witness in difference and len(witness) == min(map(len, difference))
            else:
                assert witness is None
            previous_word, previous_walks = word, walks
            count += 1
    return count


if __name__ == "__main__":
    checked = 0
    for orientations in product((-1, 0, 1), repeat=3):
        graph = [set() for _ in range(3)]
        for (a, b), direction in zip(combinations(range(3), 2), orientations):
            if direction == 1:
                graph[a].add(b)
            if direction == -1:
                graph[b].add(a)
        checked += check_graph(graph, 5)
    branching_cycle = [{1, 3}, {2}, {0}, {2}]
    checked += check_graph(branching_cycle, 6)
    print(f"Walk sets and normal traces agree on {checked} graph/word cases.")
    triangle = [{1}, {2}, {0}]
    sweep = (2, 1, 0)
    for k in (1, 2, 5, 20):
        witness = shortest_witness(triangle, sweep * k, sweep * (k + 1))
        assert len(witness) == 3 * (k - 1) + 2
        print(f"{k} vs {k+1} sweeps: shortest distinguishing walk has {len(witness)} vertices")
