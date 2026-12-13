"""DT19. Exact zero-error replacement via probability flows and stopping.

Device uses the format of check_online.py. Only unit prices are accepted.
The general program grows rapidly with the number of source questions.
"""
from fractions import Fraction
from itertools import count, product

import z3

from check_online import Device


def expected_cost(source, target, *, symmetric=False):
    """Compute Delta_0(source, target) as a Fraction.

    symmetric=True requires invariance of the source under every question
    permutation, preserving the required answers. This is checked below.
    """
    if set(source.answers) != set(target.answers):
        raise ValueError("the answer sets must coincide")
    if any(c != 1 for c, _ in source.probes + target.probes):
        raise ValueError("only unit probes supported")
    m = len(source.probes)
    rows = tuple(set((y, tuple(p[i] for _, p in source.probes))
                     for i, y in enumerate(source.answers)))
    if symmetric:
        table = set(rows)
        for y, row in rows:
            for j in range(m-1):  # adjacent swaps generate all permutations
                swapped = row[:j]+(row[j+1], row[j])+row[j+2:]
                if (y, swapped) not in table:
                    raise ValueError("source rows are not permutation invariant")

    # The possible target restrictions form a DAG ordered by size.
    all_v = frozenset(range(len(target.answers)))
    todo = [all_v]
    splits = {}
    while todo:
        v = todo.pop()
        if v in splits:
            continue
        splits[v] = []
        for _, probe in target.probes:
            parts = tuple(frozenset(i for i in v if probe[i] == s)
                          for s in {probe[i] for i in v})
            if len(parts) > 1:
                splits[v].append(parts)
                todo.extend(parts)
    order = sorted(splits, key=len, reverse=True)

    opt = z3.Optimize()
    ids = count()

    def variable():
        x = z3.Real(f"f{next(ids)}")
        opt.add(x >= 0)
        return x

    # At a given target input a single prior over compatible rows must
    # predict the probabilities of every possible source trace.
    prior = {}
    for i in all_v:
        prior[i] = {j: variable() for j, (y, _) in enumerate(rows)
                    if y == target.answers[i]}
        opt.add(sum(prior[i].values()) == 1)
        if symmetric:
            # Symmetrize the row distribution. Orbits can have different
            # weights, but all words within an orbit have the same mass.
            orbits = {}
            for j, mass in prior[i].items():
                row = rows[j][1]
                key = frozenset((s, row.count(s)) for s in set(row))
                opt.add(mass == orbits.setdefault(key, mass))

    def build(active, remaining, reached):
        # reached[v] is the probability of this transcript AND remaining
        # target set v, for each fixed input in v. It is not a posterior.
        probability = {}
        for i in all_v:
            probability[i] = sum(prior[i][j] for j in active if j in prior[i])
            opt.add(sum(f for v, f in reached.items() if i in v) == probability[i])
        if not remaining:
            return dict.fromkeys(all_v, 0)
        # Values include the option of stopping immediately, hence >= 0.
        worst = {i: variable() for i in all_v}
        for q in (remaining[:1] if symmetric else remaining):
            groups = {}
            for j in active:
                groups.setdefault(rows[j][1][q], []).append(j)
            reply = {r: {} for r in groups}
            incoming = dict(reached)
            paid = dict.fromkeys(all_v, 0)
            for v in order:
                if v not in incoming:
                    continue
                outgoing = []
                for r, group in groups.items():
                    if {target.answers[i] for i in v} <= {rows[j][0] for j in group}:
                        f = variable()
                        reply[r][v] = f
                        outgoing.append(f)
                for parts in splits[v]:
                    f = variable()
                    outgoing.append(f)
                    for child in parts:
                        incoming[child] = incoming.get(child, 0)+f
                    for i in v:
                        paid[i] += f
                opt.add(sum(outgoing) == incoming[v])
            children = [build(group, tuple(t for t in remaining if t != q), reply[r])
                        for r, group in groups.items()]
            for i in all_v:
                opt.add(worst[i] >= paid[i]-probability[i]+sum(c[i] for c in children))
        return worst

    root = build(range(len(rows)), tuple(range(m)), {all_v: 1})
    price = variable()
    for value in root.values():
        opt.add(price >= value)
    bound = opt.minimize(price)
    if opt.check() != z3.sat:
        raise RuntimeError("no optimum found")
    x = bound.value()
    return Fraction(str(x))


def erasure(n, blanks):
    rows = [(y, r) for y in (-1, 1) for r in product((0, y), repeat=n)
            if r.count(0) == blanks]
    return Device(tuple(y for y, _ in rows),
                  tuple((1, tuple(r[j] for _, r in rows)) for j in range(n)))


def tests():
    full, one, two = erasure(1, 0), erasure(2, 1), erasure(3, 2)
    for a, b, price in ((full, one, Fraction(1, 2)), (one, full, 0),
                        (one, two, Fraction(1, 2)), (two, one, 0)):
        assert expected_cost(a, b) == expected_cost(a, b, symmetric=True) == price
    # Asymmetric questions. Replacing all three distinct bit projections
    # with two coordinate reads loses one probe on the parity question.
    rows = tuple(product(range(2), repeat=2))
    bits = tuple((1, tuple(r[j] for r in rows)) for j in range(2))
    parity = (1, tuple(i ^ j for i, j in rows))
    assert expected_cost(Device(rows, bits+(parity,)), Device(rows, bits)) == 1
    print("DT19: exact flow optima on four erasure pairs and an asymmetric menu")

    rows = tuple((y, i) for y in (-1, 1) for i in range(8))
    minority = Device(tuple(y for y, _ in rows),
                      tuple((1, tuple(-y if i == j else y for y, i in rows))
                            for j in range(8)))
    result = expected_cost(minority, one, symmetric=True)
    assert result == Fraction(1, 8)
    print("DT21: independently optimized replacement cost", result)


if __name__ == "__main__":
    tests()
