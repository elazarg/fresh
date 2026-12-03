"""Comparison certificates for repeated tournament sorting."""
from functools import cache
from itertools import combinations, permutations
from math import prod

from check_sorting import merge_sort, quick


@cache
def bracketings(n):
    if n == 1:
        return (1,)
    return tuple((a, b) for k in range(1, n)
                 for a in bracketings(k) for b in bracketings(n-k))


@cache
def balanced(n):
    return 1 if n == 1 else (balanced(n//2), balanced(n-n//2))


def certificate(order, shape, target):
    ranks = {v:i for i,v in enumerate(target)}
    wins, nodes = set(), {}
    items = iter(order)

    def visit(tree):
        if tree == 1:
            return [next(items)]
        left = visit(tree[0])
        right = visit(tree[1])
        cut = frozenset(left), frozenset(right)
        for a in left:
            for b in right:
                nodes[a,b] = cut
        out = []
        i = j = 0
        while i < len(left) and j < len(right):
            a, b = left[i], right[j]
            if ranks[a] < ranks[b]:
                wins.add((a,b))
                out.append(a)
                i += 1
            else:
                wins.add((b,a))
                out.append(b)
                j += 1
        return out + left[i:] + right[j:]

    assert tuple(visit(shape)) == target
    return wins, nodes


def check_conflict(p, q, sp, sq):
    w1, a = certificate(p, sp, q)
    w2, b = certificate(q, sq, p)
    choices = [(a[u,v], b[v,u]) for u,v in combinations(p,2) if (v,u) in b]
    (al,ar), (bl,br) = min(choices, key=lambda c:sum(len(part) for cut in c for part in cut))
    u = next(z for z in q if z in al and z in br)
    v = next(z for z in p if z in ar and z in bl)
    assert (v,u) in w1 and (u,v) in w2


def phase_example(kind, periods):
    keys = []
    phases = []
    begin = 0
    for p in periods if kind == quick else sorted(periods,reverse=True):
        m = p//2
        size = p if kind == quick else 1 << p.bit_length()
        pre = 0 if kind == quick else size//2-m-1
        cores = list(range(begin + pre, begin + pre + p))
        for j in range(size):
            key = begin + j
            keys.append((len(phases), 0 if j<pre else 1 if j<pre+p else 2, key))
        phases.append((list(range(begin,begin+pre)), cores, list(range(begin+pre+p,begin+size))))
        begin += size
    total = len(keys) if kind == quick else 1 << (len(keys)-1).bit_length()
    padding = list(range(len(keys), total))
    for i in padding:
        keys.append((len(phases), 2, i))

    def wins(i,j):
        bi,ti,_ = keys[i]
        bj,tj,_ = keys[j]
        if bi == bj and ti == tj == 1:
            size = len(phases[bi][1])
            return 0 < (j-i) % size <= size//2
        return keys[i] < keys[j]

    def order(t):
        word = []
        for left, group, right in phases:
            p = len(group)
            s = t*(p//2+1) % p
            word.extend(left + group[s:] + group[:s] + right)
        return tuple(word + padding)

    period = prod(periods)
    assert order(period) == order(0)
    for p in periods:
        assert order(period//p) != order(0)
    for t in [*range(35), *(period//p for p in periods), period-1]:
        assert kind(order(t),wins) == order(t+1)
    return total,period


if __name__ == "__main__":
    count = 0
    for n in range(2,9):
        p = tuple(range(n))
        shapes = bracketings(n) if n<=5 else (balanced(n),)
        for q in permutations(p):
            if p != q:
                for a in shapes:
                    for b in shapes:
                        check_conflict(p,q,a,b)
                        count += 1
    print(f"Opposite outcomes at the predicted pair in {count:,} order/bracketing tests.")
    for kind in (quick,merge_sort):
        n,period = phase_example(kind,[3,5,7,11,13,17])
        print(f"{kind.__name__}: {n} items, period {period:,}")
