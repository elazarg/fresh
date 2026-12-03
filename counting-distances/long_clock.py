"""Verify the quotient certificates for a 232-point clock."""
from collections import Counter
from itertools import combinations
from math import lcm


def symmetric_row(half):
    return (0, *half, *reversed(half))


def tick(row):
    n = len(row)
    return tuple(sum(row[i] != row[(i + g) % n] for i in range(n))
                 for g in range(n))


def triangle_law(row):
    n = len(row)
    return tuple(sorted(Counter(
        tuple(sorted((row[i], row[j], row[j - i])))
        for i, j in combinations(range(1, n), 2)
    ).items()))


def prime_divisors(n):
    for p in range(2, n + 1):
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        if n == 1:
            break


def check_clock(half, shape_period, multiplier, mark=None, drift_period=1):
    seed = symmetric_row(half)
    n = len(seed)
    assert max(half) <= 2 * min(half)
    row = seed
    triangle_laws = set()
    for _ in range(shape_period):
        triangle_laws.add(triangle_law(row))
        row = tick(row)
    assert len(triangle_laws) == shape_period
    assert row == tuple(seed[multiplier * i % n] for i in range(n))

    if mark is None:
        return n, shape_period

    # At tick k * shape_period, the row is seed pulled back by multiplier**k.
    assert all(seed[pow(multiplier, drift_period, n) * i % n] == seed[i]
               for i in range(n))
    for prime in prime_divisors(drift_period):
        offset = pow(multiplier, drift_period // prime, n) * mark % n
        assert seed[offset] != seed[mark]
    return 3 * n, shape_period * drift_period


# Marked clocks replace each quotient vertex by three points. Use the
# stationary isosceles metric at vertices 0 and mark, equilateral elsewhere.
assert tick((0, 2, 2)) == (0, 2, 2)
isosceles = ((0, 2, 3), (2, 0, 3), (3, 3, 0))
assert all(sum(a != b for a, b in zip(isosceles[i], isosceles[j]))
           == isosceles[i][j] for i in range(3) for j in range(3))
# Each record gives the half-row, shape period, multiplier, marked offset and drift.
specifications = (
    ((14,16,14,10,14,14,14,14,14,14,16), 255, 3, 4, 11),
    ((24,22,18,18,18,24,18,16,20,18,20,18,16,22), 873, 4, 2, 7),
    ((14,12,16,12,16,14,14,12,12), 39, 6, 2, 9),
    ((16,14,12,16,14,14,10,18,12), 8, 5, None, 1),
)
clocks = [check_clock(*record) for record in specifications]
# Join the clocks successively, at cross distance equal to the new size.
size, period = clocks[0]
for next_size, next_period in clocks[1:]:
    assert size != next_size
    size += next_size
    period = lcm(period, next_period)
assert (size, period) == (232, 1_782_700_920)
print(f"{size}-point clock: verified isometry period {period:,}.")

# An exact parity automaton orbit on Z/7.
n = 7
shell = {1, 6}
for _ in range(3):
    row = tuple(0 if g == 0 else 2 if g in shell else 3 for g in range(n))
    evolved = tick(row)
    double = {2 * g % n for g in shell}
    parity_shell = {g for g in range(1, n)
                    if (3 - evolved[g] // 2) % 2 == 1}
    assert parity_shell == shell ^ double
    assert len(set(evolved[1:])) == 2
    shell = set(range(1, n)) - parity_shell
assert shell == {1, 6}

# Independently check one tick of the entire construction as a 232-by-232 matrix.
def component(half, mark, advance):
    row = symmetric_row(half)
    if advance:
        row = tick(row)
    n = len(row)
    if mark is None:
        return tuple(tuple(row[(j-i) % n] for j in range(n)) for i in range(n))
    equilateral = ((0, 2, 2), (2, 0, 2), (2, 2, 0))
    def entry(i, j):
        a, u = divmod(i, 3)
        b, v = divmod(j, 3)
        if a != b:
            return 3 * row[(b-a) % n]
        internal = isosceles if a in (0, mark) else equilateral
        return internal[u][v]
    return tuple(tuple(entry(i, j) for j in range(3*n)) for i in range(3*n))


def whole_metric(advance):
    parts = [component(half, mark, advance) for half, _, _, mark, _ in specifications]
    matrix = parts[0]
    for part in parts[1:]:
        distance = len(matrix) + len(part)
        matrix = (tuple(row + (distance,)*len(part) for row in matrix)
                  + tuple((distance,)*len(matrix) + row for row in part))
    return matrix


matrix = whole_metric(False)
predicted = whole_metric(True)
assert all(sum(a != b for a, b in zip(matrix[i], matrix[j])) == predicted[i][j]
           for i in range(len(matrix)) for j in range(i))
print("All 26,796 pair distances in the first full tick agree.")
