from itertools import product
from math import comb, gcd

from check import run


ARROWS = ((0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3))


def bridge_sums(p, q, depths):
    values = [0, 0, 0]
    for i, depth in enumerate(reversed(depths)):
        laps, residue = divmod(depth, 3)
        values[residue] += p**i * q**laps
    return values


def verify_depth_graph():
    states = {(0, 0, 0)}
    for seed in ((1, 0, 0), (1, 1, 0), (2, 1, 0)):
        states.update(seed[i:] + seed[:i] for i in range(3))
    assert states == {
        h for h in product(range(3), repeat=3)
        if min(h) == 0 and all(h[i] <= h[(i + 1) % 3] + 1 for i in range(3))
    }
    seen = {(0, 0, 0)}
    pending = list(seen)
    while pending:
        state = pending.pop()
        for i in range(3):
            updated = list(state)
            updated[i] = state[(i + 1) % 3] + 1
            increase = min(updated)
            normalized = tuple(value - increase for value in updated)
            assert increase >= 0 and normalized in states
            if normalized not in seen:
                seen.add(normalized)
                pending.append(normalized)
    assert seen == states


def path_weight(path, weights):
    value = 1
    for edge in zip(path, path[1:]):
        value *= weights[edge]
    return value


def verify_arbitrary_schedules():
    weights = dict(zip(ARROWS, (2, 3, 5, 7, 11, 13, 17)))
    p, q = 30, 1001
    checked = 0
    for length in range(6):
        for schedule in product(range(6), repeat=length):
            matrix, paths = run(6, ARROWS, weights, schedule)
            for v in range(3):
                pure, = (path for path in paths[v] if path[-1] < 3)
                spine = pure[:-1]
                depth_by_exit = {
                    path.index(3) - 1: len(path) - 1 - path.index(3)
                    for path in paths[v] if path[-1] >= 3
                }
                assert set(depth_by_exit) == {i for i, node in enumerate(spine) if node == 0}
                depths = [depth_by_exit[i] for i in sorted(depth_by_exit, reverse=True)]
                assert depths == sorted(depths)
                bridge_values = bridge_sums(p, q, depths)
                prefix = path_weight(pure[:spine.index(0) + 1], weights) if depths else 1
                for r in range(3):
                    factor = 17 * prefix * path_weight(range(3, 4 + r), weights)
                    assert matrix[v][3 + r] == factor * bridge_values[r]
            checked += 1
    return checked


def sweep_schedule(counts, terminal):
    word = []
    current = 0
    for count in counts + [terminal]:
        assert count >= current
        word.extend((5, 4, 3) * (count - current))
        word.extend((2, 1, 0))
        current = count
    return word


def verify_collision(p, q, left, right):
    assert left != right and len(left) == len(right)
    assert bridge_sums(p, q, [3 * k for k in left]) == bridge_sums(p, q, [3 * k for k in right])
    terminal = max(left[-1], right[-1])
    weights = dict(zip(ARROWS, (p, 1, 1, q, 1, 1, 17)))
    a, paths_a = run(6, ARROWS, weights, sweep_schedule(left, terminal))
    b, paths_b = run(6, ARROWS, weights, sweep_schedule(right, terminal))
    assert a == b and paths_a[0] != paths_b[0]


if __name__ == "__main__":
    verify_depth_graph()
    schedules = verify_arbitrary_schedules()
    for p, q, r, s in ((2, 5, 9, 4), (3, 4, 15, 12), (12, 18, 4, 3), (200, 300, 6, 6)):
        a, b = p**r, q**s
        assert comb(r + s, r) > max(a, b) // gcd(a, b)
    cases = [
        (2, 5, [0, 0, 0, 0, 3], [1] * 5),
        (3, 4, [0, 0, 1, 4, 5], [2] * 5),
        (12, 18, [0, 1, 1, 4], [1, 1, 3, 3]),
        (5, 1, [0], [1]),
        (1, 5, [0] * 5 + [2], [1] * 6),
    ]
    cases += [
        (2, 2**u - 1, [0] * u + [1] * (u - 1) + [3], [1] * (2 * u))
        for u in range(2, 21)
    ]
    for case in cases:
        verify_collision(*case)
    print(f"Verified ten depth states, the row formula on {schedules} schedules, "
          f"and {len(cases)} exact matrix collisions.")
