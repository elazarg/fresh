"""One-batch recovery of three classes with bounded pools and linear equations."""
from itertools import product
from random import Random

from check_partitions import partitions


def pairs(n):
    return n * (n - 1) // 2


def partition_masks(labels):
    return tuple(sum(1 << i for i, group in enumerate(labels) if group == j)
                 for j in range(max(labels) + 1))


def response(pool, groups):
    return sum(pairs((g & pool).bit_count()) for g in groups) % 2


def batch(n, cap, repetitions, rng):
    pools = [1 | (1 << i) for i in range(1, n)]
    first = (n + cap - 1) // cap
    scale = first
    while True:
        count = repetitions * (scale + (first ** 2 if scale == first else 0))
        draws = max(2, (n + scale - 1) // scale)
        for _ in range(count):
            sampled = {rng.randrange(n) for _ in range(draws)}
            pool = sum(1 << i for i in sorted(sampled) if rng.getrandbits(1))
            if pool.bit_count() >= 2:
                pools.append(pool)
        if scale >= n:
            return pools
        scale *= 2


def decode(n, answers):
    anchor = 1
    for i in range(1, n):
        if answers[1 | (1 << i)]:
            anchor |= 1 << i
    residual = ((1 << n) - 1) ^ anchor
    rows = {}
    for pool, value in answers.items():
        mask = pool & residual
        m = mask.bit_count()
        if m % 2:
            continue
        rhs = (value + pairs((anchor & pool).bit_count()) + pairs(m)) % 2
        while mask:
            j = mask.bit_length() - 1
            if j not in rows:
                rows[j] = mask, rhs
                break
            other, bit = rows[j]
            mask ^= other
            rhs ^= bit
        else:
            assert rhs == 0
    if len(rows) < residual.bit_count() - 1:
        return None
    solution = 0
    for j, (mask, rhs) in sorted(rows.items()):
        if rhs ^ ((mask & solution).bit_count() % 2):
            solution |= 1 << j
    return frozenset(g for g in (anchor, solution, residual ^ solution) if g)


def check_sampler_and_stars():
    samplers = star_cases = 0
    for n in range(2, 6):
        full = (1 << n) - 1
        for draws in range(2, min(4, n) + 1):
            # A uniform mask on the universe thins the distinct sampled items.
            frequencies = [0] * (full + 1)
            for indices in product(range(n), repeat=draws):
                sampled = sum(1 << i for i in set(indices))
                for mask in range(full + 1):
                    frequencies[mask & sampled] += 1
            for d in range(1, n):
                for e in range(1, n - d + 1):
                    left = (1 << d) - 1
                    right = ((1 << e) - 1) << d
                    hits = sum(count for pool, count in enumerate(frequencies)
                               if (pool & left).bit_count() % 2 and (pool & right).bit_count() % 2)
                    hit_both = n**draws - (n-d)**draws - (n-e)**draws + (n-d-e)**draws
                    assert 4 * hits == (1 << n) * hit_both
                    samplers += 1
    for n in range(2, 8):
        full = (1 << n) - 1
        for i in range(n):
            center = 1 << i
            others = full ^ center
            neighbors = others
            while neighbors:
                rest = others ^ neighbors
                for pool in range(full + 1):
                    apart = response(pool, (center, neighbors, rest))
                    joined = response(pool, (center | neighbors, rest))
                    detected = bool(pool & center) and (pool & neighbors).bit_count() % 2
                    assert (apart ^ joined) == detected
                    star_cases += 1
                neighbors = (neighbors - 1) & others
    print(f'{samplers:,} exact sampler probabilities and {star_cases:,} star comparisons verified.')


def check():
    cuts = schedules = 0
    rng = Random(9103)
    for n in range(2, 8):
        universe = (1 << n) - 1
        for residual in range(2, universe + 1, 2):  # Item 0 is the anchor.
            flip = (residual - 1) & residual
            while flip:
                rest = residual ^ flip
                for pool in range(1 << n):
                    all_same = response(pool, (universe ^ residual, residual))
                    split = response(pool, (universe ^ residual, rest, flip))
                    both_odd = (pool & flip).bit_count() % 2 and (pool & rest).bit_count() % 2
                    assert (all_same ^ split) == both_odd
                    cuts += 1
                flip = (flip - 1) & residual

        possible = [partition_masks(p) for p in partitions(n) if max(p) <= 2]
        anchors = [1 | (1 << i) for i in range(1, n)]
        for count in (0, 2, 5, 2 * n):
            pools = anchors + [rng.randrange(1 << n) for _ in range(count)]
            compatible = {}
            for groups in possible:
                record = tuple(response(q, groups) for q in pools)
                compatible.setdefault(record, []).append(frozenset(groups))
            for record, candidates in compatible.items():
                recovered = decode(n, dict(zip(pools, record)))
                assert recovered == (candidates[0] if len(candidates) == 1 else None)
                schedules += 1

    passes = misses = 0
    for n in (16, 48, 96):
        for cap in sorted({4, 8, n // 2, n}):
            pools = batch(n, cap, 16, rng)
            assert max(q.bit_count() for q in pools) <= cap
            for r in (0, 1, 2, 4, n // 2, n - 1):
                for _ in range(4):
                    labels = [0] * n
                    for i in rng.sample(range(1, n), r):
                        labels[i] = rng.choice((1, 2))
                    groups = partition_masks(labels)
                    recovered = decode(n, {q: response(q, groups) for q in pools})
                    if recovered is None:
                        misses += 1
                    else:
                        assert recovered == frozenset(g for g in groups if g)
                        passes += 1
    print(f'{cuts:,} cut/pool comparisons; {schedules:,} transcript fibers verified.')
    print(f'Fixed-seed capped batches: {passes} certified recoveries and {misses} inconclusive cases.')


if __name__ == '__main__':
    check()
    check_sampler_and_stars()
