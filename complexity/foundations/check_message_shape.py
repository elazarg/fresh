"""FC49 and FC64. Check cycles, then bound every four-syndrome cell at k=3."""
from itertools import combinations

SIX = [1, 2, 4, 3, 5, 6]
CYCLE = [
    0, 1, 9, 11, 10, 2, 34, 50, 51, 55, 23, 21, 17, 49, 57, 41,
    45, 44, 36, 38, 39, 47, 15, 31, 30, 26, 58, 56, 60, 28, 20, 4,
]


def syndromes(cols):
    ans = [0]
    for c in cols:
        ans += [s ^ c for s in ans]
    return ans


def check_cycle(cols, cycle):
    labels = syndromes(cols)
    assert set(cycle) == {x for x, s in enumerate(labels) if s.bit_count() <= 1}
    assert len(cycle) == len(set(cycle))
    moves = [x ^ y for x, y in zip(cycle, cycle[1:] + cycle[:1])]
    assert set(moves) == {1 << j for j in range(len(cols))}
    assert {x ^ 7 for x in cycle} == set(range(len(labels))) - set(cycle)


def duplicate(cols, cycle, i):
    bit = 1 << i
    j = next(j for j, x in enumerate(cycle) if x ^ cycle[j-1] == bit)
    path = cycle[j:] + cycle[:j]
    # The other sheet in actual coordinates flips both the old and new bits.
    return cols+[cols[i]], path+[x ^ bit ^ (1 << len(cols)) for x in path]


def one_bit():
    cols, cycle = SIX, CYCLE
    check_cycle(cols, cycle)
    for i in range(6):
        cols, cycle = duplicate(cols, cycle, i)
        check_cycle(cols, cycle)
    for t in range(1, 20):
        all_seven = (SIX+[7])*t
        weights = [sum((v & c).bit_count() % 2 for c in all_seven) for v in range(1, 8)]
        assert set(weights) == {4*t}
        if t >= 3:
            assert 2**(4*t-1)-1 > (7*t-1)*(2**t-1) + 77*t + 1
    print("Majority cycles through 12 buttons and the seven-column parity weights passed")


def components(adj):
    todo = set(adj)
    while todo:
        group = {todo.pop()}
        stack = list(group)
        while stack:
            for v in adj[stack.pop()]:
                if v in todo:
                    todo.remove(v)
                    group.add(v)
                    stack.append(v)
        yield group


def spanning_path(adj, group):
    def search(x, rest):
        return not rest or any(search(y, rest-{y}) for y in adj[x] & rest)
    return any(search(x, group-{x}) for x in group)


def test_cells(cols, minimum, linear):
    labels = syndromes(cols)
    fibers = [{x for x, v in enumerate(labels) if v == s} for s in range(64)]
    assert all(len(f) == 8 for f in fibers)
    assert min(x.bit_count() for x in fibers[0] if x) == 3
    single = [1 << i for i in range(9)]
    double = [u ^ v for u, v in combinations(single, 2)]
    adj = [{x ^ e for e in single} for x in range(512)]
    adj2 = [nb | {x ^ e for e in double} for x, nb in enumerate(adj)]
    best, plane, tightened, total = 1000, 1000, 0, 0
    for a, b, c in combinations(range(1, 64), 3):
        # Translation preserves distances. Enumerate one representative per orbit.
        cell = (0, a, b, c)
        if any(tuple(sorted(i ^ j for i in cell)) < cell for j in cell):
            continue
        total += 1
        vs = set.union(*(fibers[i] for i in cell))
        edges = {v: adj[v] & vs for v in vs}
        groups = list(components(edges))
        near = list(components({v: adj2[v] & vs for v in vs}))
        lower = 31 + len(groups)-1 + len(near)-1
        if lower < minimum:
            assert all(len(g) <= 8 for g in groups)
            lower += sum(not spanning_path(edges, g) for g in groups)
            tightened += 1
        best = min(best, lower)
        if a ^ b == c:
            plane = min(plane, lower)
    assert (best, plane) == (minimum, linear)
    print(total, "cell orbits, lower bounds", best, plane, "path refinements", tightened)


def upper(cols, vectors, cost):
    path = [0]
    for v in vectors:
        path += [v ^ x for x in path[::-1]]
    labels = syndromes(cols)
    cell = {labels[x] for x in path}
    assert len(cell) == 4 and set(path) == {i for i, v in enumerate(labels) if v in cell}
    assert sum((x ^ y).bit_count() for x, y in zip(path, path[1:])) == cost


if __name__ == "__main__":
    one_bit()
    a = SIX + [8, 16, 32]
    b = [i << j for j in (0, 2, 4) for i in (1, 2, 3)]
    test_cells(a, 31, 34)
    test_cells(b, 37, 37)
    upper(a, [1, 2, 8, 4+16, 4+32], 34)
    upper(b, [1, 2, 4, 7 << 3, 7 << 6], 37)
