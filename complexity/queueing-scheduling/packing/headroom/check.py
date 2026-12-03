"""Check the certificates against independent exhaustive scheduling on tiny traces."""
from functools import cache
from itertools import combinations_with_replacement, product

from audit import (SECOND, Job, Machine, certified_prices, isolated_time,
                   replay_with_cache, window_certificate)
from fleet import run_replica
from four_replicas import batches, verify


def batch_options(machine, jobs, state, now):
    options = []
    for job, (prompt, decode) in zip(jobs, state):
        if job.arrival > now:
            options.append(range(1))
        else:
            options.append(range(1 + (min(prompt, machine.tokens) if prompt else int(decode > 0))))
    for widths in product(*options):
        tokens = sum(widths)
        if not 0 < tokens <= machine.tokens or sum(w > 0 for w in widths) > machine.requests:
            continue
        after = tuple((p - w, d) if p else (0, d - w) for (p, d), w in zip(state, widths))
        yield now + machine.time(tokens), after


def optimal_makespan(machine, jobs):
    @cache
    def solve(state):
        if not any(p or d for p, d in state):
            return 0
        return min(end + solve(after) for end, after in batch_options(machine, jobs, state, 0))
    return solve(tuple((j.prompt, j.decode) for j in jobs))


def optimal_misses(machine, jobs, deadline):
    @cache
    def timely(now, state):
        if now >= jobs[-1].arrival + deadline:
            return 0
        # Waiting for a new release may be optimal. In each stretch between
        # releases, moving a chosen batch earlier can only help.
        later = [j.arrival for j in jobs if j.arrival > now]
        best = timely(min(later), state) if later else 0
        for end, after in batch_options(machine, jobs, state, now):
            finished = sum(before != (0, 0) and rest == (0, 0) and end <= j.arrival + deadline
                           for j, before, rest in zip(jobs, state, after))
            best = max(best, finished + timely(end, after))
        return best
    return len(jobs) - timely(jobs[0].arrival, tuple((j.prompt, j.decode) for j in jobs))


def check_four_replica_verifier():
    m = Machine(1024, 32)
    # Later arrivals occur while a prompt is running. Both traces have the
    # same observable history until the first potential end-of-sequence signal.
    first = [Job(0, 901, 1), Job(1, 2, 0), Job(2, 1, 1)]
    other = [Job(0, 901, 4), *first[1:]]
    end_of_first_decode = m.time(901) + m.time(1)
    for learn in (True, False):
        records = list(batches(first, m, learn))
        assert [r for r in records if r[1] < end_of_first_decode] == [
            r for r in batches(other, m, learn) if r[1] < end_of_first_decode]
        assert len(verify(first, m, records)[0]) == 3
    jobs = [Job(0, 1, 1), Job(1, 1, 0)]
    step = m.time(1)
    valid = [(0, 0, [(0, 1)]), (0, step, [(0, 0), (1, 1)])]
    delays, peak, _ = verify(jobs, m, valid)
    assert delays == [2 * step - 1, 2 * step] and peak == 3
    for bad, capacity in (
        (valid, 2),  # would fit only if releasing the final context too soon
        ([(0, 0, [(1, 1)])], 10),  # before release
        ([(0, 0, [(0, 0)])], 10),  # before prefill
        ([valid[0], (1, step, valid[1][2])], 10),  # migration
        ([valid[0], (0, 1, valid[1][2])], 10),  # overlap
        ([valid[0], (0, step, [(0, 0), (0, 0)])], 10),  # repeated identity
        (valid[:1], 10),  # unfinished requests
    ):
        try:
            verify(jobs, m, bad, capacity)
        except ValueError:
            continue
        raise AssertionError("Verifier accepted an invalid schedule")


def main():
    check_four_replica_verifier()
    workload_types = ((1, 0), (1, 2), (2, 1), (3, 0))
    backlogs = deadlines = 0
    for slots in (1, 2, 3):
        machine = Machine(4, slots, 2, SECOND, SECOND)
        for demand in combinations_with_replacement(workload_types, 3):
            jobs = [Job(0, p, d) for p, d in demand]
            x, y = certified_prices(machine, jobs)
            charge = sum(x * (j.prompt + j.decode) + y * j.decode for j in jobs)
            optimum = optimal_makespan(machine, jobs)
            assert charge <= optimum
            for feedback, mode, limit in product((False, True), ("reserve", "drain"), (5, 7, 12)):
                duration, peak = replay_with_cache(machine, jobs, feedback, cache_limit=limit,
                                                   decode_bound=2, admission=mode, threshold=2)
                assert optimum <= duration and peak <= limit
            for j in jobs:
                assert isolated_time(machine, j) == optimal_makespan(machine, [j])
            backlogs += 1
            for releases in ((0, 0, 0), (0, 1, 3), (0, 2, 9)):
                stream = [Job(r * SECOND, p, d) for r, (p, d) in zip(releases, demand)]
                latencies, _ = run_replica(machine, stream)
                for deadline in (2, 4, 6):
                    solo, windows, _ = window_certificate(stream, machine, (x, y), deadline, 1)
                    optimum = optimal_misses(machine, stream, deadline * SECOND)
                    assert solo + windows <= optimum <= sum(t > deadline * SECOND for t in latencies)
                    deadlines += 1

    machine = Machine(1, 1, 1, 0, SECOND)
    groups = [Job(r * SECOND, 1, 0) for r in (0, 0, 0, 8, 8, 8)] + [Job(8 * SECOND, 2, 0)]
    prices = certified_prices(machine, groups)
    # One job always misses. Each of the two bursts independently loses two more.
    assert window_certificate(groups, machine, prices, 1, 1)[:2] == (1, 4)
    for replicas in (1, 2, 3):
        burst = [Job(0, 1, 0)] * 5 + [Job(0, 2, 0)]
        assert window_certificate(burst, machine, prices, 1, replicas)[:2] == (1, 5 - replicas)
    print(f"Passed {backlogs} exhaustive makespan comparisons, {deadlines} exhaustive "
          "deadline comparisons, both cache guards, disjoint-window fleet checks, "
          "and four-replica feasibility and causality checks.")


if __name__ == "__main__":
    main()
