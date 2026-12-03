#!/usr/bin/env python3
"""Check finite certificates for the rooted PDD collisions in dimensions 2–5."""

from collections import Counter
from itertools import combinations, permutations, product


def motif(dimension, toggle):
    """Return the selected quarter-grid residues by low-bit mask."""
    zero = (0,) * dimension
    ones = (1,) * dimension
    units = [tuple(int(i == j) for j in range(dimension)) for i in range(dimension)]
    masks = [zero, ones, *(tuple(1 - x for x in unit) for unit in units)]
    choices = list(product((0, 1), repeat=dimension))
    groups = []
    for role, mask in enumerate(masks):
        points = set()
        for high in choices:
            if role < 2:
                parity = sum(high) % 2
            else:
                coordinate = role - 2
                predecessor = (coordinate - 1) % dimension
                parity = (high[coordinate] + high[predecessor]) % 2
            if parity == int(role == toggle):
                points.add(tuple(b + 2 * a for b, a in zip(mask, high)))
        groups.append(points)
    return groups


def image(point, signs, shift):
    return tuple((sign * x + offset) % 4 for x, sign, offset in zip(point, signs, shift))


def check_no_global_isometry(source, target, signs, dimension):
    """Enumerate all signed coordinate maps and all quarter-grid offsets."""
    source_points = set.union(*source)
    target_points = set.union(*target)
    for sign in signs:
        for shift in product(range(4), repeat=dimension):
            assert any(image(p, sign, shift) not in target_points for p in source_points)


def check_rooted_maps(source, target, signs, dimension):
    """Compare actual residue groups under every mask-preserving affine map."""
    maps = {}
    for sign in signs:
        for shift in product((0, 2), repeat=dimension):
            matched_roles = 0
            for role, (source_points, target_points) in enumerate(zip(source, target)):
                if {image(p, sign, shift) for p in source_points} == target_points:
                    matched_roles |= 1 << role
            maps[sign, shift] = matched_roles

    certificates = 0
    for role in range(len(source)):
        other_roles = [i for i in range(len(source)) if i != role]
        requests = [
            (1 << role) | sum(1 << i for i in subset)
            for count in range(dimension + 1)
            for subset in combinations(other_roles, count)
        ]
        for p, q in product(source[role], target[role]):
            attainable = []
            for sign in signs:
                shift = tuple((y - s * x) % 4 for x, y, s in zip(p, q, sign))
                assert image(p, sign, shift) == q
                attainable.append(maps[sign, shift])
            for request in requests:
                assert any(matched & request == request for matched in attainable)
                certificates += 1
    return certificates


def patch_signatures(groups, root, radius, maximum_order):
    """Count rooted distance matrices in a box, with coordinate scales 5**i."""
    motif_points = set.union(*groups)
    offsets = [
        offset
        for offset in product(range(-radius, radius + 1), repeat=len(root))
        if any(offset)
        and tuple((x + step) % 4 for x, step in zip(root, offset)) in motif_points
    ]
    zero = (0,) * len(root)
    scales = [5 ** i for i in range(len(root))]
    squared_distances = {}
    for a, b in combinations((zero, *offsets), 2):
        squared_distance = sum((scale * (x - y)) ** 2 for scale, x, y in zip(scales, a, b))
        squared_distances[a, b] = squared_distances[b, a] = squared_distance
    return [
        Counter(
            min(
                tuple(squared_distances[a, b] for a, b in combinations((zero, *ordering), 2))
                for ordering in permutations(neighbors)
            )
            for neighbors in combinations(offsets, order)
        )
        for order in range(1, maximum_order + 1)
    ]


def main():
    for dimension in range(2, 6):
        source = motif(dimension, toggle=None)
        target = motif(dimension, toggle=0)
        assert {len(group) for group in source + target} == {2 ** (dimension - 1)}
        signs = list(product((1, -1), repeat=dimension))
        if dimension <= 3:
            check_no_global_isometry(source, target, signs, dimension)
        count = check_rooted_maps(source, target, signs, dimension)
        print(f"dimension {dimension}: {count:,} rooted affine certificates")

        if dimension == 2:
            for source_points, target_points in zip(source, target):
                source_rows = [
                    patch_signatures(source, point, radius=4, maximum_order=2)
                    for point in source_points
                ]
                target_rows = [
                    patch_signatures(target, point, radius=4, maximum_order=2)
                    for point in target_points
                ]
                assert all(a == b for a, b in product(source_rows, target_rows))
            print("dimension 2: all same-type rooted box signatures agree")


if __name__ == "__main__":
    main()
