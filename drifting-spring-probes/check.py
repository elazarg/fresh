"""Check finite ambiguity and phase averaging using direct oscillator integration."""
import math
from pathlib import Path
import runpy

import numpy as np

PERIOD = math.pi
RESPONSE = PERIOD / 2


def spring(t, eta):
    p = 1 + 4 * eta * np.cos(4 * t)
    dp = -16 * eta * np.sin(4 * t)
    ddp = -64 * eta * np.cos(4 * t)
    dddp = 256 * eta * np.sin(4 * t)
    q = p**2 + ddp / (2 * p) - 0.75 * (dp / p)**2
    dq = (2 * p * dp + 0.5 * (dddp / p - ddp * dp / p**2)
          - 1.5 * (dp / p) * (ddp / p - (dp / p)**2))
    return q, dq


def integrate_response(q, gain, start):
    """Integrate the initialized kernel and first two starting-time norm derivatives."""
    start = np.asarray(start)
    values = np.zeros((7, *start.shape), dtype=float)
    values[1] = 1
    values[2] = -1

    def ode(t, state):
        u, du, v, dv, *_ = state
        stiffness = q(t)
        weight = gain(t)
        return np.array((du, -stiffness*u, dv, -stiffness*v,
                         weight*u*u, weight*u*v, weight*v*v))

    steps = 360
    dt = PERIOD / steps
    for i in range(steps):
        t = start + i * dt
        k1 = ode(t, values)
        k2 = ode(t + dt / 2, values + k1 * dt / 2)
        k3 = ode(t + dt / 2, values + k2 * dt / 2)
        k4 = ode(t + dt, values + k3 * dt)
        values += dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    h, middle, last = values[4:]
    return h, 2 * middle, 2 * last - 2 * q(start) * h


FIRST_ZERO = runpy.run_path(
    str(Path(__file__).resolve().parents[1] / "action-response" / "check.py")
)["first_zero_durations"]


def finite_ambiguity(periods):
    eta = 0.001 / periods

    def q(t):
        return spring(t, eta)[0]

    def drift(t):
        return t / PERIOD * RESPONSE * spring(t, eta)[1]

    def window(t):
        def step(x):
            x = np.clip(x, 1e-12, 1 - 1e-12)
            low = np.exp(-1 / x)
            high = np.exp(-1 / (1 - x))
            return low / (low + high)
        return step(t / PERIOD + 1) * step(periods + 2 - t / PERIOD)

    def baseline(t):
        return 1 + window(t) * drift(t)

    basis = (lambda t: 1, lambda t: np.cos(2 * t), lambda t: np.sin(2 * t))
    columns = [integrate_response(q, f, 0) for f in basis]
    initial = np.array(integrate_response(q, baseline, 0))
    coefficients = np.linalg.solve(np.transpose(columns),
                                   np.array([RESPONSE, 0, 0]) - initial)

    def gain(t):
        return baseline(t) + sum(c * f(t) for c, f in zip(coefficients, basis))

    for t in np.linspace(-PERIOD, (periods + 2) * PERIOD, 801):
        assert 0.5 < q(t) < 1.5
        assert 0.5 < gain(t) < 1.5

    delta = 1e-4
    starts = np.linspace(0, periods * PERIOD, 9)
    free = FIRST_ZERO(q, starts, 0)
    early = FIRST_ZERO(lambda t: q(t) + delta * gain(t), starts, 0)
    late = FIRST_ZERO(lambda t: q(t) - delta * gain(t), starts, 0)
    assert np.max(abs(free - PERIOD)) < 1e-9
    worst = np.max(abs((late - early) / (2 * delta) - RESPONSE))
    assert worst < 3e-7
    separation = abs(q(0) - 1)
    assert 0.022 < periods * separation < 0.025
    print(f"N={periods:2d}: stiffness gap ≥ {separation:.6g}, "
          f"zero-shift sensitivity difference ≤ {worst:.2g} at sampled starts")


def recovery(periods):
    def q(t):
        return spring(t, 0.007)[0]

    def gain(t):
        return 1 + 0.2 * np.tanh(t / PERIOD - 5) * np.cos(4 * t) + 0.08 * np.sin(math.sqrt(2) * t)

    def averaged_gain(t):
        return sum(gain(t + j * PERIOD) for j in range(periods)) / periods

    starts = np.linspace(0, PERIOD, 41)
    h, dh, ddh = integrate_response(q, averaged_gain, starts)
    reciprocals = 1 / h
    time = (PERIOD / 120) * (reciprocals[0] + reciprocals[-1]
                           + 4 * sum(reciprocals[1:-1:2])
                           + 2 * sum(reciprocals[2:-1:2]))
    recovered = (PERIOD / time / h)**2 - ddh / (2 * h) + (dh / (2 * h))**2
    real = q(starts)
    error = max(abs(recovered - real))
    assert error < 0.2 / periods
    print(f"N={periods:2d}: nonperiodic gain reconstruction error {error:.3g}")


if __name__ == "__main__":
    for n in (1, 4, 16):
        finite_ambiguity(n)
    for n in (1, 4, 16, 64):
        recovery(n)
