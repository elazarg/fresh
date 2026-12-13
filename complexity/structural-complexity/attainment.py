"""DT24. Decide exact finite attainment of the zero-error replacement price.

The solver uses disjunctions of rational linear constraints. Size grows
rapidly. Use symmetric=True only for sources invariant under probe
permutations. expected_cost checks that property before we use it.
"""
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import count, product

import z3

from check_online import Device
from expected_cost import erasure, expected_cost


def _decide(a, b, d, symmetric, *, optimistic=False):
    # The optimistic pass tests only simulations legal on every input
    # immediately after every reply. Unsat already rules out attainment.
    # The complete test also lets B exploit zeros in the hard distribution.
    solver = z3.SolverFor("QF_LRA")
    serial = count()

    def var():
        return z3.Real(f"x{next(serial)}")

    def mass():
        t = var()
        solver.add(t >= 0)
        return t

    n = len(b.answers)
    target = tuple(range(n))
    source = tuple(range(len(a.answers)))
    row_fees = [[[] for _ in source] for _ in target]
    zero = z3.RealVal(0)
    lex = not optimistic

    def add(pairs):
        pairs = list(pairs)
        return tuple(sum(column, zero) for column in zip(*pairs)) if pairs else (zero, zero)

    def at_most(left, right):
        x, dx = left
        y, dy = right
        if lex:
            return z3.Or(x < y, z3.And(x == y, dx <= dy))
        return x <= y

    def lower(options):
        # Only lower bounds are needed: all subsequent uses are monotone.
        # For a forbidden branch omit the corresponding upper bound.
        bound = (var(), var() if lex else zero)
        for bad, price in options:
            if bad is not True:
                constraint = at_most(bound, price)
                solver.add(constraint if bad is False else z3.Or(bad, constraint))
        return bound

    @cache
    def splits(v):
        parts = set()
        for _, probe in b.probes:
            groups = defaultdict(list)
            for j in v:
                groups[probe[j]].append(j)
            if len(groups) > 1:
                parts.add(tuple(sorted(tuple(g) for g in groups.values())))
        return tuple(sorted(parts))

    def history(active, remaining, weights):
        answers = {a.answers[i] for i in active}
        qlist = remaining[:1] if symmetric else remaining
        stop = [mass() for _ in target] if qlist else weights
        fee = [var() for _ in target]
        requests = {q: [mass() for _ in target] for q in qlist}
        for j in target:
            if qlist:
                solver.add(stop[j]+sum(w[j] for w in requests.values()) == weights[j])
            solver.add(z3.Or(stop[j] > 0, fee[j] == 0))
            for i in active:
                row_fees[j][i].append(fee[j])

        def request(q, w):
            groups = defaultdict(list)
            for i in active:
                groups[a.probes[q][1][i]].append(i)
            rest = tuple(r for r in remaining if r != q)
            children = [history(group, rest, w) for group in groups.values()]

            @cache
            def pending(v):
                options = [child(v) for child in children]
                for parts in splits(v):
                    cost = add(pending(part) for part in parts)
                    options.append((False, (cost[0]+sum(w[j] for j in v), cost[1])))
                return lower(options)

            def price(v):
                base, slope = pending(v)
                return base-sum(w[j] for j in v), slope

            return price

        prices = [request(q, w) for q, w in requests.items()]

        @cache
        def verification(v, sign):
            # The two alternatives carry masses (stop +/- fee/L)/2.
            if len({b.answers[j] in answers for j in v}) <= 1:
                return zero, zero
            probe = (sum(stop[j] for j in v)/2, sign*sum(fee[j] for j in v)/2)
            return add([probe, lower((False, add(verification(child, sign) for child in parts))
                                     for parts in splits(v))])

        @cache
        def cost(v):
            outside = [j for j in v if b.answers[j] not in answers]
            if optimistic and outside:
                return True, (zero, zero)
            bad = sum(weights[j] for j in outside) > 0 if outside else False
            terms = [(sum(fee[j] for j in v), zero)]
            if outside:
                terms.extend(verification(v, sign) for sign in (-1, 1))
            terms.extend(price(v) for price in prices)
            return bad, add(terms)

        return cost

    prior = [mass() for _ in target]
    solver.add(sum(prior) == 1)
    root = history(source, tuple(range(len(a.probes))), prior)
    solver.add(at_most((z3.RealVal(str(d)), zero), root(target)[1]))

    # Averaging over a fresh random permutation samples each source
    # probe word uniformly within its orbit, ignoring duplicate rows.
    orbits = defaultdict(dict)
    for i in source:
        word = tuple(p[i] for _, p in a.probes)
        key = (a.answers[i], frozenset((s, word.count(s)) for s in set(word))) if symmetric else i
        orbits[key][word] = i
    for j in target:
        for orbit in orbits.values():
            solver.add(sum(sum(row_fees[j][i]) for i in orbit.values()) <= 0)
    result = solver.check()
    if result == z3.unknown:
        raise RuntimeError(solver.reason_unknown())
    return result == z3.sat


def attainment(a, b, *, symmetric=False):
    """Return (exact supremum, attained by a finite client)."""
    d = expected_cost(a, b, symmetric=symmetric)
    if not d:
        return d, True
    if not _decide(a, b, d, symmetric, optimistic=True):
        return d, False
    return d, _decide(a, b, d, symmetric)


def minority(n):
    rows = tuple((y, i) for y in (-1, 1) for i in range(n))
    probes = tuple((1, tuple(-y if i == j else y for y, i in rows)) for j in range(n))
    return Device(tuple(y for y, i in rows), probes)


def tests():
    one, two = erasure(1, 0), erasure(2, 1)
    for n, h in ((2, 1), (3, 1), (3, 2)):
        target = erasure(n, h)
        for source in (one, two):
            d = max(0, Fraction(n+1, n-h+1)-Fraction(len(source.probes)+1, 2))
            assert attainment(source, target) == (d, True)
            assert attainment(source, target, symmetric=True) == (d, True)
    print("DT24: six erasure pairs, general and symmetric tests")
    rows = tuple(product(range(2), repeat=2))
    bits = tuple((1, tuple(r[j] for r in rows)) for j in range(2))
    parity = (1, tuple(x ^ y for x, y in rows))
    assert attainment(Device(rows, bits+(parity,)), Device(rows, bits)) == (1, True)
    print("DT24: attained on an asymmetric three-question menu")
    assert attainment(minority(8), two, symmetric=True) == (Fraction(1, 8), False)
    print("DT24: no finite client attains 1/8")


if __name__ == "__main__":
    tests()
