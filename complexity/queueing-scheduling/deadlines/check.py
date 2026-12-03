"""Reproduce the equal-size, single-server deadline calculation."""

from functools import cache
from itertools import combinations_with_replacement
from math import exp, factorial, floor
from random import Random


def offline_count(releases, service, deadline):
    """Search all preemptive unit-slot decisions on the integer test traces."""
    @cache
    def solve(time, remaining):
        if time >= releases[-1] + deadline:
            return 0
        best = solve(time + 1, remaining)
        for job, work in enumerate(remaining):
            if work == 0 or not releases[job] <= time < releases[job] + deadline:
                continue
            after = list(remaining)
            after[job] -= 1
            best = max(best, (work == 1) + solve(time + 1, tuple(after)))
        return best

    count = solve(0, (service,) * len(releases))
    solve.cache_clear()
    return count


def protected_count(releases, service, deadline):
    finish = 0
    count = 0
    for release in releases:
        candidate_finish = max(release, finish) + service
        if candidate_finish <= release + deadline:
            count += 1
            finish = candidate_finish
    return count


def on_time(rate, service, deadline):
    """Return (FCFS, optimal) stationary on-time probabilities for ρ < 1."""
    slack = deadline - service
    if slack < 0:
        return 0.0, 0.0
    g = 0.0
    for j in range(floor(slack / service) + 1):
        z = rate * (slack - j * service)
        g += ((-z) ** j) * exp(z) / factorial(j)
    load = rate * service
    return (1 - load) * g, g / (1 + load * g)


def capacity_at_99_percent(index):
    low, high = 0.0, 1.0
    for _ in range(52):
        middle = (low + high) / 2
        if on_time(middle, 1, 2)[index] >= 0.99:
            low = middle
        else:
            high = middle
    return low


def simulate(rate, service, deadline, samples=350_000):
    random = Random(131701)
    work_fcfs = work_protected = 0.0
    hits_fcfs = hits_protected = 0
    burn_in = 3000
    for n in range(burn_in + samples):
        gap = random.expovariate(rate)
        work_fcfs = max(0, work_fcfs - gap) + service
        work_protected = max(0, work_protected - gap)
        accepted = work_protected + service <= deadline
        if accepted:
            work_protected += service
        if n >= burn_in:
            hits_fcfs += work_fcfs <= deadline
            hits_protected += accepted
    return hits_fcfs / samples, hits_protected / samples


if __name__ == "__main__":
    cases = 0
    for releases in combinations_with_replacement(range(5), 4):
        for deadline in (2, 3, 4):
            assert offline_count(releases, 2, deadline) == protected_count(releases, 2, deadline)
            cases += 1
    print(f"Offline preemptive search agrees on {cases} trace/deadline combinations.")

    fcfs_rate, optimal_rate = (capacity_at_99_percent(i) for i in (0, 1))
    gain = 100 * (optimal_rate / fcfs_rate - 1)
    print(f"99% rates for s=1, d=2: FCFS {fcfs_rate:.11f}, optimal {optimal_rate:.11f}, gain {gain:.4f}%")

    for deadline in (1, 2, 4.5):
        theory = on_time(0.6, 1, deadline)
        samples = simulate(0.6, 1, deadline)
        assert all(abs(a - b) < 0.004 for a, b in zip(theory, samples))
        print(f"d={deadline}: FCFS and optimal predictions {theory}, simulated {samples}")
