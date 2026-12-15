"""Finite checks of the marked-read count and weighted rectangle estimates."""
from collections import defaultdict
from itertools import combinations, product
from math import comb, factorial, prod


def bits(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def rank(rows):
    basis = {}
    for row in rows:
        while row:
            j = row.bit_length()
            if j not in basis:
                basis[j] = row
                break
            row ^= basis[j]
    return len(basis)


def counts():
    # 2T+H=4m puts the inside marking ratio at one half when each
    # extra visit is a second read and each selected mark is distinct.
    for m in (120000, 240000):
        for T in (4*m//3, 7*m//5, 3*m//2):
            H = 4*m-2*T
            assert m <= H <= T
            for k in (1, 4, 9):
                ratio = comb(H, k)/comb(2*m-T, k)
                assert 2**k <= ratio < 1.001 * 2**k
    print("ER201: threshold count ratios")


def symmetric_sums():
    # Unnormalized weights 0..3. Test the two inequalities used in ER203.
    for row in product(range(4), repeat=6):
        S = sum(row)
        Q = sum(w*w for w in row)
        for k in range(1, 5):
            vals = [prod(v) for v in combinations(row, k)]
            assert max(0, S-3*k)**k <= factorial(k)*sum(vals)
            assert factorial(k)*sum(v*v for v in vals) <= Q**k
    print("ER203: 16384 elementary symmetric sum checks")


M = 5
A = (1 << M)-1
B = A << M
SECOND_B = (2, 0, 4, 1, 3)
SECOND_A = (4, 2, 3, 1, 0)
CROSS = [sum(((i <= j) ^ (SECOND_B.index(j) <= SECOND_A.index(i))) << (j+M)
             for j in range(M)) for i in range(M)]


def simulate(word):
    """Exact parity skip algorithm, with two intervals and public idle slots."""
    answer = 0
    intervals = []
    states = []
    for pairs in ([(i, i+M) for i in range(M)],
                  [(j+M, i) for j, i in zip(SECOND_B, SECOND_A)]):
        p = 0
        queries = []
        for u, v in pairs:
            bit = word >> u & 1
            answer ^= p * bit
            p ^= bit
            queries.append((u, True))
            if p:
                answer ^= word >> v & 1
                queries.append((v, False))
        intervals.append(queries)
        states.append((p, answer))
    # Independent check against the matrix, fixing the three leading bits at zero.
    clique = comb((word & A).bit_count(), 2) + comb((word & B).bit_count(), 2)
    assert answer == (clique + sum((row & word).bit_count()
                                  for i, row in enumerate(CROSS) if word >> i & 1)) % 2
    return intervals, tuple(states)


def check_rectangles():
    paths = [simulate(x) for x in range(1 << (2*M))]
    seen = 0
    nontrivial = 0
    for inside_idx, D0 in product(range(2), (3, 7, 11, 13, 21, 25, 30, 31)):
        D = D0 << M
        rectangles = defaultdict(dict)
        for word, (intervals, states) in enumerate(paths):
            inner, outer = intervals[inside_idx], intervals[1-inside_idx]
            inside = sum(1 << i for i, _ in inner)
            outside = sum(1 << i for i, _ in outer)
            X, T, Y = A & ~outside, A & inside, D & ~inside
            assert X & ~T == 0
            marked = sum(1 << i for i, mark in inner if mark)
            assert X & ~marked == 0
            counts = tuple(sum(i < M for i, _ in block) for block in intervals)
            # These nonconstant weights only use the permitted view.
            allowed = (word & (A | (B & ~D))) + (word & D & inside)
            weights = {i: 1 + ((allowed >> i) ^ states[0][0]) % 4 for i in bits(T)}
            bucket = sum(v*v for v in weights.values())//256
            for k in (1, 2, 3, 4):
                for subset in combinations(bits(X & T), k):
                    P = sum(1 << i for i in subset)
                    key = (P, Y, word & ~(P | Y), states, counts, X.bit_count(),
                           T.bit_count(), bucket)
                    rectangles[key][word] = prod(weights[i] for i in subset)
        for (P, Y, fixed, *rest), values in rectangles.items():
            left = {v & P for v in values}
            right = {v & Y for v in values}
            assert set(values) == {fixed | a | b for a in left for b in right}
            assert all(len({values[fixed | a | b] for b in right}) == 1 for a in left)
            r = rank(CROSS[i] & Y for i in bits(P))
            area = 1 << (P.bit_count() + Y.bit_count())
            assert (1 << r) * sum(values.values())**2 <= area * sum(
                v*v for v in values.values())
            seen += 1
            nontrivial += len(left) > 1 and len(right) > 1 and r > 0
    print(f"ER202–203: {seen} weighted rectangles, {nontrivial} with positive rank and both legs varying")
    assert nontrivial


if __name__ == "__main__":
    counts()
    symmetric_sums()
    check_rectangles()
