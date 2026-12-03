"""Check wrapped cube gauges by exhaustive cycles and integer lift tests."""

from collections import Counter
from itertools import product


def edge(u, v):
    return min(u, v), max(u, v)


def cube_cycles():
    cycles = set()

    def extend(path):
        for coordinate in range(3):
            neighbor = path[-1] ^ (1 << coordinate)
            if neighbor == path[0] and len(path) >= 4:
                cycles.add(frozenset(edge(u, v) for u, v in zip(path, path[1:] + path[:1])))
            elif neighbor > path[0] and neighbor not in path:
                extend(path + [neighbor])

    for start in range(8):
        extend([start])
    return cycles


def cycle_regions():
    """Find the two bounding regions of each cycle by parity of face edges."""
    faces = []
    for axis in range(3):
        for side in range(2):
            faces.append(frozenset(
                (u, u ^ (1 << step))
                for u in range(8)
                for step in range(3)
                if step != axis and (u >> axis) & 1 == side and (u >> step) & 1 == 0
            ))
    boundaries = {}
    for membership in product((False, True), repeat=6):
        region = tuple(i for i, present in enumerate(membership) if present)
        boundary = frozenset()
        for i in region:
            boundary ^= faces[i]
        boundaries.setdefault(boundary, []).append(region)

    cycles = cube_cycles()
    assert Counter(map(len, cycles)) == {4: 6, 6: 16, 8: 6}
    regions = []
    for cycle in cycles:
        first, second = boundaries[cycle]
        assert set(first).isdisjoint(second) and len(first) + len(second) == 6
        regions.append((len(cycle), min((first, second), key=lambda side: (len(side), side))))
    return sorted(regions)


def admits(face_flux, denominator, radius_ticks, regions):
    """Flux is in units 1/D and the radius is in units 1/(24D)."""
    period = 2 * denominator
    face_limit = radius_ticks // 6
    candidates = []
    for flux in face_flux:
        low = -((face_limit + flux) // period)
        high = (face_limit - flux) // period
        candidates.append(range(flux + period * low, flux + period * (high + 1), period))
    for lift in product(*candidates):
        if sum(lift) == 0 and all(
            24 * abs(sum(lift[i] for i in region)) <= radius_ticks * length
            for length, region in regions
        ):
            return True
    return False


def check():
    regions = cycle_regions()
    denominator = 6
    charges = Counter()
    for head in product(range(-denominator, denominator + 1), repeat=5):
        partial_sum = sum(head)
        for tail in range(-denominator, denominator + 1):
            if (partial_sum + tail) % (2 * denominator):
                continue
            flux = (*head, tail)
            maximum = max(map(abs, flux))
            radius = 12 * maximum if 3 * maximum < denominator else 10 * denominator
            assert admits(flux, denominator, radius, regions), flux
            charges[(partial_sum + tail) // (2 * denominator)] += 1

    # These bounds are exact: a cycle ratio's denominator divides 24D.
    for scale in range(1, 4):
        denominator = 12
        profile = (scale, -scale) * 3
        target = 12 * scale
        assert admits(profile, denominator, target, regions)
        assert not admits(profile, denominator, target - 1, regions)
    for sign in (-1, 1):
        profile = (sign * 4,) * 6
        target = 10 * denominator
        assert admits(profile, denominator, target, regions)
        assert not admits(profile, denominator, target - 1, regions)

    print(f"{len(regions)} simple cycles")
    print(f"{sum(charges.values())} exact face-grid checks by charge: {dict(sorted(charges.items()))}")
    print("Exact extremizers below the jump and at its onset")


if __name__ == "__main__":
    check()
