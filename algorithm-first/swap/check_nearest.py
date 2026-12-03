"""Fixed-port path Fredkin search and exact tests of the one-branch routing construction."""

from itertools import product


def exchange(word, i, j, pair):
    word = list(word)
    if {word[i], word[j]} == set(pair):
        word[i], word[j] = word[j], word[i]
    return tuple(word)


def path_fredkin():
    words = list(product(range(3), repeat=4))
    index = {w: i for i, w in enumerate(words)}
    operators = {}
    for i in range(3):
        for b in (1, 2):
            table = bytearray(range(256))
            for w in words:
                table[index[w]] = index[exchange(w, i, i + 1, (0, b))]
            operators[i, b] = bytes(table)
    source = bytes(index[w + (2,)] for w in product(range(2), repeat=3))
    target = bytes(index[((y, x, z) if z else (x, y, z)) + (2,)]
                   for x, y, z in product(range(2), repeat=3))
    a, s, t = (2, 2), (1, 1), (0, 1)
    tested = source
    for gate in (a, s, t, s, t, s, a):
        tested = tested.translate(operators[gate])
    assert tested == target
    frontier = {source}
    visited = set(frontier)
    for distance in range(1, 8):
        frontier = {state.translate(tab) for state in frontier for tab in operators.values()} - visited
        if target in frontier:
            assert distance == 7
            return distance, len(visited)
        visited.update(frontier)
    raise AssertionError("No witness at the expected depth")


def pack(sites):
    """Move indexed live slots, in order, to the leftmost slots of the spine."""
    return [(j, j - 1) for i, p in enumerate(sites) for j in range(p, i, -1)]


def transfer(word, i, j, alphabet):
    assert word[i] == 0 or word[j] == 0
    for b in range(1, alphabet):
        word = exchange(word, i, j, (0, b))
    return word


def check_routing(registers=4, alphabet=4):
    # Vertices 0,...,2n-2 form the spine. The final vertex is joined to its center.
    center = registers - 1
    leaf = 2 * registers - 1
    left, right = center - 1, center + 1
    claw = [(left, center), (center, leaf), (right, center),
            (center, left), (leaf, center), (center, right)]
    initialized = [2 * i for i in range(registers)]
    cases = 0
    for k in range(registers - 1):
        staged = list(range(k)) + [left, right] + list(range(right + 1, right + registers - k - 1))
        stage = pack(initialized) + list(reversed(pack(staged)))
        for data in product(range(alphabet), repeat=registers):
            word = [0] * (leaf + 1)
            for site, x in zip(initialized, data):
                word[site] = x
            word = tuple(word)
            for op in [None, *range(1, alphabet)]:
                route = word
                for i, j in stage:
                    route = transfer(route, i, j, alphabet)
                if op is None:
                    for i, j in claw:
                        route = transfer(route, i, j, alphabet)
                    swapped = True
                else:
                    route = transfer(route, left, center, alphabet)
                    route = exchange(route, center, right, (0, op))
                    route = transfer(route, center, left, alphabet)
                    swapped = set(data[k:k + 2]) == {0, op}
                for i, j in reversed(stage):
                    route = transfer(route, i, j, alphabet)
                expected = list(word)
                i, j = initialized[k:k + 2]
                if swapped:
                    expected[i], expected[j] = expected[j], expected[i]
                assert route == tuple(expected)
                cases += 1
    return cases


if __name__ == "__main__":
    d, states = path_fredkin()
    print(f"Fredkin minimum {d}; {states} distinct behaviors through depth {d-1}")
    print(f"Verified {check_routing()} routed adjacent operations with complete scratch restoration")
