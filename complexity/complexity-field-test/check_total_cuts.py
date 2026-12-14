"""TM44–46. Check all local renamings and the register with scheduled erasures."""
from itertools import combinations, product
from math import inf


def dot(x, y):
    return (x & y).bit_count() & 1


def evaluate(slots, family, hard):
    # Each slot is (header, first vector, tag, second vector).
    header = slots[0][0]
    if any(s[0] != header for s in slots):
        return False
    selected = family[header % len(family)]
    pairs = [(slots[i][1], slots[i][3])[::1-2*(j % 2)] for j, i in enumerate(selected)]
    return (len(set(pairs)) == 1
            and sum(s[2] for s in slots) % 2 == (hard and dot(*pairs[0])))


def rename(slots, family, choices):
    # Parallel involutions on intact slots. The definition also covers bad headers.
    return tuple((h, a, t ^ ((i == choices[h % len(family)]) and dot(a, b)), b)
                 for i, (h, a, t, b) in enumerate(slots))


def partitions(family, r, m):
    h = (len(family)-1).bit_length()
    length = h+2*m+1
    used = set()
    for size in range(min(map(len, family))):
        for cuts in combinations(range(1, r*length), size):
            hit = {(i-1)//length for i in cuts if i % length}
            used.add(tuple(next(j for j in e if j not in hit) for e in family))
    for mask in range(1 << r):
        if not any(all(mask >> i & 1 for i in e) for e in family):
            used.add(tuple(next(j for j in e if not (mask >> j & 1)) for e in family))
    alphabet = list(product(range(1 << h), range(1 << m), range(2), range(1 << m)))
    n = 0
    for word in product(alphabet, repeat=r):
        ans = evaluate(word, family, True)
        for choices in used:
            flipped = rename(word, family, choices)
            assert evaluate(flipped, family, False) == ans
            assert rename(flipped, family, choices) == word
            n += 1
    return n


def effective(b, loss):
    c = list(b)
    for j in reversed(range(len(loss))):
        c[j] = min(c[j], c[j+1]+loss[j])
    return c


def mask(length):
    return (1 << length)-1


def run(c, selected, m, x, y):
    """XOR slices, restoring a previously masked message before multiplication."""
    register = answer = old = start = used = 0
    for i, capacity in enumerate(c):
        register &= mask(capacity)
        old = min(old, capacity)
        if i not in selected:
            continue
        size = min(capacity, m-start)
        a, b = (y, x) if used % 2 else (x, y)
        register ^= (a >> start) & mask(size)
        assert register.bit_length() <= capacity
        # In the b scan the old slice arrives before the new slice.
        if old:
            assert previous + old <= start
            register ^= (b >> previous) & mask(old)
        assert register == (a >> start) & mask(size)
        answer ^= dot(register, b >> start)
        previous, old = start, size
        start += size
        used += 1
    assert start == m and answer == dot(x, y)


def schedules():
    m, r, count = 3, 3, 0
    for b in product(range(m+1), repeat=r):
        for loss in product((0, 1, inf), repeat=r-1):
            c = effective(b, loss)
            feasible = [v for v in product(*(range(j+1) for j in b))
                        if all(v[i] <= v[i+1]+d for i, d in enumerate(loss))]
            assert c == list(map(max, zip(*feasible)))
            for e in range(1, 1 << r):
                selected = [i for i in range(r) if e >> i & 1]
                if sum(c[i] for i in selected) >= m:
                    for x, y in product(range(1 << m), repeat=2):
                        run(c, selected, m, x, y)
                        count += 1
    # A skipped slot truncates the old mask twice, then a later slot grows again.
    for x, y in product(range(32), repeat=2):
        run([3, 2, 1, 2], [0, 3], 5, x, y)
        count += 1
    return count


if __name__ == "__main__":
    print("Local equivalences on all words including malformed copies and headers")
    print(partitions([(0, 1, 2)], 3, 2), partitions([(0, 1), (1, 2)], 3, 1))
    print("Register simulations:", schedules())
