"""Executable finite checks for the feedback quotient classification."""

from itertools import combinations, permutations, product
from random import Random


def subsets(entries):
    entries = tuple(entries)
    for size in range(len(entries) + 1):
        yield from combinations(entries, size)


def cycles_of_map(update):
    settled = set()
    result = []
    for vertex in range(len(update)):
        path = []
        here = vertex
        while here not in settled and here not in path:
            path.append(here)
            here = update[here]
        if here in path:
            result.append(frozenset(path[path.index(here):]))
        settled.update(path)
    return result


def terminal_classes(adjacency):
    reached = []
    for vertex in range(len(adjacency)):
        seen = {vertex}
        pending = [vertex]
        while pending:
            here = pending.pop()
            for neighbor in adjacency[here]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    pending.append(neighbor)
        reached.append(frozenset(seen))
    return frozenset(
        accessible for accessible in reached
        if all(reached[v] == accessible for v in accessible)
    )


def mobius_cycles(actions):
    n = len(actions[0])
    output = set()
    for assignment in product(range(len(actions)), repeat=n):
        cycle_counts = {}
        for active in subsets(range(n)):
            update = tuple(actions[assignment[v]][v] if v in active else v for v in range(n))
            count = len(cycles_of_map(update)) - n + len(active)
            recovered = count - sum(cycle_counts[mask] for mask in subsets(active) if mask != active)
            cycle_counts[active] = recovered
            assert recovered in (0, 1)
            if recovered:
                output.add(tuple((v, assignment[v]) for v in active))
    return output


def predict_terminal_classes(signature, supports):
    n = len(supports)
    retained = [cycle for cycle in signature if all(a in supports[v] for v, a in cycle)]
    labels = list(range(n))
    covered = set()
    for cycle in retained:
        covered.update(cycle)
        vertices = [v for v, _ in cycle]
        old = {labels[v] for v in vertices}
        labels = [min(old) if label in old else label for label in labels]
    return frozenset(
        group for label in set(labels)
        if all((v, a) in covered for v, row in enumerate(supports) if labels[v] == label for a in row)
        for group in (frozenset(v for v in range(n) if labels[v] == label),)
    )


def check_one_copy():
    n = 2
    identity = tuple(range(n))
    maps = tuple(product(range(n), repeat=n))
    for a, b in product(maps, repeat=2):
        actions = (identity, a, b)
        signature = mobius_cycles(actions)
        nonempty_supports = tuple(s for s in subsets(range(3)) if s)
        for supports in product(nonempty_supports, repeat=n):
            graph = tuple(tuple(actions[a][v] for a in support) for v, support in enumerate(supports))
            assert predict_terminal_classes(signature, supports) == terminal_classes(graph)

    clockwise = ((0, 1, 2), (1, 2, 0))
    counterclockwise = ((0, 1, 2), (2, 0, 1))
    assert mobius_cycles(clockwise) == mobius_cycles(counterclockwise)


def product_successor_query(update, cycle, x, z, targets):
    n = len(update)
    states = tuple(product(range(n), repeat=2))
    destinations = []
    for v, w in states:
        if (v, w) == (x, z) or (v in cycle and v != x and w in cycle and w != z):
            destination = (update[v], w)
        elif (w == z and v in targets) or (v == x and w in cycle and w != z):
            destination = (v, update[w])
        else:
            destination = (v, w)
        destinations.append(destination[0] * n + destination[1])
    idle_pairs = n * n - (1 + len(targets) + len(cycle) * (len(cycle) - 1))
    return len(cycles_of_map(destinations)) - idle_pairs


def check_product_queries():
    for length in range(2, 6):
        cycle = tuple(range(length))
        for order in permutations(cycle[1:]):
            itinerary = (0,) + order
            update = [0] * (length + 1)  # A state outside the tested cycle.
            for x, y in zip(itinerary, itinerary[1:] + (0,)):
                update[x] = y
            for x, z in product(cycle, repeat=2):
                for targets in subsets(v for v in cycle if v != x):
                    observed = product_successor_query(update, cycle, x, z, targets)
                    assert observed == (update[x] in targets)


def check_outward_invisibility():
    rng = Random(0)
    for copies in range(1, 4):
        states = tuple(product(range(3), repeat=copies))
        index = {state: i for i, state in enumerate(states)}
        controls = tuple(product((0, 1), repeat=copies))
        systems = []
        for update in ((0, 1, 0), (0, 1, 1)):
            systems.append([
                [index[tuple(update[x] if action else x for x, action in zip(state, control))]
                 for control in controls]
                for state in states
            ])
        for _ in range(100):
            supports = [
                rng.sample(range(len(controls)), rng.randint(1, len(controls)))
                for _ in states
            ]
            graphs = [
                tuple(tuple(row[a] for a in support) for row, support in zip(system, supports))
                for system in systems
            ]
            assert terminal_classes(graphs[0]) == terminal_classes(graphs[1])


if __name__ == "__main__":
    check_one_copy()
    check_product_queries()
    check_outward_invisibility()
    print("Verified cycle inversion, two-copy successor tests, and terminal-class invariance.")
