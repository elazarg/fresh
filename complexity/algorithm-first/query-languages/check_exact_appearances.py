"""Construct universal parity batches at the exact minimum total appearances."""
from functools import cache
from itertools import combinations

from check_partition_volume import decode, partition_masks, response
from check_partitions import partitions


def mask_of(items):
    return sum(1 << i for i in items)


# Supports are zero-based. The six-item supports are supplied in the review.
SIX = ((0, 3, 4, 5), (0, 1, 3), (1, 2, 4), (0, 2, 4, 5),
       (3, 4, 5), (1, 5), (0, 1, 2, 3), (1, 2, 3, 4), (0, 2, 5))
CYCLIC = ((0, 1, 2, 8, 9, 12), (0, 3, 4, 5, 8, 12),
          (0, 3, 7, 10, 14, 15))
EXTRA = {
    2: (3,),
    6: tuple(map(mask_of, SIX)),
    # Nonsingleton columns of the rebased Chubenko–Kurz generator, in paper order.
    10: (23, 59, 843, 173, 467, 803, 573, 269, 581, 202, 114, 412, 212,
         868, 808, 670, 674, 496, 960),
    19: tuple(mask_of((i + shift) % 19 for i in support)
              for support in CYCLIC for shift in range(19)),
}


@cache
def tensor_columns(size, base):
    """Supports of the columns of the systematic tensor generator."""
    if size == 1:
        return (1,)
    inner_size = size // base
    inner = tensor_columns(inner_size, base)
    outer = tuple(1 << i for i in range(base)) + EXTRA[base]
    columns = []
    for mask in outer:
        offsets = [i * inner_size for i in range(base) if mask >> i & 1]
        columns.extend(sum(col << offset for offset in offsets) for col in inner)
    return tuple(columns)


def faces(size):
    """All nonempty faces of the binary cube on labels 0 through size - 1."""
    return tensor_columns(size, 2)


def exact_batch(n, cap, base=2):
    if not 2 <= cap <= n:
        raise ValueError("Require 2 <= cap <= n.")
    residual = n - 1
    pools = [1 | (1 << i) for i in range(1, n)]
    width = max(col.bit_count() for col in EXTRA[base])
    sizes = [1]
    max_width = 1
    while sizes[-1] * base <= residual and max_width * width <= cap:
        sizes.append(sizes[-1] * base)
        max_width *= width
    if sizes[-1] == residual:
        return pools + [col << 1 for col in tensor_columns(residual, base)
                        if col.bit_count() > 1]
    if 2 * max_width > cap:
        sizes.pop()

    blocks = []
    start = 1
    for size in reversed(sizes):
        while start + size <= n:
            blocks.append((start, size))
            start += size
    for start, size in blocks:
        pools.extend(col << start for col in tensor_columns(size, base) if col.bit_count() > 1)
    for (left, large), (right, small) in combinations(blocks, 2):
        for tile in range(left, left + large, small):
            pools.extend((col << tile) | (col << right) for col in tensor_columns(small, base))
    return pools


def check():
    batches = to_decode = 0
    for n in range(2, 65):
        for cap in range(2, n + 1):
            pools = exact_batch(n, cap)
            assert len(pools) == len(set(pools))
            assert all(2 <= pool.bit_count() <= cap for pool in pools)
            assert all(sum((pool >> i) & 1 for pool in pools) == n - 1
                       for i in range(n))
            batches += 1
            if n <= 9:
                for labels in partitions(n):
                    if max(labels) >= 3:
                        continue
                    groups = partition_masks(labels)
                    recovered = decode(n, {s: response(s, groups) for s in pools})
                    assert recovered == frozenset(groups)
                    to_decode += 1
    print(f'{batches:,} batches checked for size, distinct pools, and per-item load.')
    print(f'{to_decode:,} reconstructions across every partition into at most three groups'
          ' and every cap through n=9.')
    for n in (65, 257):
        pools = exact_batch(n, n)
        volume = sum(s.bit_count() for s in pools)
        assert volume == n * (n - 1)
        print(f'n={n}: {len(pools):,} queries and {volume:,} appearances.')


if __name__ == '__main__':
    check()
