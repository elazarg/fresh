from collections import deque
from itertools import product


def inverse(rotation):
    return tuple(next((i+1 if v > 0 else -i-1)
                      for i, v in enumerate(rotation) if abs(v) == j)
                 for j in (1, 2, 3))


def compose(left, right):
    return tuple(left[abs(j)-1] if j > 0 else -left[abs(j)-1] for j in right)


def loop_group(cells, base):
    east = (-3, 2, 1)
    north = (1, -3, 2)
    steps = {(1,0): east, (0,1): north, (-1,0): inverse(east), (0,-1): inverse(north)}
    start = (base, (1,2,3))
    reach = {start}
    queue = deque([start])
    while queue:
        (x, y), rotation = queue.popleft()
        for (u, v), roll in steps.items():
            p = (x+u, y+v)
            state = p, compose(roll, rotation)
            if p in cells and state not in reach:
                reach.add(state)
                queue.append(state)
    return {rotation for p, rotation in reach if p == base}


def ring(x1, x2, y1, y2):
    return {(x,y) for x, y in product(range(x1,x2+1), range(y1,y2+1))
            if x in (x1,x2) or y in (y1,y2)}


def check_cubes():
    wide = ring(0,2,0,3)
    adjoining = wide | ring(2,5,0,2)
    assert len(adjoining) == 17
    for cells, base, size in [
        ({(0,0)}, (0,0), 1),
        (set(product(range(2), range(2))), (0,0), 3),
        (set(product(range(3), range(2))), (0,0), 12),
        (wide, (0,0), 2),
        (adjoining, (2,0), 4),
    ]:
        loop = loop_group(cells, base)
        assert len(loop) == size
        if size == 4:
            assert all(compose(r, r) == (1,2,3) for r in loop)
    print("All five cube subgroup specimens verified")


def check_tiles():
    tile = ["aabbcc", "dddeef", "gghhif", "jjjkil", "mnnkol", "mpppol"]
    tiled = {(r+6*a,c+6*b): (tile[r][c],a,b)
             for r,c,a,b in product(range(6),range(6),range(2),range(2))}
    footprints = {}
    for point, badge in tiled.items():
        footprints.setdefault(badge, []).append(point)
    for r,c,w,h in product(range(6),range(6),(2,3),(2,3)):
        for horizontal in (True,False):
            slices = [[(y,x) for x in range(c,c+w)] for y in range(r,r+h)] if horizontal else [
                      [(y,x) for y in range(r,r+h)] for x in range(c,c+w)]
            assert not all(part == footprints[tiled[part[0]]] for part in slices)
    print("Splice witness verified across both periodic seams")


def barbell(m, n, length):
    neighbors = [set() for _ in range(m+n+length-1)]
    left, right = list(range(m)), list(range(m,m+n))
    neck = [0] + list(range(m+n,len(neighbors))) + [m]
    for chain, cycle in ((left,True), (right,True), (neck,False)):
        pairs = list(zip(chain, chain[1:]))
        if cycle:
            pairs.append((chain[-1], chain[0]))
        for u,v in pairs:
            neighbors[u].add(v)
            neighbors[v].add(u)
    return neighbors, neck[0:2]


def constrained_girth(neighbors, fixed_edge):
    u,v = fixed_edge
    best = None
    for bits in range(1 << len(neighbors)):
        if (bits >> u ^ bits >> v) & 1 == 0:
            continue
        initial = u, bits
        after_bridge = v, bits ^ (1 << u)
        queue = deque([(after_bridge, 1)])
        seen = {after_bridge}
        while queue:
            (p,x), distance = queue.popleft()
            if (p,x) == initial:
                best = distance
                break
            if best is not None and distance + 1 >= best:
                continue
            for q in neighbors[p]:
                if (x >> p ^ x >> q) & 1:
                    target = q, x ^ (1 << p)
                    if target not in seen:
                        seen.add(target)
                        queue.append((target, distance+1))
    return best


def check_bridges():
    for m,n,l in [(3,3,1),(3,3,2),(3,3,3),(3,5,1),(3,5,2),(5,5,1)]:
        G, bridge = barbell(m,n,l)
        optimum = constrained_girth(G, bridge)
        shuttle = 2 * (m + n + 2*l)
        print(f"Barbell cycles {m},{n} / neck {l}: optimum {optimum}, shuttle {shuttle}")
        assert optimum == shuttle


if __name__ == "__main__":
    check_cubes()
    check_tiles()
    check_bridges()
