"""ER176–179. Exact optimization over state partitions and selector replay."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import prod


def canonical(seq):
    d = {}
    return tuple(d.setdefault(x, len(d)) for x in seq)


@cache
def factor(part):
    # prod |cell|^|cell|. Its ratio for two partitions gives
    # 2**(sample_count * conditional_entropy).
    return prod(c**c for c in Counter(part).values())


@cache
def transitions(old, x, b):
    # Each new state has one display bit. Within that bit class, try
    # every partition of the old states attainable there. Unused cells
    # can be omitted, keeping arbitrary splits such as 3+1.
    pairs = list(dict.fromkeys(zip(old, x)))
    def rec(cells, down):
        if len(down) == len(pairs):
            yield canonical(down[u, v] for u, v in zip(old, x))
            return
        p, y = pairs[len(down)]
        for i, z in enumerate(cells):
            if y == z:
                yield from rec(cells, {**down, (p,y): i})
        if len(cells) < 1 << b:
            yield from rec(cells+[y], {**down, (p,y): len(cells)})
    return tuple(rec([], {}))


def optimum(cols, budgets, h):
    blank = (0,)*len(cols[0])
    states = {blank: Fraction(1)}
    for i, x in enumerate(cols+[blank]):
        suffix = list(zip(*cols[i:i+h+1])) if i < len(cols) else [()] * len(blank)
        nxt = {}
        for old, cost in states.items():
            prior = factor(canonical(zip(old, suffix)))
            choices = transitions(old, x, budgets[i]) if i < len(cols) else [blank]
            for new in choices:
                post = factor(canonical(zip(new, suffix)))
                value = cost*Fraction(post, prior)
                if new not in nxt or value < nxt[new]:
                    nxt[new] = value
        states = nxt
    return states[blank]


def packing(vs, budgets, h):
    intervals = []
    for j, v in enumerate(vs):
        span = {0}
        for i in reversed(range(j)):
            span |= {w ^ vs[i] for w in span}
            if v in span:
                intervals.append(range(i+1, j-h))
                break
    for r in reversed(range(len(intervals)+1)):
        for chosen in combinations(intervals, r):
            if all(sum(i in edge for edge in chosen) < b for i,b in enumerate(budgets)):
                return len(vs)-r
    assert False


def test(vs, budgets, h):
    seeds = range(1 << max(vs).bit_length())
    cols = [tuple((v & z).bit_count() % 2 for z in seeds) for v in vs]
    observed = optimum(cols, budgets, h)
    expected = 2**(len(seeds)*packing(vs, budgets, h))
    assert observed == expected, (vs, budgets, h, observed, expected)


def check_library():
    total = 0
    for vs in product(range(1, 4), repeat=5):
        for b in ((1,)*5, (2,)*5, (1,2,1,2,1)):
            for h in range(3):
                test(vs,b,h)
                total += 1
    for vs in [(1,2,4,1,2,4), (1,2,4,7,3,5), (1,2,4,3,5,6,7)]:
        for b in [(2,)*len(vs), (1,2)*3+(1,)]:
            for h in range(4):
                test(vs, b[:len(vs)], h)
                total += 1
    print(total, "linear sources and budgets checked against all causal state partitions")


def selector(m, q):
    ell = m.bit_length()-1
    tables = [set() for _ in range(ell)]
    known = 0
    for v in product((0, 1), repeat=q):
        for j in range(m):
            state = v
            for i in range(ell):
                x = j >> i & 1
                state = state[x::2]
                tables[i].add((x, state))
            assert state == v[j:j+1]
            known += bool(state)
    assert all(len(t) <= 1 << (q+1) for t in tables)
    assert known == (1 << q)*q


def nested():
    # After fixing the two guard bits to their smaller display classes,
    # independently test every encoding of (A,B) and every middle update
    # for one-bit B and C with a single spare bit.
    count = 0
    for first in product(range(2), repeat=4):
        for middle in product(range(2), repeat=4):
            outputs = {}
            for a,b,c in product(range(2), repeat=3):
                s = middle[2*first[2*a+b]+c]
                outputs.setdefault((s,b), set()).add(a ^ (b & c))
            assert any(len(values) > 1 for values in outputs.values())
            count += 1
    print(count, "single-spare encodings fail on the smallest nested example")
    for m in range(1, 8):
        p = m//2
        lo = (1 << p)-1
        for a,b,c in product(range(2), range(1 << m), range(1 << m)):
            partial = a ^ ((b & lo & c).bit_count() % 2)
            state = ((c >> p) << 1) | partial
            assert state < 1 << (1+m-p)
            answer = (state & 1) ^ (((state >> 1) & (b >> p)).bit_count() % 2)
            assert answer == a ^ ((b & c).bit_count() % 2)
    print("Nested parity construction passed for one through seven repeated bits")



if __name__ == "__main__":
    check_library()
    for m in (2,4,8,16):
        for q in range(1, min(m,10)+1):
            selector(m,q)
    print("Selector state capacity and reconstruction passed through 16 possible indices")
    nested()
