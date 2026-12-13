"""DT104–106. Test weighted clipping and bank schedules without a cut solver."""
from itertools import combinations
from math import comb, lcm

import z3


def check_rounding():
    count = 0
    for m in range(3, 10):
        full = (1 << m)-1
        scale = 2*lcm(*range(1, m))
        for a in range(m+1):
            x = (1 << a)-1
            for y in range(1 << m):
                total = 0
                for t in range(1, (m+1)//2):
                    def clip(lit):
                        if lit.bit_count() <= t:
                            return 0
                        if lit.bit_count() >= m-t:
                            return full
                        return lit

                    new = (x | y) & ~(clip(x) | clip(y))
                    total += new.bit_count()*(scale//t)//(2 if 2*t == m-1 else 1)
                assert total <= scale*(m-(x | y).bit_count())
                count += comb(m, a)  # all x masks by permuting rows
    print("DT104: weighted introduction bound on", count, "pairs of truth columns")


def bank_tree(k):
    """All indices are actual binary requests in the continuation."""
    rows, paths, tests = [], [], []
    roots = list(range(4, 8))
    limit = 4 << k
    leaves = list(range(limit//2, limit))
    pasts = [("history", v) for v in leaves]

    def x(v, positive, copy=0):
        return (v, positive, copy)

    for v in range(4, limit):
        for copy in range(2 if v < limit//2 else 1):
            rows.append((x(v, False, copy), x(v, True, copy)))
        if v < limit//2:
            tests.extend([(x(v, False), x(v, True, 1)),
                          (x(v, True), x(v, False, 1))])
    prefix = list(range(len(rows)))

    def challenge(menu):
        start = len(rows)
        rows.extend(menu)
        assert len(set(b for opts in menu for b in opts)) == 2*len(menu)
        paths.append(prefix+list(range(start, len(rows))))

    challenge([(x(i, True), x(i+1, True)) for i in roots[::2]])
    for level in range(1, k):
        challenge([(x(v//2, False, v % 2), x(v, True))
                   for v in range(4 << level, 8 << level)])
    challenge(tests+[(x(v, False), h) for v, h in zip(leaves, pasts)])
    # Add two mandatory uses of a new private bank to the last path.
    for _ in range(2):
        paths[-1].insert(len(prefix), len(rows))
        rows.append(("double",))
    assert len(paths) == k+1 and len(pasts) == 2**(k+1)
    return rows, paths, pasts


def check_tree(k):
    rows, paths, pasts = bank_tree(k)
    solver = z3.Solver()
    active = [z3.Bool(f"history_{i}") for i in range(len(pasts))]
    for path in paths:
        use = {}
        for i in path:
            decision = z3.Bool(f"request_{i}")
            for j, bank in enumerate(rows[i]):
                use.setdefault(bank, []).append(True if len(rows[i]) == 1 else decision == (j == 1))
        # At most one colliding pair of reads is equivalent to at most
        # one excess use. A triple already creates three colliding pairs.
        collisions = [z3.And(a, b) for events in use.values()
                      for a, b in combinations(events, 2)]
        solver.add(z3.AtMost(*collisions, 1))
        for history, b in zip(active, pasts):
            if b in use:
                solver.add(z3.Implies(history, z3.AtMost(*collisions, *use[b], 1)))
    assert solver.check(*active) == z3.unsat
    for i in range(len(active)):
        assert solver.check(*(active[:i]+active[i+1:])) == z3.sat
    print("DT105–106:", len(paths), "paths,", len(pasts), "necessary histories,",
          len(rows), "requests")


if __name__ == "__main__":
    check_rounding()
    for k in range(1, 5):
        check_tree(k)
