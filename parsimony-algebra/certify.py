"""Exact certification of |F_V(3)| = 5682: the hash-based closure of generic.py is re-checked at the level of bytes
(all elements pairwise distinct, set closed under *, generators inside).  About 1-2 minutes."""
import numpy as np
from generic import gens
from free import Closure
types, fams, G, pack = gens(3)
C = Closure(len(types), G.shape[2], 10**6); C.add_many(G); C.close(verbose=False)
print("size", C.n, "exactly closed and duplicate-free:", C.verify())
