from itertools import combinations
from random import Random


def witness_tick(distance, masses):
    return [
        [sum(w for a, b, w in zip(row, other, masses) if a != b) for other in distance]
        for row in distance
    ]


def orbit(distance, masses, ticks):
    history = [distance]
    for _ in range(ticks):
        history.append(witness_tick(history[-1], masses))
    return history


def equilateral(masses):
    return [[0 if i == j else sum(masses) for j in range(len(masses))] for i in range(len(masses))]


def diameter(distance):
    return max(map(max, distance))


def ultrametric(distance):
    return all(sorted((distance[i][j], distance[j][k], distance[k][i]))[1]
               == max(distance[i][j], distance[j][k], distance[k][i])
               for i, j, k in combinations(range(len(distance)), 3))


def chain(levels):
    return [1, 1] + [1 << j for j in range(1, levels)]


def check_chains():
    for levels in range(1, 10):
        masses = chain(levels)
        history = orbit(equilateral(masses), masses, 2 * levels + 3)
        total = sum(masses)
        for t, matrix in enumerate(history):
            expected = 3 * total // 4 if t % 2 and t < 2 * (levels - 1) else total
            assert diameter(matrix) == expected
        assert history[2 * levels - 2] == history[2 * levels - 1]

        # Scale the chain masses by four to keep both spectator masses integral.
        masses = [4 * m for m in masses] + [3 * total, 8 * total]
        history = orbit(equilateral(masses), masses, 2 * levels + 4)
        for t, matrix in enumerate(history):
            expected = 15 * total if t % 2 == 0 else (11 if t < 2 * levels else 12) * total
            assert diameter(matrix) == expected
        assert history[2 * levels] == history[2 * levels + 2]
        assert history[2 * levels + 1] == history[2 * levels + 3]


def check_staircase():
    stages = (1, 3, 5)
    base = 16 * 2 ** max(stages)
    terminal = [i * base // 16 for i in (17, 18, 19)]
    masses = [base, 2 * base]
    for levels, target in zip(stages, terminal):
        masses.extend(target * weight // 2 ** levels for weight in chain(levels))
    total = sum(masses)
    history = orbit(equilateral(masses), masses, 2 * max(stages) + 4)
    for t, matrix in enumerate(history):
        if t % 2 == 0:
            expected = total
        else:
            expected = 2 * base + max([base] + [value for stage, value in zip(stages, terminal)
                                                 if stage <= t // 2])
        assert diameter(matrix) == expected


def check_uniform_copies():
    for levels in range(1, 6):
        masses = chain(levels)
        owners = [i for i, m in enumerate(masses) for _ in range(m)]
        total = len(owners)

        def lift(matrix):
            return [[0 if a == b else 2 if x == y else matrix[x][y]
                     for b, y in enumerate(owners)] for a, x in enumerate(owners)]

        weighted = orbit(equilateral(masses), masses, 2 * levels + 2)
        uniform = orbit(lift(weighted[0]), [1] * total, 2 * levels + 2)
        assert uniform == [lift(matrix) for matrix in weighted]


def random_ultrametric(n, rng):
    distance = [[0] * n for _ in range(n)]
    groups = [[i] for i in range(n)]
    height = 0
    while len(groups) > 1:
        height += 1
        take = rng.sample(range(len(groups)), rng.randrange(2, len(groups) + 1))
        blocks = [groups[i] for i in take]
        groups = [group for i, group in enumerate(groups) if i not in take]
        for first, second in combinations(blocks, 2):
            for i in first:
                for j in second:
                    distance[i][j] = distance[j][i] = height
        groups.append(sum(blocks, []))
    return distance


def check_ultrametrics():
    rng = Random(65088)
    checked = 0
    for n in range(3, 10):
        limit = 2 * (n - 2)
        for _ in range(100):
            masses = [rng.randrange(1, 10) for _ in range(n)]
            initial = random_ultrametric(n, rng)
            history = orbit(initial, masses, limit + 3)
            even, odd = history[limit:limit + 2]
            assert [even, odd] == history[limit + 2:limit + 4]
            assert ultrametric(even)
            assert (even == odd) == ultrametric(odd)
            checked += 1
    assert witness_tick([[0, 7], [7, 0]], [2, 3]) == [[0, 5], [5, 0]]
    return checked


if __name__ == "__main__":
    check_chains()
    check_staircase()
    check_uniform_copies()
    checked = check_ultrametrics()
    print(f"Exact diameter traces, uniform simulations, and {checked} finite ultrametric orbits passed.")
