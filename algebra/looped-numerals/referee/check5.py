"""Cross-check only: referee implementation vs lib/looped.py on a sample."""
import sys, random, itertools
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
import looped
from ref import S, TooBig, ord2

rnd = random.Random(99)
mods = [10 ** 30, 3 ** 40 * 5 ** 3, 2 ** 64 * 3 ** 20 * 5 ** 10 * 7 ** 5, 1000003 * 999983, 2 ** 61 - 1, 720720, 47, 2879,
        2 ** 2520 - 1, 2 ** 5040 - 1]
nres = nblk = 0
for trial in range(3000):
    n = rnd.randint(1, 7)
    c = [rnd.choice([0, 0, 1, 2, 3, 5]) for _ in range(n)]
    mu = [{w: rnd.choice([1, 1, 2, 3, 4]) for w in range(n) if rnd.random() < rnd.choice([0.25, 0.5])} for _ in range(n)]
    try:
        s = S(c, mu, cap_bits=(1 << 16) - 1)
    except TooBig:
        continue
    L = looped.System(mu, c)
    assert L.grounded() == s.g
    for m in mods + [rnd.randint(2, 10 ** 6) for _ in range(5)]:
        if (m + 1) & m == 0:
            mine = s.res_mersenne(m.bit_length())
        else:
            mine = s.res(m)
        assert L.residues(m) == mine, (c, mu, m)
        nres += 1
    if s.U:
        blk = s.blocks()
        mineb = {}
        for a in s.U:
            mineb.setdefault(blk[a], set()).add(a)
        assert {frozenset(b) for b in mineb.values()} == set(L.blocks()), (c, mu)
        for a in s.U:
            assert L.st(a) == s.st[a]
        nblk += 1
for m in range(1, 20001, 2):
    assert looped.ord2(m) == ord2(m)
print(f"cross-check with lib/looped.py: {nres} (system, modulus) residue vectors and {nblk} block partitions agree; ord2 agrees for odd m < 20000")
