"""Pictures that depict nothing.   .venv/bin/python algebra/looped-numerals/experiments/pictures.py [n=4]

A picture (pointed graph, node -> set of children) is *decorated* by assigning a looped
number to each node so that the elements of d(i) are exactly the numbers d(j), j a child
of i.  Under Aczel's, Finsler's, Scott's and Boffa's axioms every picture has a decoration.
Here a decoration exists iff some quotient of the picture by a bisimulation gets pairwise
different numbers (NOTES.md, Proposition 5.2).  The script lists the pictures on n nodes
that are exact under Aczel's axiom and have no decoration at all.

It also checks that z -> z - 2^z permutes the residues modulo order-closed moduli
(Corollary 1.2).
"""
import os
import sys
from itertools import permutations, product
from math import lcm

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from census import accessible, afa_exact, num_exact, show  # noqa: E402
from looped import order_chain  # noqa: E402


def partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p


def has_decoration(r, n):
    for part in partitions(list(range(n))):
        cls = {i: k for k, b in enumerate(part) for i in b}
        rows = []
        ok = True
        for b in part:
            sigs = {frozenset(cls[j] for j in range(n) if r[i] >> j & 1) for i in b}
            if len(sigs) != 1:
                ok = False
                break
            rows.append(sum(1 << k for k in sigs.pop()))
        if ok and len(set(rows)) == len(rows) and num_exact(tuple(rows), len(rows))[0]:
            return True
    return False


def canon(r, n):
    best = None
    for p in permutations(range(1, n)):
        perm = (0,) + p
        rr = [0] * n
        for i in range(n):
            rr[perm[i]] = sum(1 << perm[j] for j in range(n) if r[i] >> j & 1)
        best = tuple(rr) if best is None or tuple(rr) < best else best
    return best


def closed_modulus(m):
    out = 1
    for c in order_chain(m):
        out = lcm(out, c)
    return out


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    empty = set()
    for r in product(range(1 << n), repeat=n):
        if len(set(r)) < n or not accessible(r, n):
            continue
        if afa_exact(r, n) and not num_exact(r, n)[0]:
            assert not has_decoration(r, n)
            empty.add(canon(r, n))
    print(f"{len(empty)} pictures on {n} nodes are exact under Aczel's axiom and have no decoration:")
    for r in sorted(empty)[:12]:
        print("   root 0;", show(r, n))

    for m in (12, 60, 2520, 5040, 3 ** 4 * 7 * 16, 11 * 13 * 8):
        L = closed_modulus(m)
        a = (L & -L).bit_length() - 1
        odd = L >> a
        inv = pow(1 << a, -1, odd) if odd > 1 else 1
        image = set()
        for z in range(L):
            e = ((pow(2, z, odd) * inv) % odd) << a if odd > 1 else 0   # 0 mod 2^a, 2^z mod odd
            image.add((z - e) % L)
        assert len(image) == L
        print(f"z -> z - 2^z is a permutation of the residues modulo {L}")
