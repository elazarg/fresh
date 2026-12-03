"""Check the finite-size optimality boundary and the one-pause improvement."""
from fractions import Fraction as F
from itertools import combinations
import argparse
import heapq
import math
import random


def certificate(classes, v):
    """Sorted (size, arrival rate) pairs and fixed pause, all rational."""
    sizes = [F(size) for size, rate in classes]
    rates = [F(rate) for size, rate in classes]
    v = F(v)
    if not sizes or sizes != sorted(set(sizes)) or min(sizes + rates + [v]) <= 0:
        raise ValueError("expected positive sizes, rates and pause, and increasing sizes")
    rate = sum(rates)
    load = sum(s * lam for s, lam in zip(sizes, rates))
    if load >= 1:
        raise ValueError("offered load must be below one")
    full_second = sum(s*s * lam for s, lam in zip(sizes, rates))
    prefix = prefix_second = F(0)
    mean_population = load / 2
    priority_mean = load / rate
    weights = []
    for i, (size, lam) in enumerate(zip(sizes, rates)):
        prev = prefix
        prefix += size * lam
        prefix_second += size*size * lam
        inv_next = 1 / sizes[i+1] if i+1 < len(sizes) else 0
        weight = (1/size - inv_next) / (1-prefix)
        weights.append(weight)
        mean_population += weight * (prefix_second + prefix*(full_second-prefix_second))/2
        # Independent classical strict-priority waiting time, FCFS within ties.
        priority_mean += lam/rate * full_second/(2*(1-prev)*(1-prefix))
    assert mean_population/rate == priority_mean
    tail = [sum(weights[i:]) for i in range(len(weights))]
    critical = sizes[-1] * (1-tail[-1]/tail[0])
    pairs = [s*(1-tail[k]/tail[j]) for k, s in enumerate(sizes) for j in range(k)]
    assert critical == max(pairs, default=0)
    penalty = max([0] + [s*((sizes[-1]-v)*d - sizes[-1]*tail[-1])
                         for s, d in zip(sizes, tail)])
    lower = max(load/rate, priority_mean/(1+penalty/v))
    return critical, lower, priority_mean


def cycle(read_arrival, interrupt):
    """Replay from an idle-to-busy arrival until empty, receiving one event at a time."""
    t, root_size = read_arrival(0)
    ready = [(root_size, 0, t, root_size)]
    next_id = 1
    reward = 0.
    while ready:
        size, job, release, remaining = heapq.heappop(ready)
        end = t + remaining
        while True:
            r, arriving_size = read_arrival(next_id)
            if r >= end:
                reward += end - release
                t = end
                break
            heapq.heappush(ready, (arriving_size, next_id, r, arriving_size))
            trigger = interrupt and next_id == 1 and root_size == 4 and arriving_size == 1 and r < 1
            next_id += 1
            if trigger:
                heapq.heappush(ready, (size, job, release, end-r))
                t = r + .5
                while True:
                    r, arriving_size = read_arrival(next_id)
                    if r >= t:
                        break
                    heapq.heappush(ready, (arriving_size, next_id, r, arriving_size))
                    next_id += 1
                break
    return next_id, reward


def paired_replay(cycles):
    rng = random.Random(82419)
    records = []
    for _ in range(cycles):
        arrivals = [(0., rng.choice((1, 4)))]

        def read(i):
            if i == len(arrivals):
                arrivals.append((arrivals[-1][0] + rng.expovariate(.25), rng.choice((1, 4))))
            return arrivals[i]

        records.append((*cycle(read, False), *cycle(read, True)))

    n0, r0, n1, r1 = map(sum, zip(*records))
    m0, m1 = r0/n0, r1/n1
    influences = [(b-m1*j)/(n1/cycles) - (a-m0*i)/(n0/cycles)
                  for i, a, j, b in records]
    se = math.sqrt(sum(z*z for z in influences)/(cycles*(cycles-1)))
    return m0, m1, se


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cycles", type=int, default=150000)
    args = parser.parse_args()
    if args.cycles < 2:
        parser.error("at least two paired cycles required")
    count = 0
    for k in range(1, 5):
        for sizes in combinations(range(1, 8), k):
            for load in (F(1, 4), F(3, 4), F(99, 100)):
                rate_per_class = load / sum(sizes)
                classes = [(s, rate_per_class) for s in sizes]
                critical, lo, hi = certificate(classes, v=1)
                assert (lo == hi) == (1 >= critical)
                count += 1
    example = [(1, F(1, 8)), (4, F(1, 8))]
    assert certificate(example, F(9, 4)) == (F(9, 4), F(397, 84), F(397, 84))
    assert certificate([(1, F(2, 11)), (4, F(2, 11))], 1)[0] == 1
    print(f"Checked {count} rational size laws and loads against the priority formula and all size pairs.")

    p = -math.expm1(-.25)/4
    mean_epoch = 4 - 1/math.expm1(.25)
    conditional = -71/56 + 20/21*mean_epoch
    mean_cycle = 4 + (2.5 + p*.5)/(1-5/8)
    difference = p*conditional/(.25*mean_cycle)
    m0, m1, se = paired_replay(args.cycles)
    print(f"Analytic means {397/84:.7f}, {397/84+difference:.7f}; replay {m0:.7f}, {m1:.7f}.")
    print(f"Analytic difference {difference:.7f}; paired replay {m1-m0:.7f}, standard error {se:.7f}.")
