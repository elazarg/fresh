"""Enumerate attainable stabilizer shrinkages using actual subset queries."""
from functools import cache
from math import lcm


def one_round(n):
    unseen = set(range(1 << n))
    costs = {1: 0}
    while unseen:
        mask = min(unseen)
        start = mask
        answers = []
        while True:
            unseen.remove(mask)
            answers.append(mask & 1)  # The hidden point is zero.
            mask = ((mask << 1) & ((1 << n)-1)) | (mask >> (n-1))
            if mask == start:
                break
        period = next(k for k in range(1, n+1)
                      if all(x == answers[(i+k) % len(answers)] for i, x in enumerate(answers)))
        for shrink, cost in list(costs.items()):
            total = lcm(shrink, period)
            costs[total] = min(costs.get(total, n+1), cost + len(answers))
    return costs


def formula(n, rounds):
    total = 0
    for prime in range(2, n+1):
        exponent = 0
        while n % prime == 0:
            exponent += 1
            n //= prime
        if exponent:
            k = min(exponent, rounds)
            u, v = divmod(exponent, k)
            total += (k-v)*prime**u + v*prime**(u+1)
    return total


if __name__ == '__main__':
    actions = {n: one_round(n) for n in range(1, 10)}

    @cache
    def best(n, rounds):
        if rounds == 1:
            return actions[n][n]
        return min(c + best(n//t, rounds-1) for t, c in actions[n].items())

    for n in actions:
        for rounds in range(1, 6):
            assert best(n, rounds) == formula(n, rounds)
    print("45 bounded-round optima matched the cyclic subset-orbit census")
