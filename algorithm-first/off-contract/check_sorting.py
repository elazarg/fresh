"""Small full tournament census and explicit odd-period families."""
from itertools import combinations


def insertion(word, wins):
    out = []
    for x in word:
        i = len(out)
        while i and wins(x, out[i-1]):
            i -= 1
        out.insert(i, x)
    return tuple(out)


def quick(word, wins):
    if len(word) < 2:
        return word
    p = word[0]
    return (quick(tuple(x for x in word[1:] if wins(x, p)), wins) + (p,)
            + quick(tuple(x for x in word[1:] if wins(p, x)), wins))


def merge_sort(word, wins):
    if len(word) < 2:
        return word
    k = len(word) // 2
    left = merge_sort(word[:k], wins)
    right = merge_sort(word[k:], wins)
    i = j = 0
    merged = []
    while i < len(left) and j < len(right):
        if wins(left[i], right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return tuple(merged) + left[i:] + right[j:]


def merge_fixed(word, wins):
    if len(word) < 2:
        return True
    k = len(word) // 2
    return (all(wins(x, word[k]) for x in word[:k])
            and merge_fixed(word[:k], wins) and merge_fixed(word[k:], wins))


def check_tournaments():
    # Relabel each proposed input so its order is 0,...,n-1.
    for n in range(1, 7):
        word = tuple(range(n))
        pairs = tuple(combinations(word, 2))
        for mask in range(1 << len(pairs)):
            edges = {p if mask >> i & 1 else p[::-1] for i, p in enumerate(pairs)}
            def wins(a, b):
                return (a, b) in edges
            fixed = (all(wins(a, b) for a, b in zip(word, word[1:])), merge_fixed(word, wins),
                     all(wins(a, b) for a, b in pairs))
            for algorithm, expect in zip((insertion, merge_sort, quick), fixed):
                out = algorithm(word, wins)
                assert (out == word) == expect
                assert all(wins(a, b) for a, b in zip(out, out[1:]))
    print("All tournament/input types through six vertices: path and fixed-point tests pass")


def check_cycles():
    for m in range(1, 21):
        n = 2*m + 1
        def circular(a, b):
            return b == n or (a != n and 0 < (b-a) % n <= m)
        for sort, tail in ((quick, ()), (merge_sort, (n,))):
            first = tuple(range(n)) + tail
            word = first
            for t in range(1, n+1):
                word = sort(word, circular)
                assert (word == first) == (t == n)
    print("First-pivot quicksort and floor-split mergesort: all odd periods from 3 through 41")
    for sort, mask, start, period in (
        (merge_sort, 20772, (3, 4, 1, 5, 2, 0), 4),
        (quick, 36618121876, (5, 2, 1, 7, 0, 3, 8, 6, 4), 8),
    ):
        pairs = combinations(range(len(start)), 2)
        edges = {p if mask >> i & 1 else p[::-1] for i, p in enumerate(pairs)}
        word = start
        for t in range(1, period+1):
            word = sort(word, lambda a, b: (a, b) in edges)
            assert (word == start) == (t == period)
    print("Even cycles verified: period four for mergesort, eight for quicksort")


if __name__ == "__main__":
    check_tournaments()
    check_cycles()
