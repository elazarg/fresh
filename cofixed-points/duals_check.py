"""Check set and metric examples with exact arithmetic."""

from fractions import Fraction
from itertools import product


def check_set_examples():
    cases = 0
    for size in range(5):
        for endomap in product(range(size), repeat=size):
            points = [x for x, image in enumerate(endomap) if x == image]
            copoints = list(product(range(0), repeat=size))
            assert len(copoints) == int(size == 0)
            assert all(tuple(copoint[image] for image in endomap) == copoint for copoint in copoints)

            remaining = set(range(size))
            components = []
            while remaining:
                component = {remaining.pop()}
                while True:
                    enlarged = component | {endomap[x] for x in component}
                    enlarged |= {x for x, image in enumerate(endomap) if image in component}
                    if enlarged == component:
                        break
                    component = enlarged
                remaining -= component
                components.append(component)

            assert bool(components) == bool(size)
            binary_observers = [
                observer for observer in product(range(2), repeat=size)
                if all(observer[x] == observer[image] for x, image in enumerate(endomap))
            ]
            assert len(binary_observers) == 2 ** len(components)
            if endomap == (1, 0):
                assert not points and len(components) == 1
            cases += 1
    return cases


def path_metric(points, contraction, tolerance):
    index = {value: i for i, value in enumerate(points)}
    distances = [[abs(x - y) for y in points] for x in points]
    for i, value in enumerate(points):
        j = index.get(contraction * value)
        if j is not None:
            distances[i][j] = distances[j][i] = min(tolerance, distances[i][j])
    for k in range(len(points)):
        for i, row in enumerate(distances):
            for j in range(len(points)):
                row[j] = min(row[j], distances[i][k] + distances[k][j])
    return distances


def radial_bound(radius, contraction, tolerance):
    if tolerance == 0:
        return Fraction(0), None
    if contraction == 0:
        return min(radius, tolerance), int(radius > tolerance)
    depth = 0
    residual = radius
    while (1 - contraction) * residual > tolerance:
        residual *= contraction
        depth += 1
    return depth * tolerance + residual, depth


def check_sharp_metric_examples():
    cases = 0
    for contraction in (Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)):
        for radius in (Fraction(1, 3), Fraction(1), Fraction(3)):
            for tolerance in (Fraction(1, 11), Fraction(1, 4), Fraction(1), Fraction(4)):
                bound, depth = radial_bound(radius, contraction, tolerance)
                orbit = [radius * contraction**k for k in range(depth + 2)]
                points = sorted({0, *orbit, *(-value for value in orbit)})
                shortest = path_metric(points, contraction, tolerance)
                zero = points.index(0)
                assert shortest[-1][zero] == bound
                assert shortest[0][-1] == 2 * bound
                assert max(max(row) for row in shortest) == 2 * bound
                for i, x in enumerate(points):
                    for j, y in enumerate(points):
                        assert shortest[i][j] >= min(abs(x - y), tolerance)
                cases += 1
    return cases


def main():
    set_cases = check_set_examples()
    metric_cases = check_sharp_metric_examples()
    print(f"{set_cases} finite endomaps and {metric_cases} exact rational contraction examples passed.")


if __name__ == "__main__":
    main()
