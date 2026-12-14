"""FC65–67. Small exact list searches, component equations and masked edges."""
from itertools import combinations

from check_hidden_degrees import matching_oracle, rank_oracle


def subsets(names, lo=0, hi=None):
    if hi is None:
        hi = len(names)
    for size in range(lo, hi+1):
        yield from map(frozenset, combinations(names, size))


def components(graph, query):
    todo = set(query)
    while todo:
        group = {todo.pop()}
        stack = list(group)
        while stack:
            v = stack.pop()
            for w in list(todo):
                if frozenset((v, w)) in graph:
                    group.add(w)
                    stack.append(w)
                    todo.remove(w)
        yield frozenset(group)


def fixed_list():
    # One common list, required to distinguish within each instrument.
    names = range(6)
    tests = list(subsets(names, 2))
    columns = {}
    for t in range(7):
        for graph in combinations(combinations(names, 2), t):
            if any(sum(x in e for e in graph) > 2 for x in names):
                continue
            rank = rank_oracle(6, graph)
            match = matching_oracle(names, dict.fromkeys(graph, 1))
            columns[graph] = (tuple(map(rank, tests)), tuple(map(match, tests)))

    def enough(indices):
        return all(len({tuple(col[j][i] for i in indices) for col in columns.values()})
                   == len(columns) for j in range(2))

    chosen = list(range(len(tests)))
    for i in range(len(tests)):
        trial = [j for j in chosen if i != j]
        if enough(trial):
            chosen = trial
    assert enough(chosen) and sum(len(tests[i]) == 2 for i in chosen) == 8
    assert any(len(tests[i]) > 2 for i in chosen)
    print(len(columns), "graphs, one rank and matching list, query sizes",
          sorted(len(tests[i]) for i in chosen))


def elimination():
    # The first graph has two unknown triple values. The second differs
    # on a disjoint edge. Test the first two triples separately and jointly,
    # then with the extra edge. Reduce affine equations over the rationals.
    from fractions import Fraction
    a, b = frozenset(range(3)), frozenset(range(3, 6))
    pair = frozenset((6, 7))
    g = set(subsets(a, 2, 2)) | set(subsets(b, 2, 2))
    h = g | {pair}
    columns = [(i, z) for i in (0, 1) for z in (a, b)]

    def equation(query):
        terms = {k: 0 for k in columns}
        constant = 0
        for i, graph in enumerate((g, h)):
            for z in components(graph, query):
                if len(z) == 2:
                    constant += (-1)**i
                if len(z) == 3:
                    terms[i, z] += (-1)**i
        return list(map(Fraction, [*terms.values(), constant]))

    def pivots(queries):
        basis = {}
        for query in queries:
            row = equation(query)
            for i in range(len(row)):
                value = row[i]
                if value:
                    if i not in basis:
                        basis[i] = [v/value for v in row]
                        break
                    row = [v-value*u for u, v in zip(basis[i], row)]
        return set(basis)

    tests = [a | pair, b | pair]
    assert pivots(tests) == {0, 1}
    # Pair changes can be concealed by adjusting both unknown components.
    # Once the components appear jointly with the edge this no longer works.
    assert pivots(tests+[a | b | pair]) == {0, 1, 4}
    assert pivots([a, b, a | b]) == {0, 1}
    print("Affine component equations detect a contradiction without bounding the scores")


def repair():
    names = range(7)
    target = frozenset((0, 1))
    pairs = list(subsets(names, 2, 2))
    # After asking all other pairs the two alternatives differ just at
    # the target. Triple and larger connected scores remain unrestricted.
    menus = set()
    seen = 0
    for size in range(7):
        for edges in combinations([e for e in pairs if e != target], size):
            g = set(edges)
            h = g | {target}
            if any(sum(i in e for e in h) > 2 for i in names):
                continue
            x = next(v for v in range(2, 5)
                     if not any(v in e and e & target for e in g))
            query = target | {x}
            menus.add(query)
            assert all(len(z) == 1 for z in components(g, query))
            assert set(components(h, query)) == {target, frozenset((x,))}
            seen += 1
    assert len(menus) == 3
    print(seen, "support ambiguities repaired by a choice of three follow-up triples")


def signatures():
    names = frozenset(range(8))
    target = frozenset((0, 1))
    # A triangle and a longer connected signature overlapping that triangle.
    tags = {frozenset(x) for x in [(3, 4, 5), (2, 3, 4, 6, 7)]}
    graph = set(subsets(range(2, 6), 2, 2)) | {frozenset((4, 6)), frozenset((6, 7))}
    tests = [target | tag for tag in tags] + list(subsets(names, 2, 3))
    tests = [q for q in tests if sum(t <= q for t in tags) == int(target <= q)]
    other = graph | {target}

    def score(q):
        charge = sum(any(t <= group for t in tags) for group in components(other, q))
        return sum(e <= q for e in other) - charge

    values = {q: score(q) for q in subsets(names)}
    assert all(values[q] == sum(e <= q for e in graph) for q in tests)
    assert values[target] == 1 and target not in graph
    for q, v in values.items():
        assert v >= 0 and (v == 0) == (not any(e <= q for e in other))
        assert all(values[q | {i}] >= v for i in names-q)
        assert v == sum(values[z] for z in components(other, q))
        for left in subsets(q):
            if not values[left] and not values[q-left]:
                assert v == sum(e <= q for e in other)
    print("Masked pair invisible on", len(tests), "tests. All 256 sets satisfy the axioms")


if __name__ == "__main__":
    fixed_list()
    elimination()
    repair()
    signatures()
