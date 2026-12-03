"""Exact rational arc-flow relaxation and deterministic rounding for one block pair.

plan_block returns the empirical LP optimum and a legal artificial schedule.
In each batch (identity, width), identities below len(prompts) are real prompt
indices; later identities each stand for one distinct unit decode placeholder.
"""

from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations_with_replacement
from math import ceil, floor
from typing import NamedTuple

import z3


class Arc(NamedTuple):
    start: object
    end: object
    width: int


def make_flows(problem, name, arcs, source, sink):
    """Impose conservation at internal nodes of an acyclic flow graph."""
    incoming = defaultdict(list)
    outgoing = defaultdict(list)
    variables = {}
    for i, arc in enumerate(arcs):
        flow = z3.Real(f"{name}_{i}")
        problem.add(flow >= 0)
        variables[arc] = flow
        outgoing[arc.start].append(flow)
        incoming[arc.end].append(flow)
    for node in dict.fromkeys((*outgoing, *incoming)):
        if node != source and node != sink:
            problem.add(sum(incoming[node]) == sum(outgoing[node]))
    return variables


def decompose(variables, source, sink, model):
    """Extract (width sequence, multiplicity) paths in arc insertion order."""
    outgoing = defaultdict(list)
    left = {}
    for arc, variable in variables.items():
        amount = model.eval(variable).as_fraction()
        if amount:
            outgoing[arc.start].append(arc)
            left[arc] = amount
    paths = []
    while any(left[arc] for arc in outgoing[source]):
        path = []
        node = source
        while node != sink:
            arc = next(arc for arc in outgoing[node] if left[arc] > 0)
            path.append(arc)
            node = arc.end
        amount = min(left[arc] for arc in path)
        for arc in path:
            left[arc] -= amount
        paths.append((tuple(arc.width for arc in path if arc.width), amount))
    assert not any(left.values())
    return paths


def solve_flows(prompts, placeholders, token_cap, request_cap, times):
    counts = Counter(prompts)
    largest = max(counts, default=0)
    prompt_arcs = [Arc(None, p, 0) for p in sorted(counts)]
    for remaining in range(1, largest + 1):
        for width in range(1, min(remaining, token_cap) + 1):
            prompt_arcs.append(Arc(remaining, remaining - width, width))

    batch_source = (0, 0)
    batch_arcs = []
    for positions in range(min(request_cap, token_cap) + 1):
        totals = [0] if positions == 0 else range(positions, token_cap + 1)
        for tokens in totals:
            node = (positions, tokens)
            if positions:
                batch_arcs.append(Arc(node, None, 0))
            if positions < request_cap:
                for width in range(1, token_cap - tokens + 1):
                    batch_arcs.append(Arc(node, (positions + 1, tokens + width), width))

    problem = z3.Optimize()
    prompt_flow = make_flows(problem, "prompt", prompt_arcs, None, 0)
    batch_flow = make_flows(problem, "batch", batch_arcs, batch_source, None)
    for p, count in counts.items():
        problem.add(prompt_flow[Arc(None, p, 0)] == count)
    for width in range(1, token_cap + 1):
        supplied = sum(v for arc, v in batch_flow.items() if arc.width == width)
        needed = sum(v for arc, v in prompt_flow.items() if arc.width == width)
        problem.add(supplied >= needed + (placeholders if width == 1 else 0))
    time = sum(v * times[arc.start[1]] for arc, v in batch_flow.items() if arc.end is None)
    optimum = problem.minimize(time)
    if problem.check() != z3.sat:
        raise RuntimeError(f"Could not solve the empirical packing LP: {problem.reason_unknown()}")
    model = problem.model()
    value = model.eval(time).as_fraction()
    assert value == Fraction(str(optimum.lower()))
    return (value, decompose(prompt_flow, None, 0, model),
            decompose(batch_flow, batch_source, None, model))


def round_paths(prompts, placeholders, prompt_paths, batch_paths):
    unassigned = defaultdict(deque)
    pending = defaultdict(deque)
    for job, p in enumerate(prompts):
        unassigned[p].append(job)
    for widths, mass in prompt_paths:
        group = unassigned[sum(widths)]
        for _ in range(floor(mass)):
            job = group.popleft()
            for width in widths:
                pending[width].append(job)
    pending[1].extend(range(len(prompts), len(prompts) + placeholders))

    schedule = []
    for widths, mass in batch_paths:
        for _ in range(ceil(mass)):
            used = set()
            batch = []
            for width in widths:
                candidates = pending[width]
                for _ in range(len(candidates)):
                    job = candidates.popleft()
                    if job in used:
                        candidates.append(job)
                    else:
                        used.add(job)
                        batch.append((job, width))
                        break
            if batch:
                schedule.append(tuple(batch))

    for width, jobs in pending.items():
        schedule.extend(((job, width),) for job in jobs)
    for p, jobs in unassigned.items():
        for job in jobs:
            schedule.extend([((job, 1),)] * p)
    return schedule


def plan_block(prompts, placeholders, token_cap, request_cap, duration):
    """Return (fractional minimum time, rounded schedule) for observed inputs."""
    prompts = tuple(prompts)
    if any(type(n) is not int or n < 1 for n in (token_cap, request_cap, *prompts)):
        raise ValueError("Prompt sizes and both batch limits must be positive integers")
    if type(placeholders) is not int or placeholders < 0:
        raise ValueError("The number of decode placeholders must be a nonnegative integer")
    times = [0] + [duration(b) for b in range(1, token_cap + 1)]
    if any(type(t) is not int or t < 1 for t in times[1:]) or times != sorted(times):
        raise ValueError("Batch durations must be positive nondecreasing integers")
    value, prompt_paths, batch_paths = solve_flows(prompts, placeholders, token_cap, request_cap, times)
    return value, round_paths(prompts, placeholders, prompt_paths, batch_paths)


def check():
    from check_adaptive import make_planner
    from check_capacity import solve_slots_per_request

    def duration(tokens):
        return 1 + (tokens + 1) // 2

    count = 0
    worst_extra = 0
    for token_cap, request_cap in [(1, 1), (3, 2), (4, 2)]:
        exact = make_planner(token_cap, request_cap, duration)
        for size in range(4):
            for prompts in combinations_with_replacement(range(1, 4), size):
                for placeholders in (0, 1, 3, 5):
                    lower, schedule = plan_block(prompts, placeholders, token_cap, request_cap, duration)
                    observed = Counter()
                    elapsed = 0
                    for batch in schedule:
                        assert 0 < len(batch) <= request_cap
                        assert len(set(job for job, width in batch)) == len(batch)
                        tokens = sum(width for job, width in batch)
                        assert 0 < tokens <= token_cap
                        for job, width in batch:
                            assert 0 <= job < size + placeholders and width > 0
                            observed[job] += width
                        elapsed += duration(tokens)
                    expected = Counter(dict(enumerate((*prompts, *(1,) * placeholders))))
                    assert observed == expected
                    best, _ = exact(prompts, placeholders)
                    assert lower <= best <= elapsed
                    worst_extra = max(worst_extra, elapsed - best)
                    count += 1

    # Cross-check the arc-flow objective with the earlier configuration dual.
    for prompts, placeholders in [((1,), 2), ((3, 3), 6), ((1,) * 7 + (17,), 24)]:
        n = len(prompts)
        law = {p: Fraction(freq, n) for p, freq in Counter(prompts).items()}
        mean = Fraction(placeholders, n)
        def staircase(tokens):
            return 1 + (tokens + 3) // 4
        expected = n * solve_slots_per_request(law, mean, 8, 2, staircase)
        value, _ = plan_block(prompts, placeholders, 8, 2, staircase)
        assert value == expected

    # Both possible repairs in the rounding lemma are exercised independently
    # of the particular optimal basis returned by a solver.
    half = Fraction(1, 2)
    assert round_paths((2,), 0, [((1, 1), half), ((2,), half)],
                       [((1, 1), half), ((2,), half)]) == [((0, 1),), ((0, 1),)]
    assert round_paths((2,), 0, [((1, 1), 1)], [((1, 1), 1)]) == [((0, 1),), ((0, 1),)]
    print(f"{count} legal rounded schedules compared with the exact batch planner.")
    print(f"Largest observed excess over the integral optimum: {worst_extra} slots.")
    print("Three arc-flow objectives matched the independent configuration dual.")


if __name__ == "__main__":
    check()
