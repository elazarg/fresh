from itertools import combinations, product


def deletion_shadows(points):
    dimension = len(next(iter(points)))
    return [
        {point[:axis] + point[axis + 1:] for point in points}
        for axis in range(dimension)
    ]


def candidates(domains, shadows):
    return {
        point
        for point in product(*domains)
        if all(
            point[:axis] + point[axis + 1:] in shadow
            for axis, shadow in enumerate(shadows)
        )
    }


def count_grid(factors):
    points = {(sum(row), *row) for row in product(*factors)}
    shadows = deletion_shadows(points)
    assert all(len(shadow) == len(points) for shadow in shadows)
    x_domain = {point[0] for point in points}
    return len(candidates([x_domain, *factors], shadows))


def interval_count(k, d):
    return k ** (d - 1) + 2 * sum(j ** (d - 1) for j in range(1, k))


def check_grids():
    for d in range(3, 6):
        for k in range(1, 5):
            assert count_grid([range(k)] * (d - 1)) == interval_count(k, d)

    factors = list(combinations(range(6), 3))
    for left, right in product(factors, repeat=2):
        assert count_grid([left, right]) <= interval_count(3, 3)


def check_cube():
    for n in (1, 2, 4, 12, 30):
        axis = range(-n, n + 1)
        plane = {(a, b, -a - b) for a, b in product(axis, repeat=2) if -a - b in axis}
        shadows = deletion_shadows(plane)
        m = 3 * n**2 + 3 * n + 1
        assert all(len(shadow) == m for shadow in shadows)
        count = len(candidates([axis] * 3, shadows))
        direct_count = sum(
            abs(a + b) <= n and abs(a + c) <= n and abs(b + c) <= n
            for a, b, c in product(axis, repeat=3)
        )
        assert count == direct_count
        print(f"Cube radius {n}: {count} candidates, ratio {count / m**1.5:.6f}")


def check_paths():
    for n in range(1, 7):
        edges = [(y, z) for z in range(n) for y in (z, z + 1)]
        intended = {(index % 2, *edge) for index, edge in enumerate(edges)}
        flipped = {(1 - label, y, z) for label, y, z in intended}
        first = deletion_shadows(intended)
        second = deletion_shadows(flipped)
        assert first[:2] == second[:2]
        assert len(first[2] ^ second[2]) == 4
        assert intended.isdisjoint(flipped)
        permitted = candidates([range(2), range(n + 1), range(n)], first)
        assert len(permitted) == 4 * n - 2
        feasible = []
        for labels in product(range(2), repeat=len(edges)):
            points = {(label, *edge) for label, edge in zip(labels, edges)}
            if deletion_shadows(points) == first:
                feasible.append(points)
        assert feasible == [intended]


if __name__ == "__main__":
    check_grids()
    check_cube()
    check_paths()
    print("All additive shadow checks passed.")
