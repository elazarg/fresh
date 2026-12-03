"""Verify unknot and trefoil orders of one fixed planar xyz surface."""

from fractions import Fraction
from pathlib import Path
from runpy import run_path

import networkx as nx


HOST_CHECK = Path(__file__).resolve().parent / "all_knots_check.py"
HOST = run_path(str(HOST_CHECK))


def fixture(step):
    original = {
        (Fraction(x + 1), Fraction(y + 1))
        for y in range(5)
        for x in (y, (y + step) % 5)
    }
    grid = HOST["stabilize"](original)
    visits = HOST["original_diagram"](original)
    assert HOST["original_diagram"](grid) == visits

    signed = HOST["complete"](grid)
    edges, graph = HOST["PILOT"]["verify_graph"](signed)
    assert nx.check_planarity(nx.Graph(edges))[0]
    route = HOST["row_cycle"](grid, *min(grid))
    low, auxiliary_y, low_cap = HOST["low_levels"](grid)
    reflected_high, auxiliary_x, reflected_high_cap = HOST["low_levels"](
        HOST["transpose"](grid)
    )
    high = {x: -height for x, height in reflected_high.items()}
    maps = [{}, {}, {low_cap: (2, 0), -reflected_high_cap: (3, 0)}]
    cycle = []
    for i, (x, y) in enumerate(route):
        next_x, next_y = route[(i + 1) % len(route)]
        maps[0].update({x: (0, i), auxiliary_x[x]: (1, i)})
        maps[1].update({y: (0, i), auxiliary_y[y]: (1, i)})
        maps[2].update({low[y]: (0, i), high[x]: (1, i)})
        cycle.extend([
            (x, y, low[y]),
            (next_x, y, low[y]),
            (next_x, y, high[next_x]),
            (next_x, next_y, high[next_x]),
        ])
    assert len(cycle) == len(set(cycle)) == 28
    assert all(v in graph[u] for u, v in zip(cycle, cycle[1:] + cycle[:1]))
    assert all(signed[p] == (-1)**i for i, p in enumerate(cycle))

    def labeled(p):
        return tuple(values[level] for values, level in zip(maps, p)), signed[p]

    signed_incidence = {labeled(p) for p in signed}
    levels = tuple(len({p[axis] for p in signed}) for axis in range(3))
    for axis in range(3):
        face_edges = [(u, v) for u, v in edges if u[axis] == v[axis]]
        face_graph = nx.Graph(face_edges)
        assert set(face_graph) == set(signed)
        assert all(degree == 2 for _, degree in face_graph.degree())
        assert nx.number_connected_components(face_graph) == levels[axis]
    return signed_incidence, tuple(map(labeled, cycle)), len(edges), levels, visits


def verify_trefoil(visits):
    # Visit format is (crossing label, axis), with axis 0 under and 1 over.
    assert visits == (
        (0, 0, 1), (1, 1, 1), (2, 0, 1),
        (0, 1, 1), (1, 0, 1), (2, 1, 1),
    )
    # Start just after an undercrossing and use a different Fox color
    # on each of the three arcs between undercrossings.
    arc = 0
    over, under = {}, {}
    for crossing, axis, _ in visits[1:] + visits[:1]:
        if axis:
            over[crossing] = arc
        else:
            under[crossing] = (arc, (arc + 1) % 3)
            arc += 1
    assert arc == 3
    for crossing, (incoming, outgoing) in under.items():
        assert (incoming + outgoing - 2 * over[crossing]) % 3 == 0
        assert len({incoming, outgoing, over[crossing]}) == 3


def main():
    plain, plain_cycle, plain_edges, plain_levels, plain_visits = fixture(1)
    knotted, knot_cycle, knot_edges, knot_levels, knot_visits = fixture(2)
    assert plain == knotted and plain_cycle == knot_cycle
    assert len(plain) == 84 and plain_edges == knot_edges == 126
    assert plain_levels == knot_levels == (14, 14, 16)
    assert not plain_visits
    verify_trefoil(knot_visits)
    print("Same 84-vertex signed xyz surface and same signed 28-edge cycle.")
    print("Each placement has zero spatial crossings across its 126 edges.")
    print("The projected cycles certify an unknot and a Fox-3-colorable trefoil.")


if __name__ == "__main__":
    main()
