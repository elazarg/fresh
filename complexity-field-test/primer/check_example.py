"""Compare the conventional Euler summary with independently computed response rows."""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement

ARCS = ((0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (2, 0))


def profiles(length):
    for ids in combinations_with_replacement(range(len(ARCS)), length):
        yield tuple(ids.count(i) for i in range(len(ARCS)))


def conventional(counts):
    balance = [0, 0, 0]
    components = [{v} for v in range(3)
                  if any(count and v in arc for arc, count in zip(ARCS, counts))]
    for (u, v), count in zip(ARCS, counts):
        if count:
            balance[u] += count
            balance[v] -= count
            left = next(group for group in components if u in group)
            right = next(group for group in components if v in group)
            if left != right:
                left.update(right)
                components.remove(right)
    return tuple(balance), frozenset(map(frozenset, components))


@cache
def tour_exists(counts):
    """Construct a walk, check closure, and recount its arcs."""
    adj = [[], [], []]
    for (u, v), count in zip(ARCS, counts):
        adj[u].extend([v] * count)
    start = next((v for v in range(3) if adj[v]), None)
    if start is None:
        return False
    walk, pending = [], [start]
    while pending:
        v = pending[-1]
        if adj[v]:
            pending.append(adj[v].pop())
        else:
            walk.append(pending.pop())
    walk.reverse()
    return (walk[0] == walk[-1]
            and Counter(zip(walk, walk[1:])) == Counter(dict(zip(ARCS, counts))))


def compare(past, future):
    # Insertion order cannot change the graph. Each word has one of these profiles.
    suffixes = list(profiles(future))
    conventional_states, responses = set(), set()
    for prefix in profiles(past):
        conventional_states.add(conventional(prefix))
        responses.add(bytes(tour_exists(tuple(a + b for a, b in zip(prefix, suffix)))
                            for suffix in suffixes))
    return len(conventional_states), len(responses)


if __name__ == "__main__":
    for t, expected in [(3, (32, 18)), (6, (95, 24)), (12, (302, 24))]:
        actual = compare(t, 3)
        assert actual == expected
        print(f"{t} arrivals, 3 left: {actual[0]} conventional states, {actual[1]} response rows")
