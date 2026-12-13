"""Exhaustive intersection certificates and parity-recovery checks."""
from collections import Counter
from random import Random

from check_exact_appearances import EXTRA, exact_batch, tensor_columns
from check_partition_volume import decode, partition_masks, response
from check_partitions import partitions


def check_published_rows():
    # Chubenko and Kurz, arXiv:2312.00885v3, first generator on page 17.
    rows = (
        '11111111100000000001000000000', '01110000011111111000100000000',
        '11101100011100000100010000000', '10010011100011100100001000000',
        '01110011010010010100000100000', '11001010001011001100000010000',
        '11011100110110100010000001000', '00000101111011010010000000100',
        '11100010110010101110000000010', '00101000001110011110000000001',
    )
    masks = (1, 4, 8, 16, 32, 38, 288, 356, 416, 772)
    columns = []
    for bits in zip(*rows, strict=True):
        old = sum(int(bit) << i for i, bit in enumerate(bits))
        columns.append(sum(((old & mask).bit_count() % 2) << j
                           for j, mask in enumerate(masks)))
    assert sorted(col for col in columns if col.bit_count() == 1) == [1 << i for i in range(10)]
    assert tuple(col for col in columns if col.bit_count() > 1) == EXTRA[10]
    assert Counter(col.bit_count() for col in columns) == {1: 10, 4: 9, 5: 6, 6: 4}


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
    check_published_rows()
    certify(6)
    certify(10)
    certify(19, cyclic=True)
    for n, cap, base, count in [(7, 4, 6, 365), (11, 6, 10, 29525)]:
        pools = verify_batch(n, cap, base)
        records = set()
        for labels in partitions(n):
            if max(labels) < 3:
                groups = partition_masks(labels)
                record = sum(response(p, groups) << i for i, p in enumerate(pools))
                assert record not in records
                records.add(record)
        assert len(records) == count
        print(f'{count:,} distinct {n}-item transcripts at cap {cap}.')
    rng = Random(12547)
    for base, size, width in [(6, 15, 4), (10, 29, 6), (19, 76, 6)]:
        for power in (1, 2):
            n = base**power + 1
            pools = verify_batch(n, width**power, base)
            assert len(pools) == size**power
            assert max(p.bit_count() for p in pools) == width**power
            groups = partition_masks([rng.randrange(3) for _ in range(n)])
            assert decode(n, {p: response(p, groups) for p in pools}) == frozenset(groups)
            print(f'n={n}: {len(pools):,} queries, {n*(n-1):,} appearances, cap {width**power}.')
        for n in (base + 2, 2 * base + 3, base**2 + base + 2):
            for cap in (2, 2*width-1, 2*width, min(n, 2*width**2)):
                pools = verify_batch(n, cap, base)
                labels = [rng.randrange(3) for _ in range(n)]
                groups = partition_masks(labels)
                assert decode(n, {p: response(p, groups) for p in pools}) == frozenset(groups)
    print('36 additional capped mixed-block batches verified against the decoder.')


if __name__ == '__main__':
    check()
