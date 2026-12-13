"""ER9 and ER49. Independent forward calculation, then depth-100 enclosure."""
from functools import cache
from itertools import accumulate, combinations_with_replacement


@cache
def layouts(size, width):
    """Monotone placements of ranks, with active rows and columns disjoint."""
    result = set()

    def grow(rows, cols, left):
        if not left:
            for a in range(width + 1):
                active = rows[:a] + cols[:width-a]
                result.add(tuple(sorted(tuple(x) for x in active)))
            return
        for i in range(width):
            j = len(rows[i])
            if j == width or (i and len(rows[i-1]) <= j):
                continue
            rows[i].append(size-left)
            cols[j].append(size-left)
            grow(rows, cols, left-1)
            cols[j].pop()
            rows[i].pop()

    grow([[] for _ in range(width)], [[] for _ in range(width)], size)
    return result


def advance(front, width):
    candidates = set()
    for w in front:
        for layout in layouts(len(w), width):
            v = [sum(w[i] for i in group) for group in layout]
            candidates.add(tuple(sorted(v, reverse=True)))
    kept = {}
    for u in sorted(candidates, reverse=True):
        sums = tuple(accumulate(u))
        if not any(all(a >= b for a, b in zip(prev, sums)) for prev in kept.values()):
            kept[u] = sums
    return set(kept)


def forward(k):
    """Root to output. Only four distinct residuals fit one tick before the end."""
    front = {(1,)}
    yield max(map(sum, advance(front, 2)))
    for n in range(2, 11):
        if n > 2:
            front = advance(front, k)
        yield max(map(sum, advance(advance(front, 4), 2)))


def catch_up(v):
    # Use the four core edges and a+e. Full greedy selection can only help.
    old_sum = sum(v[:4])
    a, b, c, d, e = v
    for i in range(1, 2*(d-e).bit_length()+3):
        w = sorted((a+b, a+c, d+b, d+c, a+e), reverse=True)
        if sum(w[:4]) > old_sum * 2**i:
            return True
        a, b, c, d, e = w
    return False


def main():
    totals = {k: list(forward(k)) for k in range(4, 8)}
    for k, ns in totals.items():
        print("Forward k =", k, ns)
    for u in combinations_with_replacement(range(1, 14), 5):
        if u[1] < u[4]:
            assert catch_up(u[::-1]), u

    from check_er9_review import exact
    for k in range(4, 8):
        start, lower = [], []
        for n, front in enumerate(exact(k, 100 if k == 5 else 10), 1):
            high = 4*max(front)[0]
            low = max(sum(v[:4]) for v in front)
            start.append(high//4)
            if k == 5:
                if n == 2:
                    assert front == {(3, 3, 2, 2, 1)}
                if n >= 2:
                    assert high > low and low >= 2*last
                if n >= 4:
                    assert high <= 4*(start[n-4]*4 + lower[n-4])
                lower.append(low)
                last = low
        assert totals[k] == start[:10]
        if k == 5:
            assert low == 3347747778030095686803344036928
            assert high == 3347747778030095703539925909504
            assert lower[96] == lower[44] * 2**52
            assert all(lower[i] > 2*lower[i-1] for i in range(97, 100))
            print("Five-state enclosure", low, high, "over", 2**102)


if __name__ == "__main__":
    main()
