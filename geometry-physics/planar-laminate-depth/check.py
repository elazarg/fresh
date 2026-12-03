"""Check exact planar line fills, including continuous cell interiors."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product


def coordinate_grid(values):
    coordinates = sorted(set(map(Fraction, values)))
    middle = [(a + b) / 2 for a, b in zip(coordinates, coordinates[1:])]
    return sorted(coordinates + middle)


def fill_round(state):
    rows = defaultdict(list)
    columns = defaultdict(list)
    for x, y in state:
        rows[y].append(x)
        columns[x].append(y)
    new_state = set(state)
    for y, xs in rows.items():
        if len(xs) > 1:
            new_state.update((x, y) for x in range(min(xs) + 1, max(xs)))
    for x, ys in columns.items():
        if len(ys) > 1:
            new_state.update((x, y) for y in range(min(ys) + 1, max(ys)))
    return new_state


def fill_history(wells, required_grid_points=()):
    coordinates = (*wells, *required_grid_points)
    x_grid, y_grid = map(coordinate_grid, zip(*coordinates))
    x_indices = {value: i for i, value in enumerate(x_grid)}
    y_indices = {value: i for i, value in enumerate(y_grid)}
    state = {(x_indices[x], y_indices[y]) for x, y in wells}
    while True:
        yield {(x_grid[x], y_grid[y]) for x, y in state}
        next_state = fill_round(state)
        if next_state == state:
            break
        state = next_state


def returning_staircase(n):
    wells = [(Fraction(0), Fraction(0)), (Fraction(2), Fraction(0))]
    for i in range(2, n - 1):
        j = i // 2
        point = (2*j - 1, 2*j) if i % 2 == 0 else (2*j + 2, 2*j - 1)
        wells.append(tuple(map(Fraction, point)))
    extended_direction = (n - 2) % 2 == 0
    s = int(extended_direction)
    previous_end = max(point[s] for point in wells[:-1])
    returning_coordinate = (previous_end + wells[-1][s]) / 2
    target_coordinate = (previous_end + returning_coordinate) / 2
    if s == 0:
        wells.append((returning_coordinate, Fraction(-1)))
        target = target_coordinate, Fraction(0)
    else:
        wells.append((Fraction(-1), returning_coordinate))
        target = Fraction(0), target_coordinate
    return wells, target


def aligned_fraction(left, right, result):
    changing = [axis for axis in range(2) if left[axis] != right[axis]]
    assert len(changing) == 1
    axis = changing[0]
    assert left[1-axis] == result[1-axis]
    amount = (result[axis] - left[axis]) / (right[axis] - left[axis])
    assert 0 < amount < 1
    return amount


def check_tree(wells, target):
    connector = wells[0]
    leaf_appearances = 1
    for index, next_well in enumerate(wells[1:], start=1):
        direction = int(connector[0] == next_well[0])
        next_value = wells[index+1][direction] if index + 1 < len(wells) else Fraction(0)
        new_connector = list(connector)
        new_connector[direction] = next_value
        aligned_fraction(connector, next_well, new_connector)
        connector = tuple(new_connector)
        leaf_appearances += 1
    aligned_fraction(connector, wells[0], target)
    assert leaf_appearances + 1 == len(wells) + 1


def check_staircases():
    for n in range(4, 25):
        wells, target = returning_staircase(n)
        history = list(fill_history(wells, (target,)))
        first_seen = next(index for index, state in enumerate(history) if target in state)
        assert len(history) - 1 == first_seen == n
        for i in range(n):
            reduced = wells[:i] + wells[i+1:]
            assert target not in list(fill_history(reduced, (target,)))[-1]
        check_tree(wells, target)
    wells, target = returning_staircase(4)
    assert wells == [(0, 0), (2, 0), (1, 2), (-1, 1)]
    assert target == (0, Fraction(1, 2))
    print("Depth, all deletions, and exact laminate trees verified up to 24 wells.")


def check_small_grid():
    grid = tuple(product(range(0, 7, 2), repeat=2))
    depths = []
    for n in range(1, 6):
        largest = 0
        for wells in combinations(grid, n):
            state = set(wells)
            rounds = 0
            while True:
                new_state = fill_round(state)
                if new_state == state:
                    break
                state = new_state
                rounds += 1
            largest = max(largest, rounds)
        depths.append(largest)
    # The 4×4 input grid has no depth-five example; the all-n family does.
    assert depths == [0, 1, 2, 4, 4]
    print(f"Exhaustive 4×4 input-grid depths for 1–5 wells: {depths}.")


if __name__ == "__main__":
    check_staircases()
    check_small_grid()
