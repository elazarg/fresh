"""Number of distinct functions (Z/2^n)^k -> Z/2^n computed by polynomial MBA expressions
(= polynomial functions on n-bit tuples of nv pairwise disjoint values, nv = 2^k - 1),
via echelon form over Z/2^n of the evaluation matrix on the light test set."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "lib"))
import itertools, sys
from mbatool import light_sets, p_eval
from zmod import _echelon_mod

def count(nv, n, d):
    mons = [e for e in itertools.product(range(d + 1), repeat=nv) if sum(e) <= d]
    mod = 1 << n
    rows = []
    for J in light_sets(n, d):
        for cols in itertools.product(range(nv), repeat=len(J)):
            vals = [0] * nv
            for j, c in zip(J, cols):
                vals[c] |= 1 << j
            rows.append([p_eval({e: 1}, vals, mod) for e in mons])
    ech = _echelon_mod(rows, n)
    return sum(n - pv for _, pv, _ in ech)

if __name__ == "__main__":
    nv = int(sys.argv[1]); nmax = int(sys.argv[2]); dmax = int(sys.argv[3])
    for n in range(1, nmax + 1):
        prev = None
        for d in range(1, dmax + 1):
            c = count(nv, n, d)
            if c == prev:
                break
            prev = c
        allf = n * (nv + 1) ** n
        print(f"nv={nv} n={n}: log2 #polynomial functions = {prev}  (stable from degree {d-1}; all functions: 2^{allf})", flush=True)
