"""Exact check of an anchor seed, and a physical 516-mark realization."""
from itertools import combinations, permutations, product

from knot_minimum import verify_realization

SEED = {
    (0, 2): (0, 1, 2), (0, 3): (0, 1, 2), (0, 4): (0, 1, 2),
    (0, 5): (0, 1, 2), (1, 2): (0, 1, 2), (1, 3): (0, 1, 2),
    (1, 4): (0, 2, 1), (1, 5): (1, 2, 0), (2, 4): (0, 1, 2),
    (2, 5): (2, 1, 0), (3, 4): (1, 0, 2), (3, 5): (0, 2, 1),
}
ANCHOR_MIDDLES = (0, 0, 2, 2, 1, 2)


def check_seed():
    states = list(product(range(3), repeat=6))
    perms = list(permutations(range(3)))
    tables = {
        ((a, b), perm): sum(
            1 << i for i, t in enumerate(states) if t[b] != perm[t[a]]
        )
        for a, b in SEED for perm in perms
    }
    full = (1 << len(states)) - 1
    solutions = full
    for edge, perm in SEED.items():
        solutions &= tables[edge, perm]
    assert solutions == 1 << states.index(ANCHOR_MIDDLES)
    tree = ((0, 2), (0, 3), (0, 4), (0, 5), (1, 2))
    rest = tuple(e for e in SEED if e not in tree)
    fixed = [tables[edge, perms[0]] for edge in tree]
    for choices in product(perms, repeat=len(rest)):
        masks = fixed + [tables[edge, perm] for edge, perm in zip(rest, choices)]
        prefixes = [full]
        for mask in masks:
            prefixes.append(prefixes[-1] & mask)
        if prefixes[-1].bit_count() == 1:
            suffix = full
            for i in reversed(range(len(masks))):
                assert (prefixes[i] & suffix).bit_count() > 1
                suffix &= masks[i]


def host_and_crossings():
    target_rows = (-5, -2, -4, -3, -1)
    target_columns = (-5, -3, -2, -4, -1)
    host, grid = [], []
    for row in range(5):
        for k, col in enumerate((row, (row + 2) % 5)):
            x, y = col + 1, row + 1
            xx, yy = target_columns[col], target_rows[row]
            low, high = 10 - 2 * row, 20 + 2 * col
            sign = (-1)**k
            grid.append((x, y))
            host.extend([
                (x, y, low, sign), (x, y, high, -sign),
                (x, yy, low, -sign), (x, yy, 5, sign),
                (xx, y, high, sign), (xx, y, 25, -sign),
            ])
    crossings = []
    for x, y in product(range(1, 6), repeat=2):
        left, right = sorted(i for i, j in grid if j == y)
        down, up = sorted(j for i, j in grid if i == x)
        if left < x < right and down < y < up:
            crossings.append((x, y, 12 - 2*y, 18 + 2*x))
    return host, crossings


def perm_sending(source, target):
    return next(p for p in permutations(range(3)) if p[source] == target)


def build(public, host):
    triples = {}
    axes = {}
    for axis in range(3):
        for index in range(3):
            vertex = 2*axis + index if index < 2 else 6 + axis
            mid = ANCHOR_MIDDLES[vertex] if index < 2 else 0
            pos = [31 + 3*index, 32 + 3*index, 33 + 3*index]
            pos[1], pos[mid] = pos[mid], pos[1]
            triples[vertex] = tuple(pos)
            axes[vertex] = axis
    edges = [(a, b, perm) for (a, b), perm in SEED.items()]
    for axis in range(3):
        other = (axis + 1) % 3
        for j in range(2):
            anchor = 2*other + j
            edges.append((anchor, 6 + axis, perm_sending(ANCHOR_MIDDLES[anchor], j+1)))
    for axis, levels in enumerate(public):
        for i in range(len(levels)-2):
            vertex = (axis, i)
            triples[vertex] = levels[i:i+3]
            axes[vertex] = axis
            for shift, excluded in [(1, 0), (2, 2)]:
                other = (axis + shift) % 3
                index = i % 3
                anchor = 2*other + index if index < 2 else 6 + other
                mid = ANCHOR_MIDDLES[anchor] if anchor < 6 else 0
                edges.append((vertex, anchor, perm_sending(excluded, mid)))

    support = list(host)
    for number, (a, b, perm) in enumerate(edges):
        x, y = axes[a], axes[b]
        assert x != y
        z = 3 - x - y
        for side in range(2):
            for i, j in product(range(3), repeat=2):
                if j == perm[i]:
                    continue
                point = [0, 0, 0]
                point[x], point[y], point[z] = triples[a][i], triples[b][j], 41 + 3*number + side
                sign = 1 if (perm.index(j) - i) % 3 == 1 else -1
                support.append((*point, sign * (-1)**side))
    return len(edges), support


if __name__ == "__main__":
    check_seed()
    host, crossings = host_and_crossings()
    assert crossings == [(2, 4, 4, 22), (3, 2, 8, 24), (4, 3, 6, 26)]
    public = (tuple(range(1, 6)), tuple(range(1, 6)),
              tuple(sorted({h for _, _, low, high in crossings for h in (low, high)})))
    count, support = build(public, host)
    assert (count, len(support)) == (38, 516)
    assert len(verify_realization(support)) == 774
    print("Verified unique 12-prism seed, six-slot lower bound, and 516 marks / 774 segments.")
