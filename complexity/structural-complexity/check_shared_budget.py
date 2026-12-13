"""DT29–30. Exact checks of the caller and replacement under interleaving."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import ceil

from check_accessibility import C, caller, fib, questions, reply, sets


def cert_rates(n):
    """Extract all possible one-probe laws directly from the DT26 rows."""
    weights = caller(n)
    rates = set()
    for row in product(range(4), sets(n), range(4)):
        errors = flags = 0
        for q in questions(n):
            r, flag = reply(1, row, q)
            errors += weights[q] * (r < 0)
            flags += weights[q] * flag
            assert not flag or r == 1
        assert errors == C
        rates.add(flags)
    assert min(rates) == F(3, 32 * sum(fib(n)))
    return sorted(rates)


def pad(k, p):
    return max(0, ceil(F(9, 4) / p - 3*C*(k-1)))


def ordinary_law(same, rate, tau):
    # Probabilities of matching, adding three reads and cancelling everything.
    if same:
        wrong = (1-tau)*C
        return (1-wrong, wrong, 0)
    return ((1-tau)*C, (1-tau)*(1-C-rate), tau+(1-tau)*rate)


def enumerate_caller(rates, tau, k):
    p = tau + (1-tau)*min(rates)
    m = pad(k, p)
    laws = {ordinary_law(same, rate, tau)
            for same, rate in product((True, False), rates)}
    largest = 0
    for row in product(laws, repeat=k):
        # Convolve the actual bills. None represents an irrevocable waiver.
        bills = {m: F(1)}
        for law in row:
            new = {}
            for current, prob in bills.items():
                for event, weight in enumerate(law):
                    bill = None if current is None or event == 2 else current + 3*event
                    new[bill] = new.get(bill, 0) + prob*weight
            bills = new
        assert sum(bills.values()) == 1
        largest = max(largest, sum((bill or 0)*prob for bill, prob in bills.items()))
    assert largest <= m + 3*C*k
    if tau == 0:
        assert largest == m + 3*C*k
    return len(laws)**k


@cache
def hard_cost(state):
    """Relax correctness to the hard support and minimize expected cost there.

    Unknown, one blank, or hit before a packet. Good or bad first packet
    after completion. On a bad packet either switch for three or pay three
    at the end. Flags can only restrict choices here. Omit the fixed M.
    """
    if all(x in "gb" for x in state):
        return 3 * state.count("b")
    choices = []
    for i, x in enumerate(state):
        def go(y):
            return hard_cost(state[:i] + y + state[i+1:])

        if x in "u_":
            choices.append(3 + F(1, 2)*(go("g")+go("b")))
            if x == "u":
                choices.append(1 + F(1, 2)*(go("h")+go("_")))
            else:
                choices.append(1 + go("h"))
        if x == "h":
            choices.append(3 + go("g"))
    return min(choices)


def balanced_rows(n):
    # DT30. Enumerate the balanced mixture on D and its complement.
    rows = list(product(range(4), sets(n)[:2], range(4)))
    for y, q in product((-1, 1), questions(n)):
        answers = [reply(y, row, q) for row in rows]
        assert sum(flag for _, flag in answers) <= 7
        assert all((s, False) in answers for s in (-1, 1))


def main():
    count = 0
    for n in (4, 6, 9):
        balanced_rows(n)
        rates = cert_rates(n)
        for tau, k in product((0, F(1, 32), F(1, 1000)), range(1, 6)):
            count += enumerate_caller(rates, tau, k)
    for k in range(1, 7):
        count += enumerate_caller([0], F(1, 200*k), k)
        assert hard_cost("u"*k) == F(9*k, 2)
    for n in (4, 9, 32, 100):
        s = sum(fib(n))
        p = F(3, 32*s)
        assert pad(64*s, p) == 1 and pad(64*s+1, p) == 0
        assert pad(1, p) == 24*s
    print(count, "joint source laws checked, exact threshold through n=100 examples.")
    print(hard_cost.cache_info().currsize, "interleaved hard states, optimum 9k/2 through k=6.")


if __name__ == "__main__":
    main()
