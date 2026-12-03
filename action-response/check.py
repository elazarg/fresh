"""Independent first-zero measurements for the spring reconstruction."""
import numpy as np


def first_zero_durations(q, starts, reward, step=np.pi / 480):
    """Shoot trajectories in parallel, then refine each first crossing."""
    def advance(t, y, v, h):
        q0 = q(t) + reward
        qm = q(t + h / 2) + reward
        q1 = q(t + h) + reward
        a1 = -q0 * y
        v2 = v + h * a1 / 2
        a2 = -qm * (y + h * v / 2)
        v3 = v + h * a2 / 2
        a3 = -qm * (y + h * v2 / 2)
        v4 = v + h * a3
        a4 = -q1 * (y + h * v3)
        return y + h * (v + 2*v2 + 2*v3 + v4) / 6, v + h * (a1 + 2*a2 + 2*a3 + a4) / 6

    y = np.zeros_like(starts)
    v = np.ones_like(starts)
    left = np.full_like(starts, np.nan)
    left_y = np.zeros_like(starts)
    left_v = np.zeros_like(starts)
    for i in range(1200):
        next_y, next_v = advance(starts + i*step, y, v, step)
        crossing = np.isnan(left) & (next_y <= 0)
        left[crossing] = i*step
        left_y[crossing], left_v[crossing] = y[crossing], v[crossing]
        if np.all(np.isfinite(left)):
            break
        y, v = next_y, next_v
    else:
        raise AssertionError("missing first crossing")
    lo = np.zeros_like(starts)
    hi = np.full_like(starts, step)
    for _ in range(40):
        mid = (lo + hi) / 2
        at_mid, _ = advance(starts + left, left_y, left_v, mid)
        lo, hi = np.where(at_mid > 0, mid, lo), np.where(at_mid > 0, hi, mid)
    return left + (lo + hi) / 2


def observations(q, starts):
    epsilon = 5e-5
    free = first_zero_durations(q, starts, 0)
    plus = first_zero_durations(q, starts, epsilon)
    minus = first_zero_durations(q, starts, -epsilon)
    return free, (minus - plus) / (2*epsilon)


def trig(values, length, order, at=None):
    """Periodic differentiation/integration; discard unresolved noise modes."""
    n = len(values)
    frequencies = 2*np.pi * np.fft.fftfreq(n, d=length/n)
    coeff = np.fft.fft(values) / n
    coeff[np.abs(np.fft.fftfreq(n) * n) > 24] = 0
    if order == -1:
        coeff[0] = 0
        coeff[1:] /= 1j * frequencies[1:]
    else:
        coeff *= (1j * frequencies)**order
    if at is None:
        return np.fft.ifft(coeff * n).real
    return (np.exp(1j * np.outer(at, frequencies)) @ coeff).real


def family(t, n, amplitude):
    wave = np.cos(2*n*t)
    r = 1 + amplitude*wave
    d2 = (1 - amplitude**2)**3
    q = d2 / r**4 + (4*n*n*amplitude) * wave/r
    response = np.pi * (1 + amplitude**2/2) * r*r / (2*d2)
    return q, response


def fixed_length():
    length = np.pi
    starts = np.arange(128)*length/128
    q = lambda t: family(t, 2, 0.035)[0]
    free, response = observations(q, starts)
    baseline_error = np.max(np.abs(free-length))
    response_error = np.max(np.abs(response-family(starts, 2, 0.035)[1]))
    assert baseline_error < 2e-8 and response_error < 1e-6
    for gain in (1, 2.7):
        measured = gain * response
        c = np.pi / (length * np.mean(1/measured))
        recovered = (c/measured)**2 - trig(np.sqrt(measured), length, 2) / np.sqrt(measured)
        inverse_error = np.max(np.abs(recovered-q(starts)))
        assert inverse_error < 3e-5
    print(f"Constant waiting time: crossing error {baseline_error:.2g}, sensitivity error {response_error:.2g}, stiffness error {inverse_error:.2g}")


def variable_length():
    length = 2*np.pi
    starts = np.arange(192)*length/192
    warp = lambda t: t + 0.2*np.sin(t)
    speed = lambda t: 1 + 0.2*np.cos(t)

    def q(t):
        schwarzian = -0.2*np.cos(t)/speed(t) - 1.5*(0.2*np.sin(t)/speed(t))**2
        return speed(t)**2 + schwarzian/2

    free, response = observations(q, starts)
    end = starts + free
    assert np.max(np.abs(warp(end) - warp(starts) - np.pi)) < 1e-8
    end_prime = 1 + trig(free, length, 1)
    assert np.max(np.abs(end_prime - speed(starts)/speed(end))) < 1e-7
    h = response / end_prime
    h1, h2 = trig(h, length, 1), trig(h, length, 2)
    source = h * (end_prime**2 - 1)
    assert abs(np.mean(source)) < 1e-7
    primitive = trig(source, length, -1)
    qstar = (primitive - primitive[0] - h*h2/2 + h1*h1/4) / h**2
    residual = trig(h, length, 3) + 4*q(starts)*h1 + 2*trig(q(starts), length, 1)*h - 2*(end_prime**2-1)
    assert np.max(np.abs(residual)) < 2e-4

    # The weighted Dirichlet problem on [0,F(0)] fixes the last constant.
    nodes = 320
    spacing = free[0]/(nodes+1)
    interior = spacing*np.arange(1, nodes+1)
    hi = trig(h, length, 0, interior)
    qi = trig(qstar, length, 0, interior)
    diagonal = hi**2 * (2/spacing**2 - qi)
    off_diagonal = -hi[1:] * hi[:-1] / spacing**2
    matrix = np.diag(diagonal) + np.diag(off_diagonal, 1) + np.diag(off_diagonal, -1)
    constant = np.linalg.eigvalsh(matrix)[0]
    error = np.max(np.abs(qstar + constant/h**2 - q(starts)))
    assert error < 1e-4
    print(f"Variable waiting time: lengths {free.min():.3f} to {free.max():.3f}, moving-limit residual {np.max(np.abs(residual)):.2g}, stiffness error {error:.2g}")


def range_and_instability():
    t = np.linspace(0, np.pi, 8192, endpoint=False)

    def closure(d):
        step = np.pi/len(t)
        c = np.pi / (step*np.sum(1/d))
        rate = c/d
        phase = np.r_[0, step*np.cumsum((rate[:-1]+rate[1:])/2)]
        return abs(np.mean(d*np.exp(2j*phase))) / np.mean(d)

    sharp = family(t, 2, 0.035)[1]
    assert np.sum((sharp > np.roll(sharp, 1)) & (sharp > np.roll(sharp, -1))) == 2
    assert closure(sharp) < 1e-12
    rejected = closure(1 + 0.1*np.cos(2*t))
    assert rejected > 0.05
    previous = 1
    for n in (2, 4, 8, 16, 32):
        eta = 1/(32*n**2)
        q, d = family(np.array([0, np.pi/(2*n)]), n, eta)
        distance = np.max(np.abs(d - np.pi/2))
        assert distance < previous * 0.3 and q[0] > 1.09
        previous = distance
    print(f"Range: two-peak example closes, one-peak closure defect {rejected:.3g}. At n=32 sensitivity error {distance:.2g}, q(0)-1={q[0]-1:.4f}.")


if __name__ == "__main__":
    fixed_length()
    variable_length()
    range_and_instability()
