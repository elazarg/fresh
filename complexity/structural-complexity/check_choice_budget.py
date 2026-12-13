"""DT111–113. Exhaust finite instances of the reservation and coding lemmas."""
from itertools import combinations, permutations, product
from math import ceil


def reservation_sets():
    count = 0
    for k in range(3, 7):
        for q in (2*k, 2*k+1):
            universe = set(range(q))
            rows = [set(s) for s in combinations(universe, k)]
            for n in range(k):
                for forbidden in combinations(universe, n):
                    assert any(s.isdisjoint(forbidden) for s in rows)
                    assert all(s.difference(forbidden) for s in rows)
                    count += 1
    print("DT111: fresh rows and reservations for", count, "forbidden sets")


def slot_families(k):
    header = {0}
    core = [set(range(1, t+1)) for t in range(1, k+1)]
    for w in (1, 2, 3, 5, k):
        arms = [{j*k+x for x in p} for j in range(1, w) for p in core]
        yield [header] + core + arms, ceil((k-1)/w)
    fresh = [{-1} | {-(t*k+i) for i in range(1, t)}
             for t in range(1, k+1)]
    h = next(u for u in range(1, k) if 2+u+u*(u-1)//2 >= k)
    yield [header] + core + fresh, h
    # Arbitrary overlapping extras with a common singleton.
    extras = [{-1} | {-i-2 for i in range(5) if mask >> i & 1}
              for mask in range(32)]
    yield [header] + core + extras, min(k-2, max(2, k-7))


def first_requests():
    count = 0
    for k in range(3, 24):
        for menu, h in slot_families(k):
            # Independently maximize coverage by the first request, the
            # affordable continuations, and arbitrary prior expenditures.
            next_slots = [set().union(*(p for p in menu if len(p) <= u))
                          for u in range(k+1)]
            for price in range(1, k+1):
                budget = min(k, price+1+h)
                if budget < k:
                    assert len(menu[0] | next_slots[h]) >= k
                for first in menu:
                    for past in range(budget):
                        u = budget-1-past-price-len(first)
                        if u >= 0:
                            assert past + len(first | next_slots[u]) < k
                            count += 1
    print("DT112:", count, "first requests with room for lookup")


def check_binary():
    # All leaf lists of length at most two, ordinary and fallback.
    q = 6
    k = q//2
    H = (2*q+1) * 2**q
    m = 2*H
    checks = 0
    for row in combinations(range(q), k):
        blocks = [(a, m, a in row) for a in range(q)]
        blocks += [(a, k*m, True) for a in range(q)]
        for r in range(3):
            for tests in product(blocks, repeat=r):
                T = max(m, q + sum(cost for _, cost, _ in tests))
                assert q + sum(cost for _, cost, _ in tests[:-1]) <= T-H
                assert T-H >= r*(m-H)
                if any(cost == k*m for _, cost, _ in tests):
                    assert T-H >= k*(m-H)
                # Use the last weight interval to hit the coding boundary.
                miss = H-r
                for y in range(q):
                    hit = next((j for j, (a, _, valid) in enumerate(tests)
                                if valid and y == a), None)
                    if hit is not None and hit < r-1:
                        assert tests[hit][0] == y
                        continue
                    weight = miss + int(hit is not None)
                    assert miss <= weight <= H
                    # In first-access order the last bit can still be changed.
                    if r:
                        assert miss <= H-1
                        assert weight-miss == int(tests[-1][2] and tests[-1][0] == y)
                    checks += 1
    # Exhaust arbitrary access order, including a query of the last
    # physical position first. Repeats simply return the assigned bit.
    for order in permutations(range(7)):
        for miss in range(1, 4):
            bits = dict.fromkeys(order[:3], 0)
            for i, pos in enumerate(order[3:-1]):
                bits[pos] = int(i < miss)
            for hit in (0, 1):
                bits[order[-1]] = hit
                assert sum(bits.values()) == miss + hit
    print("DT113:", checks, "partial assignments and all 7-bit access orders")


if __name__ == "__main__":
    reservation_sets()
    first_requests()
    check_binary()
