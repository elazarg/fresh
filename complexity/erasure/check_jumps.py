"""ER125–133. Finite audits of predictions, repeated collisions and reversible records."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, log
from random import Random

from check_forks import degree, fork


def thresholds():
    checked = 0
    for g in range(2, 41):
        for r in range((g+1)//2, g):
            success = Fraction(sum(comb(g, i) for i in range(r+1)), 2**g)
            gap = Fraction(1, 2**(g+1))
            k = g-r
            x = degree(g, 1-success)[0]
            assert x.denominator == k+1 and (k+1)*(r+2-x) == 1
            assert degree(g, 1-success+gap)[0] == r+1
            assert degree(g, 1-success-gap)[0] == r+2
            checked += 1
    return checked


def prediction():
    # Exhaust all incoming states, slots, arms and phase cuts for a sample
    # of small programs with time-dependent permutations, even on blanks.
    rng = Random(125)
    checked = 0
    for _ in range(100):
        states = range(5)
        table = [[rng.sample(states, 5) for _ in range(4)] for t in range(10)]
        out = [[rng.randrange(2) for x in states] for t in range(10)]
        for length in range(1, 6):
            ends = defaultdict(list)
            for start, slot, arm in product(states, range(length), range(2)):
                state = start
                good = True
                for t in range(2*length):
                    if t == 2*slot:
                        guess = out[t-2][table[t-1][2].index(state)] if t else 0
                    letter = 3 if t < 2*slot else 2 if t % 2 else arm
                    state = table[t][letter][state]
                    good &= out[t][state] == (letter == 1)
                if good:
                    ends[state].append((start, slot, arm, guess ^ arm))
            for rows in ends.values():
                assert len({a for _, _, a, _ in rows}) == 1
                assert len({i for _, i, _, _ in rows}) == len(rows)
                for _, i, _, missed in rows:
                    if missed:
                        assert i == min(row[1] for row in rows)
                        checked += 1
    return checked


def pairs():
    # Force collisions between distinct prior histories. At each phase a
    # default opening adds one modulo q, a blank is identity. The incoming
    # state can have many histories. Reverse the common suffix for each pair.
    checked = 0
    for m in range(3, 8):
        for q in range(1, 5):
            layer = {(): 0}
            for _ in range(3):
                bound = max(Counter(layer.values()).values())
                ends = defaultdict(list)
                for hist, state in layer.items():
                    for i in range(m):
                        ends[(state+m-i) % q].append((hist, i))
                conflict, reverse = Counter(), Counter()
                for x, group in ends.items():
                    counts = Counter(i for _, i in group)
                    assert max(counts.values()) <= bound
                    z = 0
                    for (a, i), (b, j) in combinations(sorted(group, key=lambda v: v[1]), 2):
                        if i == j:
                            continue
                        assert i < j and (layer[a]+j-i) % q == layer[b]
                        conflict[a, i, j] += 1
                        reverse[b] += 1
                        z += 1
                    assert 2*z >= len(group)*(len(group)-bound)
                    checked += z
                assert max(conflict.values(), default=0) <= bound
                assert max(reverse.values(), default=0) <= m*m*bound
                layer = {a+(i,): x for x, group in ends.items() for a, i in group}
    return checked


def records(g, r, n, h, b, anytime):
    # The sampled position, if any, is either first (ER131) or last (ER128).
    for j in range(r+2):
        for order in permutations(range(g), j):
            partial = j <= r
            tags = [None] if partial else []
            if j and (anytime or not partial):
                tags.append(order[0] if anytime else order[-1])
            for tag in tags:
                ranges = [range(1, 1+(b if i == tag else n)) if i in order
                          else range(h) if partial else [None] for i in range(g)]
                for values in product(*ranges):
                    yield order, tag, values


def step(state, i, default, mark, inc, r, n, h, b, anytime):
    order, tag, values = state
    v = list(values)
    if default:
        if i in order:
            return None
        if v[i] is not None:
            v[i] = (v[i]+inc) % h
    elif i in order:
        if i != tag or mark:
            v[i] += 1
            if v[i] > (b if i == tag else n):
                return None
    else:
        if len(order) > r or v[i] != 0:
            return None
        if len(order) == r:
            if any(v[j] != 0 for j in range(len(v)) if j not in order):
                return None
            if anytime:
                if tag is None:
                    return None
            elif mark:
                tag = i
            else:
                return None
            v = [x if j in order else None for j, x in enumerate(v)]
        elif anytime and not order and mark:
            tag = i
        order += (i,)
        v[i] = 1
    return order, tag, tuple(v)


def injections():
    checked = 0
    for g, r in [(2, 1), (3, 1), (3, 2), (4, 2), (4, 3)]:
        for anytime in (False, True):
            n, h, b = 3, 2, 2
            space = set(records(g, r, n, h, b, anytime))
            for i, default, mark in product(range(g), range(2), range(2)):
                for inc in range(h if default else 1):
                    out = set()
                    for x in space:
                        y = step(x, i, default, mark, inc, r, n, h, b, anytime)
                        if y is not None:
                            assert y in space and y not in out
                            out.add(y)
                            checked += 1
    return checked


def rescue():
    # Enumerate every order of first appearances and all exception sets.
    # Relabel actual openers by their equality to the default.
    checked = 0
    g, r = 4, 2
    for anytime in (False, True):
        for length in range(1, g+1):
            for active in permutations(range(g), length):
                for flags in product((0, 1), repeat=g):
                    count = sum(flags[i] for i in active)
                    bonus = count == r+1 and all(flags[i] for i in active[:r+1])
                    if count > r and not bonus:
                        continue
                    state = (), None, (0,)*g
                    for t, i in enumerate(active):
                        state = step(state, i, not flags[i], t == (0 if anytime else r),
                                     1, r, g, 2, 1, anytime)
                        assert state is not None
                        assert set(state[0]) == {j for j in active[:t+1] if flags[j]}
                    checked += 1
    return checked


def anytime_sizes():
    checked = 0
    for k in range(1, 12):
        g = 2*k
        total = 0
        for j in range(40):
            block = 2**(j//(k+1))
            h = (2**(g+1))*block
            ticks = 2**j
            total += ticks//block
            assert ticks % block == 0 and total <= 4*ticks//block
            assert Fraction(2, h) == Fraction(1, 2**g*block)
            indices = 16*ticks*h
            assert 2*ticks*log(2)+(indices//h)*(1-log(4)) < 0
            assert indices.bit_length()-1 == 5+g+j+j//(k+1)
            checked += 1
    return checked


def binary():
    checked = 0
    for g in range(1, 4):
        table, _ = fork(g)
        d = len(table[0])
        for x, row in enumerate(table):
            for a, dest in enumerate(row):
                state = x
                pointer = 0
                for bit in [0]*a+[1]+[0]*(d-a):
                    state = table[state][pointer if bit else d-2]
                    pointer = (pointer+1-bit) % d
                assert pointer == 0 and state == dest
                checked += 1
    return checked


if __name__ == "__main__":
    for check in (thresholds, prediction, pairs, injections, rescue, anytime_sizes, binary):
        n = check()
        assert n > 0
        print(check.__name__, n)
