"""Check the prescribed-source classification with terminal enumeration and physical constraints."""

from itertools import combinations, product
from random import Random

import z3

from rounded_tree_check import make_network


def candidates(h, sources):
    n = 1 << h
    solutions = []
    for b in (-1, 0, 1):
        residues = [b] * (2 * n)
        for v in range(1, 2 * n):
            level = h + 1 - v.bit_length()
            parent_value = b if v == 1 else residues[v // 2]
            residues[v] = parent_value - (-1)**level * sources.get(v, 0)
        currents = tuple((r + 1) % 3 - 1 for r in residues[n:])
        if sum(currents) + sum(sources.values()) == n * b:
            solutions.append((b, currents))
    return solutions


def terminal_assignments(h, sources):
    n = 1 << h
    for currents in product((-1, 0, 1), repeat=n):
        total = [sources.get(v, 0) for v in range(2 * n)]
        for v, current in enumerate(currents, start=n):
            total[v] += current
        for v in range(n - 1, 0, -1):
            left, right = total[2 * v:2 * v + 2]
            if (left - right) % 3:
                break
            total[v] += left + right
        else:
            yield total[1], currents


def enumerate_terminals(h, sources):
    n = 1 << h
    return sorted((total // n, currents) for total, currents in terminal_assignments(h, sources)
                  if total in (-n, 0, n))


def check_cross_tree(h):
    sites = range(1, 2 << h)
    # Reversing the source and all terminal currents negates the root total.
    # A +1 and a -1 in opposite trees can coexist if their root totals cancel.
    totals = {v: {total for total, _ in terminal_assignments(h, {v: 1})} for v in sites}
    for u, v in product(sites, repeat=2):
        feasible = not totals[u].isdisjoint(totals[v])
        assert feasible == (abs(u.bit_length() - v.bit_length()) <= 1), (h, u, v)
    print(f"depth {h}, {len(sites)**2} cross-tree exchanges checked")


def check_profiles():
    rng = Random(41)
    for h in (1, 2, 3, 4, 5):
        n = 1 << h
        for u in range(1, 2*n):
            size = n >> (u.bit_length() - 1)
            for t in range(-2 * size - 1, 2 * size + 2):
                assert bool(candidates(h, {u: t})) == (t in (-2*size, -size, 0, size, 2*size))
        for u, v in combinations(range(1, 2*n), 2):
            profiles = candidates(h, {u: 1, v: -1})
            valid = u.bit_length() == v.bit_length() or u == v // 2
            assert len(profiles) == int(valid)
            if profiles:
                assert profiles[0][0] == 0
        if h <= 3:
            for _ in range(12):
                sources = {v: rng.randrange(-3, 4) for v in range(1, 2*n)}
                assert candidates(h, sources) == enumerate_terminals(h, sources)
        print(f"depth {h}, all single-site spectra and all same-tree exchange pairs checked")


def physical_field(h, sources, b, left_currents):
    n = 1 << h
    field = {}
    for side, currents in (("left", left_currents), ("right", [-b] * n)):
        totals = [sources.get(v, 0) if side == "left" else 0 for v in range(2*n)]
        for v, current in enumerate(currents, start=n):
            totals[v] += current
        for v in range(n - 1, 0, -1):
            totals[v] += totals[2*v] + totals[2*v+1]
        height = {1: n*b if side == "left" else 0}
        for child in range(2, 2*n):
            numerator = 2 * totals[child] + totals[child ^ 1]
            assert numerator % 3 == 0
            height[child] = height[child // 2] + numerator // 3
        for site, value in height.items():
            for j in range(2):
                field[(side, site), j] = value
        for site, current in enumerate(currents, start=n):
            for j in range(4):
                field[side, site, j] = height[site] + current
    return field


def check_physical(h):
    graph, _, edge = make_network(h)
    n = 1 << h
    examples = [{}, {1: n}, {1: n - 1}, {2: 1, 3: -1}]
    if h >= 2:
        examples += [{1: 1, 4: -1}, {2: 1, 4: -1}, {3: -2, 4: 1, 7: -1}]
    z = {v: z3.Int(f"z{i}") for i, v in enumerate(graph)}
    for sources in examples:
        solver = z3.SolverFor("QF_LIA")
        solver.add(z[edge[1]] == 0)
        fields = [physical_field(h, sources, b, currents) for b, currents in candidates(h, sources)]
        for v in graph:
            target = 0
            if len(v) == 2:
                (side, site), _ = v
                if side == "left":
                    target = 2 * sources.get(site, 0)
            imbalance = sum(z[v] - z[u] for u in graph[v])
            solver.add(imbalance >= target - 1, imbalance <= target + 1)
            assert all(abs(sum(f[v] - f[u] for u in graph[v]) - target) <= 1 for f in fields)
        if h >= 2:
            # Apply the local equal-height lemma at this size. The solver still
            # receives the original vertex inequalities and no boundary formula.
            for side in ("left", "right"):
                for site in range(1, 2*n):
                    solver.add(z[(side, site), 0] == z[(side, site), 1])
                for site in range(n, 2*n):
                    solver.add([z[side, site, j] == z[side, site, 0] for j in (1, 2, 3)])
        for field in fields:
            solver.add(z3.Or([z[v] != field[v] for v in graph]))
        assert solver.check() == z3.unsat, (h, sources)
    method = "raw inequalities" if h == 1 else "using local equal-height lemma"
    print(f"depth {h}, {len(examples)} physical source patterns, all fields checked ({method})")


if __name__ == "__main__":
    check_profiles()
    for depth in (1, 2, 3):
        check_cross_tree(depth)
    check_physical(1)
    check_physical(2)
