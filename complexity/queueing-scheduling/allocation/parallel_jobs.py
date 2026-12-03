"""Enumerate all two-core allocations with hidden sizes and one pending release."""

from fractions import Fraction as F
from functools import cache
from itertools import product

RATES = ((0, 1, 2), (0, 4, 6), (0, 3, 6))


def solve(arrival_rate):
    @cache
    def state(live, pending):
        if not live and not pending:
            return F(0), {}
        jobs = [j for j in range(3) if live & (1 << j)]
        release = arrival_rate if pending else F(0)
        release_cost = release * state(live | 4, False)[0] if pending else F(0)
        scores = {}
        for shares in product(range(3), repeat=len(jobs)):
            if sum(shares) > 2:
                continue
            hazards = [RATES[j][a] for j, a in zip(jobs, shares)]
            total = release + sum(hazards)
            if total == 0:
                continue
            numerator = len(jobs) + release_cost
            for j, rate in zip(jobs, hazards):
                if rate:
                    numerator += rate * state(live ^ (1 << j), pending)[0]
            scores[shares] = numerator / total
        return min(scores.values()), scores

    return state


def verify():
    for x in [F(1, 10), F(5), F(10)]:
        state = solve(x)
        expected = [0, F(1, 2), F(1, 6), F(5, 6), F(1, 6),
                    F(5, 6), F(19, 42), F(53, 42)]
        assert [state(mask, False)[0] for mask in range(8)] == expected
        value, actions = state(3, True)
        gap = x * (x - 5) / (21 * (x + 2) * (x + 5) * (x + 6))
        assert actions[1, 1] - actions[0, 2] == gap
        winners = [a for a, cost in actions.items() if cost == value]
        expected_winners = {(1, 1)} if x < 5 else {(0, 2)}
        if x == 5:
            expected_winners.add((1, 1))
        assert set(winners) == expected_winners
        print(f"release rate {x}, minimizing allocations {winners}, total response {value}")


if __name__ == "__main__":
    verify()
