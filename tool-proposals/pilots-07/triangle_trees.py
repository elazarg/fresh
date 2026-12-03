"""Check the induced-tree simulation using the full distance tables."""

from itertools import combinations, product

A, B, F = 2, 3, 4


def distance_table(size, edges, root=0):
    hub = size
    groups = [range(size + 1 + 6 * i, size + 7 + 6 * i) for i in range(3)]
    count = size + 19
    table = [[A if x != y else 0 for y in range(count)] for x in range(count)]

    def write(x, y, value):
        table[x][y] = table[y][x] = value

    for x, y in combinations(range(size), 2):
        write(x, y, B if (x, y) in edges else F)
    write(root, hub, B)

    for index, group in enumerate(groups):
        hue = F if index == 1 else B
        for guard in group:
            for u in range(size):
                write(guard, u, hue if index < 2 or u == root else A)
            write(guard, hub, hue if index == 2 else A)
        for triple in (group[:3], group[3:]):
            for x, y in combinations(triple, 2):
                write(x, y, hue)
    return tuple(map(tuple, table))


def legal_edits(table):
    count = len(table)
    for x, y in combinations(range(count), 2):
        witnesses = [
            k for k in range(count)
            if k != x and k != y and table[x][k] == table[y][k]
        ]
        if len(witnesses) == 1:
            new_length = table[x][witnesses[0]]
            if new_length != table[x][y]:
                yield x, y, new_length


def apply_edit(table, x, y, length):
    result = list(table)
    for point, other in ((x, y), (y, x)):
        row = list(table[point])
        row[other] = length
        result[point] = tuple(row)
    return tuple(result)


def reachable(size, edges):
    start = distance_table(size, edges)
    pending = [start]
    seen = {start}
    occupied_sets = set()
    terminal_sets = set()
    while pending:
        table = pending.pop()
        occupied = frozenset(u for u in range(size) if table[u][size] == B)
        assert occupied not in occupied_sets
        occupied_sets.add(occupied)
        edits = list(legal_edits(table))
        if not edits:
            terminal_sets.add(occupied)
        for x, y, length in edits:
            assert x < size and y == size and x not in occupied and length == B
            successor = apply_edit(table, x, y, length)
            if successor not in seen:
                seen.add(successor)
                pending.append(successor)
    return occupied_sets, terminal_sets


def induced_trees(size, edges):
    trees = set()
    for bits in product((False, True), repeat=size - 1):
        vertices = frozenset({0} | {u for u, bit in enumerate(bits, 1) if bit})
        internal = {(x, y) for x, y in edges if x in vertices and y in vertices}
        if len(internal) != len(vertices) - 1:
            continue
        reached = {0}
        while True:
            larger = reached | {
                u for x, y in internal
                if x in reached or y in reached for u in (x, y)
            }
            if larger == reached:
                break
            reached = larger
        if reached == vertices:
            trees.add(vertices)
    return trees


def check_small_graphs():
    count = 0
    for size in range(1, 5):
        pairs = list(combinations(range(size), 2))
        for bits in product((False, True), repeat=len(pairs)):
            edges = {pair for pair, present in zip(pairs, bits) if present}
            expected = induced_trees(size, edges)
            maximal = {tree for tree in expected if not any(tree < t for t in expected)}
            assert reachable(size, edges) == (expected, maximal), (size, edges)
            count += 1
    return count


def extend_path(table, hub, end):
    """Extend a hub relay so its last edited pair contains neither first endpoint."""
    z = len(table)
    extra_guards = range(z + 1, z + 10)
    count = z + 10
    extended = [
        [0 if x == y else A for y in range(count)] for x in range(count)
    ]
    for x, row in enumerate(table):
        extended[x][:z] = row

    def write(x, y, value):
        extended[x][y] = extended[y][x] = value

    write(z, hub, B)
    for guard in range(hub + 13, hub + 19):
        write(z, guard, B)
    for guard in extra_guards:
        write(guard, hub, B)
        write(guard, end, F)
    directions = {(0, 1): F, (1, 0): A, (1, 1): B, (1, 2): F}
    for x, y in combinations(extra_guards, 2):
        x1, x2 = divmod(x - extra_guards.start, 3)
        y1, y2 = divmod(y - extra_guards.start, 3)
        dx, dy = (y1 - x1) % 3, (y2 - x2) % 3
        direction = (1, (dx * dy) % 3) if dx else (0, 1)
        write(x, y, directions[direction])
    return tuple(map(tuple, extended))


def check_paths():
    lengths = (1, 2, 5, 20, 50)
    for length in lengths:
        size = length + 1
        edges = {(u, u + 1) for u in range(length)}
        table = distance_table(size, edges)
        for u in range(1, size):
            assert list(legal_edits(table)) == [(u, size, B)]
            table = apply_edit(table, u, size, B)
        assert not list(legal_edits(table))
        if length >= 2:
            start = distance_table(size, edges)
            z = len(start)
            extended = extend_path(start, size, length)
            for u in range(1, size):
                assert list(legal_edits(extended)) == [(u, size, B)]
                extended = apply_edit(extended, u, size, B)
            assert list(legal_edits(extended)) == [(length, z, B)]
            assert not list(legal_edits(apply_edit(extended, length, z, B)))
    return len(lengths)


def check_terminal_projection():
    outputs = (1, 2, 3, 4)
    family = [set(), {1}, {1, 2}, {3}]
    selectors = range(5, 5 + len(family))
    edges = set(combinations(selectors, 2))
    edges.update((0, selector) for selector in selectors)
    for selector, subset in zip(selectors, family):
        edges.update((output, selector) for output in subset)
    _, terminal_sets = reachable(5 + len(family), edges)
    observed = {frozenset(outputs).intersection(state) for state in terminal_sets}
    assert observed == {frozenset(subset) for subset in family}


def formula_graph(variable_count, clauses):
    edges = set()
    candidates = {}
    next_id = 1

    def join(x, y):
        edges.add(tuple(sorted((x, y))))

    for variable in range(1, variable_count + 1):
        for value in (False, True):
            candidates[variable, value] = next_id
            join(0, next_id)
            next_id += 1
    groups = [
        [candidates[variable, value] for value in (False, True)]
        for variable in range(1, variable_count + 1)
    ]
    for clause in clauses:
        group = []
        for literal in clause:
            join(0, next_id)
            join(candidates[abs(literal), literal < 0], next_id)
            group.append(next_id)
            next_id += 1
        groups.append(group)
    terminals = set()
    for group in groups:
        terminals.add(next_id)
        for candidate in group:
            join(candidate, next_id)
        next_id += 1
    return next_id, edges, terminals


def check_formulas():
    examples = [
        (1, ((1,),), True),
        (1, ((1,), (-1,)), False),
        (2, ((1, 2), (-1, 2), (-2,)), False),
        (2, ((1, 2), (-1, 2)), True),
    ]
    for variable_count, clauses, satisfiable in examples:
        size, edges, terminals = formula_graph(variable_count, clauses)
        states, _ = reachable(size, edges)
        assert all(any(terminal in state for state in states) for terminal in terminals)
        assert any(terminals <= state for state in states) == satisfiable, clauses
    return len(examples)


if __name__ == "__main__":
    check_terminal_projection()
    print(f"Checked {check_small_graphs()} rooted graphs, "
          f"{check_paths()} path lengths (including disjoint edits), a terminal family, and {check_formulas()} SAT instances.")
