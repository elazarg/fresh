"""Exact checks for the two algebraic algorithms in algebra.md (Python standard library)."""

from collections import Counter, deque
from functools import cache
from itertools import combinations, product
from math import gcd, prod


def trim(a):
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def run_euclid(f, g, modulus):
    """Return the degrees of all nonzero proper remainders, or None on failed inversion."""
    trace = []
    while g:
        if gcd(g[-1], modulus) != 1:
            return None
        inverse = pow(g[-1], -1, modulus)
        out = list(f)
        for i in range(len(out) - len(g), -1, -1):
            q = out[i + len(g) - 1] * inverse
            for j, b in enumerate(g):
                out[i + j] = (out[i + j] - q * b) % modulus
        f, g = g, trim(out)
        if g:
            trace.append(len(g) - 1)
    return tuple(trace)


@cache
def residue_trace(f, g, p):
    return run_euclid(tuple(x % p for x in f), tuple(x % p for x in g), p)


def subsets_by_size(values):
    for k in range(len(values) + 1):
        yield from combinations(values, k)


def check_polynomials():
    settings = [(q, 2, 2) for q in (2, 3, 4, 5, 6, 8, 9, 10, 12)]
    settings += [(q, 4, 3) for q in (2, 3, 4)] + [(6, 3, 3)]
    settings += [(q, 3, 1) for q in (4, 6, 8)]
    checked = 0
    for modulus, m, n in settings:
        primes = [p for p in (2, 3, 5) if modulus % p == 0]
        squarefree = prod(primes) == modulus
        units = sum(gcd(x, modulus) == 1 for x in range(modulus))
        counts = Counter()
        comaximal = completed_comaximal = 0
        divisors = [b + (1,) for b in product(range(modulus), repeat=n)]
        for coeff in product(range(modulus), repeat=m):
            f = coeff + (1,)
            for g in divisors:
                trace = run_euclid(f, g, modulus)
                counts[trace] += 1
                traces = [residue_trace(f, g, p) for p in primes]
                unit_ideal = all(t and t[-1] == 0 for t in traces)
                comaximal += unit_ideal
                completed_comaximal += unit_ideal and trace is not None
                if squarefree:
                    assert (trace is not None) == (len(set(traces)) == 1)
        for s in subsets_by_size(tuple(reversed(range(n)))):
            assert counts[s] == modulus**m * units**len(s)
        count = modulus**(m+n)
        assert comaximal == count * units // modulus
        assert completed_comaximal == modulus**m * units * (1 + units)**(n-1)
        assert sum(counts.values()) == count
        assert count - counts[None] == modulus**m * (1 + units)**n
        checked += count
    print(f"Euclid: {checked:,} monic input pairs, {len(settings)} settings")


def check_pivots(modulus, rows, bool_factors=0):
    if bool_factors:
        full = (1 << bool_factors) - 1
        supports = list(range(1 << bool_factors))

        def add_to(x, scale, y):
            return x ^ (scale & y)
    else:
        primes = [p for p in (2, 3, 5) if modulus % p == 0]
        full = (1 << len(primes)) - 1
        supports = [sum(1 << i for i, p in enumerate(primes) if v % p)
                    for v in range(modulus)]

        def add_to(x, scale, y):
            return (x + scale * y) % modulus

    values = range(len(supports))
    distances = {c: 0 for c in product(values, repeat=rows)
                 if any(supports[x] == full for x in c)}
    queue = deque(distances)
    while queue:
        col = queue.popleft()
        for i, x in enumerate(col):
            for j, y in enumerate(col):
                if i == j:
                    continue
                for scale in values:
                    z = add_to(x, scale, y)
                    target = col[:i] + (z,) + col[i+1:]
                    if target not in distances:
                        distances[target] = distances[col] + 1
                        queue.append(target)

    for col in product(values, repeat=rows):
        distance = None
        for indices in subsets_by_size(range(rows)):
            union = 0
            for i in indices:
                union |= supports[col[i]]
            if union == full:
                distance = len(indices) - 1
                break
        assert distances.get(col) == distance
    return len(supports)**rows


if __name__ == "__main__":
    check_polynomials()
    total = sum(check_pivots(m, 3) for m in (4, 6, 12))
    total += sum(check_pivots(0, n, r) for n, r in ((3, 3), (4, 3), (3, 4)))
    print(f"Pivot repair: all {total:,} columns agree with shortest paths under row additions")
