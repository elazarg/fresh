"""Exact small-state checks for the scheduling notes. Uses only Python's standard library."""

from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, product


def batch_cost(sizes):
    return sum(size * weight for size, weight in zip(sorted(sizes), range(len(sizes), 0, -1)))


@cache
def single_optimum(remaining, active, pause_cost):
    """Bellman search over every possible next unit of service, including interruptions."""
    if not any(remaining):
        return 0
    n = sum(size > 0 for size in remaining)
    choices = []
    for job, size in enumerate(remaining):
        if size == 0:
            continue
        delay = pause_cost if active >= 0 and active != job else 0
        after = list(remaining)
        after[job] -= 1
        next_active = job if after[job] else -1
        choices.append(n * (1 + delay) + single_optimum(tuple(after), next_active, pause_cost))
    return min(choices)


def check_single():
    count = 0
    for m, running, pause_cost in product(range(4), range(1, 7), range(1, 4)):
        for waiting in combinations_with_replacement(range(1, 6), m):
            finish_first = (m + 1) * running + batch_cost(waiting)
            gain = sum(max(running - size, 0) for size in waiting) - (m + 1) * pause_cost
            optimum = single_optimum((running, *waiting), 0, pause_cost)
            assert finish_first - max(0, gain) == optimum
            count += 1
    return count


def check_quantum(releases, sizes, quantum, pause_cost):
    """Compare every tagged response to its virtual busy period on one deterministic path."""
    n = len(releases)
    remaining = list(sizes)
    pauses = [0] * n
    completed = [None] * n
    now = 0
    while any(remaining):
        ready = [j for j in range(n) if releases[j] <= now and remaining[j]]
        if not ready:
            now = min(releases[j] for j in range(n) if remaining[j])
            continue
        job = ready[-1]  # jobs are in increasing order of original arrival
        step = min(quantum, remaining[job])
        now += step
        remaining[job] -= step
        if remaining[job] == 0:
            completed[job] = now
        elif any(releases[j] <= now and remaining[j] for j in range(job + 1, n)):
            pauses[job] += 1
            now += pause_cost  # disposition of all arrivals decided at END of this interval

    augmented = [size + pause_cost * (size // quantum) for size in sizes]
    for j in range(n):
        assert pauses[j] <= sizes[j] // quantum
        virtual_end = releases[j] + quantum + pause_cost + augmented[j]
        for later in range(j + 1, n):
            if releases[later] >= virtual_end:
                break
            virtual_end += augmented[later]
        assert completed[j] <= virtual_end


def two_server_cost(arrival_times, rule):
    """Solve the finite time-grid model, or evaluate a specified online policy."""
    initial = (1, 1, 4)
    releases = (0, 0, 0) + arrival_times
    sizes = initial + (4,) * len(arrival_times)

    @cache
    def cost(now, remaining):
        if not any(remaining):
            return 0
        ready = [j for j, size in enumerate(remaining) if size and releases[j] <= now]
        by_size = sorted(ready, key=lambda j: (remaining[j], j))
        if rule == 'optimum':
            actions = combinations(ready, min(2, len(ready)))
        elif rule == 'start_long' and now == 0:
            actions = [(0, 2)]
        else:
            actions = [by_size[:2]]
        totals = []
        for jobs in actions:
            after = list(remaining)
            for job in jobs:
                after[job] -= 1
            totals.append(len(ready) + cost(now + 1, tuple(after)))
        return min(totals)

    return cost(0, sizes)


if __name__ == "__main__":
    mu = Fraction(1, 10000)
    expected_square = 9 / (1 - mu) ** 2 + 3 * mu / (1 - mu) ** 3
    no_arrival_lower_bound = 1 - 3 * mu
    saving = (Fraction(2, 5) + 90) * no_arrival_lower_bound - 10 * expected_square
    assert saving > Fraction(35, 100)
    print(f"Constant-gap conditional saving certified above {float(saving):.6f} (rounded)")
    print(f"Single-server batch states verified: {check_single()}")
    quantum_cases = 0
    for sizes in product((1, 3, 6), repeat=4):
        for gaps in product((1, 2, 3), repeat=3):
            releases = (0, gaps[0], sum(gaps[:2]), sum(gaps))
            for quantum, pause_cost in product((1, 2, 3), (1, 2)):
                check_quantum(releases, sizes, quantum, pause_cost)
                quantum_cases += 1
    print(f"Quantum sample paths verified: {quantum_cases}")
    for arrivals in ((), (2,), (3,), (2, 3)):
        opt = two_server_cost(arrivals, 'optimum')
        early_long = two_server_cost(arrivals, 'start_long')
        srpt = two_server_cost(arrivals, 'srpt')
        assert opt == early_long == 7 + 4 * len(arrivals) + int(len(arrivals) == 2)
        assert srpt == opt + int(len(arrivals) == 2)
        print(f"Release times {arrivals}: optimum {opt}, start long {early_long}, SRPT {srpt}")
