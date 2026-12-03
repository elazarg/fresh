"""Exact geometry checks for componentwise two-ring link hosts."""
from itertools import product
from random import Random

import networkx as nx

from all_knots_check import complete, neighbors, row_cycle, stabilize
from knot_minimum import verify_realization


def host(components):
    """Place local completions in globally disjoint negative and positive bands."""
    public_axes = [set() for _ in range(2)]
    support = {}
    for index, marks in enumerate(components):
        for axis in range(2):
            labels = {p[axis] for p in marks}
            assert min(labels) > 0 and public_axes[axis].isdisjoint(labels)
            public_axes[axis].update(labels)
        local = complete(marks)
        stride = 4 * max(len(component) for component in components)
        offset = stride * index
        for (x, y, z), sign in local.items():
            p = (x-offset if x < 0 else x, y-offset if y < 0 else y,
                 z-offset if z < 0 else z+offset)
            assert p not in support
            support[p] = sign
    edges = verify_realization([(*p, s) for p, s in support.items()])
    graph = nx.Graph(edges)
    assert nx.check_planarity(graph)[0]
    assert nx.number_connected_components(graph) == len(components)
    cycle = graph.subgraph(p for p in support if min(p[:2]) > 0)
    assert cycle.number_of_nodes() == 2 * sum(map(len, components))
    assert all(d == 2 for _, d in cycle.degree())
    assert nx.number_connected_components(cycle) == len(components)
    return support


def directed_sticks(marks):
    route = row_cycle(marks, *min(marks))
    horizontal, vertical = [], []
    for (x, y), (xx, yy) in zip(route, route[1:] + route[:1]):
        horizontal.append((x, xx, y))
        vertical.append((y, yy, xx))
    return horizontal, vertical


def mixed_crossing_signs(first, second):
    hs, vs = directed_sticks(first)
    ht, vt = directed_sticks(second)
    signs = {}
    for horizontal, vertical in [(hs, vt), (ht, vs)]:
        for (left, right, y), (down, up, x) in product(horizontal, vertical):
            if min(left, right) < x < max(left, right) and min(down, up) < y < max(down, up):
                # Fixed convention: positive determinant of under- then over-tangent.
                signs[x, y] = 1 if (right-left)*(up-down) > 0 else -1
    return signs


def rectangle(x0, x1, y0, y1):
    return set(product((x0, x1), (y0, y1)))


def positive_interleaving(components, rng):
    axes = []
    for axis in range(2):
        order = [i for i, component in enumerate(components)
                 for _ in neighbors(component, axis)]
        rng.shuffle(order)
        labels = {
            i: iter(sorted(neighbors(component, axis)))
            for i, component in enumerate(components)
        }
        axes.append({(i, next(labels[i])): rank for rank, i in enumerate(order, 1)})
    return [{(axes[0][i, x], axes[1][i, y]) for x, y in component}
            for i, component in enumerate(components)]


def main():
    first = rectangle(1, 3, 1, 3)
    second = rectangle(2, 4, 2, 4)
    linked = host([first, second])
    assert len(linked) == 48
    signs = mixed_crossing_signs(first, second)
    assert set(signs) == {(2, 3), (3, 2)}
    assert abs(sum(signs.values())) == 2
    # Same coordinate equality classes and signs, but the full second host
    # lies in the open half space x>3 after moving even its auxiliary labels.
    second_component = {p for p in linked if p[1] in (2, 4) or p[1] < -2}
    assert len(second_component) == 24
    split = [((x+100 if (x, y, z) in second_component else x), y, z, sign)
             for (x, y, z), sign in linked.items()]
    verify_realization(split)
    assert all(p[0] + 100 > 3 for p in second_component)
    assert all(p[0] <= 3 for p in linked if p not in second_component)
    assert {p[0]+100 for p in second_component}.isdisjoint(p[0] for p in linked if p not in second_component)

    rng = Random(25164)
    for sizes in [(2, 3), (2, 2, 4), (3, 4), (4, 5)]:
        for _ in range(4):
            components = []
            for n in sizes:
                order = rng.sample(range(1, n+1), n)
                marks = {(order[i], i+1) for i in range(n)}
                marks |= {(order[(i+1) % n], i+1) for i in range(n)}
                components.append(stabilize(marks) if n > 2 else marks)
            host(positive_interleaving(components, rng))
    print("Exact Hopf and split hosts, plus 16 interleaved planar signed completions.")


if __name__ == '__main__':
    main()
