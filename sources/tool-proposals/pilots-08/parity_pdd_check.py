#!/usr/bin/env python3
"""Check parity constraints and exact rooted distance data for the planar pair."""

from collections import Counter
from itertools import combinations, product


def role_masks(dimension):
    return [0, *(1 << axis for axis in range(dimension)), (1 << dimension) - 1]


def parity_constraints(dimension):
    masks = role_masks(dimension)
    target = tuple(int(mask == masks[-1]) for mask in masks)
    attainable = {
        tuple(translation ^ ((signs & mask).bit_count() % 2) for mask in masks)
        for signs in range(1 << dimension)
        for translation in (0, 1)
    }
    assert target not in attainable
    for omitted in range(len(masks)):
        flipped = list(target)
        flipped[omitted] ^= 1
        assert tuple(flipped) in attainable


def plane_point(point, toggled):
    """Test membership in the displayed planar example after doubling coordinates."""
    x, y = point
    vertical, remainder = divmod(y, 3)
    if remainder:
        return False
    x_integer, x_mask = divmod(x, 2)
    y_integer, y_mask = divmod(vertical, 2)
    return (x_integer + y_integer) % 2 == (toggled and x_mask and y_mask)


def squared_distance(p, q):
    return sum((a - b) ** 2 for a, b in zip(p, q))


def rooted_pair_and_triangle_data(root, toggled, radius):
    points = []
    for offsets in product(range(-radius, radius + 1), repeat=2):
        point = tuple(coordinate + offset for coordinate, offset in zip(root, offsets))
        distance = squared_distance(point, root)
        if 0 < distance <= radius**2 and plane_point(point, toggled):
            points.append((point, distance))
    neighbors = Counter(distance for _, distance in points)
    triangles = Counter(
        (*sorted((distance_a, distance_b)), squared_distance(a, b))
        for (a, distance_a), (b, distance_b) in combinations(points, 2)
    )
    return neighbors, triangles


def main():
    for dimension in range(2, 11, 2):
        parity_constraints(dimension)
    source_roots = ((0, 0), (1, 0), (0, 3), (1, 3))
    target_roots = ((0, 0), (1, 0), (0, 3), (3, 3))
    total_neighbors = 0
    total_triangles = 0
    for source, target in zip(source_roots, target_roots):
        source_data = rooted_pair_and_triangle_data(source, False, 24)
        assert source_data == rooted_pair_and_triangle_data(target, True, 24)
        total_neighbors += source_data[0].total()
        total_triangles += source_data[1].total()
    print(f"Confirmed parity constraints for d=2,4,6,8,10 and planar rooted data for "
          f"{total_neighbors} neighbors and {total_triangles} triangles.")


if __name__ == '__main__':
    main()
