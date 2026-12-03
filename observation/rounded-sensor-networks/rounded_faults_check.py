"""Check one-display faults using physical vertex imbalance inequalities."""

import z3

from rounded_tree_check import make_network


def imbalance(graph, field, vertex):
    return sum(field[vertex] - field[neighbor] for neighbor in graph[vertex])


def check_bounded(depth, length, fault, limit):
    graph, ideal, _ = make_network(depth, length)
    anchor = (("right", 1), 0)
    solver = z3.SolverFor("QF_LIA")
    z = {v: z3.Int(f"h{index}") for index, v in enumerate(graph)}
    solver.add(z[anchor] == 0)
    for v in graph:
        bound = limit if v == fault else 1
        reading = imbalance(graph, z, v)
        solver.add(-bound <= reading, reading <= bound)

    candidates = []
    for sign in (-1, 0, 1):
        baseline = {v: sign * (ideal[v] - ideal[anchor]) for v in graph}
        candidates.append(baseline)
        if len(fault) == 3 and limit in (4, 5):
            for shift in (-1, 1):
                if sign == 0 or (limit == 5 and sign == shift):
                    shifted = baseline.copy()
                    shifted[fault] += shift
                    candidates.append(shifted)

    for field in candidates:
        assert all(abs(imbalance(graph, field, v)) <= (limit if v == fault else 1)
                   for v in graph)
        solver.add(z3.Or([z[v] != field[v] for v in graph]))
    assert solver.check() == z3.unsat, (depth, length, fault, limit)


def check_unrestricted(depth, fault):
    graph, _, (left, right) = make_network(depth)
    solver = z3.SolverFor("QF_LIA")
    z = {v: z3.Int(f"h{index}") for index, v in enumerate(graph)}
    solver.add(z[right] == 0)
    for v in graph:
        if v != fault:
            reading = imbalance(graph, z, v)
            solver.add(-1 <= reading, reading <= 1)

    width = 2**depth
    if fault[0] == left[0]:
        other_left = (left[0], 1)
        doubled_mean = 2 * z[right] - z[left] - z[other_left]
        solver.add(*(z3.Abs(doubled_mean - 2 * target) > 1
                     for target in (-width, 0, width)))
    else:
        violations = []
        for j in range(2):
            for k in range(2):
                drop = z[(right[0], j)] - z[(left[0], k)]
                violations.append(z3.And(*(drop != target
                                           for target in (-width, 0, width))))
                violations.append(drop != z[right] - z[left])
        solver.add(z3.Or(violations))
    assert solver.check() == z3.unsat, (depth, fault)


def check_root_example(depth):
    graph, ideal, (left, right) = make_network(depth)
    width = 2**depth
    eta = next(sign for sign in (-1, 1) if (width + sign) % 3 == 0)
    m = (-width - eta) // 3
    d = 2 * m + eta
    b = m + eta
    fault = (left[0], 1)

    field = {}
    for v, height in ideal.items():
        side = v[0] if len(v) == 3 else v[0][0]
        field[v] = b if side == "right" else height - width + m
    field[left] = 0
    field[fault] = d

    expected = {v: 1 for v in graph if len(v) == 3 and v[0] == "left"}
    expected.update({(("left", child), j): -eta
                     for child in (2, 3) for j in range(2)})
    expected.update({(right[0], j): eta for j in range(2)})
    expected[fault] = 6 * d
    assert all(imbalance(graph, field, v) == expected.get(v, 0) for v in graph)
    assert field[right] - field[left] == m + eta
    assert field[right] - field[fault] == -m
    if depth >= 2:
        assert abs(field[right] - field[fault]) not in (0, width)


if __name__ == "__main__":
    # Symmetry reduces fault positions to one per level and vertex type.
    faults = [(("left", 1), 0), (("left", 2), 0), ("left", 2, 0)]
    for fault in faults:
        for k in (3, 4, 5):
            check_bounded(1, 1, fault, k)
        check_unrestricted(1, fault)
    print("depth 1: complete physical constraint checks for every fault type")
    for position in (1, 2):
        check_bounded(1, 4, (("bridge", position), 0), 3)
    print("stretched depth 1: complete checks for intermediate path faults")
    for h in (1, 2, 4, 8, 10):
        check_root_example(h)
    print("explicit unrestricted root fault checked through depth 10")
