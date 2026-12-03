"""Exhaustive certificate that planar signed xyz hosts of size <=18 are knotless."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product

import networkx as nx


def box(dimensions):
    return list(product(*(range(d) for d in dimensions)))


def differs_on_one_axis(a, b):
    return sum(x != y for x, y in zip(a, b)) == 1


def legal_graph(points):
    graph = nx.Graph()
    for axis in range(3):
        lines = defaultdict(list)
        for p in points:
            lines[p[:axis] + p[axis+1:]].append(p)
        if any(len(pair) != 2 for pair in lines.values()):
            return None
        graph.add_edges_from(lines.values())
    if not (nx.is_connected(graph) and nx.is_bipartite(graph)
            and nx.check_planarity(graph)[0]):
        return None
    for (a, b), (c, d) in combinations(graph.edges, 2):
        if {a, b} & {c, d}:
            continue
        if all(max(min(x, y), min(u, v)) <= min(max(x, y), max(u, v))
               for x, y, u, v in zip(a, b, c, d)):
            return None
    return graph


def cube_surface_skeleton(cells):
    """Return sharp edges if the boundary square complex is a sphere."""
    faces = set()
    for cell in cells:
        for axis, side in product(range(3), (0, 1)):
            bounds = [(x+side,) if j == axis else (x, x+1)
                      for j, x in enumerate(cell)]
            faces.symmetric_difference_update({frozenset(product(*bounds))})
    incident = defaultdict(list)
    links = defaultdict(nx.Graph)
    for face in faces:
        normal = next(j for j in range(3) if len({v[j] for v in face}) == 1)
        for u in face:
            a, b = [v for v in face if sum(abs(x-y) for x, y in zip(u, v)) == 1]
            links[u].add_edge(a, b)
            for v in (a, b):
                if u < v:
                    incident[u, v].append(normal)
    if not incident or any(len(normals) != 2 for normals in incident.values()):
        return None
    if any(not nx.is_connected(g) or any(d != 2 for _, d in g.degree())
           for g in links.values()):
        return None
    if not nx.is_connected(nx.Graph(incident)) or len(links)-len(incident)+len(faces) != 2:
        return None
    sharp = nx.Graph(edge for edge, normals in incident.items() if normals[0] != normals[1])
    while (p := next((v for v in sharp if sharp.degree(v) == 2), None)) is not None:
        a, b = sharp[p]
        if not differs_on_one_axis(a, b):
            return None
        sharp.remove_node(p)
        sharp.add_edge(a, b)
    return {frozenset(e) for e in sharp.edges}


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def triangle_move(poly, i):
    n = len(poly)
    a, b, c = poly[i-1], poly[i], poly[(i+1) % n]
    normal = cross(sub(b, a), sub(c, a))
    if normal == (0, 0, 0):
        return dot(sub(a, b), sub(c, b)) < 0
    triangle = [a, b, c]
    sides = [cross(normal, sub(v, u)) for u, v in zip(triangle, [b, c, a])]

    def contact(u, v):
        fu, fv = dot(normal, sub(u, a)), dot(normal, sub(v, a))
        if fu * fv > 0:
            return None
        if fu != fv:
            t = Fraction(fu, fu-fv)
            p = tuple(x+t*(y-x) for x, y in zip(u, v))
            if all(dot(h, sub(p, w)) >= 0 for h, w in zip(sides, triangle)):
                return t, t
            return None
        lo, hi = Fraction(0), Fraction(1)
        for h, w in zip(sides, triangle):
            u0, v0 = dot(h, sub(u, w)), dot(h, sub(v, w))
            if u0 < 0 and v0 < 0:
                return None
            if u0 < 0:
                lo = max(lo, Fraction(-u0, v0-u0))
            if v0 < 0:
                hi = min(hi, Fraction(-u0, v0-u0))
        return (lo, hi) if lo <= hi else None

    for j, (u, v) in enumerate(zip(poly, poly[1:]+poly[:1])):
        if j in ((i-1) % n, i):
            continue
        meet = contact(u, v)
        if meet is None or (meet == (0, 0) and u in (a, c)) or (
                meet == (1, 1) and v in (a, c)):
            continue
        return False
    return True


def simple_cycles(graph):
    for root in sorted(graph):
        def walk(path):
            for nxt in graph[path[-1]]:
                if nxt == root and len(path) > 2 and path[1] < path[-1]:
                    yield path.copy()
                if nxt > root and nxt not in path:
                    yield from walk(path + [nxt])
        yield from walk([root])


def check_cycles(graph):
    count = 0
    for poly in simple_cycles(graph):
        if len(poly) < 12:  # Huh–Oh lower bound for all nontrivial lattice knots.
            continue
        count += 1
        while len(poly) > 3:
            i = next((j for j in range(len(poly)) if triangle_move(poly, j)), None)
            assert i is not None, poly
            poly.pop(i)
    return count


def canonical_support(points, dimensions):
    return min(tuple(sorted(
        tuple(dimensions[i]-1-p[axes[i]] if reverse[i] else p[axes[i]]
              for i in range(3)) for p in points))
        for axes in permutations(range(3))
        if tuple(dimensions[i] for i in axes) == dimensions
        for reverse in product((False, True), repeat=3))


def enumerate_hosts(size, dimensions):
    indices = {p: i for i, p in enumerate(box(dimensions))}
    positions = list(indices)
    cells = box(tuple(d-1 for d in dimensions))
    masks = [sum(1 << indices[p] for p in product(*[(x, x+1) for x in c]))
             for c in cells]
    legal = spherical = cycles = 0
    orbits = set()
    corners = 0
    for step in range(1, 1 << len(cells)):
        # The binary-reflected Gray code toggles the low set bit of step.
        corners ^= masks[(step & -step).bit_length()-1]
        if corners.bit_count() != size:
            continue
        points = [p for i, p in enumerate(positions) if corners >> i & 1]
        if any(len({p[i] for p in points}) != d for i, d in enumerate(dimensions)):
            continue
        graph = legal_graph(points)
        if graph is None:
            continue
        legal += 1
        occupancy = step ^ (step >> 1)
        cells_used = [c for i, c in enumerate(cells) if occupancy >> i & 1]
        if cube_surface_skeleton(cells_used) == {frozenset(e) for e in graph.edges}:
            spherical += 1
        else:
            representative = canonical_support(points, dimensions)
            if representative not in orbits:
                orbits.add(representative)
                cycles += check_cycles(legal_graph(representative))
    return legal, spherical, len(orbits), cycles


def main():
    cases = [(14, (3, 3, 3), (32, 32, 0, 0)),
             (16, (3, 3, 3), (0, 0, 0, 0)),
             (16, (3, 3, 4), (56, 56, 0, 0)),
             (18, (3, 3, 3), (0, 0, 0, 0)),
             (18, (3, 3, 4), (0, 0, 0, 0)),
             (18, (3, 3, 5), (0, 0, 0, 0)),
             (18, (3, 4, 4), (560, 528, 3, 1254))]
    for size, dimensions, expected in cases:
        result = enumerate_hosts(size, dimensions)
        print(size, dimensions, result, flush=True)
        assert result == expected


if __name__ == "__main__":
    main()
