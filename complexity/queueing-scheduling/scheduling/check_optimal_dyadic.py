"""Rational lower and feasible upper bounds for the known-size dyadic workload."""
from fractions import Fraction as F


def bounds(levels):
    if levels < 4:
        raise ValueError("at least the first four levels are required")
    arrival = F(3, 8)
    mean_effective = F(169, 81)
    slack = 1-arrival*mean_effective
    # Total expected sum of squared noninterruptible segment durations.
    cap_square = sum(F(2, 3**(j+1))*4**j for j in range(4))
    cap_square += F(25, 4)*2*F(2, 3)**4 - 9*F(1, 3)**4

    prefix = prefix_second = served_square = F(0)
    raw_prefix = raw_second = F(0)
    lower, upper_sum = F(1, 2), F(0)
    for i in range(levels):
        size = 2**i
        prob = F(2, 3**(i+1))
        raw_prefix += prob*size
        raw_second += prob*size**2
        tail_prob = F(1, 3**(i+1))
        lower += (raw_second / (2*size) + tail_prob*size)/(2*(1-arrival*raw_prefix))

        final = 4 if size > 8 else size
        checkpoints = (size-1)//4 if size > 8 else 0
        effective = size + checkpoints
        prev = prefix
        prefix += arrival*prob*effective
        prefix_second += prob*effective**2
        served_square += prob*(checkpoints*25 + final**2)
        waiting_work = arrival*(prefix_second + cap_square - served_square)/(2*(1-prefix))
        upper_sum += prob*(final + (waiting_work + effective-final)/(1-prev))

    # For every size s, effective work is <= 5s/4 and segments last <= 8.
    coefficient = F(5, 4) + (arrival*(F(25, 8)+8*mean_effective)/(2*slack)+F(5, 4))/slack
    upper = upper_sum + coefficient*2*F(2, 3)**levels
    return lower, upper_sum, upper


if __name__ == "__main__":
    lower, policy_lo, upper = bounds(88)
    assert lower > F(38726025, 10**7)
    assert F(55509288, 10**7) < policy_lo <= upper < F(55509290, 10**7)
    assert upper/lower < F(14334, 10000)
    print(f"Free-preemption lower certificate {float(lower):.8f} (rounded)")
    print(f"Checkpoint policy mean {float(upper):.8f}; certificate width {float(upper-policy_lo):.2e}")
    print(f"Certified ratio to optimal below 1.4334; bounded above numerically by {float(upper/lower):.7f}")
