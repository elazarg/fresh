from random import Random
from math import exp
from itertools import combinations
from shifts_erasures_rhythms import DIRS, move, component, connected, hole_free


def excess(points):
    remaining = set(points)
    count = -1
    while remaining:
        remaining -= component(remaining, next(iter(remaining)))
        count += 1
    return count


def score(points):
    return sum(excess(points ^ {move(q, direction) for q in points})
               for direction in DIRS[::2])


def search():
    rng = Random(972109)
    best = {}
    for run in range(60):
        side = 4 + run % 6
        box = set((x, y) for x in range(side) for y in range(side))
        points = set(box)
        value = score(points)
        for step in range(3000):
            boundary = sorted({move(q, d) for q in points for d in DIRS}
                              & box)
            q = rng.choice(boundary)
            candidate = points ^ {q}
            if len(candidate) < 2 or not connected(candidate) or not hole_free(candidate):
                continue
            new = score(candidate)
            temperature = 2.5 * (1 - step / 3000) + 0.08
            if new <= value or rng.random() < exp((value-new)/temperature):
                points, value = candidate, new
                best[side] = min(best.get(side, value), value)
                if value == 0:
                    assert all(connected(points ^ {move(q, d) for q in points})
                               for d in DIRS[::2])
                    print("counterexample", sorted(points))
                    return
    print("best total component excess by box side", best)


def check_box(side):
    box = [(x, y) for x in range(side) for y in range(side)]
    for size in range(2, len(box) + 1):
        for selection in combinations(box, size):
            patch = set(selection)
            if connected(patch) and hole_free(patch) and score(patch) == 0:
                return selection
    return None


if __name__ == "__main__":
    assert check_box(4) is None
    print("exact 4 by 4 box check passed", flush=True)
    search()
