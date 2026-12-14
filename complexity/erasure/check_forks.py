"""ER117–125. Finite checks and exact simultaneous degrees for the fork family."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import permutations, product
from math import comb

from group_layers import delay_analysis
from regular_classes import classify, graph, minimize


def degree(copies, error):
    """Leading coefficient interval at an exact rational error, 0 <= error < 1/2."""
    if copies < 1 or not 0 <= error < Fraction(1, 2):
        raise ValueError("need positive copies and error in [0,1/2)")
    target = (1-error)*2**copies
    total = 0
    for r in range(copies+1):
        total += comb(copies, r)
        if total >= target:
            k = copies-r
            exponent = r+1 + (Fraction(k, k+1) if total == target else 0)
            return exponent, exponent  # Preserve the earlier interval interface.
    raise AssertionError("incomplete binomial sum")


def fork(copies):
    # Local alphabet a, d, e. State order Start, Left, Right, D, E, Dead.
    local = [(5, 3, 4), (5, 3, 5), (5, 5, 4), (1, 5, 5), (2, 5, 5)]
    live = list(product(range(5), repeat=copies))
    index = {q: i for i, q in enumerate(live)}
    sink = len(live)
    rows, final = [], set()
    for i, state in enumerate(live):
        row = []
        for j, q in enumerate(state):
            for t in local[q]:
                row.append(index.get(state[:j]+(t,)+state[j+1:], sink))
        rows.append(row+[i, sink])
        if state.count(4) % 2 == 0:
            final.add(i)
    return rows+[[sink]*(3*copies+2)], final


def automata():
    for copies in (1, 2, 3):
        rows, final = minimize(*fork(copies))
        assert len(rows) == 5**copies+1
        reach, comp, merge = graph(rows)
        assert merge is None
        assert delay_analysis(rows, final, set(range(len(rows))), reach, comp)[0] == 1
    # No global kill letter is needed for one copy. Use an extra close.
    rows, final = fork(1)
    r = classify([row[:-1] for row in rows], final)
    assert r["closing_fork"]["failure"] == 0
    assert r["delay_height"] == 1 and r["individual_bits"] == "bounded"
    assert r["annotated_height"] == r["group_height"] == r["simultaneous_degree"] == 2


def arrivals():
    # At one slot boundary old states on opposite arms are disjoint (the
    # preceding close has a unique inverse). Enumerate their allocation and
    # the maps of one blank pair and both launch pairs. All prefixes are
    # allowed as possible starts. This overapproximates actual programs.
    states = range(3)
    perms = list(permutations(states))
    count = 0
    for colors in product(range(3), repeat=3):
        for wait, left, right in product(perms, repeat=3):
            old = [{i for i in states if colors[i] == arm} for arm in range(2)]
            images = [{pair[i] for i in old[arm]} for arm, pair in enumerate((left, right))]
            for start in states:
                x = wait[start]
                assert (left[x] in images[0])+(right[x] in images[1]) <= 1
            count += 1
    return count


def sparse():
    checked = 0
    n = 4
    for g in range(1, 5):
        for r in range(g+1):
            space = {x for x in product(range(n+1), repeat=g) if sum(bool(t) for t in x) <= r}
            assert len(space) == sum(comb(g, j)*n**j for j in range(r+1))
            for i in range(g):
                def step(x):
                    if sum(bool(v) for j, v in enumerate(x) if j != i) >= r:
                        return x
                    return x[:i]+((x[i]+1) % (n+1),)+x[i+1:]
                assert {step(x) for x in space} == space
            for actual in product((None, 0, 1), repeat=g):
                # Inactive copies cost no sparse coordinate.
                success = sum(sum(a is not None and a != b for a, b in zip(actual, default)) <= r
                              for default in product(range(2), repeat=g))
                target = sum(comb(g, j) for j in range(r+1))
                assert success >= target
                if None not in actual:
                    assert success == target
                checked += 1
    return checked


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("copies", nargs="?", type=int)
    parser.add_argument("error", nargs="?", type=Fraction)
    args = parser.parse_args()
    if args.copies is not None or args.error is not None:
        if args.copies is None or args.error is None:
            parser.error("give both copies and error, e.g. 2 1/4")
        print("Leading coefficient of log2(n)", degree(args.copies, args.error)[0])
        return
    automata()
    print("Six-state obstruction verified. Product delays through three copies.")
    print("Local reversible arrival cases", arrivals())
    print("Sparse permutations and default cases", sparse())
    assert degree(2, Fraction(1, 4)) == (2.5, 2.5)
    assert degree(3, Fraction(1, 8)) == (3.5, 3.5)
    assert degree(4, Fraction(5, 16)) == (Fraction(11, 3),)*2
    for g, pair in enumerate([(2, 2), (3, 2), (3, 3), (4, 3)], 1):
        for e, expected in zip((Fraction(1, 5), Fraction(1, 3)), pair):
            assert degree(g, e) == (expected, expected)


if __name__ == "__main__":
    main()
