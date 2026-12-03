from collections import Counter
from itertools import combinations


def step(marked):
    counts = Counter(
        (a + b) // 2 for a, b in combinations(marked, 2) if (a + b) % 2 == 0
    )
    additions = {x for x, count in counts.items() if count == 1} - marked
    return marked | additions, counts


def terminal(seeds):
    marked = set(seeds)
    while True:
        next_marked, counts = step(marked)
        if next_marked == marked:
            return marked, counts
        marked = next_marked


def runs(marked, end):
    left = right = current = longest = 0
    while left in marked:
        left += 1
    while end - right in marked:
        right += 1
    for x in range(end + 1):
        current = current + 1 if x in marked else 0
        longest = max(longest, current)
    return left, right, longest


def protected_gaps(marked, counts):
    ordered = sorted(marked)
    for before, after in zip(ordered, ordered[1:]):
        if after == before + 1 or any(
            counts[x] < 2 for x in range(before + 1, after)
        ):
            continue
        left, right = before, after
        while left - 1 in marked:
            left -= 1
        while right + 1 in marked:
            right += 1
        yield before + 1, after - 1, before - left + 1, right - after + 1


def check_triples(limit):
    best = [0] * 4
    witnesses = [None] * 4
    for end in range(2, limit + 1):
        for middle in range(1, end):
            seeds = (0, middle, end)
            marked, counts = terminal(seeds)
            left, right, longest = runs(marked, end)
            for i, score in enumerate((longest, min(left, right))):
                if score > best[i]:
                    best[i], witnesses[i] = score, seeds
            for lo, hi, left, right in protected_gaps(marked, counts):
                length = hi - lo + 1
                for i, score in enumerate((length, min(length, left, right)), 2):
                    if score > best[i]:
                        best[i], witnesses[i] = score, (seeds, lo, hi, left, right)
    for name, score, witness in zip(
        ('run', 'both endpoint runs', 'protected gap', 'joint'), best, witnesses
    ):
        print(name, score, witness)


def check_dyadic():
    for exponent in range(1, 13):
        end = 2**exponent
        marked, _ = terminal((0, end))
        even = {x for x in marked if x % 2 == 0}
        odd = marked - even
        sums = {a + b for a in even for b in odd}
        print(exponent, runs(marked, end), len(sums) == end)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=256)
    parser.add_argument("--dyadic", action="store_true")
    args = parser.parse_args()
    if args.dyadic:
        check_dyadic()
    else:
        check_triples(args.limit)
