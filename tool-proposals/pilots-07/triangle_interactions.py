"""Verify forced cascades and enumerate the small binary all-pairs cases."""

from functools import cache
from itertools import combinations, permutations
from math import ceil, log
from random import Random

from unique_witness_edits import INITIAL, legal_edits, length_table


def cascade(path_length):
    path = [0, 2, *range(5, path_length + 4)]
    original_count = len(path) + 3
    originals = range(original_count)
    gadget_pairs = set(combinations(range(5), 2))
    path_pairs = [
        tuple(sorted((path[i], path[i + 1])))
        for i in range(path_length)
    ]
    skip_pairs = {
        tuple(sorted((a, c))) for a, c in zip(path, path[2:])
    }
    star_pairs = {(0, leaf) for leaf in range(1, 5)}
    whitelist = star_pairs | set(path_pairs)
    original_pairs = set(combinations(originals, 2))
    parents = {leaf: 0 for leaf in range(1, 5)}
    parents.update(zip(path[2:], path[1:]))
    parity = [0] * original_count
    for child, parent in parents.items():
        parity[child] = 1 - parity[parent]

    palette = (1, 2, 1.5)
    guard_rows = []
    remaining = original_pairs - whitelist
    random = Random(path_length)
    bound = ceil(log(len(original_pairs), 4 / 3)) + 1
    for _ in range(bound):
        row = [random.randrange(3)] * original_count
        for child, parent in parents.items():
            row[child] = (row[parent] + random.randrange(1, 3)) % 3
        guard_rows.append(row)
        remaining = {(a, b) for a, b in remaining if row[a] != row[b]}
        if not remaining and len(guard_rows) >= 3:
            break
    assert not remaining and len(guard_rows) >= 3

    points = range(original_count + 9 * len(guard_rows))
    table = [[0] * len(points) for _ in points]
    for a, b in combinations(points, 2):
        if b in originals:
            if (a, b) in INITIAL or (a, b) in skip_pairs:
                hue = 0
            elif (a, b) in gadget_pairs or (a, b) in path_pairs:
                hue = 1
            else:
                hue = 2 if parity[a] != parity[b] else 0
        elif a in originals:
            bank, _ = divmod(b - original_count, 9)
            hue = guard_rows[bank][a]
        else:
            bank_a, local_a = divmod(a - original_count, 9)
            bank_b, local_b = divmod(b - original_count, 9)
            hue = 0
            if bank_a == bank_b:
                row_a, col_a = divmod(local_a, 3)
                row_b, col_b = divmod(local_b, 3)
                dx = (row_b - row_a) % 3
                dy = (col_b - col_a) % 3
                hue = (dy * dx) % 3 if dx else 2
        table[a][b] = table[b][a] = palette[hue]
    return table, path, path_pairs, palette[0], palette[1]


def cascade_edits(table):
    points = range(len(table))
    for u, v in combinations(points, 2):
        witness = None
        for k in points:
            if k in (u, v) or table[u][k] != table[v][k]:
                continue
            if witness is not None:
                break
            witness = k
        else:
            if witness is not None and table[u][v] != table[u][witness]:
                yield (u, v, witness, table[u][witness])


def check_cascade(path_length):
    table, path, path_pairs, red, other = cascade(path_length)
    assert set(cascade_edits(table)) == {
        (0, 2, 1, red), (0, 3, 2, other), (0, 4, 2, other)
    }

    def apply(edit, state):
        u, v, _, length = edit
        state[u][v] = state[v][u] = length

    for a, witness in ((3, 3), (4, 4)):
        branch = [row.copy() for row in table]
        apply((0, a, 2, other), branch)
        second = (0, 1, witness, other)
        assert set(cascade_edits(branch)) == {second}
        apply(second, branch)
        assert set(cascade_edits(branch)) == set()

    apply((0, 2, 1, red), table)
    for i, (u, v) in enumerate(path_pairs[1:], start=1):
        step = (u, v, path[i - 1], red)
        assert set(cascade_edits(table)) == {step}
        apply(step, table)
    assert set(cascade_edits(table)) == set()
    assert set(path_pairs[0]).isdisjoint(path_pairs[-1])
    print(f"Cascade of {path_length} edits checked on {len(table)} points.")


def binary_classification(n):
    points = range(n)
    pairs = tuple(combinations(points, 2))
    pair_set = frozenset(pairs)
    position = {pair: i for i, pair in enumerate(pairs)}
    permutations_of_pairs = [
        [position[tuple(sorted((p[a], p[b])))] for a, b in pairs]
        for p in permutations(points)
    ]

    def canonical(state):
        mask = sum(1 << position[edge] for edge in state)
        full = (1 << len(pairs)) - 1
        relabelings = [
            sum(((mask >> i) & 1) << j for i, j in enumerate(mapping))
            for mapping in permutations_of_pairs
        ]
        return min(min(relabelings), full ^ max(relabelings))

    @cache
    def reachable(state):
        touched, terminals, lengths = set(), set(), set()
        edits = legal_edits(length_table(points, state))
        if not edits:
            return touched, {state}, {0}
        for a, b, _, _ in edits:
            edge = (a, b)
            future, ends, remaining = reachable(state ^ {edge})
            touched.update(future)
            touched.add(edge)
            terminals.update(ends)
            lengths.update(1 + count for count in remaining)
        return touched, terminals, lengths

    qualifying = []
    for mask in range(1 << len(pairs)):
        state = frozenset(edge for i, edge in enumerate(pairs) if mask >> i & 1)
        touched, terminals, lengths = reachable(state)
        if touched == pair_set:
            qualifying.append((state, terminals, lengths))

    if n <= 3:
        assert not qualifying
    else:
        path = {(0, 1), (1, 2), (2, 3)}
        pentagon = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
        expected_start = path if n == 4 else pentagon
        expected_ends = [{(0, 1)}] if n == 4 else [
            {(0, 1), (1, 2), (0, 2)},
            {(0, 1), (1, 2), (3, 4)},
        ]
        expected_lengths = {2} if n == 4 else {2, 4}
        assert len(qualifying) == 12
        for state, terminals, lengths in qualifying:
            assert canonical(state) == canonical(expected_start)
            assert len(terminals) == (6 if n == 4 else 20)
            assert {canonical(end) for end in terminals} == {
                canonical(end) for end in expected_ends
            }
            assert lengths == expected_lengths
    print(f"Binary all-pairs classification checked for {n} points.")


if __name__ == "__main__":
    for length in (3, 4, 5, 8, 13, 21):
        check_cascade(length)
    for n in range(2, 6):
        binary_classification(n)
