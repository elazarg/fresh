"""Exact average-cost Bellman certificate for an unbounded three-server queue."""

from fractions import Fraction as F

ARRIVALS = 1
RATES = (6, 2, 1)
CAPACITY = sum(RATES)
DRIFT = CAPACITY - ARRIVALS
CLOCK = ARRIVALS + CAPACITY
FULL = (1 << len(RATES)) - 1
K = 12  # Start of the analytic tail; jobs are never lost or blocked.
STATES = [(n, b) for n in range(K + 1) for b in range(FULL + 1)
          if b.bit_count() <= n]
INDEX = {state: i for i, state in enumerate(STATES)}


def actions(n, busy):
    return [c for c in range(FULL + 1) if c & busy == busy and c.bit_count() <= n]


def equation(n, busy, c):
    """Linear form n - g + clock * (P_c h - h), including the analytic tail."""
    row = [F(0)] * (len(STATES) + 2)
    row[-1] = F(n)  # Constant term
    row[-2] = F(-1)  # Coefficient of g
    row[INDEX[n, busy]] -= CLOCK
    if n < K:
        row[INDEX[n + 1, c]] += ARRIVALS
    else:
        row[INDEX[K, FULL]] += ARRIVALS
        row[-1] += ARRIVALS * (F(K + 1, DRIFT) + F(ARRIVALS, DRIFT**2))
        row[-2] -= F(ARRIVALS, DRIFT)
    for i, rate in enumerate(RATES):
        if c & (1 << i):
            row[INDEX[n - 1, c ^ (1 << i)]] += rate
        else:
            row[INDEX[n, c]] += rate
    return row


def solve(rows):
    """Gaussian elimination for a square system supplied as affine forms equal to zero."""
    dim = len(rows)
    for i in range(dim):
        pivot = next(j for j in range(i, dim) if rows[j][i])
        rows[i], rows[pivot] = rows[pivot], rows[i]
        for j in range(i + 1, dim):
            if rows[j][i]:
                scale = rows[j][i] / rows[i][i]
                for k in range(i, dim + 1):
                    if rows[i][k]:
                        rows[j][k] -= scale * rows[i][k]
    result = [F(0)] * dim + [F(1)]
    for i in reversed(range(dim)):
        result[i] = -sum(rows[i][j] * result[j] for j in range(i + 1, dim + 1)) / rows[i][i]
    return result


def evaluate(policy):
    # Pin the additive constant of the relative value function.
    rows = [equation(*state, policy[state]) for state in STATES]
    rows.append([F(1)] + [F(0)] * (len(STATES) + 1))
    return solve(rows)


def dispatch(n, busy):
    """Return post-assignment server mask; bits 0, 1, 2 are fastest to slowest."""
    medium_threshold = 4 if busy & 4 else 3
    for bit, threshold in [(1, 1), (2, medium_threshold), (4, 8)]:
        if n > busy.bit_count() and n >= threshold:
            busy |= bit
    return busy


def verify():
    policy = {state: dispatch(*state) for state in STATES}
    values = evaluate(policy)
    smallest_gap = None
    gain = values[-2]
    count = 0
    for n, b in STATES:
        for c in actions(n, b):
            gap = sum(x * y for x, y in zip(equation(n, b, c), values) if x)
            if c == policy[n, b]:
                assert gap == 0
            else:
                assert gap > 0
                smallest_gap = gap if smallest_gap is None else min(smallest_gap, gap)
            count += 1
        # A dummy service tick triggers no further assignments.
        c = policy[n, b]
        assert policy[n, c] == c
    assert all(values[INDEX[K, b]] == values[INDEX[K, FULL]] for b in range(FULL + 1))
    assert F(K + 1 - gain, DRIFT) + F(ARRIVALS, DRIFT**2) > 0
    immediate = {
        state: max(actions(*state), key=lambda c: sum(
            rate for i, rate in enumerate(RATES) if c & (1 << i)))
        for state in STATES
    }
    immediate_gain = evaluate(immediate)[-2]
    print(f"immediate dispatch = {immediate_gain} ({float(immediate_gain):.9f})")
    print(f"mean population = {gain} ({float(gain):.9f})")
    print(f"smallest competing residual = {smallest_gap}")
    print(f"verified {count} finite inequalities and the increasing tail increment")
    print("busy mask -> post-assignment mask, grouped by first total population n")
    for b in range(FULL + 1):
        previous = None
        changes = []
        for n in range(b.bit_count(), K + 1):
            c = policy[n, b]
            if c != previous:
                changes.append((n, c))
            previous = c
        print(b, changes)


if __name__ == "__main__":
    verify()
