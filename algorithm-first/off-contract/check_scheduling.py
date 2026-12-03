"""Exact worst-case additive maximum-lateness regret of a predetermined job order."""

from itertools import permutations, product
from random import Random


def lateness(order, releases, dues, sizes):
    completion = 0
    maximum = None
    for j in order:
        completion = max(completion, releases[j]) + sizes[j]
        late = completion - dues[j]
        maximum = late if maximum is None else max(maximum, late)
    return maximum


def interval_bound(releases, dues):
    n = len(dues)
    largest = 0
    for a in range(n):
        for b in range(a + 1, n):
            smallest = min(releases[u] - dues[v]
                           for u in range(a, b + 1) for v in range(a, b + 1) if u != v)
            largest = max(largest, releases[a] - dues[b] - smallest)
    return largest


def linear_bound(releases, dues):
    n = len(dues)
    lo = list(dues)
    for j in reversed(range(n - 1)):
        lo[j] = min(lo[j], lo[j + 1])
    result = 0
    hi = releases[0]
    prior_release_drop = 0
    prior_release_plus_due = hi + dues[0]
    for k in range(1, n):
        hi = max(hi, releases[k])
        result = max(result, prior_release_drop + dues[k] - lo[k],
                     prior_release_plus_due - releases[k] - lo[k])
        prior_release_drop = max(prior_release_drop, hi - releases[k])
        prior_release_plus_due = max(prior_release_plus_due, hi + dues[k])
    return result


def edd_bound(releases, dues):
    assert list(dues) == sorted(dues)
    if len(dues) == 1:
        return 0
    hi = releases[0]
    loss = 0
    for r in releases[1:-1]:
        loss = max(loss, hi - r)
        hi = max(hi, r)
    return max(loss, hi - releases[-1] - (dues[-1] - dues[-2]))


def monotone(values):
    return all(a <= b for a, b in zip(values, values[1:]))


def check_one(releases, dues, orders, sizes):
    n = len(dues)
    fixed = range(n)
    bound = interval_bound(releases, dues)
    assert bound == linear_bound(releases, dues)
    assert (bound == 0) == (monotone(releases[:-1]) and monotone(dues[1:])
                            and monotone([r + d for r, d in zip(releases, dues)]))
    if monotone(dues):
        assert bound == edd_bound(releases, dues)
    observed = max(lateness(fixed, releases, dues, p) -
                   min(lateness(order, releases, dues, p) for order in orders)
                   for p in sizes)
    assert observed == bound, (releases, dues, bound, observed)


def check_boxes(rng):
    for _ in range(80):
        n = 4
        orders = list(permutations(range(n)))
        releases = [rng.randrange(8) for _ in range(n)]
        dues = [rng.randrange(10) for _ in range(n)]
        lower = [rng.randrange(3) for _ in range(n)]
        upper = [l + rng.randrange(1, 4) for l in lower]
        def regret(p):
            return (lateness(range(n), releases, dues, p) -
                    min(lateness(order, releases, dues, p) for order in orders))
        full = max(regret(p) for p in product(*(range(l, h+1) for l, h in zip(lower, upper))))
        blocks = max(regret([upper[j] if a <= j <= b else lower[j] for j in range(n)])
                     for a in range(n) for b in range(a, n))
        assert full == blocks
    print("Contiguous high blocks capture the worst regret in 80 additional integer boxes.")


def main():
    instances = 0
    scenarios = 0
    for n in (2, 3):
        orders = list(permutations(range(n)))
        sizes = list(product((0, 1, 2, 7), repeat=n))
        for releases in product((0, 1, 2), repeat=n):
            for dues in product((0, 1, 2), repeat=n):
                check_one(releases, dues, orders, sizes)
                instances += 1
                scenarios += len(sizes)
    rng = Random(20261202)
    for n, trials in ((4, 180), (5, 80), (6, 12)):
        orders = list(permutations(range(n)))
        for i in range(trials):
            releases = [rng.randrange(8) for _ in range(n)]
            dues = [rng.randrange(10) - 3 for _ in range(n)]
            if i % 2 == 0:
                dues.sort()
            sizes = list(product((0, 24), repeat=n))
            sizes += [tuple(rng.randrange(12) for _ in range(n)) for _ in range(4)]
            check_one(releases, dues, orders, sizes)
            instances += 1
            scenarios += len(sizes)
    print(f"Compared with every competing order across {instances:,} instances, "
          f"{scenarios:,} processing-time scenarios, and up to six jobs.")
    check_boxes(rng)


if __name__ == "__main__":
    main()
