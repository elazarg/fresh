"""Exact finite checks for DT182."""

from fractions import Fraction as F
from itertools import permutations, product
from random import Random


def retry():
    count = 0
    for rows, cols in [(2, 3), (2, 4), (3, 4)]:
        for helper in product(range(cols), repeat=rows):
            for selected in product(range(rows), repeat=cols):
                bad = {c for c in range(cols) if helper[selected[c]] == c}
                assert bad <= set(helper)
                stops = [next(j + 1 for j, c in enumerate(order) if c not in bad)
                         for order in permutations(range(cols))]
                assert max(stops) <= rows + 1
                assert sum(stops)*(cols-rows) <= cols*len(stops)
                count += 1
    return count


def guesses():
    count = 0
    for keys in range(2, 7):
        for proposals in product(range(keys), repeat=5):
            # The best way to limit the cost after a correct guess is to stop.
            first = [proposals.index(k)+1 if k in proposals else len(proposals)
                     for k in range(keys)]
            hits = len(set(proposals))
            assert hits*keys <= 2*sum(first)
            count += 1
    return count


def interleaving():
    # One selected key per copy. Its hit may alter every later address.
    # Exhaust the uniform keys and the named leaf for each random tree.
    rng = Random(182)
    cases = 0
    for k, p, q in [(2, 1, 2), (4, 2, 1)]:
        n = k**q
        for _ in range(120):
            copies = [(rng.randrange(n), rng.randrange(q)) for _ in range(3)]
            sizes = [1 + p*k**(i+1) for _, i in copies]
            u = rng.randrange(1, 6)
            probes = []
            for _ in range(2**u):
                copy = rng.randrange(len(copies))
                probes.append((copy, rng.randrange(sizes[copy])))
            num, den = 0, 0
            for keys in product(*(range(d) for d in sizes)):
                node, hit = 1, set()
                for _ in range(u):
                    copy, guess = probes[node]
                    equal = keys[copy] == guess
                    if equal:
                        hit.add(copy)
                    node = 2*node + equal
                for leaf in range(n):
                    num += any(c in hit and j//k**i == leaf//k**i
                               for c, (j, i) in enumerate(copies))
                    den += 1
            assert F(num, den) <= F(2*u, n*k*p)
            cases += 1
    return cases


if __name__ == "__main__":
    print("DT182 retry arrays, repeated key sequences, adaptive trees:",
          retry(), guesses(), interleaving())
