"""Exact degree-at-most-two comparison of uniform digit operations in radix b."""

from itertools import combinations
from math import comb
from polynomial_probes import OutsideFragment, evaluate, parse, support, variables


def quadratic_columns(colours, degree):
    """The pattern indices at the units and next digit; index zero is the background."""
    if degree not in (0, 1, 2):
        raise OutsideFragment("digit columns support degree through two")
    yield 0, 0
    if not degree:
        return
    for c in range(1, colours):
        yield c, 0
    if degree == 2:
        for c in range(1, colours):
            yield 0, c
        yield from combinations(range(1, colours), 2)


def input_probes(base, arity, degree, limit):
    colours = base**arity
    if comb(colours - 1 + degree, degree) > limit:
        raise OutsideFragment("digit-pattern table exceeds probe budget")
    for low, high in quadratic_columns(colours, degree):
        yield tuple(
            (low // base**i) % base + base * ((high // base**i) % base)
            for i in range(arity)
        )


def compare(spec, limit=16384):
    base, arity, width = (spec[k] for k in ("base", "arity", "width"))
    if (
        any(type(x) is not int for x in (base, arity, width))
        or base < 2
        or width < 1
        or arity < 1
    ):
        raise ValueError("expected radix >= 2 and positive arity and width")
    a, b = parse(spec["lhs"]), parse(spec["rhs"])
    terms = support(a, limit) | support(b, limit)
    degree = max(map(len, terms), default=0)
    if degree > 2:
        raise OutsideFragment("digit operation checker supports degree through two")
    names = set(variables(a)) | set(variables(b))
    tables = spec["tables"]
    if not isinstance(tables, dict) or not names <= tables.keys():
        raise ValueError("missing digit lookup table")
    for n in names:
        table = tables[n]
        if (
            not isinstance(table, (list, tuple))
            or len(table) != base**arity
            or any(type(v) is not int or not 0 <= v < base for v in table)
        ):
            raise ValueError("invalid digit table for " + n)
    modulus = base**width
    for i, raw in enumerate(input_probes(base, arity, degree, limit), 1):
        witness = [x % modulus for x in raw]
        words = witness.copy()
        env = dict.fromkeys(names, 0)
        place = 1
        for _ in range(width):
            index = sum((x % base) * base**j for j, x in enumerate(words))
            for n in names:
                env[n] += place * tables[n][index]
            words = [x // base for x in words]
            place *= base
        lv, rv = evaluate(a, env) % modulus, evaluate(b, env) % modulus
        if lv != rv:
            return dict(equal=False, probes=i, witness=witness, left=lv, right=rv)
    return dict(equal=True, probes=i)
