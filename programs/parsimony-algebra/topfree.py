"""Partial test: do valuations avoiding the top set [k] test all identities of F_k?  (k, n, cap) -> a breadth-first
portion of the free algebra F_{V(F_k)}(n); compares #operations with #restrictions to top-free valuations.
A strict inequality is a rigorous refutation (explicit pair printed); equality is only evidence unless closed."""
import sys, itertools, numpy as np
from free import free, restrict_count
k, n, cap = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
C, pts, ok = free(k, n, cap, verbose=False)
print(f"k={k} n={n}: {C.n} operations", "(whole free algebra)" if ok else "(breadth-first portion)")
print("   restrictions to valuations avoiding the top:", restrict_count(C, pts, k, k - 1))
