"""ER111–115. Explicit transformation, partition and power-group checks."""
from collections import Counter
from itertools import product, permutations
from random import Random

from check_random_classes import generated, multiply
from check_regular_classes import binary_tasks
from group_layers import delay_analysis, group_height, separable
from regular_classes import classify, graph, minimize, reachable


def exhaustive(rows, final):
    # Include an idle. The live graph is the whole minimized automaton.
    rows = [row+(i,) for i, row in enumerate(rows)]
    reach, comp, collision = graph(rows)
    if collision:
        return None
    states = range(len(rows))
    live = set(states)
    h, project = delay_analysis(rows, final, live, reach, comp)
    # Independent calculation. Enumerate all word transformations, and all
    # two-piece factorizations at the point of the distinguishing observation.
    monoid = generated(list(zip(*rows)), tuple(states))
    idem = {x for x in monoid if multiply(x, x) == x}
    assert all(project[i] == {e[i] for e in idem} for i in states)
    edges = {(i, j, 0) for i in states for j in rows[i]}
    for x, y in product(monoid, repeat=2):
        w = multiply(x, y)
        for i, j in enumerate(w):
            if w[j] == j and ((x[i] in final) != (x[j] in final)):
                edges.add((i, j, 1))
    height = [0]*len(rows)
    for _ in states:
        for i, j, charge in edges:
            height[j] = max(height[j], height[i]+charge)
    assert max(height) == h
    # Compare greedy to every nonincreasing assignment of heights.
    for mode in [None, project]:
        best = len(rows)
        for v in product(states, repeat=len(rows)):
            if max(v) >= best or any(v[i] < v[j] for i, j, _ in edges):
                continue
            if all(separable(rows, final, comp, {i for i in states if v[i] == t}, mode)
                   for t in set(v)):
                best = max(v)
        assert best == group_height(rows, final, live, reach, comp, mode)
        assert h <= best
    central = all(multiply(e, x) == multiply(x, e) for e in idem for x in monoid)
    if central:
        assert group_height(rows, final, live, reach, comp) == h
    return central


def power_groups():
    # Fixed sample of actions on subsets of S3, including nonabelian groups.
    rng = Random(31)
    g = list(permutations(range(3)))
    table = [[g.index(multiply(x, y)) for y in g] for x in g]
    tally = Counter()
    for _ in range(3000):
        lifts = [rng.sample(range(6), rng.choice([1, 1, 2, 2, 3])) for _ in range(3)] + [[0]]
        def edges(s):
            return (frozenset(table[i][j] for i in s for j in y) for y in lifts)
        delta, _ = reachable(frozenset([0]), edges)
        rows, final = minimize(delta, {i for i in range(len(delta)) if rng.getrandbits(1)})
        reach, comp, collision = graph(rows)
        assert not collision
        live = set(range(len(rows)))
        h, relation = delay_analysis(rows, final, live, reach, comp)
        upper = group_height(rows, final, live, reach, comp)
        refined = group_height(rows, final, live, reach, comp, relation)
        assert h <= refined <= upper
        tally[h, upper, refined] += 1
    return sorted(tally.items())


def examples():
    pulse = [(1, 1, 0, 0), (2, 1, 3, 1), (2, 2, 2, 2), (2, 2, 2, 3)]
    mixed = [tuple(2*t+x for t in row)+(2*q+1-x,)
             for q, row in enumerate(pulse) for x in (0, 1)]
    for rows, final in [(pulse, {3}), (mixed, {1, 3, 5, 6})]:
        r = classify(rows, final)
        assert (r["delay_height"], r["group_height"], r["annotated_height"]) == (1, 2, 1)
        assert r["simultaneous_degree"] == 1
    for m in range(1, 6):
        rows = []
        accept = set()
        for s, parity in product(range(1 << m), range(2)):
            i = 2*s+parity
            rows.append([2*(s | (1 << j))+parity for j in range(m)]+[i ^ 1, i])
            if (s == (1 << m)-1) != bool(parity):
                accept.add(i)
        r = classify(rows, accept)
        assert (r["exact_degree"], r["delay_height"], r["group_height"]) == (m, 1, 1)


if __name__ == "__main__":
    examples()
    census = Counter(exhaustive(*pair) for pair in set(binary_tasks()))
    print("Binary tasks with idles, central / other finite / collision", census[True],
          census[False], census[None])
    print("S3 sample (delay, group, annotated)", power_groups())
