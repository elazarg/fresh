"""ER69–73. Exact checks of reverse walks, terminal slots and quantile stakes."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

from check_clean_bit import step
from check_wagers import backward


def walk(n):
    return Counter({2*j-n: comb(n, j) for j in range(n+1)})


def top(n, fraction):
    left = fraction*2**n
    mass = walk(n)
    total = F(0)
    for value in sorted(mass, reverse=True):
        x = min(left, mass[value])
        total += x*value
        left -= x
    assert not left
    return total/2**n


def formula(n, d, e):
    u = min(e, d*(1-d)/(1+d))
    first = 2*d*top(n, (d-u)/(2*d)) if d else 0
    second = (1-d)*top(n, u/(1-d)) if d < 1 else 0
    return first+second


def dual(n):
    h = [F(sum(max(0, s-c)*v for s, v in walk(n).items()), 2**n)
         for c in range(n+1)]
    for i, j in product(range(9), repeat=2):
        d, e = F(i, 8), F(j, 8)
        cost = min(a*d+(b-a)*e+2*d*h[a]+(1-d)*h[b]
                   for b in range(n+1) for a in range(b+1))
        assert formula(n, d, e) == cost
        assert formula(n, d, 1) == (1+d)*top(n, d/(1+d))
        assert formula(n, d, 0) == 2*d*top(n, F(1, 2))


def trajectory(n, m, rng, mode):
    # State numbers 2j, 2j+1 share label j. Only even starts are occupied.
    w = 2*m
    program = []
    for _ in range(n):
        maps = []
        for bit in (0, 1):
            table = rng.sample(range(w), w)
            if mode == 1:
                # Label zero is reliable, sometimes with two possible states.
                table = rng.sample(range(2), 2)+rng.sample(range(2, w), w-2)
            if mode == 2:
                # Every label stays uniform on every word.
                table = [i for j in rng.sample(range(m), m)
                         for i in rng.sample([2*j, 2*j+1], 2)]
            maps.append(table)
        program.append((maps, [rng.randrange(2) for _ in range(w)]))
    scores = [Counter() for _ in range(w)]
    success = [0]*m
    a = rng.randint(0, n)
    b = rng.randint(a, n)
    total_score = failures = doubles = 0
    for word in product(range(2), repeat=n):
        end, score = list(range(w)), [0]*w
        for bit, (maps, read) in zip(word, program):
            end = [maps[bit][i] for i in end]
            score = [s+(1 if read[i] == bit else -1) for s, i in zip(score, end)]
        for z, value in zip(end, score):
            scores[z][value] += 1
        total_score += sum(score[::2])
        for j in range(m):
            starts = [end.index(2*j), end.index(2*j+1)]
            occupied = [i for i in starts if i % 2 == 0]
            r = 2*j in occupied
            success[j] += r
            failed = len(occupied)-r
            double = len(occupied) == 2
            assert mode != 2 or not double
            failures += failed
            doubles += double
            bound = a*failed+(b-a)*double
            bound += sum(max(0, score[i]-(b if r else a)) for i in starts)
            if r:
                bound += min(score[2*j], b)
            assert sum(score[i] for i in occupied) <= bound
    assert all(row == walk(n) for row in scores)
    assert all(4*x <= 3*2**n or x == 2**n for x in success)
    assert sum(success)+failures == m*2**n
    assert doubles <= failures
    if not failures:
        assert total_score <= m*2**n


def rounded(n, w, k):
    # Fold the reference martingale by number of pluses at each level.
    assert n < k <= w//2
    left, row = k*2**n, [F(0)]*(n+1)
    for i in reversed(range(n+1)):
        v = min(w*comb(n, i), left)
        row[i] = F(v, comb(n, i))
        left -= v
    assert not left
    expected = w*top(n, F(k, w))
    bets = []
    for t in reversed(range(n)):
        stakes = [(y-x)/2 for x, y in zip(row, row[1:])]
        assert min(stakes) >= 0
        assert sum(comb(t, i)*r for i, r in enumerate(stakes))*n == expected*2**t
        bets.append([round(r*F(k-n, k)) for r in stakes])
        row = [(x+y)/2 for x, y in zip(row, row[1:])]
    assert row == [k]
    lo = hi = [k]
    for t, stakes in enumerate(reversed(bets)):
        assert sum(comb(t, i)*r for i, r in enumerate(stakes))*n >= ((1-F(n, k))*expected-F(n, 2))*2**t
        low, high = [w]*(t+2), [0]*(t+2)
        for i, r in enumerate(stakes):
            assert 0 <= r <= min(lo[i], w-hi[i])
            for dest, delta in ((i, -r), (i+1, r)):
                low[dest] = min(low[dest], lo[i]+delta)
                high[dest] = max(high[dest], hi[i]+delta)
        lo, hi = low, high


def paired(w, weights):
    v, layers = [F(0)]*w, []
    for x in reversed(weights):
        v, update = step(v, x)
        layers.append(update)
    assert v == backward(weights, w)[1]
    for k in range(1, w//2+1):
        total = 0
        for word in product((0, 1), repeat=len(weights)):
            active = list(range(k))
            for bit, weight, (perm, read) in zip(word, weights, reversed(layers)):
                active = [perm[bit][i] for i in active]
                assert len({min(i, w-1-i) for i in active}) == k
                total += weight*sum(1 if read[i] == bit else -1 for i in active)
        assert total == sum(v[:k])*2**len(weights)


if __name__ == "__main__":
    rng = Random(69)
    for i in range(180):
        trajectory(2+i % 6, rng.randint(2, 6), rng, (i//6) % 3)
    print("ER69–70: all words and terminal scores for 180 programs")
    for n in range(1, 13):
        dual(n)
    print("ER70–72: 972 budget pairs against direct minimization")
    for m in range(1, 8):
        for weights in product(range(3), repeat=3):
            paired(2*m, weights)
    print("ER71: paired occupancy for all starting sizes on 189 programs")
    for n in (4, 13, 41, 107):
        for k in (n+1, n*n, n**3):
            for w in (2*k, 2*k+1, 23*k):
                rounded(n, w, k)
    print("ER71–73: exact rounded stakes at all histories of 36 games")
