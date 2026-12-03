"""Check the 54-point circle collision and its periodic-line lift."""

PERIOD = 154
A = {0, 1, 3}
B = {0, 1, 3}
NEGATED_A = {(-i) % 7 for i in A}


def coordinates(t):
    return t % 2, t % 7, t % 11


def folded_row(points, root):
    return sorted(
        min((point - root) % PERIOD, (root - point) % PERIOD)
        for point in points
    )


def line_row(points, root, count):
    # With this many full periods there are at least count points closer
    # than any point in an omitted period.
    copies = count // len(points) + 2
    return sorted(
        abs(point + shift * PERIOD - root)
        for shift in range(-copies, copies + 1)
        for point in points
        if point + shift * PERIOD != root
    )[:count]


def main():
    grid = range(PERIOD)
    inverse = {coordinates(t): t for t in grid}
    assert len(inverse) == PERIOD
    p = {t for t in grid if (t % 7 in A if t % 2 == 0 else t % 11 in B)}
    q = {t for t in grid if (t % 7 in NEGATED_A if t % 2 == 0 else t % 11 in B)}
    paired = {
        t: inverse[(t % 2, (-t) % 7, t % 11)]
        for t in p
    }
    assert len(p) == len(q) == len(set(paired.values())) == 54
    assert set(paired.values()) == q
    assert all(match == (111 * root) % PERIOD for root, match in paired.items())
    assert len({tuple(folded_row(p, root)) for root in p}) == len(p)
    assert len({tuple(folded_row(q, root)) for root in q}) == len(q)
    assert (paired[0], paired[1]) == (0, 111)
    assert min(paired[1], PERIOD - paired[1]) == 43
    for root, match in paired.items():
        assert folded_row(p, root) == folded_row(q, match)
        assert line_row(p, root, 432) == line_row(q, match, 432)
    for sign in (-1, 1):
        for shift in grid:
            assert {(sign * t + shift) % PERIOD for t in p} != q
    for points in (p, q):
        for shift in range(1, PERIOD):
            assert {(t + shift) % PERIOD for t in points} != points
    print("Verified all 54 matched rows and excluded 308 grid isometries.")
    print("The first 432 periodic-line neighbor distances also agree in every row.")


if __name__ == "__main__":
    main()
