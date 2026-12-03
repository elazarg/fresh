from fractions import Fraction
from itertools import combinations
from math import lcm
from random import Random

from equal_mass_cascade_check import equilateral, orbit, random_ultrametric


def stages(masses, ticks):
    current = [frozenset({i}) for i in range(len(masses))]

    def weight(block):
        return sum(masses[i] for i in block)

    answer = []
    for _ in range(ticks):
        current.sort(key=weight, reverse=True)
        answer.append([(weight(block), block) for block in current])
        by_mass = {}
        for block in current:
            by_mass.setdefault(weight(block), []).append(block)
        current = [frozenset().union(*group) for group in by_mass.values()]
    return answer


def measure_gap(matrix):
    distinct = sorted({distance for row in matrix for distance in row})
    return distinct[-1] - distinct[-2]


def regular(blocks):
    return len({weight for weight, _ in blocks[1:]}) >= 2


def root_assertions(masses, initial, ticks):
    history = orbit(initial, masses, 2 * ticks)
    gaps = [measure_gap(history[2 * tick + 1]) for tick in range(ticks)]
    return gaps


def check_explicit_reset():
    masses = [24, 10, 9, 6, 6, 3, 3, 2, 2, 2]
    rows = stages(masses, 6)
    gaps = root_assertions(masses, equilateral(masses), 6)
    assert gaps[:2] == [1, 2]
    assert rows[1][1][0] == 12
    assert [mass for mass, _ in rows[3]][:2] == [24, 24]
    assert [mass for mass, _ in rows[4]][:2] == [48, 10]
    assert rows[1][1][1] < rows[4][0][1]
    # A unique leader with tied runners can have gap larger than the runner.
    masses = [10, 2, 2]
    assert root_assertions(masses, equilateral(masses), 4) == [8, 10, 10, 10]


def earliest_up_intervals(gaps, step):
    intervals = []
    candidate = None
    for end, value in enumerate(gaps):
        if candidate is not None and value - gaps[candidate] >= step:
            intervals.append((candidate, end))
            candidate = None
        elif candidate is None or value < gaps[candidate]:
            candidate = end
    return intervals


def check_stack(masses, rows, gaps, step):
    intervals = earliest_up_intervals(gaps, step)
    good_ends = set()
    for start, end in intervals:
        if all(regular(row) and row[0][0] > row[1][0] > row[2][0]
               for row in rows[start:end+1]):
            assert rows[end][1][0] - rows[start][1][0] >= step
            good_ends.add(end)

    records = []
    charges = []
    for tick, row in enumerate(rows):
        if not regular(row):
            break
        if tick > 0 and rows[tick-1][0][0] == rows[tick-1][1][0]:
            leader, block = row[0]
            assert leader >= 2 * rows[tick-1][0][0]
            cut = len(records)
            while cut and records[cut-1][0] > row[1][0]:
                cut -= 1
            popped = records[cut:]
            assert all(record < block for _, record in popped)
            assert len(popped) ** 2 * step <= 36 * leader
            charges.extend(popped)
            records = records[:cut]
        if tick in good_ends:
            item = row[1]
            assert not records or item[0] - records[-1][0] >= step
            records.append(item)
    assert len(records) ** 2 * step <= 36 * sum(masses)
    assert len(records) + len(charges) == len(good_ends)
    return bool(charges)


def check_prime_tree():
    # Terminal 1 is born at stage one across seven leaves. Terminal
    # 13/11 is born at stage two across three-leaf and five-leaf fans.
    second = Fraction(13, 11)
    values = [Fraction(3), Fraction(7, 10), Fraction(17, 20)]
    values += [Fraction(1, 7)] * 7
    values += [second / 6] * 3 + [second / 10] * 5
    scale = lcm(*(value.denominator for value in values))
    masses = [int(value * scale) for value in values]
    rows = stages(masses, 4)
    assert len(rows[1]) == 6
    assert [m for m, _ in rows[1]].count(second * scale / 2) == 2
    assert len(rows[2]) == 5
    assert rows[2][1][0] == second * scale
    gaps = root_assertions(masses, equilateral(masses), 4)
    assert gaps == [Fraction(3, 20) * scale, Fraction(3, 20) * scale,
                    Fraction(2, 11) * scale, Fraction(2, 11) * scale]


def main():
    check_explicit_reset()
    check_prime_tree()
    rng = Random(91385)
    checked = 0
    resets = 0
    templates = [[24, 10, 9, 6, 6, 3, 3, 2, 2, 2]]
    for n in range(3, 13):
        for _ in range(28):
            templates.append([rng.randrange(1, 17) for _ in range(n)])
    for masses in templates:
        ticks = len(masses) + 3
        rows = stages(masses, ticks)
        gaps = root_assertions(masses, equilateral(masses), ticks)
        for row, value in zip(rows, gaps):
            if regular(row):
                weights = [mass for mass, _ in row]
                sums = sorted({a + b for a, b in combinations(weights, 2)})
                assert value == sums[-1] - sums[-2] <= weights[1]
        for step in (1, 2, 3, 5, 8):
            resets += check_stack(masses, rows, gaps, step)
        initial = random_ultrametric(len(masses), rng)
        gaps = root_assertions(masses, initial, ticks)
        assert gaps[-1] == gaps[-2]
        checked += 1
    assert resets
    print(f"{checked} direct equilateral and nested ultrametric tests passed; {resets} nonempty stack-pop cases.")


if __name__ == "__main__":
    main()
