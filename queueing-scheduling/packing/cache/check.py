"""Finite trace and cache reachability checks for the hidden-length capacity proof."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product


def check_schedule(cache_size, outputs):
    n = len(outputs)
    lengths = [1 + d for d in outputs]
    progress = [0] * n
    batches = 0

    def run(ids):
        """Return only the completed job IDs; the scheduler cannot read lengths."""
        nonlocal batches
        assert 1 <= len(ids) <= 3 and len(set(ids)) == len(ids)
        assert all(0 <= i < n and progress[i] < lengths[i] for i in ids)
        assert sum(h for h, end in zip(progress, lengths) if h < end) <= cache_size
        for i in ids:
            progress[i] += 1
        assert sum(h for h, end in zip(progress, lengths) if h < end) <= cache_size
        batches += 1
        return {i for i in ids if progress[i] == lengths[i]}

    run([0])
    terminal = []
    for i in range(n):
        ids = terminal + [i]
        if i + 1 < n:
            ids.append(i + 1)
        done = run(ids)
        assert not terminal or terminal[0] in done
        terminal = []
        if i not in done:
            for _ in range(cache_size - 3):
                if i in run([i]):
                    break
            else:  # Still live at age cache_size - 1, so next decode is terminal.
                terminal = [i]
    if terminal:
        assert run(terminal) == set(terminal)
    assert progress == lengths
    lower = 2 + sum(d - int(d == cache_size - 1) for d in outputs[:-1])
    lower += outputs[-1] - 1
    assert batches == lower
    return 2 * batches


def can_get_first_departure(cap, cache_before, reserve):
    """Search concurrent updates of a group whose true lengths are all cap."""
    @cache
    def visit(state):
        for k in range(1, len(state) + 1):
            if reserve and sum(state) + k > cap:
                continue
            for ids in combinations(range(len(state)), k):
                updated = list(state)
                for i in ids:
                    updated[i] += 1
                after = tuple(sorted(h for h in updated if h != cap))
                if sum(after) > cap:
                    continue
                if len(after) < len(state) or visit(after):
                    return True
        return False

    return visit(cache_before)


def main():
    total = 0
    for cap in (6, 9, 12, 24):
        p = Fraction(1, cap - 2)
        for n in range(1, 10):
            expectation = 0
            for marks in product((False, True), repeat=n):
                slots = check_schedule(cap, [cap - 1 if x else 1 for x in marks])
                longs = sum(marks)
                expectation += p**longs * (1 - p)**(n - longs) * slots
                total += 1
            assert expectation == 2 * (n * (1 + p * (cap - 3)) + 1 + p)
    general = 0
    for cap, n in product(range(4, 9), range(1, 5)):
        for outputs in product(range(1, cap), repeat=n):
            check_schedule(cap, outputs)
            general += 1
    for cap in range(4, 13):
        assert not can_get_first_departure(cap, (2, 2), reserve=False)
        assert not can_get_first_departure(cap, (1, 1, 1), reserve=False)
        assert can_get_first_departure(cap, (1, 1), reserve=False)
        assert not can_get_first_departure(cap, (1, 1), reserve=True)
        assert can_get_first_departure(cap, (1,), reserve=True)
    p = Fraction(1, 22)
    boundary = 1 / (2 * (1 + p * 21))
    reserve = 1 / (2 * (2 + p * 22))
    assert (boundary, reserve) == (Fraction(11, 43), Fraction(1, 6))
    print(f"Verified {total} finite hidden-output traces and exact mean clearance through n=9.")
    print(f"Verified {general} traces with arbitrary intermediate lengths (M=4,...,8).")
    print("Verified first-departure obstructions for both cache accounting rules at M=4,...,12.")
    print(f"M=24 rate suprema: boundary release {boundary}, reserve before release {reserve}.")


if __name__ == "__main__":
    main()
