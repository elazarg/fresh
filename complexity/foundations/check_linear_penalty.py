"""FC68/70. Compare against metric spanning trees and replay the block walks."""
from itertools import combinations
from random import Random

from check_feedback_search import span


def kernels(n):
    # Canonical row bases with distinct leading pivots.
    for k in range(n+1):
        for pivots in combinations(range(n), k):
            free = [(i, j) for i, p in enumerate(pivots)
                    for j in range(p+1, n) if j not in pivots]
            for bits in range(1 << len(free)):
                rows = [1 << p for p in pivots]
                for h, (i, j) in enumerate(free):
                    if bits >> h & 1:
                        rows[i] ^= 1 << j
                yield span(rows)


def metric_tree(vertices):
    # Prim on the complete Hamming graph. Every first-visit order costs at least this.
    todo = {v: (v ^ vertices[0]).bit_count() for v in vertices[1:]}
    total = 0
    while todo:
        w = min(todo, key=todo.get)
        total += todo.pop(w)
        for x in todo:
            todo[x] = min(todo[x], (x ^ w).bit_count())
    return total


def gray_cost(subspace):
    seen = {0}
    total = 0
    for x in sorted(subspace, key=int.bit_count):
        if x not in seen:
            seen |= {y ^ x for y in seen}
            total += x.bit_count() * (len(subspace)//len(seen))
    assert len(seen) == len(subspace)
    return total


def quotient(n, kernel):
    blocks = []
    space = set(kernel)
    for x in range(1 << n):
        if x not in space:
            blocks.append(x)
            space |= {y ^ x for y in space}
    return [[x ^ y for y in kernel] for x in span(blocks)]


def linear(fibers, t):
    spaces = set()
    for rows in combinations(range(1, len(fibers)), t):
        group = frozenset(span(rows))
        if len(group) == 1 << t:
            spaces.add(group)
    return min(gray_cost([x for a in group for x in fibers[a]]) for group in spaces)


def check_four():
    total = cells = 0
    for n in range(2, 7):
        for kernel in kernels(n):
            m = len(kernel)
            if m == 1 or 4*m > 1 << n:
                continue
            total += 1
            fibers = quotient(n, kernel)
            best = linear(fibers, 2)
            for a, b, c in combinations(range(1, len(fibers)), 3):
                # Pick the translate with the least sorted list.
                if min(a ^ b, b ^ c, a ^ c) < a:
                    continue
                group = (0, a, b, c)
                if any(tuple(sorted(i ^ j for i in group)) < group for j in group):
                    continue
                cells += 1
                bound = metric_tree(fibers[0]+fibers[a]+fibers[b]+fibers[c])
                assert best <= bound+m-1
                assert 6*best <= 7*bound
    print(total, "nontrivial kernels through six buttons,", cells, "four-point cells")


def check_eight():
    # Eight chosen points need not tile. Use all kernels with four syndrome bits at n=5.
    tests = 0
    rng = Random(700)
    for k in kernels(5):
        if len(k) != 2:
            continue
        fibers = quotient(5, k)
        best = linear(fibers, 3)
        for _ in range(100):
            group = rng.sample(range(16), 8)
            lower = metric_tree([x for a in group for x in fibers[a]])
            assert best <= lower + 4*(len(k)-1)
            tests += 1
    print(tests, "eight-point comparisons including affinely dependent sets")


def block_walk(t, k):
    a = (1 << t)-1
    blocks = [((1 << a)-1) << (a*i) for i in range(k+1)]
    kernel = span([x ^ blocks[0] for x in blocks[1:]])
    path = [0]
    for i in range(1 << k):
        if i:
            j = (i & -i).bit_length()
            for bit in range(a):
                path.append(path[-1] ^ (1 << (a*j+bit)))
        assert path[-1] == kernel[i ^ (i >> 1)]
        for bit in range(a):
            path.append(path[-1] ^ (1 << bit))
    targets = {x ^ ((1 << b)-1) for x in kernel for b in range(a+1)}
    # Travel between successive blocks is allowed to visit non-targets.
    assert targets <= set(path) and len(targets) == len(kernel)*(1 << t)
    m = len(kernel)
    p = gray_cost([x ^ y for x in kernel for y in range(1 << t)])
    assert len(path)-1 == a*(2*m-1)
    assert p-len(path)+1 == (a-t)*(m-1)
    if t == 2 and k <= 3:
        assert p == linear(quotient((k+1)*a, kernel), t)


if __name__ == "__main__":
    check_four()
    check_eight()
    for t in range(1, 5):
        for k in range(7):
            block_walk(t, k)
    print("28 block examples attain the additive bound")
