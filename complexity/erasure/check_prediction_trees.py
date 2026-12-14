"""ER151–154. Exact small-tree calculator, e.g. python3 check_prediction_trees.py 00 01 10."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations, product

from regular_classes import classify, minimize, reachable


def rank(paths):
    if len(paths) <= 1:
        return len(paths)-1
    a, b = (rank([p[1:] for p in paths if p[0] == i]) for i in '01')
    return max(a, b) + (a == b)


def maximal(paths, r):
    """Maximal sets covered by a rule. Spend one mistake in the unpredicted child."""
    if r < 0:
        return {frozenset()}
    if rank(paths) <= r:
        return {frozenset(paths)}
    children = [[p[1:] for p in paths if p[0] == i] for i in '01']
    candidates = set()
    for guess in range(2):
        sides = [maximal(c, r-(guess != i)) for i, c in enumerate(children)]
        for left, right in product(*sides):
            candidates.add(frozenset('0'+p for p in left) | frozenset('1'+p for p in right))
    return {s for s in candidates if not any(s < t for t in candidates)}


def cover(matrix):
    """Reciprocal of max sum y subject to A y <= 1, y >= 0. Bland's rule."""
    n, m = len(matrix[0]), len(matrix)
    if not all(map(any, zip(*matrix))):
        return F(0)
    basis = list(range(n, n+m))
    rows = [[*map(F, a), *(F(i == j) for j in range(m)), F(1)]
            for i, a in enumerate(matrix)]
    obj = [F(-1)]*n + [F(0)]*(m+1)
    while True:
        j = next((j for j, x in enumerate(obj[:-1]) if x < 0), None)
        if j is None:
            break
        _, _, i = min((row[-1]/row[j], basis[i], i)
                      for i, row in enumerate(rows) if row[j] > 0)
        pivot = rows[i] = [x/rows[i][j] for x in rows[i]]
        basis[i] = j
        for row in [*rows, obj]:
            if row is not pivot and row[j]:
                row[:] = [x-row[j]*v for x, v in zip(row, pivot)]
    # Independently check primal and dual certificates in the original coordinates.
    y = [F(0)]*(m+n)
    for k, row in zip(basis, rows):
        y[k] = row[-1]
    y, z = y[:n], obj[n:-1]
    assert min(y+z) >= 0 and sum(y) == sum(z) == obj[-1]
    assert all(sum(v for x, v in zip(row, y) if x) <= 1 for row in matrix)
    assert all(sum(v for x, v in zip(col, z) if x) >= 1 for col in zip(*matrix))
    return 1/sum(y)


def value(paths, r, b=1):
    if rank(paths) <= r:
        return F(1)
    # Any shorter list extends to one of these, ignoring repetitions.
    lists = list(map(frozenset, combinations(paths, min(b, len(paths)))))
    return cover([[t <= s for t in lists] for s in sorted(maximal(paths, r), key=sorted)])


def monitor(paths):
    """Minimal DFA. Columns are blank, d, e, a, #, !."""
    g = len(paths[0])
    prefixes = {p[:j] for p in paths for j in range(1, g+1)}

    def step(q, letter):
        if q is None or letter == '_':
            return q
        p, bit, pending = q
        if len(p) == g:
            return None
        if letter in 'de' and not pending:
            x = str('de'.index(letter))
            if bit in ('', x) and p+x in prefixes:
                return p, x, True
        if letter == 'a' and pending:
            return p, bit, False
        if letter == '#' and bit and not pending:
            return p+bit, '', False
        return None

    rows, states = reachable(('', '', False), lambda q: [step(q, a) for a in '_dea#!'])
    return minimize(rows, [i for i, q in enumerate(states) if q and q[1:] != ('1', True)])


def recover(delta, accept):
    """Recognize the subclass by the accepted slice of complete one-pair stages."""
    rows, final = minimize(delta, accept)
    if len(rows[0]) != 6 or 0 not in final:
        return None
    frontier = {'': 0}
    for _ in rows:
        new = {}
        for p, q in frontier.items():
            for a in (1, 2):
                t = rows[rows[rows[q][a]][3]][4]
                if t in final:
                    new[p+str(a-1)] = t
        if not new:
            paths = sorted(frontier)
            if paths != [''] and monitor(paths) == (rows, final):
                return paths
            return None
        frontier = new
    return None  # a recognized finite-depth tree cannot repeat a state on this slice


def check():
    four = [''.join(t) for t in product('01', repeat=4)]
    unstable = [i+p for i in '01' for p in four if p.count('1') <= 1]
    stable = '00000 00010 00100 01000 01010 01110 10000 10010 10100 11100'.split()
    profiles = []
    for paths in (unstable, stable):
        rows, final = monitor(paths)
        profiles.append(classify(rows, final))
        assert recover(rows, final) == paths
        assert recover(rows, final - {0}) is None
        assert rank(paths) == 2 and value(paths, 0) == F(1, 10)
        print(len(rows), "states, rank 2, C(1,1) =", value(paths, 1))
    assert value(unstable, 1) == F(3, 5)
    assert value(unstable, 1, 2) == F(1, 5)
    assert value(unstable, 1, 4) == 0
    assert value(stable, 1) == F(1, 2)
    sets = maximal(stable, 1)
    assert all(len(s) == 5 and frozenset(stable)-s not in sets for s in sets)
    assert profiles[0] == profiles[1] and profiles[0]['minimal_states'] == 34
    assert profiles[0]['exact_degree'] == 6 and profiles[0]['individual_bits'] == 'bounded'
    assert profiles[0]['simultaneous_degree_bounds'] == [2, 3]
    # Check the recursion against brute force for every subset of the depth-3 tree.
    leaves = [p[:3] for p in four[::2]]
    for size in range(1, len(leaves)+1):
        for paths in combinations(leaves, size):
            for r in range(rank(paths)+1):
                sets = maximal(paths, r)
                assert all(rank(s) <= r for s in sets)
                assert all(any(set(t) <= s for s in sets)
                           for j in range(size+1) for t in combinations(paths, j)
                           if rank(t) <= r)
    assert value(leaves, 1, 2) == F(3, 16)
    print("prediction trees passed")


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*")
    parser.add_argument("-b", type=int, default=1, help="number of replays")
    args = parser.parse_args()
    paths = sorted(set(args.paths))
    if not paths:
        check()
    elif (args.b < 1 or not paths[0] or len(set(map(len, paths))) != 1
          or any(set(p)-set('01') for p in paths)):
        parser.error("use a positive list length and equal-length nonempty binary paths")
    else:
        d = rank(paths)
        print(len(monitor(paths)[0]), "states, rank", d)
        print("stable" if not d or value(paths, d-1) <= F(1, 2) else "unstable")
        for r in range(d+1):
            print(f"C({r},{args.b}) = {value(paths, r, args.b)}")
