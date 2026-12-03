from itertools import combinations, product
from verify import intervals, character_table, weight

p = 3
field = character_table(p)
for m in range(2, 11):
    rows = [(0,) + values + (1,) for values in product(range(p), repeat=m-1)]
    trees = intervals(0, m)
    edge_bits = {}
    for i, j in combinations(range(m+1), 2):
        if j - i == 1 or (i == 0 and j == m):
            continue
        bits = bytearray((len(rows) + 7) // 8)
        for index, values in enumerate(rows):
            if values[i] != values[j]:
                bits[index // 8] |= 1 << (index % 8)
        edge_bits[i, j] = int.from_bytes(bits, "little")
    support = {}
    collisions = []
    for ti, tree in enumerate(trees):
        vector = (1 << len(rows)) - 1
        for edge in tree - {(0, m)}:
            vector &= edge_bits[edge]
        if vector in support:
            collisions.append((ti, support[vector]))
        else:
            support[vector] = ti
    equal = [
        (i, j) for i,j in collisions
        if tuple(weight(field, trees[i], r) for r in rows)
        == tuple(weight(field, trees[j], r) for r in rows)
    ]
    print(m, len(collisions), len(equal), equal[:4])
    if m <= 9:
        assert not collisions
    else:
        assert len(collisions) == len(equal) == 4

A = (0,2,4,6,8,10)
C = frozenset(zip(A,A[1:])) | {(0,10)}
X = C | {(0,4),(0,8),(4,8)}
Y = C | {(2,6),(2,10),(6,10)}
assert X != Y and X in trees and Y in trees
assert all(weight(field, X, r) == weight(field, Y, r) for r in rows)
print("hexagon candidate verified")

C = {(0,8),(1,3),(3,5),(6,8)}
extras = [
    {(1,5),(1,8),(5,8)}, {(1,6),(1,8),(3,6)},
    {(0,3),(0,5),(5,8)}, {(0,3),(0,6),(3,6)},
]
trees = [C | diagonal for diagonal in extras]
assert all(tree in intervals(0,8) for tree in trees)
assert all(sum(sign * weight(field, tree, (0,) + r + (1,))
               for sign, tree in zip((1,1,-1,-1),trees)) == 0
           for r in product(range(p), repeat=7))
print("arity-eight identity verified")

reflected = [{(8 - j, 8 - i) for i, j in tree} for tree in trees]
assert all(tree in intervals(0,8) for tree in reflected)
assert set(map(frozenset,trees)).isdisjoint(map(frozenset,reflected))
assert all(sum(sign * weight(field, tree, (0,) + r + (1,))
               for sign, tree in zip((1,1,-1,-1),reflected)) == 0
           for r in product(range(p), repeat=7))
print("independent reflected arity-eight identity verified")
