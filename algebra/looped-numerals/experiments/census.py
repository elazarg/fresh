"""Census of small pictures.   .venv/bin/python algebra/looped-numerals/experiments/census.py [nmax=4]

A picture is a pointed directed graph (loops allowed) in which every node is reachable from
the root; node -> set of children.  For each n it counts, up to isomorphism, the pictures on
n nodes that are

  wf      well-founded (no cycle): the hereditarily finite sets with n sets in tc({x})
  afa     exact under Aczel's axiom: no two different nodes are bisimilar (hypersets)
  num     exact as numbers: the n nodes get n different numbers (Theorem 3 decides this);
          these are the looped numbers N whose membership graph has n nodes
  both    afa and num
  clash   afa but not num: two different hypersets with the same number
  extra   num but not afa: different numbers that Aczel's axiom would identify

All classes consist of rigid graphs, so labelled counts with a fixed root are divided by
(n-1)!.  n = 5 runs over 2^25 graphs on all cores (a few minutes).
"""
import os
import sys
from itertools import product
from math import factorial
from multiprocessing import Pool


def accessible(r, n):
    seen, todo = 1, 1
    while todo:
        i = todo.bit_length() - 1
        todo &= ~(1 << i)
        new = r[i] & ~seen
        seen |= new
        todo |= new
    return seen == (1 << n) - 1


def afa_exact(r, n):
    block = [0] * n
    k = 1
    while True:
        sigs = {}
        new = [0] * n
        for i in range(n):
            m, x = 0, r[i]
            while x:
                j = (x & -x).bit_length() - 1
                x &= x - 1
                m |= 1 << block[j]
            new[i] = sigs.setdefault((block[i], m), len(sigs))
        if len(sigs) == k:
            return k == n
        k, block = len(sigs), new


def num_exact(r, n):
    """True iff the n nodes get n different numbers.  Also returns whether well-founded."""
    full = (1 << n) - 1
    g, val = 0, [0] * n
    changed = True
    while changed:
        changed = False
        for i in range(n):
            if not g >> i & 1 and r[i] & ~g == 0:
                v, x = 0, r[i]
                while x:
                    j = (x & -x).bit_length() - 1
                    x &= x - 1
                    v += 1 << val[j]
                val[i] = v
                g |= 1 << i
                changed = True
    gl = [val[i] for i in range(n) if g >> i & 1]
    if len(set(gl)) < len(gl):
        return False, g == full
    if g == full:
        return True, True
    ns = [i for i in range(n) if not g >> i & 1]
    st = [0] * n
    for i in ns:
        x = r[i] & g
        while x:
            j = (x & -x).bit_length() - 1
            x &= x - 1
            st[i] += 1 << val[j]
    block = {i: 0 for i in ns}
    k = 1
    while True:
        sigs, new = {}, {}
        for a in ns:
            w = [0] * k
            x = r[a] & ~g
            while x:
                j = (x & -x).bit_length() - 1
                x &= x - 1
                w[block[j]] += 1 << st[j]          # big-integer addition performs the carries
            new[a] = sigs.setdefault((block[a], tuple(w)), len(sigs))
        if len(sigs) == k:
            break
        k, block = len(sigs), new
    keys = {(block[a], st[a]) for a in ns}
    return len(keys) == len(ns), False


def scan(args):
    n, first = args
    counts = dict(wf=0, afa=0, num=0, both=0, clash=0, extra=0)
    examples = {"clash": [], "extra": []}
    for rest in product(range(1 << n), repeat=n - 1):
        r = (first,) + rest
        if len(set(r)) < n or not accessible(r, n):
            continue
        a = afa_exact(r, n)
        h, wf = num_exact(r, n)
        if wf and h:
            counts["wf"] += 1
        counts["afa"] += a
        counts["num"] += h
        counts["both"] += a and h
        if a and not h:
            counts["clash"] += 1
            if len(examples["clash"]) < 3:
                examples["clash"].append(r)
        if h and not a:
            counts["extra"] += 1
            if len(examples["extra"]) < 3:
                examples["extra"].append(r)
    return counts, examples


def show(r, n):
    return "  ".join(f"{i}={{{','.join(str(j) for j in range(n) if r[i] >> j & 1)}}}" for i in range(n))


def census(n, pool):
    total = dict(wf=0, afa=0, num=0, both=0, clash=0, extra=0)
    ex = {"clash": [], "extra": []}
    for counts, examples in pool.imap_unordered(scan, [(n, f) for f in range(1 << n)]):
        for k in total:
            total[k] += counts[k]
        for k in ex:
            ex[k].extend(examples[k])
    f = factorial(n - 1)
    assert all(v % f == 0 for v in total.values()), total
    return {k: v // f for k, v in total.items()}, ex


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    print(f"{'n':>2} {'wf':>8} {'afa':>8} {'num':>8} {'both':>8} {'clash':>8} {'extra':>8}")
    with Pool(os.cpu_count()) as pool:
        for n in range(1, nmax + 1):
            t, ex = census(n, pool)
            print(f"{n:>2} {t['wf']:>8} {t['afa']:>8} {t['num']:>8} {t['both']:>8} {t['clash']:>8} {t['extra']:>8}",
                  flush=True)
            for kind in ("clash", "extra"):
                for r in sorted(ex[kind])[:2]:
                    print(f"      {kind}: root 0;  {show(r, n)}")
