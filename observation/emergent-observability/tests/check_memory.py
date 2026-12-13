"""Compare the persistent three-state classification with exact partitions."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd, lcm
from pathlib import Path
import sys

import numpy as np
from sympy import Matrix, eye

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from quotients import classify


def partition_test(n):
    # Select output zero at the first word to remove complements.
    return np.array([(0, *bits) for bits in product(range(2), repeat=n-1)
                     if any(bits)], dtype=np.int64)


ONE, TWO = partition_test(3), partition_test(9)


def exists(mat, tests):
    # The first row sets the off probability. The first 1 sets the on probability.
    sums = tests @ mat.T
    off = sums[:, 0]
    gap = sums[np.arange(len(tests)), tests.argmax(axis=1)] - off
    matches = (sums == off[:, None] + gap[:, None]*tests).all(axis=1)
    return bool(np.any(matches & (gap != 0)))


def compare(rows):
    denom = lcm(*(x.denominator for r in rows for x in r))
    p = np.array([[int(denom*x) for x in row] for row in rows], dtype=np.int64)
    assert denom**2 < 2**62
    ans, reason = classify(rows, persistent=True)
    assert exists(p, ONE) == (ans == 1)
    assert exists(np.kron(p, p), TWO) == (ans in (1, 2))
    return ans, reason


def census():
    counts = Counter()
    # Sorting the three edge weights discards only relabellings.
    for n in range(3, 26):
        for a, b, c in combinations_with_replacement(range(1, n), 3):
            if b+c >= n or gcd(n, a, b, c) != 1:
                continue
            rows = ((n-a-b, a, b), (a, n-a-c, c), (b, c, n-b-c))
            counts[compare([[F(x, n) for x in r] for r in rows])] += 1
    assert {reason for ans, reason in counts} == {
        "singleton", "low rank", "equality", "transposition", "centered lines"}
    print("Direct one- and two-copy tests:", sum(counts.values()), dict(counts))


def reflection():
    # The original generator has weights 1,2. Their difference is odd.
    u, v = Matrix([1, 2, -3]), Matrix([5, -4, -1])
    a = u*u.T/14 + v*v.T/21
    t = Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    b = t*a*t.T
    bracket = a*b - b*a
    assert bracket != Matrix.zeros(3)
    assert bracket.T == -bracket and bracket*Matrix.ones(3, 1) == Matrix.zeros(3, 1)
    count = 0
    for i in range(1, 22):
        for j in range(i+1, 25):
            if gcd(i, j) != 1:
                continue
            w = [i, j, -i-j]
            half = sum(x*x for x in w)//2
            assert half % 2
            for x, y in product(range(3), repeat=2):
                residue = (half*(x == y)-w[x]*w[y]) % 2
                expected = int(w[x] % 2 and w[y] % 2) if x != y else 1-w[x]%2
                assert residue == expected
            count += 1
    print("Primitive reflection directions:", count)


def special_cases():
    # A memoryless singleton can occur even though no persistent bit exists.
    for u, expected in [((1, -1, 0), "infinite"), ((1, 1, -2), 1), ((0, 0, 0), "infinite")]:
        rows = [[F(1, 3) + F(x*y, 30) for x in u] for y in u]
        assert classify(rows)[0] == 1 and compare(rows)[0] == expected
    p = [[F(x, 21) for x in r] for r in ((16, 1, 4), (1, 11, 9), (4, 9, 8))]
    assert classify(p)[0] == 7 and compare(p)[0] == "infinite"
    u, v = (1, 2, -3), (5, -4, -1)
    # Even differences of weights require higher order roots of unity.
    for a, b in ((1, 2), (2, 1), (1, 3), (1, 5), (1, 9), (3, 7)):
        p = [[F(1, 3) + F(x*y, 14*2**a) + F(z*w, 42*2**b)
              for x, z in zip(u, v)] for y, w in zip(u, v)]
        assert compare(p)[0] == "infinite"
        assert classify(p) == ("infinite", "reflection")


if __name__ == "__main__":
    reflection()
    special_cases()
    census()
