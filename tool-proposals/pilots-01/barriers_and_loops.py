from collections import Counter
from itertools import combinations, permutations, product

P = list(permutations(range(3)))
identity = (0, 1, 2)
p = (1, 0, 2)
q = (2, 1, 0)
tie_sets = {(i, j): {identity} for i, j in combinations(range(3), 2)}
tie_sets.update({(0, 3): {identity, p}, (1, 3): {p, q}, (2, 3): {q, identity}})

support = {edge: {(i, match[i]) for match in matches for i in range(3)}
           for edge, matches in tie_sets.items()}
centered = {}
for edge, pairs in support.items():
    r = Counter(i for i, _ in pairs)
    c = Counter(j for _, j in pairs)
    centered[edge] = {(i, j): 9 * ((i, j) in pairs) - 3*r[i] - 3*c[j] + len(pairs)
                      for i, j in product(range(3), repeat=2)}
joint = {x: sum(centered[i, j][x[i], x[j]] for i, j in tie_sets)
         for x in product(range(3), repeat=4)}
base = 1 - min(joint.values())
for i, j in tie_sets:
    marg = Counter()
    for x, v in joint.items():
        marg[x[i], x[j]] += base + v
    values = {g: sum(marg[k, g[k]] for k in range(3)) for g in P}
    assert {g for g in values if values[g] == max(values.values())} == tie_sets[i, j]

def inv(g):
    return tuple(g.index(k) for k in range(3))

def comp(f, g):
    return tuple(f[g[k]] for k in range(3))

def choices(i, j):
    return tie_sets[i, j] if i < j else [inv(g) for g in tie_sets[j, i]]

cycles = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3),
          (0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)]
for cycle in cycles:
    reachable = {identity}
    for i, j in zip(cycle, cycle[1:] + cycle[:1]):
        reachable = {comp(g, a) for a in reachable for g in choices(i, j)}
    assert identity in reachable
assert not any(all(comp(inv(g[j]), g[i]) in allowed for (i, j), allowed in tie_sets.items())
               for g in ((identity,) + t for t in product(P, repeat=3)))
print(f'All seven local loop checks pass, no global optimum, {sum(base + v for v in joint.values())} objects.')

faces = []
for x, y in product(range(2), repeat=2):
    a, b, c, d = (x, y), (x+1, y), (x+1, y+1), (x, y+1)
    faces += [(a, b, c), (a, d, c)]
def edges(poly):
    return {tuple(sorted((a, b))) for a, b in zip(poly, poly[1:])}
boundaries = [edges(f + f[:1]) for f in faces]
edge_weights = dict(zip(sorted(set.union(*boundaries)),
                        (3, 11, 9, 4, 8, 9, 4, 12, 3, 7, 11, 7, 2, 7, 7, 4)))
initial = edges([(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)])
final = edges([(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (1, 0), (2, 0), (2, 1), (2, 2)])
energy = []
for mask in range(256):
    chain = initial.copy()
    for i, boundary in enumerate(boundaries):
        if mask >> i & 1:
            chain ^= boundary
    energy.append(sum(edge_weights[e] for e in chain))
    if chain == final:
        goal = mask
assert goal == 15

def possible(cap, once):
    queue = [0]
    seen = {0}
    for state in queue:
        for i in range(8):
            if once and (not goal >> i & 1 or state >> i & 1):
                continue
            new = state ^ (1 << i)
            if new not in seen and energy[new] <= cap:
                seen.add(new)
                queue.append(new)
    return goal in seen

assert energy[0] <= 47
assert not possible(47, False) and possible(48, False)
assert not possible(48, True) and possible(49, True)
witness = [4, 6, 5, 0, 1, 2, 3, 6, 5, 4]
state = 0
for i in witness:
    state ^= 1 << i
    assert energy[state] <= 48
assert state == goal
print('Route example has unrestricted peak 48 and once-only peak 49.')
