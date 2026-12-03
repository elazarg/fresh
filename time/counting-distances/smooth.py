"""Update a finite metric using Gaussian readings and uniform observers."""

from math import expm1, sqrt


def gaussian_tick(distance, sigma):
    """Hellinger distance between the joint laws of observer and noisy reading."""
    if sigma <= 0:
        raise ValueError("sigma must be positive")
    n = len(distance)
    if not n or any(len(row) != n for row in distance):
        raise ValueError("expected a nonempty square distance matrix")
    scale = 8 * sigma * sigma
    return tuple(tuple(sqrt(sum(-expm1(-((x - y) ** 2) / scale)
                                for x, y in zip(a, b)) / n)
                       for b in distance) for a in distance)


if __name__ == "__main__":
    row = (0, 6, 8, 8, 10, 10, 10, 10, 8, 8, 6)
    d = tuple(tuple(sqrt(row[(i - j) % 11] / 11) for j in range(11))
              for i in range(11))
    for step in range(11):
        triangles = sum(min(d[i][j], d[i][k], d[j][k]) > 0.9
                        for i in range(11) for j in range(i) for k in range(j))
        shortest = min(d[i][j] for i in range(11) for j in range(i))
        assert triangles == (11 if step % 2 else 0)
        print(f"tick {step:2}   shortest {shortest:.12f}   long-edge triangles {triangles}")
        d = gaussian_tick(d, 0.01)
