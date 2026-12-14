"""DT135–137. Integer and rational checks for shared probe verification."""
from fractions import Fraction as F
from itertools import product
from math import prod


def amplification():
    # Fix all true signs to zero by symmetry. Verify the observation law
    # and test (1) for every pair of indicators on two coordinates at
    # one small exponent. The uniform exponent is proved in the note.
    k = 2
    words = list(product((0, 1), repeat=k))
    prior = [F(9**(k-sum(x)), 10**k) for x in words]
    step = [[F(31**sum(a == b for a, b in zip(x, y)), 32**k)
             for y in words] for x in words]
    noisy = [sum(p*row[j] for p, row in zip(prior, step)) for j in range(4)]
    assert noisy == [F(7**(k-sum(y)), 8**k) for y in words]
    events = [[i for i in range(4) if mask >> i & 1] for mask in range(16)]
    for event in events:
        alpha = sum(noisy[i] for i in event)
        q = [sum(row[i] for i in event) for row in step]
        for other in events:
            prob = sum(prior[i] for i in other)
            assert sum(prior[i]*q[i] for i in other) >= (alpha*prob)**64
        for z in set(q):
            p = sum(b for b, a in zip(prior, q) if a <= z)
            assert alpha**64 * p**63 <= z


def transfer():
    # Arbitrary dependence of two signs, with two inputs sharing the
    # same signs and differing in whether a particular index is required.
    y = [(0, 0), (0, 1), (1, 0), (1, 1), (0, 1)]
    prior = [F(i, 15) for i in range(1, 6)]

    def scores(reveal, event, tau):
        def prob(a, b):
            if reveal:
                return F(9, 25) if b == 2 else F(16*(a == b), 25)
            return F(9 if a == b else 1, 10)

        for obs in product(range(3 if reveal else 2), repeat=2):
            mass = [p*prod(prob(a, b) for a, b in zip(word, obs))
                    for word, p in zip(y, prior)]
            total = sum(mass)
            post = sum(m for m, b in zip(mass, event) if b)/total
            yield total*post**2/(post+tau)

    for event in product((0, 1), repeat=5):
        for tau in (F(1, 128), F(1, 2), F(5)):
            assert sum(scores(True, event, tau)) >= sum(scores(False, event, tau))

    p = F(16, 25)
    assert p+(1-p)*F(11, 36) == F(3, 4)
    assert F(3, 2)*(F(3, 4)-p) == F(33, 200)


def check_remainders(edges, n):
    width = max(map(len, edges))
    population = set().union(*edges)
    heavy = {i for i in population
             if 2*n*width*sum(i in e for e in edges) >= len(edges)}
    remains = [e-heavy for e in edges]
    if not all(remains):
        return False
    used = set()
    for _ in range(n):
        possible = [e for e in remains if e.isdisjoint(used)]
        assert 2*len(possible) >= len(edges)
        used.update(possible[0])
    return True


def petals():
    # Uniform distributions on overlapping certificates with a common
    # core, and repeated edges to check unequal conditional probabilities.
    for n in range(2, 12):
        m = 20*n
        edges = [{0, 1+i, 1+(i+1) % m} for i in range(m)]
        assert check_remainders(edges, n)
        assert not check_remainders(edges+[edges[0]]*m, n)


def adaptive():
    # Enumerate depth-three adaptive binary trees with shared probes.
    # A fixed vector of free first replies has already been supplied.
    for nodes in product(range(4), repeat=7):
        for depth in (1, 2, 3):
            choices = set(nodes[:2**depth-1])
            assert len(choices) <= 2**depth-1
            for replies in product(range(2), repeat=depth):
                visited = set()
                i = 0
                for b in replies:
                    visited.add(nodes[i])
                    i = 2*i + 1 + b
                assert visited <= choices and len(visited) <= depth


if __name__ == "__main__":
    amplification()
    transfer()
    petals()
    adaptive()
    print("Reverse correlation, transfer, shared supports and adaptive counts passed")
