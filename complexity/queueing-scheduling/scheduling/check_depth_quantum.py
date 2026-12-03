"""Exact depth recursions for bounded integer job sizes and a chronological check."""
import math
import random


def exact_mean(rate, sizes, penalties, unit):
    """Finite support specified by equiprobable lists. Times are in unit ticks."""
    mean = sum(sizes) / len(sizes)
    rho = rate * mean
    if not 0 < rho < 1:
        raise ValueError("requires a subcritical Poisson input")
    v = sum(penalties) / len(penalties)
    v2 = sum(t*t for t in penalties) / len(penalties)
    second = sum(x*x for x in sizes) / len(sizes)
    family_time = mean / (1-rho)
    family_count = 1 / (1-rho)
    response_sum = family_count * (mean + rate*second/(2*(1-rho)))
    deepest = (max(sizes)-1)//unit
    for depth in reversed(range(deepest)):
        q = unit * (depth+1)
        p = -math.expm1(-rate*q)
        chunks = [(x-1)//q for x in sizes]
        n = sum(chunks)/len(sizes)
        last_square = sum((x-j*q)**2 for x,j in zip(sizes,chunks))/len(sizes)
        a = mean+p*v*n
        u = rate*(q+p*v)*n
        b = rate*(last_square/2+n*(q*q/2+q*v+p*v2/2))
        m = rate*a
        response_sum = a+b+(u+rate*b)*family_time+m*response_sum
        family_time = a+m*family_time
        family_count = 1+m*family_count
    return response_sum/family_count, family_count, family_time


def busy_cycle(rng, rate, sizes, penalties, unit):
    # Single exogenous Poisson timeline. Only the event driver uses remaining
    # work to detect completion. Pending stack order implements the policy.
    now = 0.0
    next_release = rng.expovariate(rate)
    stack = [(0., rng.choice(sizes), 0)]
    count, response_sum = 0, 0.
    while stack:
        arrival, left, depth = stack.pop()
        quantum = unit*(depth+1)
        now += min(quantum,left)
        children = []
        while next_release < now:
            children.append((next_release,rng.choice(sizes),depth+1))
            next_release += rng.expovariate(rate)
        if left > quantum:
            stack.append((arrival,left-quantum,depth))
            if children:
                now += rng.choice(penalties)
                while next_release < now:
                    children.append((next_release,rng.choice(sizes),depth+1))
                    next_release += rng.expovariate(rate)
        else:
            count += 1
            response_sum += now-arrival
        stack.extend(reversed(children))
    return count, now, response_sum


def compare(rate, sizes, penalties, unit, cycles=100000):
    expected, n_theory, time_theory = exact_mean(rate,sizes,penalties,unit)
    rng = random.Random(17091)
    total_n = total_time = total_response = total_residual_sq = 0.
    for _ in range(cycles):
        n, elapsed, response = busy_cycle(rng,rate,sizes,penalties,unit)
        total_n += n
        total_time += elapsed
        total_response += response
        total_residual_sq += (response-expected*n)**2
    estimate = total_response/total_n
    error = math.sqrt(cycles*total_residual_sq/(cycles-1))/total_n
    assert abs(estimate-expected) < 7*error+1e-10
    assert abs(n_theory-1-rate*time_theory) < 1e-8
    print(f"q0={unit} V={penalties} exact={expected:.5f} simulation={estimate:.5f}"
          f" standard_error={error:.5f} cycles={cycles} jobs={int(total_n)}")


if __name__=="__main__":
    sizes = [1]*9+[21]
    # With all jobs fitting in one quantum the exact answer is the
    # Pollaczek--Khinchine mean even when several siblings wait.
    rate = .22
    pk = 3+rate*45/(2*(1-rate*3))
    assert abs(exact_mean(rate,sizes,[4],30)[0]-pk) < 1e-12
    compare(rate,sizes,[4],30)
    compare(rate,sizes,[4],1)
    compare(rate,sizes,[0,8],1)
