"""Supplement to ER9-review.md. Run with Python 3 and assertions enabled."""
from itertools import accumulate, product


def labels(size):
    # Interchanging letters transposes the pair matrix.
    for tail in product((0, 1), repeat=size - 1):
        yield (0,) + tail


def step(weights, bits, k):
    return tuple(sorted((a * (1 - x) + b * y
                         for a, x in zip(weights, bits)
                         for b, y in zip(weights, bits)), reverse=True)[:k])


def frontier(vectors, k):
    candidates = {step(v, bits, k) for v in vectors for bits in labels(len(v))}
    kept = set()
    for v in sorted(candidates, reverse=True):
        if not any(all(x <= y for x, y in zip(accumulate(v), accumulate(w)))
                   for w in kept):
            kept.add(v)
    return kept


def exact(k, n):
    vectors = {(1, 1)}
    for _ in range(n):
        vectors = frontier(vectors, k)
        yield vectors


def direct(table):
    # Forward ER1 on literal residual truth tables, without any pruning.
    copies = {table: 1}
    peak = 1
    while len(next(iter(copies))) > 1:
        targets = {}
        for row, count in copies.items():
            h = len(row) // 2
            for bit, child in enumerate((row[:h], row[h:])):
                targets.setdefault(child, [0, 0])[bit] += count
        copies = {child: max(counts) for child, counts in targets.items()}
        peak = max(peak, len(copies))
    return peak, sum(copies.values())


def brute():
    for n in range(1, 5):
        best = {k: 0 for k in range(2, 8)}
        for table in product((0, 1), repeat=2**n):
            width, cost = direct(table)
            for k in best:
                if width <= k:
                    best[k] = max(best[k], cost)
        for k, val in best.items():
            assert val == max(list(exact(k, n))[-1])[0], (n, k, val)
    print("Forward check on all binary truth tables through four inputs passed.")


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def ge(a, b):
    return a[0] >= b[0] and a[1] >= b[1]


def children(v):
    # Pairs (intercept, slope) encode functions on x >= 0.
    for bits in labels(len(v)):
        values = sorted((add(a if not i else (0, 0), b if j else (0, 0))
                         for a, i in zip(v, bits) for b, j in zip(v, bits)),
                        reverse=True)
        # Verify every comparison used to order the top four and discard the rest.
        for i in range(4):
            assert all(ge(values[i], y) for y in values[i+1:])
        yield tuple(values[:4])


def forms(m, slope, d):
    return {((m+d, slope), (m+d//2, slope), (3*m//4+d, 3*slope//4),
             (3*m//4+d//2, 3*slope//4)),
            ((m+d, slope), (m, slope), (m, slope), (m-d, slope))}


def induction():
    start = forms(80, 4, 4)
    target = forms(320, 16, 8)
    assert list(exact(4, 7))[-1] == {tuple(a for a, b in v) for v in start}
    once = [w for v in start for w in children(v)]
    assert max(once)[0] == (166, 8) and all(ge((166, 8), v[0]) for v in once)
    twice = [w for v in once for w in children(v)]
    assert len(twice) == 128 and target <= set(twice)
    for v in twice:
        assert any(all(map(ge, accumulate(t, add), accumulate(v, add))) for t in target)
    print("Width four induction passed for all 128 two-step cases as affine forms.")


def witness(k, choices, expected):
    # Build actual residuals as pairs, then compute the root cost forward.
    weights = (1, 1)
    layers = []
    for bits in choices:
        bits = tuple(map(int, bits))
        assert len(bits) == len(weights)
        ranked = sorted(((a*(1-bits[i])+b*bits[j], (i, j))
                         for i, a in enumerate(weights)
                         for j, b in enumerate(weights)), reverse=True)[:k]
        weights, rows = zip(*ranked)
        layers.append(rows)
    assert weights[:4] == (expected,)*4
    for root in range(4):
        copies = {root: 1}
        for rows in reversed(layers):
            counts = {}
            for i, w in copies.items():
                for bit, child in enumerate(rows[i]):
                    counts.setdefault(child, [0, 0])[bit] += w
            copies = {child: max(pair) for child, pair in counts.items()}
        assert sum(copies.values()) == expected


def ten_bits(k, expected):
    # Recover a maximizing label sequence and build the literal truth table.
    paths = {(1, 1): ()}
    for _ in range(10):
        pool = {step(v, b, k): path + (b,) for v, path in paths.items()
                for b in labels(len(v))}
        paths = {v: pool[v] for v in frontier(paths, k)}
    weights, rows = (1, 1), ((0,), (1,))
    for bits in paths[max(paths)]:
        cells = ((x*(1-bits[i])+y*bits[j], rows[i]+rows[j])
                 for i, x in enumerate(weights) for j, y in enumerate(weights))
        weights, rows = zip(*sorted(cells, reverse=True)[:k])
    assert direct(rows[0]) == (k, expected)


def main():
    brute()
    induction()
    witness(7, "01 0111 0110111 0111111 0111101 0111111".split(), 43)
    witness(6, "01 0111 011011 011111 011101 011111 011001 011110 011111".split(), 343)
    for k in range(4, 8):
        vs = list(exact(k, 30 if k == 5 else 10))
        values = [max(v)[0] for v in vs]
        ten_bits(k, values[9])
        print("k =", k, "first ten maxima", values[:10])
        assert values[:6] == [2, 3, 6, 11, 22, 43]
        if k == 4:
            assert values[6:] == [84, 166, 328, 652]
        if k == 5:
            lo = max(sum(v[:4]) for v in vs[-1])
            hi = 4 * values[-1]
            print("k = 5 limiting fraction between", lo, "and", hi, "over", 2**32)
        if k == 6:
            assert values[6:9] == [86, 172, 343]
        if k == 7:
            assert values[6:] == [86, 172, 344, 688]


if __name__ == "__main__":
    main()
