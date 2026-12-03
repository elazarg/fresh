"""Check triple representation counts and a two-summand obstruction."""

from collections import Counter
from itertools import product

from flint import fq_default_ctx


def elements(p, n):
    field = fq_default_ctx(p, n, "a")
    return [field(list(c)) for c in product(range(p), repeat=n)]


def binary_counts():
    field = elements(2, 4)
    values = [x**12 + x**3 + x**2 + x for x in field]
    counts = Counter(a + b + c for a, b, c in product(values, repeat=3))
    assert set(counts) == {x for x in field if x.trace() == 0}
    assert Counter(counts.values()) == {384: 2, 512: 4, 608: 1, 672: 1}
    print("F_16: 4096 triples, eight trace-zero targets, counts verified")


def ternary_obstruction():
    field = elements(3, 7)
    values = set()
    for x in field:
        h = (x**2 + 1)**2 - 1
        values.add(h**3 + h)
    pairs = {a + b for a in values for b in values}
    # The two absent targets are precisely the nonzero prime-field elements.
    assert set(field) - pairs == {field[0] + 1, field[0] + 2}
    for target in field:
        assert any(target - a in pairs for a in values)
    print(f"F_2187: {len(values)} values, {len(pairs)} two-fold targets, all three-fold targets")


if __name__ == "__main__":
    binary_counts()
    ternary_obstruction()
