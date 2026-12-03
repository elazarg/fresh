"""Exact rational verification of anisotropic cube repair."""
from fractions import Fraction as F
from itertools import combinations, permutations
from random import Random

import z3


def rational(value):
    return z3.RealVal(str(value))


def signed_edge(field, vertex, axis):
    other = vertex ^ (1 << axis)
    return field[vertex, axis] if other > vertex else -field[other, axis]


def integral(field, start, axes):
    total = 0
    vertex = start
    for axis in axes:
        total += signed_edge(field, vertex, axis)
        vertex ^= 1 << axis
    return total


def mixture(n, budget, errors):
    orders = list(permutations(range(n)))
    solver = z3.Solver()
    weights = [z3.Real(f'w{i}') for i in range(len(orders))]
    solver.add([w >= 0 for w in weights])
    solver.add(sum(weights) == 1)
    for i in range(n):
        loads = [sum(budget[tuple(sorted((i,j)))] for j in order[order.index(i)+1:]) for order in orders]
        solver.add(sum(w * rational(l) for w, l in zip(weights, loads)) <= rational(2*errors[i]))
    assert solver.check() == z3.sat
    result = []
    for w, order in zip(weights, orders):
        value = solver.model().eval(w)
        if value.numerator_as_long():
            result.append((F(value.numerator_as_long(), value.denominator_as_long()), order))
    return result


def check(n, budgets, errors):
    pairs = list(combinations(range(n), 2))
    budget = dict(zip(pairs, budgets, strict=True))
    vertices = range(2**n)
    edges = [(v,i) for v in vertices for i in range(n) if not v & (1 << i)]
    field = {(v,i): sum(budget[j,i] for j in range(i) if v & (1 << j)) for v,i in edges}
    for bits in range(1, 2**n):
        subset = [i for i in range(n) if bits & (1 << i)]
        obstruction = sum(budget[i,j] for i,j in combinations(subset, 2))
        assert integral(field, 0, subset) - integral(field, 0, reversed(subset)) == obstruction
        assert 2 * sum(errors[i] for i in subset) >= obstruction
    orders = mixture(n, budget, errors)
    rng = Random(11)
    fields = [field]
    if min(budgets) > 0:
        fields.append({key: F(rng.randrange(-9,10), 36)*min(budgets) for key in edges})
    background = [rng.randrange(-6,7) for _ in vertices]
    for field in fields:
        field = {(v,i): a + background[v^(1 << i)] - background[v] for (v,i),a in field.items()}
        for v in vertices:
            for i,j in pairs:
                assert abs(integral(field, v, (i,j,i,j))) <= budget[i,j]
        potential = [F() for _ in vertices]
        for weight, order in orders:
            for v in vertices:
                for root in vertices:
                    changed = (i for i in order if (v^root) & (1 << i))
                    potential[v] += weight * integral(field, root, changed) / len(vertices)
        for v,i in edges:
            assert abs(potential[v^(1 << i)] - potential[v] - field[v,i]) <= errors[i]
    print(f'{n} dimensions, {len(orders)} orders used, {len(edges)} edges checked per field')


if __name__ == '__main__':
    check(3, [1,1,1], [F(1,2)]*3)
    check(4, [1]*6, [F(3,4)]*4)
    check(4, [2,2,0,2,0,0], [1,1,1,0])
    check(5, [int(i == 0) for i,j in combinations(range(5),2)], [0]+[F(1,2)]*4)
