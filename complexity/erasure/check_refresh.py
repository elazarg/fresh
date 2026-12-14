"""ER147–150. Exact two-run thresholds, e.g. python3 check_refresh.py 4 7/16."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product
from math import comb


@cache
def cdf(g, r):
    return F(sum(comb(g, j) for j in range(min(g, r)+1)), 2**g)


def joint(g, r):
    return cdf(g-1, r)*cdf(g-1, r-1)


def degree(g, success):
    if g < 1 or not 0 < success <= 1:
        raise ValueError("expected positive g and joint success in (0,1]")
    for r in range(1, g):
        if success < joint(g, r):
            return F(r+1)
        if success == joint(g, r):
            return r+2-F(1, g-r+1)
    return F(g+1)


def normalize(lists):
    """Rename and flip coordinates so the first list is (0,0),(1,0),..."""
    key = {i: (j, x) for j, (i, x) in enumerate(lists[0])}
    return tuple(tuple((key[i][0], x ^ key[i][1]) for i, x in p) for p in lists)


def split(lists, guesses):
    groups = defaultdict(list)
    for path in lists:
        for j, (i, x) in enumerate(path):
            if guesses[i] != x:
                groups[frozenset(path[:j]), i, x].append(path[j+1:])
                break
    return groups.values()


@cache
def evaluate(lists, r):
    """Enumerate initial vectors, then recurse only on identical refresh records."""
    g = len(lists[0])
    if r < 0 or r >= g:
        return F(r >= g)
    if len(lists) == 1:
        return cdf(g, r)
    total = 0
    for guesses in product(range(2), repeat=g):
        prob = F(1)
        for group in split(lists, guesses):
            prob *= evaluate(normalize(group), r-1)
        total += prob
    return total/2**g


def injections(g, r):
    """Check the record/sum component on the reachable finite graph, h=2.

    Vary mark, increment and opener. The parity/close and failure components
    are separate translations. Keep two possible positive values per count.
    """
    def step(state, letter):
        history, registers = state
        i, x, marked, inc = letter
        extra = len(history) > r
        exceptions = dict((j, t) for _, j, t in history)
        frozen = dict(pair for correct, _, _ in history for pair in correct)
        regs = list(registers)

        def guess(j):
            # One deterministic table varying across refreshes.
            return (j + sum(1+k+t+len(s) for s, k, t in history)) % 2

        if i in exceptions:
            if exceptions[i] != x:
                return None
            regs[i] += (not extra or history[-1][1] != i or marked)
            if regs[i] > 2:
                return None
        elif frozen.get(i, guess(i)) == x:
            if not extra:
                regs[i] ^= inc
        else:
            if extra or i in frozen or regs[i]:
                return None
            seen = tuple((j, guess(j)) for j in range(g)
                         if j not in frozen and j not in exceptions and regs[j])
            if len(history) == r:
                if not marked or seen or frozen:
                    return None
                regs = [v if j in exceptions else None for j, v in enumerate(regs)]
            regs[i] = 1
            history += ((seen, i, x),)
        return history, tuple(regs)

    start = (), (0,)*g
    states, todo, inverse = {start}, [start], {}
    while todo:
        state = todo.pop()
        for letter in product(range(g), range(2), range(2), range(2)):
            target = step(state, letter)
            if target is not None:
                assert inverse.setdefault((letter, target), state) == state
                if target not in states:
                    states.add(target)
                    todo.append(target)
    assert any(len(h) > r for h, _ in states)
    assert any(s for h, _ in states for s, _, _ in h)
    return len(states)


def check():
    assert degree(4, F(7, 16)) == F(11, 3)
    assert degree(4, F(43, 100)) == 3 and degree(4, F(44, 100)) == 4
    for g in range(1, 21):
        for r in range(g+1):
            assert cdf(g, r)**2-joint(g, r) == F(comb(g-1, r), 2**g)**2
    for g in range(2, 6):
        first = tuple((j, 0) for j in range(g))
        for r in range(1, g):
            best = joint(g, r)
            count = 0
            for order, bits in product(permutations(range(g)), product(range(2), repeat=g)):
                second = tuple(zip(order, bits))
                p = evaluate((first, second), r)
                assert p >= best
                if second[0] == (0, 1):
                    assert p == best
                if second[0] == first[0] and g-r >= 2:
                    assert p > best
                count += 1
        print(g, "copies,", count, "relative lists at each interior threshold")
    print("partial injections passed on", [injections(g, r) for g, r in [(3, 1), (3, 2), (4, 2)]],
          "states")


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("g", type=int, nargs="?")
    parser.add_argument("success", type=F, nargs="?")
    args = parser.parse_args()
    if args.g is None:
        check()
    elif args.success is None:
        parser.error("give copies and required joint success")
    else:
        print("width exponent", degree(args.g, args.success))
