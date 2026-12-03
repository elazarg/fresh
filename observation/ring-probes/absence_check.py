"""Exhaustive small-ring checks for absence.md. Run with Python 3."""

from itertools import combinations
from math import gcd


def check_ring(half_size):
    site_count = 2 * half_size
    sites = range(site_count)
    evens = set(range(0, site_count, 2))
    odds = set(sites) - evens
    steps = {step for step in range(1, half_size) if gcd(step, site_count) == 1}
    all_steps = frozenset(steps)
    holes = {step: {0, step} for step in steps}
    outcomes_by_size = []

    for size in range(half_size + 1):
        # Complementing gives probes from size site_count down through half_size.
        outcomes = set()
        for points in combinations(sites, size):
            complement = set(points)
            fits = {
                step
                for step in steps
                if any(
                    all((hole - shift) % site_count in complement for hole in holes[step])
                    for shift in sites
                )
            }
            absent = all_steps - fits
            assert fits == {
                step
                for step in steps
                if any((point + step) % site_count in complement for point in complement)
            }
            if size == half_size:
                assert absent == (all_steps if complement in (evens, odds) else set())
            outcomes.add(absent)
        outcomes_by_size.append(outcomes)

    # Below half_size the complement is larger than any independent set.
    for step in steps:
        assert all(
            any((point + step) % site_count in points for point in points)
            for points in map(set, combinations(sites, half_size + 1))
        )

    assert outcomes_by_size[half_size - 1] == {
        frozenset(), all_steps, *(frozenset({step}) for step in steps)
    }

    is_prime = all(half_size % divisor for divisor in range(2, half_size))
    if is_prime or half_size in (4, 6, 9):
        attainable = set(outcomes_by_size[half_size])
        for extra in range(1, half_size - 1):
            attainable.update(outcomes_by_size[half_size - extra])
            expected = {all_steps}
            for size in range((extra + 1) // 2 + 1):
                expected.update(map(frozenset, combinations(steps, size)))
            assert attainable == expected

    if half_size in (8, 10):
        complement = (evens - {0, 2, half_size, half_size + 2}) | {1, half_size + 1}
        probe = set(sites) - complement
        assert len(probe) == half_size + 2
        assert {
            step
            for step in steps
            if not any(
                {(point + shift) % site_count for point in probe}.isdisjoint(holes[step])
                for shift in sites
            )
        } == {1, half_size - 1}


if __name__ == "__main__":
    for half_size in range(3, 11):
        check_ring(half_size)
        print(f"Verified {2 * half_size} sites", flush=True)
