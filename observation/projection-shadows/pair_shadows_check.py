"""Exact checks for full pair support with an identifiable joint law."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb

import sympy as sp
import z3


def subsets(labels, size):
    return {sum(1 << i for i in subset) for subset in combinations(labels, size)}


def crosses(left, right, full):
    return all((left & right, left & (full ^ right), right & (full ^ left),
                full ^ (left | right)))


def questions(m):
    k = m // 2
    full = (1 << m) - 1
    if m % 2 == 0:
        extra = (1 << (k - 1)) - 1
        ordinary = {a for a in subsets(range(m), k)
                    if a < (full ^ a) and crosses(a, extra, full)}
    else:
        extra = (1 << k) - 1
        ordinary = {a | (1 << (m - 1)) for a in subsets(range(m - 1), k - 1) if a & extra}
    return sorted(ordinary | {extra})


def affine_cube_points(m, columns):
    # Pick independent tests. Their bits and sum(w)=1 fix all barycentric coordinates.
    tests = [[1] * m] + [[(a >> i) & 1 for i in range(m)] for a in columns]
    pivots = sp.Matrix(tests).T.rref()[1]
    assert len(pivots) == m and pivots[0] == 0
    inverse = sp.Matrix([tests[j] for j in pivots]).inv()
    denominator = int(sp.ilcm(*(entry.q for entry in inverse)))
    rows = [[int(x * denominator) for x in row] for row in inverse.tolist()]
    candidates = []
    for bits in product((0, 1), repeat=m - 1):
        pattern = (1,) + bits
        weights = [sum(a * b for a, b in zip(row, pattern)) for row in rows]
        if all(sum(w * a for w, a in zip(weights, test)) in (0, denominator)
               for test in tests[1:]):
            candidates.append(tuple(weights))
    units = {tuple(denominator * int(i == j) for j in range(m)) for i in range(m)}
    return len(candidates), set(candidates) == units


def check(m):
    k = m // 2
    full = (1 << m) - 1
    columns = questions(m)
    threshold = comb(m - 1, k - 1) + m - 3 * k
    assert len(columns) == threshold
    assert all(crosses(a, b, full) for a, b in combinations(columns, 2))
    candidate_count, only_rows = affine_cube_points(m, columns)
    assert only_rows
    # For the ambiguity construction above the threshold, integer masses with
    # ordinary entries 1 and center m-2k+1 give balanced columns in the standard array.
    standard = [a | (1 << (m - 1)) for a in sorted(subsets(range(m - 1), k - 1))]
    masses = [1] * (m - 1) + [m - 2 * k + 1]
    assert 2 * (masses[-1] + k - 1) == sum(masses)
    last = standard[:threshold + 1]
    occupied = [tuple((a >> i) & 1 for a in last) for i in range(m)]
    assert all(any(row) for row in occupied)
    for j, l in combinations(range(len(last)), 2):
        table = Counter()
        for row, mass in zip(occupied, masses):
            table[row[j], row[l]] += mass
        assert table[0, 0] == table[1, 1] and table[0, 1] == table[1, 0]
    print(f"{m} states, {threshold} questions, {candidate_count} binary points in affine hull")


def has_unique_pair_marginals(rows, dimensions):
    weights = [z3.Real(f"mass{s}") for s in range(1 << dimensions)]
    solver = z3.Solver()
    solver.add([w >= 0 for w in weights])
    solver.add(z3.Sum(weights) == len(rows))
    for size in (1, 2):
        for bits in combinations(range(dimensions), size):
            mask = sum(1 << bit for bit in bits)
            solver.add(z3.Sum([w for s, w in enumerate(weights) if s & mask == mask]) ==
                       sum(row & mask == mask for row in rows))
    # An alternative to unit mass per row must change at least one occupied mass.
    solver.add(z3.Or([weights[row] != 1 for row in rows]))
    verdict = solver.check()
    assert verdict in (z3.sat, z3.unsat)
    return verdict == z3.unsat


def small_capacity(m):
    full = (1 << m) - 1
    def canonical(a):
        return min(a, a ^ full)

    columns = [a for a in range(1, full) if canonical(a) == a and
               min(a.bit_count(), m - a.bit_count()) >= 2]
    families = {}
    def extend(chosen, available):
        if len(chosen) >= 2:
            families.setdefault(len(chosen), set()).add(chosen)
        for j, a in enumerate(available):
            extend(chosen + (a,), [b for b in available[j+1:] if crosses(a, b, full)])
    extend((), columns)

    relabelings = []
    for permutation in permutations(range(m)):
        relabelings.append({a: canonical(sum(1 << permutation[i] for i in range(m)
                                             if a & (1 << i))) for a in columns})
    for d in sorted(families, reverse=True):
        remaining = families[d]
        while remaining:
            design = remaining.pop()
            remaining.difference_update(tuple(sorted(rel[a] for a in design)) for rel in relabelings)
            rows = {sum(((a >> i) & 1) << j for j, a in enumerate(design)) for i in range(m)}
            if len(rows) < m:
                continue
            if all(2 * a.bit_count() == m for a in design):
                if any((row ^ ((1 << d) - 1)) not in rows for row in rows):
                    continue  # Flipping the uniform law gives a distinct feasible law.
            if has_unique_pair_marginals(rows, d):
                return d
    return None


if __name__ == "__main__":
    for m, expected in ((4, 2), (5, None), (6, 4)):
        assert small_capacity(m) == expected
        print(f"{m} states, exhaustive small capacity = {expected}")
    for m in range(7, 12):
        check(m)
