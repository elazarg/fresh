"""Check coordinate reordering in a fixed signed pattern, and a six-cycle constraint."""

from itertools import permutations, product
from pathlib import Path
from runpy import run_path


PILOT = run_path(str(Path(__file__).with_name("pilot-knots.py")))


def reflected_cloud(n, step):
    marks = {}
    for i in range(n):
        for j in (i, (i + step) % n):
            for sx, sy in product((1, -1), repeat=2):
                for high in (False, True):
                    z = (5*n + 2*j + (sy < 0)) if high else (3*n - 2*i + (sx < 0))
                    point = (sx*(j+1), sy*(i+1), z)
                    sign = (-1)**((j != i) + high + (sx < 0) + (sy < 0))
                    assert point not in marks
                    marks[point] = sign
    return marks


def reorder_5grid(p):
    x, y, z = p
    new_col = 3*(abs(x)-1) % 5
    new_row = 3*(abs(y)-1) % 5
    new_x = (new_col+1) * (1 if x > 0 else -1)
    new_y = (new_row+1) * (1 if y > 0 else -1)
    new_z = 25 + 2*new_col + (y < 0) if z >= 25 else 15 - 2*new_row + (x < 0)
    return new_x, new_y, new_z


def grid_crossings(n, step):
    count = 0
    for row, col in product(range(n), repeat=2):
        lo_x, hi_x = sorted((row, (row+step) % n))
        lo_y, hi_y = sorted((col, (col-step) % n))
        count += lo_x < col < hi_x and lo_y < row < hi_y
    return count


def test_reflections():
    old = reflected_cloud(5, 2)
    new = reflected_cloud(5, 1)
    old_edges, _ = PILOT["verify_graph"](old)
    new_edges, _ = PILOT["verify_graph"](new)
    assert {reorder_5grid(p): sign for p, sign in old.items()} == new
    assert {tuple(sorted(map(reorder_5grid, e))) for e in old_edges} == new_edges
    for axis in range(3):
        assert len({p[axis] for p in old}) == len({p[axis] for p in new})
        labels = {(p[axis], reorder_5grid(p)[axis]) for p in old}
        assert len(labels) == len({p[axis] for p in old})
    assert grid_crossings(5, 2) == 3
    assert all(grid_crossings(n, 1) == 0 for n in range(2, 31))
    _, certified = PILOT["verify_graph"](PILOT["vertices"]())
    assert PILOT["verify_knot"](certified) == 3


def test_six_cycles():
    crosses = 0
    for xs, ys in product(permutations(range(3)), repeat=2):
        rows = {y: [xs[x] for x in range(3) if x != y] for y in range(3)}
        cols = {x: [ys[y] for y in range(3) if x != y] for x in range(3)}
        crossing = any(min(rows[y]) < xs[x] < max(rows[y]) and
                       min(cols[x]) < ys[y] < max(cols[x])
                       for x, y in product(range(3), repeat=2))
        assert crossing == (xs.index(1) == ys.index(1))
        crosses += crossing
    assert crosses == 12


if __name__ == "__main__":
    test_reflections()
    test_six_cycles()
    print("Same signed 80-point incidence admits trefoil and staircase orders.")
    print("Six-cycle test agrees for all 36 order pairs: 12 crossings, 24 legal.")
