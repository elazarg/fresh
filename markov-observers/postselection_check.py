"""Check the generators and scores in postselection.md using uniformization."""

from math import exp, isclose, log, pi, sin, sqrt


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def multiply(left, right):
    columns = list(zip(*right))
    return [[dot(row, column) for column in columns] for row in left]


def cross(left, right):
    return [
        left[(i + 1) % 3] * right[(i + 2) % 3]
        - left[(i + 2) % 3] * right[(i + 1) % 3]
        for i in range(3)
    ]


def transition(generator, time):
    # If N is Poisson with mean rate*time, P^N averages to exp(time*Q).
    size = len(generator)
    identity = [[float(i == j) for j in range(size)] for i in range(size)]
    rate = max(-generator[i][i] for i in range(size))
    jump = [
        [identity[i][j] + generator[i][j] / rate for j in range(size)]
        for i in range(size)
    ]
    mean = rate * time
    assert mean < 30
    power = identity
    weight = exp(-mean)
    result = [[weight * value for value in row] for row in power]
    for steps in range(1, 160):
        power = multiply(power, jump)
        weight *= mean / steps
        for i in range(size):
            for j in range(size):
                result[i][j] += weight * power[i][j]
    return result


def score(generator, time):
    probabilities = transition(generator, time)
    return probabilities[0][2] - probabilities[1][2]


def four_state_generator(weights, eigenvalues):
    alpha = [sqrt(abs(weight)) for weight in weights]
    beta = [value if weight > 0 else -value for weight, value in zip(weights, alpha)]
    past = [value / sqrt(2) for value in (1, -1, 0, 0)]
    future = [value / sqrt(12) for value in (-1, -1, 3, -1)]
    remaining = [value / sqrt(6) for value in (1, 1, 0, -2)]
    basis = multiply(list(zip(past, future, remaining)), [alpha, beta, cross(alpha, beta)])
    return [
        [sum(eigenvalues[k] * row[k] * other[k] for k in range(3)) for other in basis]
        for row in basis
    ]


def check_reversible():
    generator = four_state_generator((1 / 6, -1 / 2, 1 / 3), (-9, -10, -11))
    assert all(isclose(sum(row), 0, abs_tol=1e-12) for row in generator)
    assert all(generator[i][j] > 0 for i in range(4) for j in range(4) if i != j)
    scores = []
    for time in (0, 0.25, log(2), 1):
        x = exp(-time)
        expected = sqrt(1.5) / 3 * exp(-9 * time) * (x - 1) * (x - 0.5)
        observed = score(generator, time)
        assert isclose(observed, expected, rel_tol=1e-10, abs_tol=1e-15)
        scores.append(observed)
    assert scores[1] < 0 < scores[-1]
    print(f"Symmetric generator reversal at log(2), scores {scores}")


def check_finite_radius():
    radius, baseline = 0.25, 2
    low, high = exp(-radius), exp(radius)
    middle = (low + high) / 2
    eigenvalues = [log(node) - baseline for node in (low, middle, high)]
    generator = four_state_generator((0.25, -0.5, 0.25), eigenvalues)
    assert isclose(score(generator, 1), 0, abs_tol=1e-15)
    assert score(generator, 0.5) < 0 < score(generator, 2)
    normalized = exp(2 * baseline) * score(generator, 2) / sqrt(1.5)
    # For z in [low, high], the uniform error approximating z^2 by an affine
    # function is half the midpoint gap between z^2 and its secant line.
    assert isclose(normalized, (high - low) ** 2 / 8, rel_tol=1e-12)
    print("Finite-radius score attains the uniform approximation error")


def check_cyclic():
    clockwise, counterclockwise = 1.2, 0.2
    diagonal = -clockwise - counterclockwise
    generator = [
        [diagonal, clockwise, counterclockwise],
        [counterclockwise, diagonal, clockwise],
        [clockwise, counterclockwise, diagonal],
    ]
    frequency = sqrt(3) * (clockwise - counterclockwise) / 2
    for phase in (pi / 2, pi, 3 * pi / 2, 2 * pi, 5 * pi / 2):
        time = phase / frequency
        expected = -2 / sqrt(3) * exp(1.5 * diagonal * time) * sin(phase)
        assert isclose(score(generator, time), expected, rel_tol=1e-8, abs_tol=1e-15)
    print("Cyclic generator matches the damped sine and reverses at successive zeros")


if __name__ == "__main__":
    check_reversible()
    check_finite_radius()
    check_cyclic()
