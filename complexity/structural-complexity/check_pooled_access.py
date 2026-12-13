"""Exact checks for DT108–110. Run with Python 3.10+ from this directory."""
from fractions import Fraction as F
from collections import defaultdict
from functools import cache
from itertools import product
from math import ceil

C = F(1, 8)


@cache
def target(states):
    """Optimal extra bill over M on the hard distribution, allowing all
    solvers correct just on its support. The ordinary bits and tags are
    independent so we charge the required prefix at termination.

    States 0, -1, -2 mean fresh, blank seen, sign hit. Positive states
    are masks of purchased packets, relative to s in the order
    ordinary match, ordinary mismatch, certified match, certified mismatch.
    A completed packet reveals s=y on the support, so later device probes
    can be dropped. Exchangeability permits sorting the coordinates.
    """
    options = []
    if all(mask > 0 and mask & 7 for mask in states):
        options.append(F(3 * sum(not (mask & 5) for mask in states)))
    for i, state in enumerate(states):
        if i and state == states[i-1]:
            continue

        def after(x):
            return target(tuple(sorted(states[:i] + (x,) + states[i+1:])))

        if state == 0:
            options.append(1 + (after(-1) + after(-2))/2)
        if state == -1:
            options.append(1 + after(-2))
        if state in (0, -1):
            # Before a hit or a packet, the sign is unbiased.
            for flag in (1, 4):
                options.append(3 + (after(flag) + after(2*flag))/2)
        else:
            mask = max(0, state)
            for packet in (1, 2, 4, 8):
                if not mask & packet:
                    options.append(3 + after(mask | packet))
    return min(options)


def mean_prefix(M, tau, rows):
    """Propagate probability and first moment on paths with no waiver."""
    survival, length = F(1), F(M)
    for discrepant, cert in rows:
        error = (1-tau)*C
        waiver = tau+(1-tau)*cert if discrepant else F(0)
        increment = 1-error-waiver if discrepant else error
        length = (1-waiver)*length + 3*survival*increment
        survival *= 1-waiver
    return length


def check_rows():
    # S = F_{n+2}-1 for n=4,5,8. With an active bad group either
    # three or four groups can supply a certificate for the fixed row.
    count = 0
    for S in (None, 7, 12, 54):
        certs = (F(0),) if S is None else (F(3, 32*S), F(4, 32*S))
        for k in range(1, 6):
            for eps in (F(0), F(1, 100), F(k, 16)):
                tau = eps/(2*k)
                q = tau+(1-tau)*min(certs)
                if not q:
                    continue
                M = ceil(3/q) if eps else max(0, ceil(24*S-F(21+3*k, 8)))
                rows = product((False, True), certs)
                worst = max(mean_prefix(M, tau, r) for r in product(rows, repeat=k))
                assert worst <= M + 3*C*k
                source = (4 + 2*tau)*k + worst
                assert M + F(9*k, 2) - source >= k*C-eps
                if eps == 0:
                    assert source == M + F(35*k, 8)
                count += 1
    return count


def check_threshold():
    for S in (7, 12, 54):
        p = F(3, 32*S)
        # With M=0, one least-certifying discrepancy is enough to show
        # sharpness for this particular algorithm just below the threshold.
        for k in (64*S-8, 64*S-7):
            one = [(True, p)] + [(False, p)]*(k-1)
            assert (mean_prefix(0, F(0), one) <= 3*C*k) == (k == 64*S-7)



def check_one_followup():
    """Enumerate actual pairs of distinct positions with a minority at 0.
    Track total disagreements and those which would pass a second probe.
    The second position can be drawn independently in advance for each
    device. Only the selected one is paid for and revealed.
    """
    for k in range(1, 9):
        for j in range(k+1):
            counts = {(0, 0): 1}
            for i in range(k):
                new = defaultdict(int)
                for first, second in product(range(8), repeat=2):
                    if first == second:
                        continue
                    mismatch = (first == 0) != (i < j)
                    passes = mismatch and first != 0 and second != 0
                    for (t, hits), weight in counts.items():
                        new[t+mismatch, hits+passes] += weight
                counts = new
            assert sum(counts.values()) == 56**k
            for M in (0, 2, 5, 61, 103):
                cost = F(0)
                for (t, hits), weight in counts.items():
                    bill = M + 3*t
                    if t:
                        attempt = F(3*t, bill-1) if M else F(1)
                        bill += attempt*(1 - bill*F(hits, t))
                    cost += weight*bill
                deficit = cost/56**k - M - 3*k*C
                assert deficit <= (3*k*C/(M-1) if M else 1)
                if not M:
                    assert deficit == 1 - C**j*(1-C)**(k-j)


if __name__ == "__main__":
    for k in range(1, 4):
        assert target((0,)*k) == F(9*k, 2)
    print(f"Target optimization passed for k=1,2,3 ({target.cache_info().currsize} states)")
    print(f"Source row checks passed for {check_rows()} settings")
    check_threshold()
    print("Shared-prefix thresholds passed")
    check_one_followup()
    print("Random follow-up checks passed")
