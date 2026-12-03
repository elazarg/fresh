"""Measured-irradiance sizing example and exact scalar benchmark."""
from argparse import ArgumentParser
from datetime import datetime, timedelta
from fractions import Fraction as Q
from pathlib import Path
from statistics import median
from time import perf_counter

from obstacle_sweep import Response, Step, sweep


def load(path, gain):
    steps = []
    previous = None
    for row in path.read_text().splitlines():
        date, time, irradiance, flag = row.split()
        stamp = datetime.strptime(date + time, "%Y%m%d%H%M")
        assert (previous is None or stamp - previous == timedelta(hours=1))
        previous = stamp
        assert flag == "0" and int(irradiance) >= 0
        demand = Q(13, 20) + (Q(3, 5) if 17 <= int(time) // 100 <= 22 else 0)
        steps.append(Step(gain, -demand, Q(irradiance) / 1000, 0, 12))
    return tuple(steps)


def simulator(steps, periodic, number=Q):
    rows = tuple(
        tuple(map(number, (s.gain, s.shift, s.forcing, s.lower, s.upper))) for s in steps
    )
    A, B, C = number(1), number(0), number(0)
    if periodic:
        for gain, shift, forcing, _, _ in rows:
            A, B, C = gain * A, gain * B + forcing, gain * C + shift
        B, C = B / (1 - A), C / (1 - A)

    def at(parameter):
        if periodic:
            state = B * parameter + C
            for gain, shift, forcing, lower, upper in rows:
                raw = gain * state + shift + forcing * parameter
                state = min(upper, max(lower, raw))
        else:
            state = number(12)
        shortfall = spill = number(0)
        for gain, shift, forcing, lower, upper in rows:
            raw = gain * state + shift + forcing * parameter
            if raw < lower:
                shortfall += lower - raw
                state = lower
            elif raw > upper:
                spill += raw - upper
                state = upper
            else:
                state = raw
        return shortfall, spill

    return at


def timed(function, repetitions=3):
    durations = []
    for _ in range(repetitions):
        start = perf_counter()
        result = function()
        durations.append(perf_counter() - start)
    return result, median(durations)


def show(steps, periodic):
    print("periodic" if periodic else "full start, lossless", flush=True)
    result, aggregate_seconds = timed(lambda: sweep(steps, (0, 12), periodic=periodic))
    _, contact_seconds = timed(lambda: sweep(steps, (0, 12), periodic=periodic,
                                            aggregate=False))
    builtin_exact = simulator(steps, periodic)
    builtin_float = simulator(steps, periodic, float)
    print("n, knots in shortfall, spill, combined endpoint checks, pieces:",
          len(steps), len(result.shortfall.knots), len(result.spill.knots),
          result.endpoint_checks, result.piece_creations, flush=True)
    print(f"contacts only: {contact_seconds:.6f}s, all curves: {aggregate_seconds:.6f}s", flush=True)
    demand = -sum(s.shift for s in steps)
    target = demand / 100
    chosen = result.shortfall.first_at_most(target)
    assert chosen >= 0 and builtin_exact(chosen)[0] == target
    assert builtin_exact(chosen - Q(1, 10000))[0] > target
    print(f"demand: {float(demand):.4f} kWh, target: {float(target):.4f} kWh; "
          f"least PV rating: {float(chosen):.9f} kW; "
          f"spill: {float(result.spill(chosen)):.6f} kWh", flush=True)
    for setting in (2, 3, 4, 5):
        shortfall, spill = builtin_exact(Q(setting))
        assert (shortfall, spill) == (result.shortfall(setting), result.spill(setting))
        print(f"{setting} kW: {float(shortfall):.6f} kWh shortfall, "
              f"{float(spill):.6f} kWh spill", flush=True)

    if not periodic:
        print("exact least PV rating:", chosen, "kW", flush=True)
    for n in (10, 100, 500):
        parameters = [Q(2) + Q(i, n - 1) * 4 for i in range(n)]
        from_curve, cached = timed(
            lambda: [(result.shortfall(p), result.spill(p)) for p in parameters])
        replay, exact = timed(lambda: [builtin_exact(p) for p in parameters],
                              repetitions=1 if n == 500 else 3)
        assert from_curve == replay
        float_parameters = list(map(float, parameters))
        float_replay, approx = timed(lambda: [builtin_float(p) for p in float_parameters])
        assert max(abs(float(point) - estimate) for pair, estimates in zip(replay, float_replay)
                   for point, estimate in zip(pair, estimates)) < 1e-9
        print(f"{n} settings: curve {cached:.6f}s + preprocessing, "
              f"exact replay {exact:.6f}s, float replay {approx:.6f}s", flush=True)

    # The floating-point simulator returns approximate numbers. Time it separately
    # to show where a prebuilt exact curve pays off even against approximate replay.
    n = 30000 if periodic else 3000
    float_parameters = [2 + 4 * i / (n - 1) for i in range(n)]
    shortfall_knots = tuple(map(float, result.shortfall.knots))
    spill_knots = tuple(map(float, result.spill.knots))
    shortfall_lines = tuple(tuple(map(float, pair)) for pair in result.shortfall.lines)
    spill_lines = tuple(tuple(map(float, pair)) for pair in result.spill.lines)
    shortfall = Response(shortfall_knots, shortfall_lines)
    spill = Response(spill_knots, spill_lines)
    from_curve, cached = timed(lambda: [(shortfall(p), spill(p)) for p in float_parameters])
    replay, approx = timed(lambda: [builtin_float(p) for p in float_parameters])
    assert max(abs(point - estimate) for pair, estimates in zip(replay, from_curve)
               for point, estimate in zip(pair, estimates)) < 1e-9
    print(f"{n} approximate settings: converted curves {cached:.6f}s + preprocessing, "
          f"float replay {approx:.6f}s", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("trace", type=Path, nargs="?",
                        default=Path(__file__).with_name("asheville_june_2024.txt"))
    args = parser.parse_args()
    show(load(args.trace, Q(1)), periodic=False)
    show(load(args.trace, Q(9999, 10000)), periodic=True)
