"""ER99–101. Compare exact residual copy counts, degrees and witnesses."""
from itertools import product

from regular_classes import classify, minimize


def binary_tasks():
    for m in range(1, 4):
        for table in product(range(m), repeat=2*m):
            rows = tuple(zip(table[::2], table[1::2]))
            for mask in product(range(2), repeat=m):
                final = [q for q in range(m) if mask[q]]
                yield minimize(rows, final)


def width(rows, n):
    counts = [1] + [0]*(len(rows)-1)
    for _ in range(n):
        counts = [max(sum(x for x, t in zip(counts, targets) if t == i)
                      for targets in zip(*rows)) for i in range(len(rows))]
    return sum(counts)


def alternating(d):
    return [tuple(i + int(i < d and a == i % 2) for a in range(3))
            for i in range(d+1)]


def main():
    tasks = set(binary_tasks())
    checked = set()
    for rows, final in tasks:
        result = classify(rows, final)
        d = result["exact_degree"]
        idle = [row+(i,) for i, row in enumerate(rows)]
        assert classify(idle, final)["exact_degree"] == result["fixed_guess_bound"]
        if rows in checked:
            continue
        checked.add(rows)
        # Independent finite differences on a sparse time grid for these small DFAs.
        # Individual coordinates can have periodic fluctuations.
        samples = [width(rows, 30+6*i) for i in range(7)]
        if d == "infinite":
            assert samples[-1] >= 2*samples[-2]
        else:
            for _ in range(d):
                samples = [b-a for a, b in zip(samples, samples[1:])]
            assert min(samples) > 0 and len(set(samples)) == 1, (rows, d, samples)
    for d in range(1, 10):
        rows = alternating(d)
        assert classify(rows, {d})["exact_degree"] == d
        assert classify([(i, min(i+1, d)) for i in range(d+1)], {d})["exact_degree"] == 1
        # A mandatory first 1 starts the alternating pattern. Other letters reject.
        start = [(d+2, 1, d+2)] + [tuple(q+1 for q in row) for row in rows] + [(d+2,)*3]
        r = classify(start, {d+1})
        assert (r["exact_degree"], r["fixed_guess_bound"]) == (d, d+1)
    print(f"{len(tasks)} minimal binary tasks, {len(checked)} transition graphs,"
          " exact recurrence and idle insertion checked")


if __name__ == "__main__":
    main()
