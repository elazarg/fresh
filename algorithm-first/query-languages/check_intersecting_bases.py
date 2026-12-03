"""Exhaustive intersection certificates and parity-recovery checks for the two bases."""
from collections import Counter
from random import Random

from check_exact_appearances import EXTRA, exact_batch, tensor_columns
from check_partition_volume import decode, partition_masks, response
from check_partitions import partitions


def certify(base, cyclic=False):
    # A signature records the odd intersections with the nonsingleton columns.
    extras = EXTRA[base]
    full = (1 << base) - 1
    singleton = [sum(1 << j for j, pool in enumerate(extras) if pool >> i & 1)
                 for i in range(base)]
    signatures = [0] * (full + 1)
    weights = Counter()
    for mask in range(full + 1):
        if mask:
            bit = mask & -mask
            signatures[mask] = signatures[mask ^ bit] ^ singleton[bit.bit_length() - 1]
        weights[mask.bit_count() + signatures[mask].bit_count()] += 1

    # Overlapping messages already share a systematic coordinate. For every
    # disjoint pair the remaining signatures must share a 1. In the cyclic
    # case simultaneous rotation permutes the columns of the generator.
    seen = bytearray(full + 1)
    if cyclic:
        rotate = lambda word: ((word << 1) & full) | (word >> (base - 1))
        assert set(extras) == {rotate(col) for col in extras}
    cases = orbits = 0
    for left in range(1, full):
        if seen[left]:
            continue
        orbits += 1
        if cyclic:
            shift = left
            while not seen[shift]:
                seen[shift] = 1
                shift = rotate(shift)
        complement = full ^ left
        right = complement
        while right:
            assert signatures[left] & signatures[right]
            cases += 1
            right = (right - 1) & complement

    cols = tensor_columns(base, base)
    assert len(cols) == len(set(cols)) and all(v.bit_count() == base-1 for v in singleton)
    assert min(w for w in weights if w) == base
    if base == 6:
        assert weights == {0: 1, 6: 30, 8: 15, 10: 18}
    if cyclic:  # 19 is prime. Every nonconstant cyclic orbit has size 19.
        assert cases * base == 3**base - 2 * 2**base + 1
    print(f'Base {base}: {len(cols)} columns, minimum distance {base},'
          f' {orbits:,} first sets tested, {cases:,} disjoint pairs tested.')


def verify_batch(n, cap, base):
    pools = exact_batch(n, cap, base)
    assert len(set(pools)) == len(pools)
    assert all(2 <= p.bit_count() <= cap for p in pools)
    assert all(sum((p >> i) & 1 for p in pools) == n-1 for i in range(n))
    return pools


def check():
    certify(6)
    certify(19, cyclic=True)
    pools = verify_batch(7, 4, 6)
    records = {tuple(response(p, partition_masks(labels)) for p in pools)
               for labels in partitions(7) if max(labels) < 3}
    assert len(records) == 365
    print('365 distinct seven-item transcripts at cap 4.')
    rng = Random(12547)
    for base, size, width in [(6, 15, 4), (19, 76, 6)]:
        for power in (1, 2):
            n = base**power + 1
            pools = verify_batch(n, width**power, base)
            assert len(pools) == size**power
            assert max(p.bit_count() for p in pools) == width**power
            print(f'n={n}: {len(pools):,} queries, {n*(n-1):,} appearances, cap {width**power}.')
        for n in (base + 2, 2 * base + 3, base**2 + base + 2):
            for cap in (2, 2*width-1, 2*width, min(n, 2*width**2)):
                pools = verify_batch(n, cap, base)
                labels = [rng.randrange(3) for _ in range(n)]
                groups = partition_masks(labels)
                assert decode(n, {p: response(p, groups) for p in pools}) == frozenset(groups)
    print('24 additional capped mixed-block batches verified against the decoder.')


if __name__ == '__main__':
    check()
