"""Build zero-error confusability components without using their classification."""
from itertools import groupby, product


def runs(w):
    return [(a, sum(1 for _ in g)) for a, g in groupby(w)]


def verify(n, alphabet, minimum, radius, neighbors=False):
    words = [w for w in product(range(alphabet), repeat=n)
             if all(length >= minimum for _, length in runs(w))]
    indices = [tuple(j for j in range(n) if abs(i-j) <= radius
                     and (not neighbors or j != i)) for i in range(n)]
    windows = [[{w[j] for j in js} for js in indices] for w in words]
    parents = list(range(len(words)))

    def root(i):
        while i != parents[i]:
            parents[i] = parents[parents[i]]
            i = parents[i]
        return i

    for i, first in enumerate(windows):
        for j in range(i):
            if root(i) != root(j) and all(a & b for a, b in zip(first, windows[j])):
                parents[root(i)] = root(j)

    expected = {}
    for i, w in enumerate(words):
        labels = tuple(a for a, _ in runs(w))
        if neighbors and minimum == 1:
            key = (w[1], w[-2])
        elif n < 2*minimum or minimum > 2*radius:
            key = labels
        elif minimum > radius:
            key = (w[0], w[-1])
        else:
            key = ()
        expected.setdefault(key, set()).add(root(i))

        if minimum > 2*radius:
            stride = minimum-2*radius
            positions = range(0, n, stride)
            for observed in product(*(windows[i][j] for j in positions)):
                decoded = []
                last = -2*radius-1
                for pos, symbol in zip(positions, observed):
                    if pos-last > 2*radius and (not decoded or decoded[-1] != symbol):
                        decoded.append(symbol)
                        last = pos
                assert tuple(decoded) == labels
    assert all(len(group) == 1 for group in expected.values())
    assert len({root(i) for i in range(len(words))}) == len(expected)


if __name__ == '__main__':
    cases = 0
    for alphabet, last_n in [(2, 9), (3, 6)]:
        for n in range(3, last_n+1):
            for minimum in range(1, n+1):
                for radius, neighbors in [(1, False), (2, False), (1, True)]:
                    verify(n, alphabet, minimum, radius, neighbors)
                    cases += 1
    print(f"{cases} exact component partitions; all sampled decoder transcripts passed")
