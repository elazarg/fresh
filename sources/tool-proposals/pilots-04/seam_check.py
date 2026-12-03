#!/usr/bin/env python3
"""Compare the height formula and witness stitches with exhaustive search."""

import argparse
from collections import Counter, defaultdict, deque
from functools import lru_cache
from itertools import combinations


def arc_mask(start, length, size):
    return sum(1 << ((start + offset) % size) for offset in range(length))


def clean_mask(stitch, size):
    marked = 0
    for left, right in stitch:
        distance = (right - left) % size
        if 2 * distance == size:
            return 0
        if 2 * distance < size:
            marked |= arc_mask(left, distance, size)
        else:
            marked |= arc_mask(right, size - distance, size)
    return ((1 << size) - 1) ^ marked


@lru_cache(maxsize=None)
def matchings(word):
    if not word:
        return ((),)
    found = []
    for partner in range(1, len(word), 2):
        if word[0] == word[partner]:
            continue
        for inside in matchings(word[1:partner]):
            for outside in matchings(word[partner + 1:]):
                found.append(
                    ((0, partner),)
                    + tuple((a + 1, b + 1) for a, b in inside)
                    + tuple((a + partner + 1, b + partner + 1) for a, b in outside)
                )
    return tuple(found)


def exact_cover(masks, full):
    union = 0
    for mask in masks:
        union |= mask
    if union != full:
        return None
    queue = deque([(0, 0)])
    visited = {0}
    while queue:
        covered, count = queue.popleft()
        if covered == full:
            return count
        missing = full ^ covered
        first_missing = missing & -missing
        for mask in masks:
            if not mask & first_missing:
                continue
            new = covered | mask
            if new not in visited:
                visited.add(new)
                queue.append((new, count + 1))
    raise AssertionError("cover exists but search exhausted")


def height_groups(word):
    height = 0
    groups = defaultdict(list)
    for vertex, sign in enumerate(word):
        height += 1 if sign == "+" else -1
        groups[height].append(vertex)
    return groups


def witness(word, gaps):
    size = len(word)
    stitch = []
    for first, last in zip(gaps, gaps[1:] + [gaps[0] + size]):
        if 2 * (last - first) > size:
            return None
        stack = []
        opening = word[(first + 1) % size]
        for index in range(first + 1, last + 1):
            vertex = index % size
            if word[vertex] == opening:
                stack.append(vertex)
            else:
                stitch.append((stack.pop(), vertex))
        assert not stack
    return stitch


def validate_witness(word, stitch, gaps):
    size = len(word)
    assert sorted(vertex for pair in stitch for vertex in pair) == list(range(size))
    pairs = [sorted(pair) for pair in stitch]
    for left, right in pairs:
        assert word[left] != word[right]
    for (a, b), (c, d) in combinations(pairs, 2):
        assert not (a < c < b < d or c < a < d < b)
    assert clean_mask(stitch, size) == sum(1 << gap for gap in gaps)


def verify(word):
    groups = height_groups(word)
    masks = {clean_mask(stitch, len(word)) for stitch in matchings(word)}
    expected_union = 0
    group_masks = [sum(1 << gap for gap in gaps) for gaps in groups.values()]
    for mask in masks:
        assert any(mask & group_mask == mask for group_mask in group_masks)
    for gaps in groups.values():
        stitch = witness(word, gaps)
        if stitch is not None:
            validate_witness(word, stitch, gaps)
            expected_union |= clean_mask(stitch, len(word))
    actual_union = 0
    for mask in masks:
        actual_union |= mask
    assert actual_union == expected_union
    full = (1 << len(word)) - 1
    predicted = len(groups) if expected_union == full else None
    assert exact_cover(masks, full) == predicted
    return predicted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=7)
    parser.add_argument("--max-family-k", type=int, default=100)
    args = parser.parse_args()
    for n in range(1, args.max_n + 1):
        counts = Counter()
        for pluses in combinations(range(2 * n), n):
            letters = ["-"] * (2 * n)
            for vertex in pluses:
                letters[vertex] = "+"
            counts[verify("".join(letters))] += 1
        matchings.cache_clear()
        print(f"n={n}: finite={dict(sorted((k, v) for k, v in counts.items() if k is not None))}"
              f", infinite={counts[None]}", flush=True)
    for k in range(1, args.max_family_k + 1):
        word = ("+" * k + "-" * k) * 2
        groups = height_groups(word)
        assert len(groups) == k + 1
        for gaps in groups.values():
            stitch = witness(word, gaps)
            assert stitch is not None
            validate_witness(word, stitch, gaps)
    print(f"Validated explicit witnesses for k=1 through {args.max_family_k}.")


if __name__ == "__main__":
    main()
