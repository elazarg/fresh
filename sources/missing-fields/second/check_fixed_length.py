"""BR4 and BR6. Finite checks of the algebra and the combinatorial counting steps."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product
from math import comb, prod

from flint import fmpz_poly as Poly

X = Poly([0, 1])


@cache
def dickson(n, a):
    if n == 0:
        return Poly([2])
    if n == 1:
        return X
    return X*dickson(n-1, a) - a*dickson(n-2, a)


def check_special():
    count = 0
    for outer, inner in product(range(2, 7), repeat=2):
        for a in (-2, -1, 0, 1, 2):
            for c in ((0, 1) if a <= 0 else (3, 4)):
                p = dickson(inner, a)(X+c)
                q = dickson(outer, a**inner)(X+p[0])
                whole = dickson(inner*outer, a)(X+c)
                assert q(p-p[0]) == whole
                assert all(min(f.coeffs()[1:]) >= 0 for f in (p, q, whole))
                count += 1
    print(f"BR6: {count} shifted Dickson compositions, including sparse laws")


def check_collision():
    # A nontrivial intermediate position of the smaller block in Ritt's power case.
    for b in (3, 5, 7):
        v = X*(1 + 2*X**b)
        u = X**2*(3 - X**b)
        r = u(v)
        assert r.degree() > b
        total = r**b
        v_shifted = X*(1 + 2*X)**b
        u_shifted = X**2*(3 - X)**b
        assert total == u_shifted(v_shifted(X**b))
        assert total == u_shifted(v**b)
        assert total == (X**b)(r)
    print("BR6: power collision in the two extreme positions and a strict interior position")


def posets(n):
    """Every transitively closed relation compatible with the given total order."""
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        rel = {p for i, p in enumerate(pairs) if mask >> i & 1}
        if all((i, k) in rel for i, j in rel for m, k in rel if m == j):
            yield rel


def check_marks():
    # Enumerate possible labelings after imposing the necessary witness inequality.
    # Marks may omit elements of their own stage, which can then have other labels.
    n = 5
    assignments = []
    for h in (3, 4, 5):
        for labels in product(range(h), repeat=n):
            if len(set(labels)) == h:
                levels = [tuple(i for i, a in enumerate(labels) if a == j)
                          for j in range(1, h-1)]
                assignments.append((labels, levels))

    orders = groups = wide = 0
    for rel in posets(n):
        orders += 1
        incomparable = [{j for j in range(n) if i != j and
                         (min(i, j), max(i, j)) not in rel} for i in range(n)]

        @cache
        def others(mark):
            return set.intersection(*(incomparable[i] for i in mark))

        for weights in ((1, 1, 1, 1, 1), (1, 1, 3, 1, 1)):
            classes = defaultdict(list)

            @cache
            def marks(level):
                if len(level) == 1:
                    return [level]
                # Allow extra marks, even nonconsecutive ones, for a stronger test.
                return [b for size in (2, 3) for b in combinations(level, size)
                        if sum(weights[i] for i in others(b)) <= sum(weights[i] for i in b)]

            for labels, levels in assignments:
                if all(labels[i] <= labels[j] for i, j in rel):
                    for marked in product(*(marks(level) for level in levels)):
                        classes[marked].append(labels)
            for marked, words in classes.items():
                groups += 1
                palettes = [set(column) for column in zip(*words)]
                for x, palette in enumerate(palettes):
                    for j in palette - {min(palette), max(palette)}:
                        b = marked[j-1]
                        assert len(b) > 1 and x in others(b)
                        wide += 1
                assert prod(len(s)**w for s, w in zip(palettes, weights)) <= 2**sum(weights)
    assert orders == 357 and wide > 0
    print(f"BR6: {orders} orders, {groups} marked classes, {wide} interior palette entries")


def check_antichain():
    # Actual divisor windows for squarefree N. Check the conditional bound separately
    # for each assignment of the outside prime exponents, including empty fibers.
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    for n in (6, 9, 12, 15):
        l = n//3
        small, rest = primes[:l], primes[l:n]
        assert prod(small) < prod(rest)
        counts = defaultdict(int)
        for choices in product((0, 1), repeat=n):
            d = prod(p for p, bit in zip(primes, choices) if bit)
            counts[choices[l:], d.bit_length()] += 1
        assert max(counts.values()) <= comb(l, l//2)
    print("BR4: conditional Sperner bounds for squarefree degrees with 6, 9, 12 and 15 primes")


if __name__ == "__main__":
    check_special()
    check_collision()
    check_marks()
    check_antichain()
