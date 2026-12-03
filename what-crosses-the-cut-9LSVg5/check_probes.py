"""Exhaustive small GF(2) checks for selected-probe flags and their tree rule."""

from functools import cache
from itertools import product


ZERO = frozenset({0})


@cache
def add(left, right):
    return frozenset(x ^ y for x in left for y in right)


def span(vectors):
    result = ZERO
    for vector in vectors:
        result = add(result, frozenset({0, vector}))
    return result


def subspaces(space):
    found = {ZERO}
    for vector in sorted(space):
        line = frozenset({0, vector})
        found.update(add(prior, line) for prior in list(found))
    return found


@cache
def distinguishes(probes, targets, dimension):
    """Enumerate all hidden assignments and group them by actual probe answers."""
    seen = {}
    for world in range(1 << dimension):
        observed = tuple((world & v).bit_count() % 2 for v in sorted(probes))
        required = tuple((world & v).bit_count() % 2 for v in sorted(targets))
        if observed in seen and seen[observed] != required:
            return False
        seen[observed] = required
    return True


def flag(probes, targets, interface):
    if targets <= add(probes, interface):
        return probes & interface, add(probes, targets) & interface
    return None


def fits(left, right):
    if left is None or right is None:
        return False
    return add(left[0], right[0]) == add(left[1], right[1])


def check_two_pieces():
    first = span([1, 2, 4])
    second = span([1, 2, 8])
    interface = first & second
    examples = []
    for space in (first, second):
        choices = subspaces(space)
        examples.append([(u, t, flag(u, t, interface)) for u, t in product(choices, repeat=2)])
    count = 0
    for (u, t, left), (v, s, right) in product(*examples):
        predicted = fits(left, right)
        actual = distinguishes(add(u, v), add(t, s), 4)
        if predicted != actual:
            raise AssertionError((u, t, v, s, predicted, actual))
        count += 1
    return count


def check_separating_tests():
    counts = []
    for k in range(4):
        interface = frozenset(range(1 << k))
        spaces = subspaces(interface)
        hyperplanes = [h for h in spaces if 2 * len(h) == len(interface)]
        flags = [(a, c) for a in spaces for c in spaces if a <= c]
        profiles = set()
        for p in flags:
            row = tuple(fits(p, test) for h in hyperplanes for test in ((h, interface), (h, h)))
            profiles.add(row)
        if len(profiles) != len(flags):
            raise AssertionError((k, len(flags), len(profiles)))
        counts.append(len(flags))
    return counts


def solve_tree(tree, leaves):
    """The state table retains purchase masks so each reported recipe can be checked."""
    @cache
    def subtree_span(node):
        if isinstance(node, int):
            return span([leaves[node][0]])
        return add(subtree_span(node[0]), subtree_span(node[1]))

    def visit(node, outside):
        interface = subtree_span(node) & outside
        table = {}
        if isinstance(node, int):
            vector, is_probe = leaves[node]
            line = span([vector])
            choices = [(ZERO, line, 0)]
            if is_probe:
                choices = [(ZERO, ZERO, 0), (line, ZERO, 1 << node)]
            for purchased, required, mask in choices:
                state = flag(purchased, required, interface)
                if state is not None:
                    table.setdefault(state, set()).add(mask)
            return table

        left, right = node
        left_table = visit(left, add(outside, subtree_span(right)))
        right_table = visit(right, add(outside, subtree_span(left)))
        for (left_flag, left_masks), (right_flag, right_masks) in product(left_table.items(), right_table.items()):
            supplied = add(left_flag[0], right_flag[0])
            demanded = add(left_flag[1], right_flag[1])
            if demanded <= add(supplied, interface):
                state = supplied & interface, demanded & interface
                masks = table.setdefault(state, set())
                masks.update(x | y for x, y in product(left_masks, right_masks))
        return table

    return visit(tree, ZERO).get((ZERO, ZERO), set())


def check_tree(probes, targets, dimension, tree):
    leaves = [(v, True) for v in probes] + [(v, False) for v in targets]
    actual = set()
    for mask in range(1 << len(probes)):
        selected = frozenset(v for i, v in enumerate(probes) if mask >> i & 1)
        if distinguishes(selected, frozenset(targets), dimension):
            actual.add(mask)
    predicted = solve_tree(tree, leaves)
    if predicted != actual:
        raise AssertionError((predicted, actual))
    return len(actual)


if __name__ == "__main__":
    pair_count = check_two_pieces()
    print(f"Matched all {pair_count:,} glued choices against the 16-world truth space.")
    print("Distinct hyperplane test profiles in dimensions 0 through 3:", check_separating_tests())

    # Six graph edges and two terminal pairs on five vertices, interspersed at the leaves.
    def edge(u, v):
        return (1 << u) ^ (1 << v)

    graph_probes = [edge(0, 1), edge(1, 2), edge(2, 3), edge(1, 3), edge(2, 4), edge(0, 4)]
    graph_targets = [edge(0, 3), edge(3, 4)]
    graph_count = check_tree(graph_probes, graph_targets, 5, (((0, 2), (6, 4)), ((1, 7), (3, 5))))
    linear_count = check_tree([5, 14, 3, 9, 12, 10], [13, 2, 4], 4, (((0, 6), (4, 1)), ((7, 3), (2, (5, 8)))))
    print(f"Tree tables matched all 64 availability patterns in each of two examples.")
    print(f"Successful patterns: {graph_count} for graph parity and {linear_count} for linear probes.")
