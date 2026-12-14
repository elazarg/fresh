"""DT144–147. Finite replays of protected winners, signaling and sparse prices."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

from check_repricing import ceil_log2


def protected():
    # All histories of 6 ticks on these three price lists, including intervening
    # reserve ticks which change prices but do not touch any of the main banks.
    prices = [(1,)*13, tuple(range(1, 14)), tuple(range(13, 0, -1))]
    count = 0
    for history in product(range(6), repeat=6):
        prev = None
        spent = set()
        loaded = set()
        charged = 0
        switches = 0
        for symbol in history:
            if symbol >= 3:
                continue
            eligible = set(range(13))-spent
            j = min(eligible, key=lambda x: (prices[prev or 0][x], x))
            donor = min(eligible-loaded-{j})
            spent.add(donor)
            if symbol != prev:
                switches += 1
            else:
                assert prices[symbol][j] <= prices[symbol][donor]
                loaded.add(j)
                charged += 1
            prev = symbol
            assert not loaded & spent
            assert len(loaded) <= switches
        assert charged+switches == sum(i < 3 for i in history)
        count += 1
    return count


def codes():
    # Prefix-free at each history. Exhaust all positions of empty codewords
    # versus paid ticks and all affordable lengths of one exceptional message.
    n, budget = 13, 16
    count = 0
    for i in range(n+1):
        for free in combinations(range(n), i):
            for t in range(n):
                if t in free:
                    continue
                preceding = sum(j not in free for j in range(t))
                for length in range(1, budget-(n-i)+2):
                    remaining = budget-preceding-length
                    forced = max(0, n-t-1-remaining)
                    assert sum(j > t for j in free) >= forced
                    assert i >= max(0, n-budget+length-1)
                    count += 1
    return count


def prices(seed, restart):
    # Exact accounting on reduced thresholds. Extra startup potential is
    # charged twice to the slack, matching the pooled strategy.
    rng = Random(seed)
    n = 1600
    delta, w, t, u, r, q = F(1, 5), 2, 5, 8, 4, F(13)
    potential, spent = [F(0)]*n, [F(0)]*n
    price = [F(1)]*n
    low = set()
    high = set(range(restart))
    entry = high.copy()
    buffer = set()
    end = {}
    for j in high:
        potential[j] = q
    reserve = q*restart
    activated = starts = resets = 0
    for i in range(n):
        # Each donor pays a unit. Later donors have already been loaded.
        for j in low:
            p = potential[j]
            if j in entry or price[j] < (1-2*delta)*p:
                price[j] = (1-delta)*p
            assert (1-2*delta)*p <= price[j] <= (1-delta)*p
        for j in high:
            x = (r-1)*potential[j]/(1+4*r*(j == i))
            if j in entry or not x <= price[j] <= 4*x:
                price[j] = F(3, 2)*F(2)**ceil_log2(x)
                assert F(3, 2)*x <= price[j] <= 3*x
                resets += 1
        entry.clear()
        target = rng.choice([0, 1, 2, n-1, n-2, n-3])
        b = min(F(1), price[i]/price[target])
        assert price[target]*b <= price[i]
        for j in high:
            potential[j] *= F(1+(r-1)*b*(j == target), 1+4*r*(i == j))
        if target in low:
            potential[target] += price[target]*b
            if potential[target] >= q:
                end[target] = potential[target]
                low.remove(target)
                high.add(target)
                potential[target] *= delta/2
                entry.add(target)
        elif target not in high:
            spent[target] += b
            if target not in buffer and spent[target] >= t:
                buffer.add(target)
                activated += 1
                spent[target] = F(0)
                price[target] = F(w)
            elif target in buffer and spent[target] >= w*w:
                buffer.remove(target)
                starts += 1
                low.add(target)
                potential[target] = F(u, 2)
                entry.add(target)
        e = sum(end.values())+sum(potential[j] for j in low)
        h = sum(potential[j] for j in high)
        d = n+2*reserve-activated*(t-w)
        assert delta*e/2+h+reserve <= d-starts*u/2
        assert len(high)*delta*q/2 <= d
    assert starts >= 3 and len(high) > restart and resets > len(high)
    return resets


if __name__ == "__main__":
    print("Protected-bank histories", protected())
    print("Instantaneous budget histories", codes())
    print("High resets with ordinary and inherited starts",
          [prices(144, inherited) for inherited in (0, 2)])
