"""Exact saturated occupancy LP for one-token prompts and bounded hidden outputs.

All resident jobs retain KV between batches. During one decision each selected
resident gets one decode token; fresh jobs get one prefill token. z3 finds
matching primal/dual certificates, rechecked with Fraction arithmetic.
"""

from collections import Counter, defaultdict, deque
from fractions import Fraction as F
from itertools import product
from math import comb

import z3


def safe(state, memory, max_output, reserve_final):
    # With a common possible maximum, finishing the largest resident first
    # leaves the least pinned memory while taking that job to its peak.
    peak = max_output + int(reserve_final)
    return (not state or sum(state) - max(state) + peak <= memory)


def group_outcomes(age, count, chosen, law):
    # age is cached tokens: one prompt and age-1 completed decode steps.
    hazard = law.get(age, F(0)) / sum(p for d, p in law.items() if d >= age)
    outcomes = []
    for finished in range(chosen + 1):
        prob = comb(chosen, finished) * hazard**finished * (1 - hazard)**(chosen - finished)
        if prob:
            survivors = (age,) * (count - chosen) + (age + 1,) * (chosen - finished)
            outcomes.append((survivors, prob))
    return outcomes


def actions(state, law, memory, batch_cap, reserve_final):
    yield 1, 0, {state: F(1)}  # an idle slot
    groups = sorted(Counter(state).items())
    for selected in product(*(range(min(count, batch_cap) + 1) for _, count in groups)):
        slots = sum(selected)
        if slots > batch_cap:
            continue
        outcomes = [((), F(1))]
        for (age, count), chosen in zip(groups, selected):
            steps = group_outcomes(age, count, chosen, law)
            outcomes = [(s + t, p * q) for s, p in outcomes for t, q in steps]
        for fresh in range(batch_cap - slots + 1):
            if fresh + slots == 0:
                continue
            if reserve_final and sum(state) + fresh + slots > memory:
                continue
            kernel = defaultdict(F)
            for ages, prob in outcomes:
                after = tuple(sorted(ages + (1,) * fresh))
                if sum(after) > memory or not safe(after, memory, max(law), reserve_final):
                    break
                kernel[after] += prob
            else:
                assert sum(kernel.values()) == 1
                yield 2, fresh, dict(kernel)


def enumerate_system(law, memory, batch_cap, reserve_final):
    states = {()}
    pending = deque([()])
    rows = []
    while pending:
        state = pending.popleft()
        for time, fresh, kernel in actions(state, law, memory, batch_cap, reserve_final):
            rows.append((state, time, fresh, kernel))
            for after in kernel:
                if after not in states:
                    states.add(after)
                    pending.append(after)
    return sorted(states), rows


def as_fraction(model, expr):
    value = model.eval(expr, model_completion=True)
    return F(value.numerator_as_long(), value.denominator_as_long())


def solve(law, memory, batch_cap, reserve_final):
    states, rows = enumerate_system(law, memory, batch_cap, reserve_final)
    x = [z3.Real(f"x{i}") for i in range(len(rows))]
    h = {s: z3.Real(f"h{i}") for i, s in enumerate(states)}
    gain = z3.Real("gain")
    solver = z3.Solver()
    solver.add(h[()] == 0)
    balance = {s: [] for s in states}
    for v, (s, time, fresh, kernel) in zip(x, rows):
        solver.add(v >= 0)
        balance[s].append(v)
        for after, prob in kernel.items():
            balance[after].append(-prob * v)
        solver.add(gain * time >= fresh + sum(prob * h[t] for t, prob in kernel.items()) - h[s])
    solver.add(*(z3.Sum(terms) == 0 for terms in balance.values()))
    solver.add(sum(v * row[1] for v, row in zip(x, rows)) == 1)
    solver.add(sum(v * row[2] for v, row in zip(x, rows)) == gain)
    assert solver.check() == z3.sat
    model = solver.model()
    value = as_fraction(model, gain)
    flows = [as_fraction(model, v) for v in x]
    potentials = {s: as_fraction(model, y) for s, y in h.items()}

    net = Counter()
    for v, (s, time, fresh, kernel) in zip(flows, rows):
        assert v >= 0
        net[s] += v
        for after, prob in kernel.items():
            net[after] -= prob * v
        assert time * value >= fresh + sum(prob * potentials[t] for t, prob in kernel.items()) - potentials[s]
    assert all(v == 0 for v in net.values())
    assert sum(v * row[1] for v, row in zip(flows, rows)) == 1
    assert sum(v * row[2] for v, row in zip(flows, rows)) == value
    return value, len(states), len(rows)


if __name__ == "__main__":
    cases = [
        (9, 3, {1: F(4, 7), 4: F(2, 7), 8: F(1, 7)}),
        (24, 8, {1: F(21, 22), 23: F(1, 22)}),
        (24, 8, {1: F(98, 100), 5: F(1, 100), 23: F(1, 100)}),
        (24, 8, {1: F(21, 1000), 2: F(978, 1000), 23: F(1, 1000)}),
    ]
    for memory, cap, law in cases:
        mean = sum(d * p for d, p in law.items())
        for reserve in (False, True):
            result, states, rows = solve(law, memory, cap, reserve)
            expected = 1 / (2 * (mean + (1 if reserve else -law[memory - 1])))
            assert result == expected
            print(f"M={memory}, E[D]={mean}, reserve_final={reserve}: {result} "
                  f"({states} states, {rows} actions)")
