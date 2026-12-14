"""Finite checks for DT81. No enumeration of the full table menu."""
from itertools import product
from random import Random


def check_delay():
    # All possible interleavings of key-bit probes and guesses within a copy.
    for d in range(1, 5):
        keys = frozenset(range(1 << d))
        states = {keys}
        for step in range(1, d + 1):
            new = set()
            for s in states:
                for i in range(d):
                    side = frozenset(x for x in s if x & (1 << i))
                    new.add(max((side, s - side), key=len))
                for x in keys:
                    new.add(s - {x})
            assert min(map(len, new)) >= 1 << (d - step)
            states = new


def gate(label, j, r, c):
    a, exceptions, _ = label
    return j == a and (r not in exceptions or c == exceptions[r])


def check_source():
    # Two banks, two rows, two columns. Enumerate all private choices
    # projected to the probed flags, including extra hits and early stops.
    labels = [(a, {i: c for i, c in enumerate(pair) if c >= 0}, tag)
              for a, tag in product(range(2), repeat=2)
              for pair in product(range(-1, 2), repeat=2)]
    for x in labels:
        for rows in product(range(2), repeat=2):
            for cols in product(range(2), repeat=2):
                a = x[0]
                if not gate(x, a, rows[a], cols[a]):
                    continue
                choices = [[(y, h) for y in labels for h in range(2)
                            if h >= gate(y, j, rows[j], cols[j])]
                           for j in range(2)]
                for (y, h), (z, g) in product(*choices):
                    output = (x == y and y == z) if h else (
                        (x == z and z == y) if g else False)
                    assert output == (x == y == z)


def check_reservations():
    rng = Random(81)
    for p in range(3, 9):
        k = 2 ** p
        L = 13 * p + k * (1 + 18 * p)
        T, U, R = k**2 * L, k**7, k**9
        assert L < k**4 and T < U < R and T + k**2 < R
        assert T + k**2 * U < k**12 - 2

        # Saturate the number of activations and leave only one
        # possible active bank. Represent up to U-1 touched columns
        # per path by an initial interval. Test both completions.
        bank = rng.randrange(k)
        order = [j for j in range(k) for _ in range(k - (j == bank))]
        rng.shuffle(order)
        seen = [set() for _ in range(k)]
        entries = [{} for _ in range(k)]
        paths = []
        for j in order:
            row = rng.randrange(R)
            while row in seen[j]:
                row = rng.randrange(R)
            seen[j].add(row)
            count = rng.randrange(U)
            entries[j][row] = count
            paths.append((j, row, count))
        assert len(order) * L < T
        assert len(entries[bank]) == k - 1
        for tag in (k**12 - 2, k**12 - 1):
            y = (bank, entries[bank], tag)
            for j, row, count in paths:
                if j == bank:
                    assert gate(y, j, row, entries[j][row])
                if count:
                    assert not gate(y, j, row, count - 1)
                assert 0 <= entries[j][row] < R


if __name__ == "__main__":
    check_delay()
    check_source()
    check_reservations()
    print("DT81 binary delay, source flags and reservations passed")
