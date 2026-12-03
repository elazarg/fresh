"""Finite checks for the graph criterion and the sparse kernel construction."""

from itertools import combinations, permutations, product


def induced_components(vertices, edges):
    pending = set(vertices)
    result = []
    while pending:
        stack = [pending.pop()]
        component = set(stack)
        while stack:
            site = stack.pop()
            neighbors = {
                other for other in pending if tuple(sorted((site, other))) in edges
            }
            pending -= neighbors
            component |= neighbors
            stack.extend(neighbors)
        result.append(component)
    return result


def check_pruning():
    vertices = set(range(5))
    edges_to_choose = tuple(edge for edge in combinations(range(5), 2) if edge != (0, 1))
    cases = 0
    for flags in product((False, True), repeat=len(edges_to_choose)):
        edges = {(0, 1)} | {edge for edge, enabled in zip(edges_to_choose, flags) if enabled}
        for caps in product((False, True), repeat=3):
            allowed = {0, 1} | {i for i, enabled in enumerate(caps, 2) if enabled}
            root = next(c for c in induced_components(allowed, edges) if 0 in c)
            left, right = {0}, {1}
            crossing = []
            for component in induced_components(root - {0, 1}, edges):
                attached_u = any((0, j) in edges for j in component)
                attached_v = any((1, j) in edges for j in component)
                if attached_u and attached_v:
                    crossing.append(component)
                elif attached_u:
                    left |= component
                elif attached_v:
                    right |= component
                else:
                    raise AssertionError("Detached component in the root graph")
            without_old_edge = induced_components(root, edges - {(0, 1)})
            assert bool(crossing) == (len(without_old_edge) == 1)
            for count in range(1, len(root) + 1):
                for sites in combinations(root, count):
                    if len(induced_components(sites, edges)) != 1:
                        continue
                    if left.intersection(sites) and right.intersection(sites):
                        assert {0, 1} <= set(sites)
                    if not (left | right).intersection(sites):
                        assert any(set(sites) <= component for component in crossing)
            cases += 1
    return cases


def determinant(matrix):
    size = len(matrix)
    result = 0j
    for ordering in permutations(range(size)):
        term = 1 + 0j
        for i, j in enumerate(ordering):
            term *= matrix[i][j]
        parity = sum(i > j for i, j in combinations(ordering, 2)) % 2
        result += (-1)**parity * term
    return result


def check_kernel_forms():
    # Integer unnormalized spinors and weights make all computations exact in binary.
    cases = 0
    for size, edge_pairs, gateways in (
        (1, (), (0, 0)),
        (2, ((0, 1),), (0, 1)),
        (3, ((0, 1), (1, 2)), (0, 2)),
    ):
        dimensions = size + 2
        edges = {(0, 1)} | {(2+i, 2+j) for i, j in edge_pairs}
        edges |= {(i, 2+gate) for i, gate in enumerate(gateways)}
        for psi, (cosine, sine) in product(
            ((1, 0), (0, 1j), (1+1j, 2-1j), (3, -2j)), ((1, 0), (1, 2), (0, 1)),
        ):
            forms = [dict(enumerate((psi[1], -psi[0])))]
            forms += [{2+i: 1, 2+j: -1} for i, j in edge_pairs]
            forms += [
                {i: sine, 2+gate: -cosine*psi[i]} for i, gate in enumerate(gateways)
            ]
            matrix = [
                [
                    sum(complex(row.get(i, 0)).conjugate() * row.get(j, 0) for row in forms)
                    for j in range(dimensions)
                ]
                for i in range(dimensions)
            ]
            vector = (cosine*psi[0], cosine*psi[1], *((sine,) * size))
            assert any(vector)
            for i, j in product(range(dimensions), repeat=2):
                if i != j and tuple(sorted((i, j))) not in edges:
                    assert matrix[i][j] == 0
            assert all(sum(a*b for a, b in zip(row, vector)) == 0 for row in matrix)
            omit = next(i for i, entry in enumerate(vector) if entry)
            minor = [[x for j, x in enumerate(row) if j != omit]
                     for i, row in enumerate(matrix) if i != omit]
            assert determinant(minor).imag == 0
            assert determinant(minor).real > 0
            cases += 1
    return cases


def main():
    print(f"{check_pruning()} graph/cap masks and {check_kernel_forms()} exact sparse ground kernels passed.")


if __name__ == "__main__":
    main()
