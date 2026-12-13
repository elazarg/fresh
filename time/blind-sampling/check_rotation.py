"""BS6. Integer frequency certificates, including the optimal three-person example."""
from itertools import combinations, product
from math import gcd, lcm, prod


def powerset(n):
    return [frozenset(s) for k in range(n+1) for s in combinations(range(n), k)]


def coefficients(d, n):
    """All integer vectors of l1 norm at most d."""
    if n == 0:
        yield ()
        return
    for j in range(-d, d+1):
        for rest in coefficients(d-abs(j), n-1):
            yield (j,) + rest


def verify_access(h, primes):
    n = len(h)
    people = powerset(n)
    for a in people:
        other = prod(p for i, p in enumerate(primes) if i not in a)
        if len(a) >= 2:
            for s in people[1:]:
                d = gcd(*(h[i] for i in s))
                assert (2*other % d == 0) == (a <= s)
        if len(a) < n:
            assert all((x % other == 0) == (i in a) for i, x in enumerate(h))


def check_linear_bound():
    for n in (2, 3, 4, 5):
        primes = (7, 11, 13, 17, 19)[:n]
        top = 2*prod(primes)
        scales = [top//p for p in primes]
        step = 2*lcm(top, *range(1, n+1))
        targets = {top//prod(primes[i] for i in a) for a in powerset(n) if len(a) >= 2}
        for d in (2, 5, 8):
            m = (top//step+1 + d*n*max(scales))*step + 1
            h = [(m+(i+1)*step)*g for i, g in enumerate(scales)]
            verify_access(h, primes)
            assert all(abs(sum(x*y for x, y in zip(h, a))) not in targets
                       for a in coefficients(d, n))
    print("BS6: joint frequency and clock divisibility checks for 12 parameter choices")


def check_smallest():
    h = (175, 126, 240)
    verify_access(h, (3, 5, 7))
    target = {2, 6, 10, 14}
    short = list(coefficients(18, 3))
    assert not any(abs(i*h[0]+j*h[1]+k*h[2]) in target for i, j, k in short)
    assert 8*h[0]-11*h[1] == 14
    # Find the first frequencies independently using signed walks in Z.
    for group, expected in [
        ((0, 1), {14: 19}), ((0, 2), {10: 38}), ((1, 2), {6: 29}),
        ((0, 1, 2), {2: 22, 6: 23, 10: 22, 14: 19})
    ]:
        found = {}
        reached = {0}
        for length in range(1, max(expected.values())+1):
            reached = {a+s*h[i] for a in reached for s in (-1, 1) for i in group}
            for k in target & reached:
                found.setdefault(k, length)
        assert found == expected
    # The pair gcds must be 7 or 14, 5 or 10 and 3 or 6. This forces
    # each individual power to be a multiple of the product of two primes.
    total = passing_gcd = 0
    for x, y, z in product(range(35, 240, 35), range(21, 240, 21), range(15, 240, 15)):
        total += 1
        if gcd(x, y) not in (7, 14) or gcd(x, z) not in (5, 10) or gcd(y, z) not in (3, 6):
            continue
        passing_gcd += 1
        assert any(abs(i*x+j*y+k*z) in target for i, j, k in short)
    print(f"BS6: {total} candidates under 240, {passing_gcd} pass pair gcds, none blind through 18")


if __name__ == "__main__":
    check_linear_bound()
    check_smallest()
