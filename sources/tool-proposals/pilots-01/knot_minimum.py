"""Verify a 60-point trefoil lift and test the 8n lower boundary."""

from itertools import combinations
import argparse
from fractions import Fraction


def minimum_grid(rows):
    import z3

    n = len(rows)
    solver = z3.Solver()
    row_targets = [z3.Real(f"y_{r}") for r in range(n)]
    col_targets = [z3.Real(f"x_{c}") for c in range(n)]
    vertices = []
    x_lines, y_lines, fixed_vertical = [], [], []
    low_in_rows = {r: [] for r in range(n)}
    high_in_cols = {c: [] for c in range(n)}
    assert all(len(row) == 2 for row in rows)
    for r, row in enumerate(rows):
        solver.add(row_targets[r] != r + 1)
        solver.add(col_targets[r] != r + 1)
        for k, c in enumerate(row):
            index = len(vertices)
            sign = (-1)**k
            low, high = n - r, n + 1 + c
            vertices.extend([
                (c+1, r+1, low, sign),
                (c+1, r+1, high, -sign),
                (c+1, row_targets[r], low, -sign),
                (col_targets[c], r+1, high, sign),
            ])
            y_lines += [(index, index+2)]
            x_lines += [(index+1, index+3)]
            fixed_vertical += [(index, index+1)]
            low_in_rows[r].append(index)
            high_in_cols[c].append(index+1)
    for pair in low_in_rows.values():
        a, b = pair
        x_lines += [(a,b), (a+2,b+2)]
    for pair in high_in_cols.values():
        a, b = pair
        y_lines += [(a,b), (a+2,b+2)]
        assert vertices[a][3] == -vertices[b][3], "alternating grid marks required"

    def equals(a, b):
        return z3.And(*(vertices[a][k] == vertices[b][k] for k in (0, 1)))

    old = [a for a, b in fixed_vertical]
    new = [a for a in range(len(vertices)) if a % 4 >= 2]
    possible = {}
    for a, b in combinations(new, 2):
        if vertices[a][3] == vertices[b][3] or vertices[a][2] == vertices[b][2]:
            solver.add(z3.Not(equals(a,b)))
        else:
            possible[a,b] = equals(a,b)
    for a in new:
        for b in old:
            solver.add(z3.Not(equals(a,b)))
        solver.add(z3.PbEq([(formula,1) for pair, formula in possible.items()
                            if a in pair], 1))

    def lower(a,b):
        return z3.If(a <= b, a, b)

    def upper(a,b):
        return z3.If(a <= b, b, a)

    def disjoint(edge1, edge2):
        a,b = edge1
        c,d = edge2
        return z3.Or(*(side for k in range(3) for side in (
            upper(vertices[a][k],vertices[b][k]) <
            lower(vertices[c][k],vertices[d][k]),
            upper(vertices[c][k],vertices[d][k]) <
            lower(vertices[a][k],vertices[b][k]),
        )))

    edges = [(e,True) for e in x_lines+y_lines+fixed_vertical] + list(possible.items())
    for (e, active_e), (f, active_f) in combinations(edges,2):
        if not set(e) & set(f):
            solver.add(z3.Implies(z3.And(active_e,active_f), disjoint(e,f)))
    result = solver.check()
    if result == z3.sat:
        model = solver.model()
        realized = [tuple(Fraction(t) if isinstance(t, int)
                          else model.eval(t).as_fraction()
                          for t in v) for v in vertices]
        verify_realization(realized)
    return result


def verify_realization(realized):
    points = {v[:3]: v[3] for v in realized}
    assert len(points) == len(realized)
    edges = []
    for axis in range(3):
        lines = {}
        for point in points:
            lines.setdefault(point[:axis] + point[axis+1:], []).append(point)
        for group in lines.values():
            assert len(group) == 2
            left, right = group
            assert points[left] == -points[right]
            edges.append((left, right))
    for (a,b), (c,d) in combinations(edges, 2):
        if {a,b}.isdisjoint((c,d)):
            assert any(max(a[k], b[k]) < min(c[k], d[k])
                       or max(c[k], d[k]) < min(a[k], b[k]) for k in range(3))
    return set(edges)


def verify_sixty_point_trefoil():
    target_rows = (-5, -2, -4, -3, -1)
    target_columns = (-5, -3, -2, -4, -1)
    turns = []
    original = set()
    for row in range(5):
        for k, column in enumerate((row, (row + 2) % 5)):
            x, y = column + 1, row + 1
            new_x, new_y = target_columns[column], target_rows[row]
            low, high = 10 - 2 * row, 20 + 2 * column
            sign = (-1) ** k
            original.update(((x, y, low), (x, y, high)))
            turns.extend([
                (x, y, low, sign), (x, y, high, -sign),
                (x, new_y, low, -sign), (x, new_y, 5, sign),
                (new_x, y, high, sign), (new_x, y, 25, -sign),
            ])
    edges = verify_realization(turns)
    graph = {v[:3]: set() for v in turns}
    for a, b in edges:
        graph[a].add(b)
        graph[b].add(a)
    assert len(turns) == 60
    assert all(len(graph[v] & original) == 2 for v in original)
    for population in (original, set(graph)):
        pending = [next(iter(population))]
        visited = set(pending)
        while pending:
            for neighbor in (graph[pending.pop()] & population) - visited:
                visited.add(neighbor)
                pending.append(neighbor)
        assert visited == population
    print("Verified 60 points, 90 segments and the original 20-point cycle.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("n", type=int, nargs="*", default=[3, 4, 5])
    parser.add_argument("--completion-only", action="store_true")
    args = parser.parse_args()
    verify_sixty_point_trefoil()
    for n in [] if args.completion_only else args.n:
        if n < 3:
            parser.error("grid size must be at least three")
        print(n, minimum_grid([(i, (i+2)%n) for i in range(n)]), flush=True)
