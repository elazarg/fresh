"""Minimum expected fast decode steps at a target miss rate for an empirical length law."""
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction


def class_hull(hist, model, slack):
    """Lower convex hull as (timely count, fast work, covered length) for one class."""
    sizes = sorted(hist)
    counts, sums = [0], [0]
    for d in sizes:
        counts.append(counts[-1] + hist[d])
        sums.append(sums[-1] + d * hist[d])

    def clipped(k):
        j = bisect_right(sizes, k)
        return sums[j] + k * (counts[-1] - counts[j])

    baseline = slack // model.slow
    hull = [(counts[bisect_right(sizes, baseline)], 0, baseline)]
    for j, k in enumerate(sizes, 1):
        if k <= baseline:
            continue
        h = model.minimum(slack, k)
        if h is None:
            break
        cost = clipped(k) - clipped(k - h)
        x = counts[j]
        while len(hull) >= 2:
            x0, y0, _ = hull[-2]
            x1, y1, _ = hull[-1]
            if (y1 - y0) * (x - x1) < (cost - y1) * (x1 - x0):
                break
            hull.pop()
        hull.append((x, cost, k))
    return hull


def frontier_cost(counts, model, prefill, required):
    """Exact sum of expected fast steps at the required total expected completions."""
    groups = defaultdict(Counter)
    for (block, length), count in counts.items():
        groups[block][length] += count
    edges = []
    baseline = 0
    for b, hist in groups.items():
        hull = class_hull(hist, model, model.deadline - prefill(b))
        baseline += hull[0][0]
        for (x0, y0, _), (x1, y1, _) in zip(hull, hull[1:]):
            edges.append((Fraction(y1 - y0, x1 - x0), x1 - x0))
    need = max(0, required - baseline)
    total = Fraction(0)
    for slope, width in sorted(edges):
        take = min(need, width)
        total += take * slope
        need -= take
        if not need:
            break
    return None if need else total
