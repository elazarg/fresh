"""Compare the symbolic resource criterion to exhaustive location/slot assignments."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import prod


def antichains(ports):
    masks = range(1, 1 << ports)
    for size in range(1, len(masks) + 1):
        for family in combinations(masks, size):
            if all((a & b) not in (a, b) for a, b in combinations(family, 2)):
                yield family


def trapping_family(eligible_sets, ports):
    return frozenset(
        cut for cut in range(1 << ports)
        if any((eligible & cut) == eligible for eligible in eligible_sets)
    )


def normal_form(symbols):
    ordered = list(symbols)
    for end in range(1, len(ordered)):
        for right in range(end, 0, -1):
            u, v = ordered[right - 1:right + 1]
            ordered[right - 1:right + 1] = [u | v, u & v]
    return ordered


def admits_assignment(eligible_sets, slots):
    if not eligible_sets:
        return True
    for port, available in enumerate(slots):
        if available and eligible_sets[0] & (1 << port):
            remaining = list(slots)
            remaining[port] -= 1
            if admits_assignment(eligible_sets[1:], remaining):
                return True
    return False


def check_calendars():
    ports = 3
    cuts = range(1 << ports)
    families = list(antichains(ports))
    checks = 0
    for size in range(3):
        for jobs in combinations_with_replacement(families, size):
            symbols = [trapping_family(job, ports) for job in jobs]
            demand = [sum(cut in u for u in symbols) for cut in cuts]
            expected = [
                frozenset(cut for cut in cuts if demand[cut] >= level)
                for level in range(1, size + 1)
            ]
            assert normal_form(symbols) == expected
            for slots in product(range(3), repeat=ports):
                symbolic = all(
                    demand[cut] <= sum(
                        slots[a] for a in range(ports) if cut & (1 << a)
                    )
                    for cut in cuts
                )
                direct = all(
                    admits_assignment(eligible, slots)
                    for eligible in product(*jobs)
                )
                assert symbolic == direct, (jobs, slots)
                checks += 1
    return checks


def check_crossover():
    primes = [2, 3, 5, 7]
    period = prod(primes)
    multiplicities = [(-pow(period // p, -1, p)) % p for p in primes]
    assert multiplicities == [1, 2, 2, 3]
    records = sum(multiplicities)
    slope = records + sum(Fraction(m, p) for m, p in zip(multiplicities, primes))
    quote = slope + Fraction(1, period)
    assert quote == 10

    def budget(copies):
        return records * copies + sum(
            m * ((copies + p - 1) // p) for m, p in zip(multiplicities, primes)
        )

    first = next(n for n in range(1, period + 1) if budget(n) < quote * n)
    assert first == period and budget(first) == 2099
    return first, budget(first)


if __name__ == "__main__":
    print(f"{check_calendars()} direct assignment checks agree with the cut criterion.")
    first, cost = check_crossover()
    print(f"First strict saving at {first} copies. Reservation costs {cost}.")
