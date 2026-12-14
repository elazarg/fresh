"""Integer certificates for observing unlabeled triples of polynomial trajectories."""

from functools import lru_cache
from itertools import combinations
from math import prod


def partitions_into_three(times):
    """Three unlabeled groups of the same size, each listed in increasing order."""
    size = len(times) // 3
    for tail_a in combinations(times[1:], size - 1):
        a = (times[0],) + tail_a
        rest = tuple(x for x in times if x not in a)
        for tail_b in combinations(rest[1:], size - 1):
            b = (rest[0],) + tail_b
            c = tuple(x for x in rest if x not in b)
            yield a, b, c


def coefficients(roots):
    result = [1]
    for r in roots:
        updated = [0] * (len(result) + 1)
        for i, coefficient in enumerate(result):
            updated[i] -= r * coefficient
            updated[i + 1] += coefficient
        result = updated
    return result[:-1]  # omit the common leading one


@lru_cache(maxsize=None)
def realizable_block(times):
    for partition in partitions_into_three(times):
        a, b, c = map(coefficients, partition)
        d = [y-x for x, y in zip(a, b)]
        e = [z-x for x, z in zip(a, c)]
        if all(d[i]*e[j] == d[j]*e[i] for i, j in combinations(range(len(a)), 2)):
            return True
    return False


def ambiguous_nine(times):
    return any(realizable_block(subset) for subset in combinations(times, 6)) or realizable_block(times)


def snapshot(f, g):
    """Snapshot for U=FG with each input represented by a + i*sqrt(3)*b."""
    a, b = f
    c, d = g
    real, imag = a*c - 3*b*d, a*d + b*c
    return sorted((2*real, -real - 3*imag, -real + 3*imag))


def agree(f, g):
    return snapshot(f, g) == snapshot(f, (g[0], -g[1]))


def consecutive_example(t):
    q = t*(t-5)
    return (-5*q-24, q), (1, t-7)


def prescribed_factor(times, t):
    # With B and A-B prescribed up to scales, impose A+B=0 at the last time.
    s = (len(times) - 1) // 2
    a, b, last = times[:s], times[s:2*s], times[-1]
    u = prod(last - z for z in b) * prod(t - z for z in a)
    v = -2 * prod(last - z for z in a) * prod(t - z for z in b)
    return u+v, u


def main():
    for t in range(-6, 16):
        assert agree(*consecutive_example(t)) == (0 <= t <= 8)
    assert ambiguous_nine(tuple(range(9)))
    print("The two integer cubic triples agree exactly on dates 0 through 8 in the tested range.")

    chosen = (0, 1, 3, 4, 5, 7, 9, 14, 15)
    assert not ambiguous_nine(chosen)
    tested = 0
    for span in range(8, 15):
        for middle in combinations(range(1, span), 7):
            assert ambiguous_nine((0,) + middle + (span,))
            tested += 1
    assert tested == 3003
    print("A nine-date schedule of span 15 succeeds. All 3,003 shorter integer schedules fail.")

    for r in range(2, 9):
        times = tuple(k*k + 3*k for k in range(2*r + 2))
        first, second = times[:3], times[3:]
        for t in times:
            assert agree(prescribed_factor(first, t), prescribed_factor(second, t))
        # A nonzero degree-3r polynomial cannot vanish on this entire extra grid.
        assert any(not agree(prescribed_factor(first, t), prescribed_factor(second, t))
                   for t in range(-3*r-1, 0))
    print("Direct snapshot evaluations of the general collision construction pass for degrees 2 through 8.")


if __name__ == "__main__":
    main()
