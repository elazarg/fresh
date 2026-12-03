from functools import cache
from itertools import product

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def move(p, d):
    return p[0] + d[0], p[1] + d[1]


def component(points, start):
    visited = {start}
    pending = [start]
    while pending:
        p = pending.pop()
        for d in DIRS:
            q = move(p, d)
            if q in points and q not in visited:
                visited.add(q)
                pending.append(q)
    return visited


def connected(points):
    return bool(points) and len(component(points, next(iter(points)))) == len(points)


def hole_free(points):
    x, y = zip(*points)
    background = set(product(range(min(x)-1, max(x)+2),
                             range(min(y)-1, max(y)+2))) - points
    return connected(background)


def normalize(points):
    x, y = zip(*points)
    return frozenset((a-min(x), b-min(y)) for a, b in points)


def polyomino():
    shapes = {frozenset({(0, 0)})}
    for n in range(1, 11):
        survivors = [p for p in shapes if hole_free(p) and
                     all(connected(p ^ {move(q, d) for q in p}) for d in DIRS[::2])]
        print(n, len(shapes), len(survivors), flush=True)
        if n > 1 and survivors:
            print(sorted(survivors[0]))
            return
        if n == 10:
            return
        shapes = {normalize(p | {move(q, d)}) for p in shapes for q in p
                  for d in DIRS if move(q, d) not in p}


@cache
def ends(word):
    following = [word[:i] + word[i+3:] for i in range(len(word)-2)
                 if len(set(word[i:i+3])) == 3]
    if not following:
        return frozenset({len(word)})
    return frozenset().union(*(ends(child) for child in following))


if __name__ == '__main__':
    print('erasure seed', ends('AABBCACBC'))
    for m in range(2, 16):
        word = 'A'*m + 'BBCA' + 'CB'*(m-1) + 'C'
        assert ends(word) == {0, 3*m}
    print('erasure family passed for m=2..15')
    n = 36
    a = {12*i+3*j for i in range(3) for j in range(2)}
    b = {18*i+3*j for i in range(2) for j in range(2)}
    e = a | {x+1 for x in b}
    f = a | {x+4 for x in b}
    deck = lambda s: [sum((x+d)%n in s and (x+h)%n in s for x in s)
                      for d, h in product(range(n), repeat=2)]
    assert deck(e) == deck(f)
    assert not any({(sign*x+t)%n for x in e} == f
                   for sign, t in product((-1, 1), range(n)))
    print('full 3-deck collision in Z/36', sorted(e), sorted(f))
    patch = {(0, 0), (1, 0), (2, 0), (0, 1), (2, 1)}
    assert hole_free(patch) and connected(patch ^ {move(q, (1, 0)) for q in patch})
    polyomino()
