#!/usr/bin/env python3
"""Independent FLINT checks for rooted quiver edge-deletion queries."""
from itertools import accumulate, combinations
from random import Random
from math import lcm

import numpy as np
from flint import fmpz_mat, nmod_mat

from quiver_faults import Edge, GramFaultOracle, SpanFaultOracle, Tree, dual_batch, gram_single_faults

rng = Random(18140027)


def matrix(p, rows, width):
    args = len(rows), width, [int(z) for row in rows for z in row]
    return fmpz_mat(*args) if p is None else nmod_mat(*args, p)


def horizontal(m):
    return [m[i, j] for i in range(m.nrows()) for j in range(m.ncols())]


def test(dims, edges, tree_edge, probes, primes):
    graphs = {p: Tree(dims, edges, tree_edge, p) for p in [None, *primes]}
    indexes = {p: SpanFaultOracle(t) for p, t in graphs.items()}
    gram = GramFaultOracle(graphs[None])
    nofault, singles = gram_single_faults(graphs[None])
    assert (nofault, singles) == dual_batch(dims, edges)
    root = tree_edge.index(None)
    columns = list(accumulate([0, *dims]))
    width = columns[-1]
    coboundaries = []
    for e in edges:
        residual = [[0] * width for _ in range(dims[e.target])]
        for i, row in enumerate(residual):
            row[columns[e.target] + i] += 1
            for j in range(dims[e.source]):
                row[columns[e.source] + j] -= int(e.transfer[i, j])
        coboundaries.append(residual)
    for fault in probes:
        rows = [row for e, block in enumerate(coboundaries) if e not in fault for row in block]
        field_results = []
        for p, implementation in indexes.items():
            global_mat = matrix(p, rows, width)
            target_dim = width - global_mat.rank()
            field_results.append(target_dim)
            free_vertices, queried = implementation.query(fault)
            assert set(free_vertices) == {root, *[v for v, e in enumerate(tree_edge) if e in fault]}
            z_width = sum(dims[v] for v in free_vertices)
            assert target_dim == z_width - len(queried)
            # Independent reconstruction of the embedding from the selected coordinate
            # defects by solving the global set of tree equations with fixed defects.
            embedding = [[0] * z_width for _ in range(width)]
            z_col = 0
            for v in free_vertices:
                for i in range(dims[v]):
                    embedding[columns[v] + i][z_col] = 1
                    z_col += 1
            solved = {root}
            while len(solved) != len(dims):
                for v, number in enumerate(tree_edge):
                    if v in solved:
                        continue
                    e = edges[number]
                    if e.source in solved:
                        for i in range(dims[v]):
                            dest = embedding[columns[v] + i]
                            for j in range(dims[e.source]):
                                src = embedding[columns[e.source] + j]
                                for k in range(z_width):
                                    dest[k] += int(e.transfer[i, j]) * src[k]
                        solved.add(v)
            check = global_mat * matrix(p, embedding, z_width)
            assert check.rank() == len(queried)
            query_rows = [[row.get(i, 0) for i in range(z_width)] for row in queried.values()]
            if p is None:
                # Clear denominators without changing the rational row space.
                integer_rows = []
                for row in query_rows:
                    denominator = lcm(*(term.denominator for term in row))
                    integer_rows.append([int(value * denominator) for value in row])
                query_rows = integer_rows
            assert matrix(p, [*check.tolist(), *query_rows], z_width).rank() == len(queried)
            if p is None:
                free, gram_mat = gram.query(fault)
                assert free == free_vertices
                expected_gram = check.transpose() * check
                assert horizontal(expected_gram) == [int(v) for v in gram_mat.flat]
                if len(fault) == 1:
                    assert target_dim == singles[next(iter(fault))]
                if not fault:
                    assert target_dim == nofault
        yield tuple(field_results)


def random_graph(size, family):
    dims = [rng.randrange(0 if family == 0 else 1, 5) for v in range(size)]
    vertex_order = list(range(size))
    rng.shuffle(vertex_order)
    ordered_edges = [(vertex_order[i-1] if family == 2 else rng.choice(vertex_order[:i]), v, v)
                     for i, v in enumerate(vertex_order) if i > 0]
    ordered_edges += [(rng.randrange(size), rng.randrange(size), None)
                      for _ in range(rng.randrange(size + 3))]
    rng.shuffle(ordered_edges)
    tree_edge = [None] * size
    edges = []
    for u, v, target in ordered_edges:
        if target is not None:
            tree_edge[target] = len(edges)
        vals = [0, 0, 0, -9, -5, -2, -1, 1, 2, 6]
        if family == 2:
            vals.extend([2**81 + 3, 1 - 2**123, 2**257 + 11])
        a = np.array([rng.choice(vals) for _ in range(dims[v] * dims[u])],
                     dtype=object).reshape(dims[v], dims[u])
        edges.append(Edge(u, v, a))
    return dims, edges, tree_edge


def main():
    count, differences = 0, 0
    primes = [2, 3, 101]
    for i in range(80):
        case = random_graph(1+i % 13, i % 3)
        limit = len(case[1])
        probes = [set(s) for k in range(2) for s in combinations(range(limit), k)]
        probes += [set(rng.sample(range(limit), rng.randrange(limit+1))) for _ in range(12)]
        for observed in test(*case, probes, primes):
            count += 1
            differences += len(set(observed)) > 1
    print(f"FLINT: 80 graphs, {count} failure sets, {count * 4} rank/row-space checks, "
          f"{differences} sets with genuinely characteristic-dependent answers.")

    # Intentional non-rootability after one tree failure and an exact characteristic split.
    edges = [Edge(0, 1, np.array([[0, 0], [0, 0]], dtype=object)),
             Edge(1, 1, np.array([[0, -1], [-1, 2]], dtype=object))]
    assert next(test([2, 2], edges, [None, 0], [{0}], [2, 3])) == (2, 3, 2)
    print("Verified root-disconnecting singular example: dimensions Q=2, F2=3, F3=2.")

    # Selected incoming edges cannot form a detached cycle or target another vertex.
    for edges, selected in [
        ([Edge(1, 2, [[1]]), Edge(2, 1, [[1]])], [None, 1, 0]),
        ([Edge(0, 1, [[1]]), Edge(0, 2, [[1]])], [None, 1, 0]),
        ([Edge(0, 1, [[1]]), Edge(0, 2, [[1]])], [None, 1, 1]),
        ([Edge(0, 1, [[1]]), Edge(0, 2, [[1]])], [None, 0, None]),
    ]:
        try:
            Tree([1, 1, 1], edges, selected)
        except ValueError:
            pass
        else:
            raise AssertionError(selected)
    print("Invalid root witness cases rejected.")


if __name__ == "__main__":
    main()
