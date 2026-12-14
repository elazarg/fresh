"""Replay the finite tests in parts.md. Python standard library only."""
from collections import deque
from functools import lru_cache
from itertools import permutations, product


def access(controls):
    paths = {0: ()}
    q = deque(paths)
    while q:
        s = q.popleft()
        for label, control in enumerate(controls):
            t = control[s]
            if t not in paths:
                paths[t] = paths[s] + (label,)
                q.append(t)
    return paths


def run(controls, word):
    s = 0
    for label in word:
        s = controls[label][s]
    return s


def deletion(controls, paths):
    a, b = controls
    if any(a[b[s]] != b[a[s]] for s in paths):
        return False
    for x, button in enumerate(controls):
        for s, w in paths.items():
            t = button[s]
            for y in range(2):
                left = run(controls, (z for z in w + (x,) if z == y))
                right = run(controls, (z for z in paths[t] if z == y))
                if left != right:
                    return False
    return True


@lru_cache(None)
def possible_coordinates(n):
    """Enumerate rooted product coordinates and all one-factor transition maps."""
    layouts = []
    for width in range(1, n + 1):
        if n % width:
            continue
        height = n // width
        for tail in permutations(range(1, n)):
            lookup = (0,) + tail
            index = [lookup.index(s) for s in range(n)]
            row = {tuple(lookup[h[z // width] * width + z % width] for z in index)
                   for h in product(range(height), repeat=height)}
            col = {tuple(lookup[(z // width) * width + h[z % width]] for z in index)
                   for h in product(range(width), repeat=width)}
            layouts.append((row, col))
    return layouts


def check_tables():
    count = 0
    for n in range(1, 5):
        for a, b in product(product(range(n), repeat=n), repeat=2):
            paths = access((a, b))
            if len(paths) != n:
                continue
            expected = any(a in row and b in col for row, col in possible_coordinates(n))
            assert deletion((a, b), paths) == expected
            count += 1
    return count


def classes(rows):
    index = {}
    return tuple(index.setdefault(row, len(index)) for row in rows)


def quotient(n, lamps):
    """Direct Moore refinement from immediate readings, without a rank oracle."""
    labels = classes(tuple((x & sensor).bit_count() % 2 for sensor in lamps)
                     for x in range(1 << n))
    while True:
        new = classes((labels[x], *(labels[x ^ (1 << i)] for i in range(n)))
                      for x in range(1 << n))
        if new == labels:
            return labels
        labels = new


def separated(kernel, n, a, b):
    """Try every bipartition separating pair a,b by projecting invisible words."""
    for left in range(1 << n):
        if left & a and not left & b:
            if all((z & left) in kernel for z in kernel):
                return True
    return False


def lamps(k, local):
    stride = 4 if local else 2
    n = stride * (k - 1) + 2
    x = [1 << (stride * i) for i in range(k)]
    y = [2 * z for z in x]
    u = [0] + [4 * z if local else 0 for z in x[:-1]] + [0]
    left = sum(x) | sum(u)
    if local:
        top = [u[i] | x[i] | u[i + 1] for i in range(k)]
    else:
        top = [sum(x)]
    initial = top + [2 * t for t in top]
    additions = [sensor for a, b in zip(x[:-1], y[:-1]) for sensor in (a | b, a)]
    if local:
        for sensor in initial + additions:
            assert sensor.bit_count() <= 3
            assert sensor.bit_length() - (sensor & -sensor).bit_length() < 5
    for i in range(len(additions) + 1):
        labels = quotient(n, initial + additions[:i])
        ker = {j for j, q in enumerate(labels) if q == labels[0]}
        assert separated(ker, n, x[-1], y[-1]) == (i % 2 == 0)
        assert all(labels[1 << j] != labels[0] for j in range(n))
        size = len(set(labels))
        assert size == 2 ** (len(initial) + i)
        top_states = {labels[s & left] for s in range(1 << n)}
        bottom_states = {labels[s & ~left] for s in range(1 << n)}
        assert len(top_states) * len(bottom_states) == size * (1 + i % 2)


def two_sites():
    """All two-site sensor histories on four bits, merged by predictive kernel."""
    n = 4
    periods = {frozenset(z for z in range(4) if all(f[x] == f[x ^ z] for x in range(4)))
               for f in product(range(4), repeat=4)}
    assert len(periods) == 5
    sensors = {frozenset(z for z in range(1 << n)
                         if ((z >> i & 1) + 2 * (z >> j & 1)) in k)
               for i in range(n) for j in range(i) for k in periods}

    @lru_cache(None)
    def changes(k):
        now = separated(k, n, 1, 2)
        return max((changes(k & s) + (now != separated(k & s, n, 1, 2))
                    for s in sensors if not k <= s), default=0)

    assert changes(frozenset(range(1 << n))) == 2
    return changes.cache_info().currsize


if __name__ == "__main__":
    tables = check_tables()
    for local, maximum in [(False, 5), (True, 3)]:
        for k in range(2, maximum + 1):
            lamps(k, local)
    print(f"OK: {tables} rooted tables, {two_sites()} sensor kernels, "
          "long and local parity chains through ten bits")
