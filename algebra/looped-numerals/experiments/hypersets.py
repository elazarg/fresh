"""Which of Aczel's hypersets share a number?   .venv/bin/python algebra/looped-numerals/experiments/hypersets.py [nmax=4]

Lists every pointed picture with at most nmax nodes in which no two nodes are bisimilar
(one picture per hereditarily finite hyperset with that many sets in its transitive closure),
computes the number of its root, and groups the hypersets by number.  Equality inside a
group is confirmed exactly with Theorem 3; different groups have different residues.
nmax = 5 takes about 20 minutes on one core (saved in out/hypersets5.txt).
"""
import os
import sys
from collections import defaultdict
from itertools import product

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from census import accessible, afa_exact, show  # noqa: E402
from looped import System  # noqa: E402
from pictures import canon  # noqa: E402

MODS = [2 ** 2520 - 1, 10 ** 18 + 9, 3 ** 20 * 5 ** 10 * 7 ** 8 * 11 ** 5]

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    hyper = []
    for n in range(1, nmax + 1):
        seen = set()
        for r in product(range(1 << n), repeat=n):
            if len(set(r)) == n and accessible(r, n) and afa_exact(r, n):
                c = canon(r, n)
                if c not in seen:
                    seen.add(c)
                    hyper.append((n, c))
    buckets = defaultdict(list)
    for n, c in hyper:
        s = System.from_sets([[j for j in range(n) if c[i] >> j & 1] for i in range(n)])
        key = ("ordinary", s.values()[0]) if s.grounded()[0] else tuple(s.residue(0, m) for m in MODS)
        buckets[key].append((n, c, s))
    shared = [v for v in buckets.values() if len(v) > 1]
    print(f"{len(hyper)} hypersets with at most {nmax} names get {len(buckets)} different numbers; "
          f"{len(shared)} numbers are shared, by {sum(len(v) for v in shared)} hypersets")
    for v in sorted(shared, key=lambda v: (min(x[0] for x in v), -len(v))):
        n0, c0, s0 = v[0]
        for n1, c1, s1 in v[1:]:
            big, off = s0.merged(s1)
            assert big.equal(0, off)
        st, W, _ = s0.matrix_form(0)
        print(f"  {st} + {W}  ({len(v)} hypersets), e.g. " + "  |  ".join(show(c, n) for n, c, _ in v[:3]))
