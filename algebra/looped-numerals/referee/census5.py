"""Independent census for n = 5 (lean bitmask implementation, referee's own)."""
import sys
from itertools import product
from math import factorial
from multiprocessing import Pool

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
FULL = (1 << N) - 1
BITS = [[j for j in range(N) if r >> j & 1] for r in range(1 << N)]


def reach_all(rows):
    seen = 1
    stack = [0]
    while stack:
        i = stack.pop()
        for j in BITS[rows[i] & ~seen]:
            seen |= 1 << j
            stack.append(j)
    return seen == FULL


def bisim_exact(rows):
    cls = [0] * N
    k = 1
    while True:
        names = {}
        new = []
        for i in range(N):
            key = (cls[i], frozenset(cls[j] for j in BITS[rows[i]]))
            new.append(names.setdefault(key, len(names)))
        if len(names) == k:
            return k == N
        cls, k = new, len(names)


def number_keys(rows):
    """key per node such that equal keys <=> equal numbers (Theorem 3)."""
    grounded = 0
    val = [None] * N
    progress = True
    while progress:
        progress = False
        for i in range(N):
            if not grounded >> i & 1 and rows[i] & ~grounded == 0:
                val[i] = sum(1 << val[j] for j in BITS[rows[i]])
                grounded |= 1 << i
                progress = True
    U = [i for i in range(N) if not grounded >> i & 1]
    keys = [None] * N
    for i in range(N):
        if grounded >> i & 1:
            keys[i] = ("g", val[i])
    if U:
        st = {a: sum(1 << val[j] for j in BITS[rows[a] & grounded]) for a in U}
        cls = {a: 0 for a in U}
        k = 1
        while True:
            names = {}
            new = {}
            for a in U:
                w = {}
                for j in BITS[rows[a] & ~grounded]:
                    w[cls[j]] = w.get(cls[j], 0) + (1 << st[j])
                new[a] = names.setdefault((cls[a], frozenset(w.items())), len(names))
            if len(names) == k:
                break
            cls, k = new, len(names)
        for a in U:
            keys[a] = ("u", cls[a], st[a])
    return keys, grounded == FULL


def scan(first):
    c = [0] * 6  # wf, afa, num, both, clash, extra
    for rest in product(range(1 << N), repeat=N - 1):
        rows = (first,) + rest
        if len(set(rows)) < N or not reach_all(rows):
            continue
        afa = bisim_exact(rows)
        keys, wf = number_keys(rows)
        num = len(set(keys)) == N
        c[0] += wf and num
        c[1] += afa
        c[2] += num
        c[3] += afa and num
        c[4] += afa and not num
        c[5] += num and not afa
    return c


if __name__ == "__main__":
    tot = [0] * 6
    with Pool(6) as pool:
        for c in pool.imap_unordered(scan, range(1 << N)):
            tot = [a + b for a, b in zip(tot, c)]
    f = factorial(N - 1)
    assert all(t % f == 0 for t in tot), tot
    print("n =", N, dict(zip(["wf", "afa", "num", "both", "clash", "extra"], [t // f for t in tot])))
