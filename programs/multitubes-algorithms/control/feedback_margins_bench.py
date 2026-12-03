"""Benchmark shared-head profiles against one HiGHS support LP per candidate."""

import argparse
from fractions import Fraction as F
from random import Random
from time import perf_counter

from feedback_margins import Arc, Baseline


def make_graph(size, random):
    arcs = [
        Arc(u, (u + 1) % size, F(9, 10), F(0)) for u in range(size)
    ]
    for _ in range(3 * size):
        u = random.randrange(size)
        v = (u + random.randrange(-17, 18)) % size
        arcs.append(Arc(u, v, F(random.randrange(8, 11), 10), F(-random.randrange(3), 5)))
    budget = [F(random.randrange(4, 101), 10) for _ in range(size)]
    return budget, arcs


def run(size, count, head_count, use_lp, warm_lp):
    random = Random(202711)
    budget, arcs = make_graph(size, random)
    heads = random.sample(range(size), head_count)
    queries = [
        (random.choice(heads), random.randrange(size), F(random.randrange(11), 10))
        for _ in range(count)
    ]

    start = perf_counter()
    base = Baseline(budget, arcs)
    profiles = {head: base.head_profile(head) for head in heads}
    computed = [profiles[head].margin(tail, gain) for head, tail, gain in queries]
    elapsed = perf_counter() - start
    print(f"{size} modes, {len(arcs)} arcs, {count} candidates, {head_count} query heads")
    print(f"Exact profiles and queries {elapsed:.4f} s")
    forward_scans = sum(profile.seed.scanned_arcs for profile in profiles.values())
    print(f"Upper-bound arc scans {base.upper.scanned_arcs}, seeded-radius arc scans {forward_scans}")
    if not use_lp:
        return
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix

    index, col, val = [], [], []
    for i, arc in enumerate(arcs):
        index.extend((i, i))
        col.extend((arc.tail, arc.head))
        val.extend((float(arc.gain), -1))
    matrix = coo_matrix((val, (index, col)), shape=(len(arcs), size)).tocsr()
    right = np.array([-float(arc.bias) for arc in arcs])
    bounds = [(0.0, float(upper)) for upper in budget]
    start = perf_counter()
    for (head, tail, gain), expected in zip(queries, computed):
        objective = np.zeros(size)
        objective[head] -= 1
        objective[tail] += float(gain)
        fit = linprog(objective, A_ub=matrix, b_ub=right, bounds=bounds, method="highs")
        assert fit.success, fit
        assert abs(-fit.fun - float(expected)) <= 1e-7, (fit.fun, expected)
    elapsed_lp = perf_counter() - start
    print(f"Cold HiGHS support LPs {elapsed_lp:.4f} s, all margins within 1e-7")
    print(f"Cold wall-time ratio {elapsed_lp / elapsed:.1f}x")
    if warm_lp:
        warmed_lp = solve_warm(size, matrix, right, budget, queries, computed)
        print(f"Warm wall-time ratio {warmed_lp / elapsed:.1f}x")


def solve_warm(size, matrix, right, budget, queries, expected):
    import numpy as np
    from highspy import Highs, HighsModelStatus

    start = perf_counter()
    highs = Highs()
    highs.silent()
    highs.setOptionValue("solver", "simplex")
    highs.setOptionValue("threads", 1)
    integer = np.int32
    highs.addCols(size, np.zeros(size), np.zeros(size), np.array(budget, dtype=float),
                  0, np.empty(0, dtype=integer), np.empty(0, dtype=integer), np.empty(0))
    highs.addRows(len(right), np.full(len(right), -np.inf), right, matrix.nnz,
                  matrix.indptr.astype(integer), matrix.indices.astype(integer), matrix.data)
    previous = set()
    pivots = 0
    for (head, tail, gain), target in zip(queries, expected):
        changes = dict.fromkeys(previous | {head, tail}, 0.0)
        changes[head] -= 1
        changes[tail] += float(gain)
        highs.changeColsCost(len(changes), np.array(list(changes), dtype=integer),
                             np.array(list(changes.values())))
        highs.run()
        assert highs.getModelStatus() == HighsModelStatus.kOptimal
        assert abs(-highs.getObjectiveValue() - float(target)) <= 1e-7
        previous = {head, tail}
        pivots += highs.getInfo().simplex_iteration_count
    elapsed = perf_counter() - start
    print(f"Persistent HiGHS simplex {elapsed:.4f} s, {pivots} pivots, all margins within 1e-7")
    return elapsed


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=400)
    parser.add_argument("--queries", type=int, default=256)
    parser.add_argument("--heads", type=int, default=4)
    parser.add_argument("--no-lp", action="store_true")
    parser.add_argument("--warm-lp", action="store_true")
    args = parser.parse_args()
    run(args.size, args.queries, args.heads, not args.no_lp, args.warm_lp)
