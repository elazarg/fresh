"""Exact finite checks for tilted-entropy.md. Python standard library only."""

from itertools import product
from random import Random


def check_tilt():
    """Compare every oriented competitor."""
    count = 0
    for n in range(2, 15):
        for a in range(1, n // 2 + 1):
            b = n - a
            target = (1 << a) - 1
            # One orientation per split, excluding the final anchor.
            weights = [(8 * a + 1) * b] * a + [2 * a] * (b - 1)
            # Use denominator 16 a^2 b so that all weights are integral.
            half = 8 * a * a * b
            assert sum(weights) < 2 * half
            for mask in range(1 << (n - 1)):
                mismatch = (mask ^ target).bit_count()
                k = min(mismatch, n - mismatch)
                mass = sum(w for i, w in enumerate(weights) if mask >> i & 1)
                assert abs(mass - half) >= a * b + 2 * a * k
                count += 1
    return count


def check_cyclic():
    """Check the normalized exchange before using the entropy derivative."""
    count = 0
    for n in range(3, 8):
        for a in range(1, n // 2 + 1):
            b = n - a
            for weights in product(range(1, 4), repeat=n):
                left, right = weights[:a], weights[a:]
                u, v = sum(left), sum(right)
                prefix = [(sum(left[:i]) * v - sum(right[:j]) * u) % (u * v)
                          for i in range(a) for j in range(b)]
                prefix.sort()
                gaps = [y - x for x, y in zip(prefix, prefix[1:] + [prefix[0] + u * v])]
                assert min(gaps) * a * b <= u * v
                target = (1 << a) - 1
                # Omit the final name to select one orientation per split.
                def bias(mask):
                    return abs(u + v - 2 * sum(
                        w for i, w in enumerate(weights) if mask >> i & 1))
                best = min(bias(m) for m in range(1 << (n - 1)) if m != target)
                assert (best - abs(u - v)) * a * b <= u + v
                count += 1
    return count


def allocations(n, bins):
    if bins == 1:
        yield (n,)
    else:
        for first in range(n + 1):
            for rest in allocations(n - first, bins - 1):
                yield (first,) + rest


def check_slots():
    """Enumerate slot sizes separately for the two values of f on C."""
    count = 0
    for n, k in [(12, 1), (24, 2)]:
        for outside in range(2 * k):
            for missing_ones in range(outside + 1):
                ones = list(allocations(n // 2 - missing_ones, 4))
                zeros = list(allocations(n // 2 - outside + missing_ones, 4))
                for x, y in product(ones, zeros):
                    # One half must contain slot zero. Try all three partners.
                    for j in (1, 2, 3):
                        errs = (n // 2 - missing_ones - x[0] - x[j] + y[0] + y[j])
                        if k <= errs <= n - outside - k:
                            break
                    else:
                        raise AssertionError((x, y))
                    count += 1
    return count


def reach(weights, target):
    """Shortest prefix reaching a given nonnegative sum."""
    total = 0
    for i, w in enumerate(weights):
        if total >= target:
            return i, total
        total += w
    assert total >= target
    return len(weights), total


def compensate(x, y, k):
    if sum(x) <= sum(y):
        w = sum(x[:2 * k])
        j, v = reach(y, w)
        if v > w:
            j -= 1
            v -= y[j]
        return 2 * k + j, w - v
    w = sum(y[:2 * k])
    i, u = reach(x, w)
    return i + 2 * k, u - w


def large_exchange(x, y, k, s):
    """A streaming implementation of the two-large-lists pigeonhole step."""
    first = {}
    u = 0
    for i, a in enumerate(x + [0]):
        v = 0
        for j, b in enumerate(y + [0]):
            key = (u - v) // s
            ii, jj, uu, vv = first.setdefault(key, (i, j, u, v))
            if i - ii >= 2 * k:
                if j >= jj:
                    return i - ii + j - jj, (u - uu) - (v - vv)
                return i - ii, u - uu
            v += b
        u += a
    raise AssertionError("no collision found")


def exchange(x, y, k, n, bias):
    """Masses in units of 1/N^2, bias in the same units."""
    s = 8192 * k
    r = n // 16
    if bias >= 8 * n:
        return "wide", compensate(x, y, k)

    def select(values):
        small = [v for v in values if v <= s]
        if len(small) >= r:
            return True, small[:r]
        return False, [v for v in values if v > s][:r]

    sx, x = select(x)
    sy, y = select(y)
    if sx and sy:
        return "small", compensate(x, y, k)
    if not (sx or sy):
        return "large", large_exchange(x, y, k, s)
    if sy:
        x, y = y, x
    sign = 1 if sx else -1
    x.sort()
    w = sum(x[:2 * k])
    if sum(x) <= 16 * n:
        return "tiny", (2 * k, sign * w)
    j, v = reach(y, w)
    i, u = reach(x[2 * k:], v - w)
    return "mixed", (2 * k + i + j, sign * (w + u - v))


def check_exchange():
    """Force every exchange case, including both orientations of the mixed case."""
    random = Random(166)
    cases = set()
    count = 0
    n = 16384
    for k in (1, 2, 3, 16, n // 64):
        for bias in (0, 6 * n, 10 * n):
            for a, b in product((0, 60, n // 4, 3 * n // 4, 2 * n), repeat=2):
                def make(scale):
                    return [random.randint(scale, scale + scale // 4) for _ in range(n // 8)]
                x, y = make(a), make(b)
                # Remaining names on each side can carry residual mass.
                assert 2 * sum(x) <= n * n + bias
                assert 2 * sum(y) <= n * n - bias
                assert max(x + y) <= 8 * n
                branch, (moved, z) = exchange(x, y, k, n, bias)
                assert 2 * k <= moved <= n // 4
                if bias >= 8 * n:
                    assert 0 <= z <= bias
                else:
                    assert abs(z) <= 8192 * k
                cases.add(branch)
                count += 1
    assert cases == {"small", "large", "mixed", "tiny", "wide"}
    return count


def intervals(n):
    return {sum(1 << ((start + h) % n) for h in range(length))
            for start in range(n) for length in range(n + 1)}


def check_short_menu():
    """Exhaustive child restrictions, all conditional flips and depth-one biases."""
    count = 0
    for a in range(2, 7):
        f = (1 << a) - 1
        full = (1 << (2 * a)) - 1
        masks = intervals(a)
        menu = {u | (v << a) for u in masks for v in masks} - {f, full ^ f}
        assert all((full ^ g) in menu for g in menu)
        for u in masks:
            for v in masks:
                if u not in (0, f) or v not in (0, f):
                    assert (u | (v << a)) in menu
        for node in menu - {0, full}:
            outside = full ^ node
            flip = f ^ (outside & -outside)
            assert flip in menu
            assert (flip & node) == (f & node)
            count += 1
        if a > 4:
            continue
        for weights in product(range(1, 4), repeat=2 * a):
            total = sum(weights)
            target = abs(total - 2 * sum(weights[:a]))
            bound = target + total // (a * a)

            def close(g):
                mass = sum(w for i, w in enumerate(weights) if g >> i & 1)
                return abs(total - 2 * mass) <= bound

            assert any(close(g) for g in menu)
            count += 1
    return count


if __name__ == "__main__":
    print("Tilts", check_tilt())
    print("Cyclic exchange", check_cyclic())
    print("Half-slot assignments", check_slots())
    print("Last-level exchanges", check_exchange())

    print("Short menu", check_short_menu())
