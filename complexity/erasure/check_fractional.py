"""ER121–123. Check record injections and count losses on actual reversible programs."""
from itertools import product
from random import Random


def step(record, copy, default, special, inc, n, h):
    # Record is (ordered exceptional indices, register 0, register 1).
    # Registers are default sums for ordinary copies, counts for exceptions.
    order, *values = record
    if default:
        if copy in order:
            return None
        values[copy] = (values[copy]+inc) % h
    elif copy in order:
        second = order.index(copy) == 1
        if not second or special:
            values[copy] += 1
            if values[copy] > (h if second else n):
                return None
    else:
        if values[copy] or (order and not special):
            return None
        order += (copy,)
        values[copy] = 1
    return order, *values


def injections():
    tested = 0
    for n in range(4, 26):
        h = next(i for i in range(n+1) if i*i >= 4*n)
        space = set()
        for order in ((), (0,), (1,), (0, 1), (1, 0)):
            ranges = [range(h) if i not in order else
                      range(1, 1+(h if order.index(i) else n)) for i in (0, 1)]
            space.update(product((order,), *ranges))
        assert len(space) == h*h+4*n*h
        for a, default, sp in product(range(2), repeat=3):
            for inc in range(h if default else 1):
                out = set()
                for state in space:
                    y = step(state, a, default, sp, inc, n, h)
                    if y is None:
                        continue
                    assert y in space and y not in out
                    out.add(y)
                    tested += 1
    return tested


def audit(m, seed):
    # Permutations on tick and letter. Blank is identity. Shuffle both
    # opener actions and the common close. Bias readout toward acceptance.
    rng = Random(seed)
    width = (m+1)*(2*m+1) if seed < 0 else 2+seed % 10
    def perm():
        row = list(range(width))
        if rng.random() < .45:
            rng.shuffle(row)
        return row
    maps = [[perm() for _ in range(7)] for _ in range(7*m)]
    yes = [[rng.random() < .87 for _ in range(width)] for _ in maps]
    if seed < 0:
        # Deliberately forget every first d. Count B's e openings.
        # On the last phase reject permanently on e unless it first
        # occurs in the final slot, where we give the valid answer.
        unit = m+1
        for t in range(7*m):
            for a in range(7):
                inc = 0
                if 2*m <= t < 4*m and a == 4:
                    inc = 1
                elif 4*m <= t < 6*m and a == 1:
                    inc = unit*(unit if t == 6*m-2 else 1)
                maps[t][a] = [(x+inc) % width for x in range(width)]
            for x in range(width):
                if t < 2*m:
                    yes[t][x] = True
                elif t < 4*m:
                    yes[t][x] = t % 2 == 1 or x == 0
                else:
                    yes[t][x] = x < unit or (t == 6*m-1 and x//unit == unit)

    blank = (-1, -1)

    def phase(copy, arm, start, length):
        return blank*start+(copy*3+arm, copy*3+2)*(length-start)

    def run(word):
        x = 0
        for t, a in enumerate(word):
            if a >= 0:
                x = maps[t][a][x]
            if yes[t][x] != (a not in (1, 4)):
                return None
        return x

    def finish(x, word, reverse):
        for t, a in enumerate(word, (6 if reverse else 4)*m):
            if a >= 0:
                x = maps[t][a][x]
            if yes[t][x] != (a < 0):
                return False
        return True

    def count(t, reverse=False):
        slots = range(m)
        seen1, seen2, first, nonfresh, misses = set(), set(), {}, {}, {}
        for i, a in product(range(t), range(2)):
            word = blank*m*reverse+phase(int(reverse), a, i, t)
            x = run(word)
            if x is None:
                continue
            first[i, a] = word
            if (a, x) in seen1:
                assert i not in nonfresh
                nonfresh[i] = a, x
                misses[i] = 2*m*m
            seen1.add((a, x))
        good = 0
        bad = set(product(slots, repeat=2))
        for s in slots:
            layer, repeat = set(), set()
            for (i, a), w in first.items():
                for b in range(2):
                    word = w+blank*(0 if reverse else m-t)+phase(int(not reverse), b, s, m)
                    x = run(word)
                    if x is None:
                        continue
                    layer.add((b, x))
                    if (b, x) in seen2:
                        assert (i, a) not in repeat
                        repeat.add((i, a))
                    if nonfresh.get(i, (None,))[0] == a:
                        if reverse and run(word[:-2*m]+phase(0, 1-b, s, m)) is not None:
                            bad.discard((i, s))
                    for u in slots:
                        suffix = ((-1,)*u+(6,)*(m-u) if reverse
                                  else phase(0, 1-a, u, m))
                        if finish(x, suffix, reverse):
                            good += 1
                            if nonfresh.get(i, (None,))[0] == a:
                                misses[i] -= 1
            seen2.update(layer)
        loss = sum(misses.values())
        slack = (t-len(nonfresh))*m*m+loss
        assert good+slack <= 3*t*m*m+(1 if reverse else 2)*width
        if reverse:
            assert len(bad)*m <= slack
            return len(bad)
        return nonfresh, misses, loss

    bad = count(m, True)
    tests = {t: count(t) for t in range(1, m+1)}
    ends, misses, _ = tests[m]
    kept = [i for i in ends if 2*misses[i] <= m*m]
    assert len(set(ends[i] for i in kept))*m*m <= 4*width
    pairs = 0
    for i, j in product(kept, repeat=2):
        if i < j and ends[i] == ends[j]:
            pairs += 1
            assert tests[j][0][i][0] == ends[i][0]
            assert tests[j][1][i] >= m*m-bad
    assert pairs*(m*m-bad) <= sum(test[2] for test in tests.values())
    if seed < 0:
        assert pairs == (m-1)*(m-2)//2 and bad < m*m
    return pairs


def multiple_histories():
    # A dense grouping. At each slot every history selects one arm and
    # the map from histories on that arm to group indices is injective.
    # Permute the indices to force collisions between different histories.
    cross = 0
    for m in range(2, 12):
        for p in (1, m, m*m):
            groups = {}
            for i, a in product(range(m), range(p)):
                groups.setdefault((i % 2, (a+i) % p), []).append((i, a))
            conflicts, reverse = set(), {}
            for members in groups.values():
                for (i, a), (j, b) in product(members, repeat=2):
                    if i >= j:
                        continue
                    assert (a, i, j) not in conflicts
                    conflicts.add((a, i, j))
                    reverse[b] = reverse.get(b, 0)+1
                    cross += a != b
            assert all(k <= m*m for k in reverse.values())
    return cross



if __name__ == "__main__":
    print("Unsignaled record transitions checked", injections())
    pairs = sum(audit(m, seed) for m in range(2, 7) for seed in range(300))
    print("1500 reversible programs checked, incidental heavy pairs", pairs)
    print("Collision pairs involving distinct histories", multiple_histories())
    forced = sum(audit(m, -1) for m in range(4, 11))
    print("Deliberate heavy collisions checked across both orders", forced)
