"""Check the unique-witness edit gadget and the binary tree product."""

from itertools import combinations


LOCAL_POINTS = range(5)
INITIAL = frozenset({(0, 1), (0, 3), (0, 4), (1, 2)})
SHORT = INITIAL | {(0, 2)}
LONG = frozenset({(0, 4), (1, 2)})
LONG_REFLECTED = frozenset({(0, 3), (1, 2)})
AFTER_03 = INITIAL - {(0, 3)}
AFTER_04 = INITIAL - {(0, 4)}


def length_table(points, short_pairs):
    table = [[0] * len(points) for _ in points]
    for u, v in combinations(points, 2):
        table[u][v] = table[v][u] = 1 if (u, v) in short_pairs else 2
    return table


def agreeing_vertices(table, u, v):
    return [
        k for k in range(len(table))
        if k != u and k != v and table[u][k] == table[v][k]
    ]


def legal_edits(table):
    edits = set()
    for u, v in combinations(range(len(table)), 2):
        witnesses = agreeing_vertices(table, u, v)
        if len(witnesses) == 1:
            k = witnesses[0]
            if table[u][v] != table[u][k]:
                edits.add((u, v, k, table[u][k]))
    return edits


def count_equilateral(table):
    return sum(
        table[u][v] == table[u][w] == table[v][w]
        for u, v, w in combinations(range(len(table)), 3)
    )


def check_local():
    expected = {
        INITIAL: {(0, 2, 1, 1), (0, 3, 2, 2), (0, 4, 2, 2)},
        AFTER_03: {(0, 1, 3, 2)},
        AFTER_04: {(0, 1, 4, 2)},
        SHORT: set(),
        LONG: set(),
        LONG_REFLECTED: set(),
    }
    seen = set()
    pending = [INITIAL]
    while pending:
        state = pending.pop()
        if state in seen:
            continue
        seen.add(state)
        table = length_table(LOCAL_POINTS, state)
        edits = legal_edits(table)
        assert edits == expected[state]
        for u, v, _, new_value in edits:
            successor = state ^ {(u, v)}
            updated = length_table(LOCAL_POINTS, successor)
            assert updated[u][v] == new_value
            assert count_equilateral(updated) == count_equilateral(table) + 1
            pending.append(successor)
    assert seen == expected.keys()
    counts = [
        count_equilateral(length_table(LOCAL_POINTS, state))
        for state in (INITIAL, SHORT, LONG, LONG_REFLECTED)
    ]
    assert counts == [2, 3, 4, 4]
    print("Five-point edit tree and equilateral counts checked.")
    return expected


def base_tree(size):
    edges = set()
    next_vertex = 1
    for arm_length in (1, 2, size - 4):
        parent = 0
        for child in range(next_vertex, next_vertex + arm_length):
            edges.add((parent, child))
            parent = child
        next_vertex += arm_length
    assert next_vertex == size
    return edges


def product_table(states, tree):
    points = range(5 * len(states))
    short_pairs = set()
    for u, v in combinations(points, 2):
        block_u, local_u = divmod(u, 5)
        block_v, local_v = divmod(v, 5)
        if block_u == block_v:
            short = (local_u, local_v) in states[block_u]
        else:
            edge_bit = (block_u, block_v) in tree
            cross_bit = (local_u == 0) ^ (local_v == 0) ^ edge_bit
            short = cross_bit == 0
        if short:
            short_pairs.add((u, v))
    return length_table(points, short_pairs)


def check_separation(size, tree):
    neighbors = [set() for _ in range(size)]
    for u, v in tree:
        neighbors[u].add(v)
        neighbors[v].add(u)
    for u, v in combinations(range(size), 2):
        outside = set(range(size)) - {u, v}
        assert outside - neighbors[u] - neighbors[v]
        assert outside & (neighbors[u] ^ neighbors[v])


def check_product_table(states, tree, local_edits):
    table = product_table(states, tree)
    expected = {
        (5 * block + u, 5 * block + v, 5 * block + k, value)
        for block, state in enumerate(states)
        for u, v, k, value in local_edits[state]
    }
    assert legal_edits(table) == expected
    recovered_stars = {
        (u, v)
        for u, v in combinations(range(len(table)), 2)
        if len(agreeing_vertices(table, u, v)) < 5
    }
    assert recovered_stars == {
        (5 * block, 5 * block + leaf)
        for block in range(len(states))
        for leaf in range(1, 5)
    }
    for u, v in combinations(range(len(states)), 2):
        long_count = sum(
            table[5 * u + a][5 * v + b] == 2
            for a in LOCAL_POINTS
            for b in LOCAL_POINTS
        )
        assert long_count == (17 if (u, v) in tree else 8)


def main():
    local_edits = check_local()
    for size in range(8, 81):
        check_separation(size, base_tree(size))
    print("Tree separation checked for sizes 8 through 80.")
    for size in (8, 9, 12):
        tree = base_tree(size)
        for block in range(size):
            for state in local_edits:
                states = [INITIAL] * size
                states[block] = state
                check_product_table(states, tree, local_edits)
        mixed_terminals = [
            (SHORT, LONG, LONG_REFLECTED)[block % 3]
            for block in range(size)
        ]
        check_product_table(mixed_terminals, tree, local_edits)
        print(f"Full product distance tables checked for {size} copies.")


if __name__ == "__main__":
    main()
