"""Enumerate causal action sequences and their randomized mixtures on small instances."""
from collections import Counter
from fractions import Fraction
from itertools import product

from decode_budget import Decoder
from fast_frontier import class_hull, frontier_cost


def exact_points(sizes, model, slack):
    # Each string specifies a deterministic action on the surviving path.
    # Charge setup on every slow-to-fast transition, including an initial fast step.
    points = set()
    choices = list(product((0, 1), repeat=max(sizes)))
    for path in choices:
        time = [0]
        used = [0]
        for i, mode in enumerate(path):
            enter = mode and (i == 0 or path[i - 1] == 0)
            time.append(time[-1] + (model.fast if mode else model.slow) + model.setup * bool(enter))
            used.append(used[-1] + mode)
        x = sum(n for d, n in sizes.items() if time[d] <= slack)
        y = sum(n * used[d] for d, n in sizes.items())
        points.add((x, y))
    return points


def mix_opt(points, required):
    costs = [Fraction(y) for x, y in points if x >= required]
    for x0, y0 in points:
        for x1, y1 in points:
            if x0 < required < x1:
                costs.append(y0 + Fraction((required - x0) * (y1 - y0), x1 - x0))
    return min(costs, default=None)


def main():
    windows = mixtures = 0
    sizes = {0: 1, 2: 7, 4: 2, 6: 1}
    for setup in (0, 2, 5):
        model = Decoder(slow=4, fast=2, deadline=17, setup=setup)
        for slack in range(-1, 22):
            for cap in range(7):
                start, h = model.block(slack, cap)
                for d in sizes:
                    used = min(h, max(0, d - start))
                    elapsed = 4*d - 2*used + setup*bool(used)
                    # Enumerate every legal placement with the same per-request cap.
                    shortest = min(sum(2 if x else 4 for x in path) +
                                   setup * sum(x and (i == 0 or not path[i-1])
                                               for i, x in enumerate(path))
                                   for path in product((0, 1), repeat=d) if sum(path) <= cap)
                    assert used <= cap and (elapsed <= slack) == (shortest <= slack)
                    windows += 1
            points = exact_points(sizes, model, slack)
            hull = {(x, y) for x, y, _ in class_hull(sizes, model, slack)}
            assert hull <= points
            for target in range(sum(sizes.values()) + 1):
                assert mix_opt(points, target) == mix_opt(hull, target)
                mixtures += 1
    # Explicitly enumerate two classes before allowing arbitrary mixing.
    model = Decoder(slow=4, fast=2, deadline=16, setup=1)
    hist = Counter({(1, 2): 4, (1, 5): 2, (2, 2): 3, (2, 5): 1})
    points = {(a+c, b+d) for a,b in exact_points({2:4, 5:2}, model, 15)
              for c,d in exact_points({2:3, 5:1}, model, 14)}
    for target in range(11):
        assert frontier_cost(hist, model, lambda b:b, target) == mix_opt(points, target)
    # All lengths individually feasible. Compare the proved lower bound to
    # exact causal cost for q=0.01, delta=q/n and eased miss budget q+delta/2.
    for n in (2, 4, 8, 16, 32, 64):
        count = 200 * n
        hist = Counter({(0,n): count - 2*n - 2, (0,n+1):2, (0,2*n):2*n})
        cost = frontier_cost(hist, Decoder(2, 1, 2*n), lambda b:0, count - 2*n - 1)
        assert cost / count >= Fraction(1, 4)
    print(f"Passed {windows} cap/length checks, {mixtures} one-class frontier checks, "
          "the two-class mixture check and six separation checks.")


if __name__ == "__main__":
    main()
