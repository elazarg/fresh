"""Independent exact re-verification with Codex's digit-closure certificate (python-flint, exact
integers, no precision bookkeeping) of the point sets produced here.
usage: check_codex.py d [lex]     -- 'lex' also certifies the lex-greedy sets for all k <= min(d,12)"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True      # do not leave .pyc files in the folders we import from
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mba_digit_certificate import certify
from core import *

d = int(sys.argv[1])
B = Basis(2, d)
prev = 0
incs = []
for k in range(d + 1):
    P = B.P[:B.n(k)]
    if (0, 0) not in P:
        print("zero point missing"); break
    idx = certify(P, 2, k)
    incs.append(idx - prev); prev = idx
print("Codex certificate passed for the pivot sets of degree 0..%d" % d)
print("index increments (exact):", incs)
print("core.py extra_by_degree :", B.extra_by_degree(), "AGREE" if incs == B.extra_by_degree() else "DISAGREE")
if "lex" in sys.argv:
    from lexgreedy import lex_sets
    sets = lex_sets(B)
    for k, S in enumerate(sets[:13]):
        certify(S, 2, k)
    print("Codex certificate passed for the lex-greedy sets of degree 0..%d" % min(d, 12))
