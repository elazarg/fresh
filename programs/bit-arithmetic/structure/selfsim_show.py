"""Rebuild and certify a twisted self-similar ordering from its class word.
   p_0 = 0,  p_n = w(n) . t_{w(n)}(p_k),  k = #{m < n : w(m) = w(n)}   (twists fixing colour 0 only,
   so that all points are natural numbers).  Certified with the F_2 criterion and with Codex's
   exact digit-closure certificate.
usage: selfsim_show.py dmax [rule] [twist]     (runs the block-level search of selfsim3.py first)"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True      # do not leave .pyc files in the folders we import from
sys.path.insert(0, str(Path(__file__).resolve().parent))
from mba_digit_certificate import certify
from core import *
from selfsim3 import search

dmax = int(sys.argv[1])
rule = sys.argv[2] if len(sys.argv) > 2 else "rclass"
tw = tuple(tuple(int(ch) for ch in part) for part in (sys.argv[3] if len(sys.argv) > 3 else "012,012,021").split(","))
assert all(t[0] == 0 for t in tw)
B = Basis(2, max(dmax, 8))
ok, word, blocks, nodes, best = search(B, dmax, tw, rule, limit=10**6)
assert ok, f"search failed (best degree {best[0]})"
seq = [""]
cnt = [1, 0, 0]
for ch in word[1:]:
    c = int(ch)
    parent = seq[cnt[c]]
    seq.append(str(c) + "".join(str(tw[c][int(x)]) for x in parent))
    cnt[c] += 1
pts = [from_string(s.rstrip("0") or "e") for s in seq]
print("twist", tw, "rule", rule)
print("class word:", word)
print("points per class in each degree block:", blocks)
for d in range(dmax + 1):
    lo = B.n(d - 1) if d else 0
    P = pts[:B.n(d)]
    assert is_universal(B, P, d)
    certify(P, 2, d)
    print(d, " ".join((s.rstrip("0") or "e") for s in seq[lo:B.n(d)]))
print(f"all prefixes of length C(d+2,2), d <= {dmax}, pass the F_2 criterion and Codex's exact certificate")
