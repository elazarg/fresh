from fractions import Fraction
from functools import lru_cache


def rgs(n):
    if n == 0:
        yield ()
    else:
        for tail in rgs(n - 1):
            for next_item in range(max(tail, default=-1) + 2):
                yield tail + (next_item,)


def relabel(word):
    labels = {}
    return tuple(labels.setdefault(value, len(labels)) for value in word)


@lru_cache(None)
def canonical(word):
    return min(relabel(word[i:] + word[:i]) for i in range(len(word)))


def waits(word):
    n = len(word)
    return tuple(next(step for step in range(1, n + 1) if word[(i + step) % n] == value)
                 for i, value in enumerate(word))


def cycles(n):
    unseen = {canonical(word) for word in rgs(n)}
    total = len(unseen)
    longest = ()
    while unseen:
        word = unseen.pop()
        route, seen = [], {}
        while word not in seen:
            route.append(word)
            seen[word] = len(route) - 1
            following = canonical(waits(word))
            if following not in unseen and following not in seen:
                break
            unseen.discard(following)
            word = following
        else:
            cycle = route[seen[word]:]
            if len(cycle) > len(longest):
                longest = cycle
    return total, longest


def projected_product(partitions):
    dimension = len(partitions[0])
    matrix = [[int(i == j) for j in range(dimension)] for i in range(dimension)]
    for previous, current in zip(partitions, partitions[1:]):
        overlap = [[Fraction(len(set(new) & set(old)), len(new)) for old in previous]
                   for new in current]
        matrix = [[sum(a * b for a, b in zip(row, column))
                   for column in zip(*matrix)] for row in overlap]
    return matrix


def projection_examples():
    six = [("01", "23", "45"), ("02", "14", "35"), ("03", "15", "24"),
           ("04", "13", "25"), ("01", "23", "45")]
    assert projected_product(six) == [[Fraction(x, 16) for x in row]
                                       for row in ((5, 6, 5), (5, 5, 6), (6, 5, 5))]
    points = [(x, j) for x in range(3) for j in range(4)]
    twelve = [[{(x, j) for x, j in points if (x + t * (j == 0)) % 3 == label}
               for label in range(3)] for t in range(4)]
    exact = ((28, 9, 27), (27, 28, 9), (9, 27, 28))
    assert projected_product(twelve) == [[Fraction(x, 64) for x in row] for row in exact]


if __name__ == "__main__":
    projection_examples()
    for n in range(1, 10):
        total, longest = cycles(n)
        print(n, total, len(longest), longest if len(longest) > 1 else "", flush=True)
