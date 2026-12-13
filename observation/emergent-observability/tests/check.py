"""Independent finite tests for the claims in NOTES.md. All arithmetic is exact."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))

from quotients import classify, memory_bound


def matrix(d, a, b, c):
    return ((d-a-b, a, b), (a, d-a-c, c), (b, c, d-b-c))


def scaled(m, d):
    return [[F(x, d) for x in row] for row in m]


def brute(m, d, k, floor=0, error=0):
    """Try each indicator up to complement. Integer row sums, no spectral tests."""
    words = list(product(range(len(m)), repeat=k))
    assert len(words) <= 9
    cols = []
    for y in words:
        col = []
        for x in words:
            entry = 1
            for i, j in zip(x, y):
                entry *= m[i][j]
            col.append(entry)
        cols.append(col)
    scale = d**k
    for mask in range(1, 1 << (len(words)-1)):
        ones = [i for i in range(len(words)) if mask >> i & 1]
        sums = list(map(sum, zip(*(cols[i] for i in ones))))
        groups = [[s for i, s in enumerate(sums) if (mask >> i & 1) == b]
                  for b in range(2)]
        if not floor and not error:
            if all(min(g) == max(g) for g in groups):
                return True
            continue
        intervals = [(max(0, max(g)-error*scale), min(scale, min(g)+error*scale))
                     for g in groups]
        if all(l <= h for l, h in intervals) and any(
                intervals[i][1]-intervals[1-i][0] >= floor*scale for i in range(2)):
            return True
    return False


def census(d):
    counts = Counter()
    for a, b, c in product(range(1, d), repeat=3):
        m = matrix(d, a, b, c)
        if min(map(min, m)) <= 0:
            continue
        ans, reason = classify(scaled(m, d))
        counts[ans, reason] += 1
        for k in (1, 2):
            found = brute(m, d, k)
            if ans != 'open':
                assert found == (ans in range(1, k+1)), (m, ans, k)
            elif found:
                raise AssertionError(("new witness in open case", m, k))
    print("Denominator", d, "labelled matrices", sum(counts.values()), dict(counts))
    return counts


def examples():
    m = matrix(252, 62, 47, 38)
    p = scaled(m, 252)
    assert classify(p) == ('infinite', 'independent')
    assert classify(scaled(matrix(10, 2, 1, 3), 10)) == (2, 'transposition')
    assert classify(scaled(matrix(12, 1, 2, 4), 12)) == ('infinite', 'quadratic')
    # Build P = J/3 + u u^T / d with u perpendicular to the desired kernel.
    for u, reason in [((5, -4, -1), 'kernel denominator'), ((3, -2, -1), 'kernel 145'),
                      ((4, -3, -1), 'kernel')]:
        rows = [[F(1, 3) + F(x*y, 120) for x in u] for y in u]
        assert classify(rows)[1] == reason
    # Centered eigenvalues 1/2 and 1/4.
    u, v = (1, 2, -3), (5, -4, -1)
    rows = [[F(1, 3)+F(x*y, 28)+F(z*w, 168) for x, z in zip(u, v)]
            for y, w in zip(u, v)]
    assert classify(rows) == ('infinite', 'reflection')
    assert memory_bound(p, F(3, 10), F(1, 200)) == (1, 1)
    assert not brute(m, 252, 1, F(3, 10), F(1, 200))
    assert not brute(m, 252, 2, F(3, 10), F(1, 200))
    assert memory_bound(p, F(1, 4), F(1, 8)) is None
    # Parity of noisy bits hits the exact contrast threshold q^2.
    bits = ((3, 1), (1, 3))
    assert memory_bound(scaled(bits, 4), F(1, 4)) == (2, 4)
    assert memory_bound(scaled(bits, 4), F(1, 2)) == (1, 1)
    assert memory_bound(scaled(bits, 4), F(3, 4)) == (0, 0)
    print("Three-state examples and memory cutoffs passed.")


def kernel():
    from quotients import kernel_modulus
    m = matrix(21, 1, 4, 9)
    assert classify(scaled(m, 21)) == (7, 'kernel 145')
    assert all(a + 4*b - 5*c == 0 for a, b, c in m)
    p, q = kernel_modulus(5), kernel_modulus(4)
    assert (p, q) == (125, 16)
    for k in range(1, 8):
        # Complement if necessary to output zero on the constant third letter.
        sizes = [h for h in range(p, 3**k, p) if h % q in (0, 3**k % q)]
        assert sizes == ([] if k <= 6 else [875, 2000])
    # For h=2000 the constant second letter and its first layer output zero.
    # Under (0,5,4)/9 the word weights are 5^j 4^(7-j).
    possible = 1
    for j in range(2, 6):
        for _ in range(comb(7, j)):
            possible |= possible << (5**j * 4**(7-j))
    assert (possible >> (2000 * 3**7)) & 1 == 0
    print("Kernel obstruction through k=6. At k=7 only size 875 survives this test.")

    for k in range(1, 11):
        candidates = []
        for h in range(kernel_modulus(7), 3**k, kernel_modulus(7)):
            if h % 125 not in (0, 3**k % 125):
                continue
            # Near the second center all words up to distance two have its value.
            forced = sum(comb(k, j)*5**j * 7**(k-j) for j in range(3))
            same = h if h % 125 else 3**k - h
            if forced <= same * 4**k:
                candidates.append(h)
        assert candidates == ([] if k < 10 else [42875, 49049])
    print("Kernel (2,5,-7): first nine powers impossible.")


if __name__ == '__main__':
    examples()
    kernel()
    assert census(12) == {(1, "singleton"): 110, (2, "transposition"): 24,
                          (2, "equality"): 42, ("infinite", "quadratic"): 114}
    assert census(21) == {(1, "singleton"): 415, (2, "transposition"): 126,
                          (2, "equality"): 162, ("infinite", "quadratic"): 1110,
                          ("infinite", "independent"): 36, (7, "kernel 145"): 6}
