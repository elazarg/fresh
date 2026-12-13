"""CO6 and CO9. Check the explicit witness and relaxation, or export OPB."""
from argparse import ArgumentParser
from itertools import product
from math import comb, prod

K = 7
H = 875
# Counts indexed by (number of first letters, number of second letters).
# Entries not listed are zero. This is a relaxed solution ONLY.
COUNTS = {
    (0, 3): 19, (0, 4): 6, (0, 5): 11, (0, 6): 7, (0, 7): 1,
    (1, 2): 23, (1, 4): 102, (1, 5): 22, (1, 6): 7,
    (2, 1): 2, (2, 3): 210, (2, 4): 40, (2, 5): 11,
    (3, 0): 1, (3, 2): 166, (3, 3): 79,
    (4, 0): 24, (4, 1): 85, (4, 3): 24,
    (5, 0): 21, (5, 2): 11, (6, 0): 2, (6, 1): 1,
}


def equations():
    for choices in product((0, 1), repeat=K):
        terms = {}
        for word in product(*[(x, 2) for x in choices]):
            terms[word] = prod(5 if x != 2 else 1+3*t for x, t in zip(word, choices))
        r = sum(choices)
        yield r, terms, H * 2**(K-r) * 3**r


def verify():
    from collections import Counter
    totals = [Counter() for _ in range(K+1)]
    targets = [0]*(K+1)
    for r, terms, rhs in equations():
        targets[r] += rhs
        assert sum(terms.values()) * H == 3**K * rhs
        totals[r].update(terms)
    assert sum(COUNTS.values()) == H
    for r, coefficients in enumerate(totals):
        for w in product(range(3), repeat=K):
            i, j = w.count(0), w.count(1)
            count = COUNTS.get((i, j), 0)
            size = comb(K, i)*comb(K-i, j)
            assert 0 <= count <= size
            if i+j < 3 or j >= 6:
                assert count == (size if j >= 6 else 0)
            expected = 0 if r < j or K-r < i else 5**(i+j)*4**(r-j)*comb(K-i-j, r-j)
            assert coefficients[w] == expected
        lhs = sum(count*coefficients[(0,)*i + (1,)*j + (2,)*(K-i-j)]
                  for (i, j), count in COUNTS.items())
        assert lhs == targets[r] == comb(K, r)*H*2**(K-r)*3**r
    print("CO9: all eight aggregated equations admit integer counts.")


def rotation_min(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def certificate():
    """Read the two independent cyclic blocks and expand every input word."""
    from pathlib import Path
    table = {}
    for line in Path(__file__).with_name("seven.txt").read_text().splitlines():
        key, *suffixes = line.split()
        assert key not in table and len(key) == 4
        assert len(suffixes) == len(set(suffixes))
        assert all(len(b) == 3 for b in suffixes)
        assert all(set(b) <= set("ABC") and rotation_min(b) == b for b in [key, *suffixes])
        table[key] = set(suffixes)
    assert len(table) == 24
    for word in product("ABC", repeat=K):
        w = "".join(word)
        yield int(rotation_min(w[4:]) in table[rotation_min(w[:4])])


def verify_witness():
    import numpy as np
    f = np.array(list(certificate()), dtype=np.int64).reshape((3,)*K)
    assert f.sum() == H
    for _, terms, target in equations():
        assert sum(weight * int(f[w]) for w, weight in terms.items()) == target
    # Apply the original integer transition matrix to one axis per step.
    # Nonnegative partial sums are at most 21^7, well below 2^63.
    p = ((16, 1, 4), (1, 11, 9), (4, 9, 8))
    values = f
    for _ in range(K):
        values = np.tensordot(p, values, axes=(1, -1))
    assert np.all(values == H * 7**K)
    print("CO6: 875 ones. All 128 product equations and 2187 original rows verified.")


def export():
    # Variable x1 corresponds to 0000000, x2187 to 2222222 in base three.
    index = {w: i for i, w in enumerate(product(range(3), repeat=K), 1)}
    print(f"* #variable= {len(index)} #constraint= {2**K}")
    for _, terms, target in equations():
        print(" ".join(f"+{v} x{index[w]}" for w, v in terms.items()), "=", target, ";")


def search():
    """Optional rediscovery with OR-Tools. The default check needs no solver."""
    from collections import Counter
    from ortools.sat.python import cp_model

    model = cp_model.CpModel()
    variables = {}
    representatives = {}
    for w in product(range(3), repeat=K):
        key = rotation_min(w[:4]) + rotation_min(w[4:])
        if key not in representatives:
            x = model.new_bool_var("".join(map(str, key)))
            representatives[key] = x
            if w.count(2) > 4:
                model.add(x == 0)
            if w.count(1) > 5:
                model.add(x == 1)
        variables[w] = representatives[key]
    model.add(sum(variables.values()) == H)

    for pattern in product(range(2), repeat=K):
        if pattern != rotation_min(pattern[:4]) + rotation_min(pattern[4:]):
            continue
        # A fixed set of center positions. See NOTES.md for the congruences.
        for c, modulus in [(1, 4), (2, 5)]:
            terms = [variables[w] for w in product(*[
                (c,) if bit else (0, 3-c) for bit in pattern])]
            if len(terms) >= modulus:
                multiple = model.new_int_var(0, len(terms)//modulus, "")
                model.add(sum(terms) == modulus * multiple)

        # Each pair spans the same plane. Redundancy helps propagation.
        rows = [(4, -1, 0), (5, 0, 1), (0, 5, 4)]
        for i, j in [(0, 1), (2, 1), (2, 0)]:
            factors = [(rows[i], rows[j])[bit] for bit in pattern]
            weights = Counter()
            for w in product(*[tuple(c for c in range(3) if row[c]) for row in factors]):
                weights[variables[w]] += prod(row[c] for row, c in zip(factors, w))
            model.add(sum(x*a for x, a in weights.items()) ==
                      H * prod(sum(row)//3 for row in factors))

    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    status = solver.solve(model)
    if status not in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        raise RuntimeError(solver.status_name(status))
    assert sum(solver.value(x) for x in variables.values()) == H
    for _, terms, target in equations():
        assert sum(weight * solver.value(variables[w]) for w, weight in terms.items()) == target
    for prefix in sorted({w[:4] for w in representatives}):
        print("".join("ABC"[i] for i in prefix),
              *("".join("ABC"[i] for i in w[4:]) for w, x in representatives.items()
                if w[:4] == prefix and solver.value(x)))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--search", action="store_true", help="seek a new witness with OR-Tools")
    group.add_argument("--opb", action="store_true", help="emit pseudo-Boolean constraints")
    args = parser.parse_args()
    if args.opb:
        export()
    elif args.search:
        search()
    else:
        verify()
        verify_witness()
