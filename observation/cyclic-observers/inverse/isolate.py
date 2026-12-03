"""Verify optimal-length isolation for named directed walks in small graphs."""

from itertools import combinations, product


def walk_set(out, word):
    """Enumerate the directed walks that are subsequences of the reversed word."""
    walks = set()
    for vertex in reversed(word):
        extensions = {
            walk + (vertex,) for walk in walks if vertex in out[walk[-1]]
        }
        walks.add((vertex,))
        walks.update(extensions)
    return walks


def isolation_pair(walk):
    """Return chronological input words whose walk sets differ exactly on walk."""
    if len(walk) == 1:
        return (), walk
    a, b = walk[-2:]
    without, with_walk = (a, b), (b, a)
    for a, b in reversed(tuple(zip(walk[:-2], walk[1:-1]))):
        without += (a, b)
        with_walk += (a, b)
    return without, with_walk


def graphs():
    edges = tuple(combinations(range(3), 2))
    for directions in product((-1, 0, 1), repeat=len(edges)):
        out = [set() for _ in range(3)]
        for (a, b), direction in zip(edges, directions):
            if direction == 1:
                out[a].add(b)
            elif direction == -1:
                out[b].add(a)
        yield out
    yield [{1, 3}, {2}, {0}, {2}]
    yield [{1, 2, 3}, {2, 3}, {3}, set()]
    yield [{1, 2}, {2, 3}, {3, 4}, {4, 0}, {0, 1}]


def main():
    count = 0
    for out in graphs():
        walks = [(vertex,) for vertex in range(len(out))]
        for length in range(1, 9):
            for walk in walks:
                without, with_walk = isolation_pair(walk)
                absent, present = walk_set(out, without), walk_set(out, with_walk)
                assert present - absent == {walk} and not absent - present
                assert max(len(without), len(with_walk)) == max(length, 2 * length - 2)
                count += 1
            walks = [walk + (v,) for walk in walks for v in out[walk[-1]]]
    print(f"Verified exact isolation for {count} walks.")


if __name__ == "__main__":
    main()
