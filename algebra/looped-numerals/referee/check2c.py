"""Theorem 3, adversarial: lumpable systems with large weights/shifts, plus one-entry perturbations."""
import random, itertools
from ref import S, TooBig

MERS = [2520, 5040, 27720, 55440, 2520 * 23, 2520 * 17 * 19]
GEN = [10 ** 30, 3 ** 40 * 5 ** 3, 2 ** 64 * 3 ** 20 * 5 ** 10 * 7 ** 5, 1000003 * 999983, 2 ** 61 - 1, 47 ** 5, 2879]
rnd = random.Random(2026)


def build():
    k = rnd.randint(1, 3)
    W = [[rnd.choice([0, 0, 1, 2, 3, 7, 16, 100, 1 << 12, (1 << 20) + 5]) for _ in range(k)] for _ in range(k)]
    for i in range(k):
        if not any(W[i]):
            W[i][rnd.randrange(k)] = rnd.randint(1, 50)
    nodes = [(C, rnd.choice([0, 0, 1, 2, 5, 11, 33])) for C in range(k) for _ in range(rnd.randint(1, 3))]
    c = [sh for _, sh in nodes]
    mu = []
    for (C, sh) in nodes:
        row = {}
        for C2 in range(k):
            rem = W[C][C2]
            members = [i for i, (B, _) in enumerate(nodes) if B == C2]
            for _ in range(40):
                if rem == 0:
                    break
                i = rnd.choice(members)
                unit = 1 << nodes[i][1]
                if unit <= rem:
                    t = rnd.randint(1, rem // unit)
                    row[i] = row.get(i, 0) + t
                    rem -= t * unit
            if rem:
                return None
        mu.append(row)
    return c, mu, [B for B, _ in nodes]


def verify(c, mu):
    s = S(c, mu)
    blk = s.blocks()
    same = diff = 0
    unres = []
    Ym = {}
    Yg = {}
    for a, b in itertools.combinations(s.U, 2):
        if blk[a] == blk[b]:
            same += 1
            for n in MERS:
                Ym.setdefault(n, s.Y(n, mersenne=True))
                assert Ym[n][a] == Ym[n][b], ("SOUNDNESS", c, mu, a, b, n)
            for m in GEN:
                Yg.setdefault(m, s.Y(m))
                assert Yg[m][a] == Yg[m][b], ("SOUNDNESS", c, mu, a, b, m)
        else:
            diff += 1
            sep = False
            for n in MERS:
                Ym.setdefault(n, s.Y(n, mersenne=True))
                if Ym[n][a] != Ym[n][b]:
                    sep = True
                    break
            if not sep:
                for m in itertools.chain(GEN, range(2, 4000)):
                    y = s.Y(m)
                    if y[a] != y[b]:
                        sep = True
                        break
            if not sep:
                unres.append((c, mu, a, b))
    return same, diff, unres, blk


tot = [0, 0]
unres_all = []
built = 0
while built < 1500:
    r = build()
    if r is None:
        continue
    c, mu, B = r
    built += 1
    same, diff, unres, blk = verify(c, mu)
    for a in range(len(c)):
        for b in range(a):
            if B[a] == B[b]:
                assert blk[a] == blk[b]
    tot[0] += same; tot[1] += diff; unres_all += unres
    # perturb one entry
    c2 = list(c); mu2 = [dict(r_) for r_ in mu]
    i = rnd.randrange(len(c))
    if rnd.random() < 0.5 and mu2[i]:
        j = rnd.choice(list(mu2[i]))
        mu2[i][j] += rnd.choice([1, 2])
    else:
        c2[i] += 1
    same, diff, unres, blk = verify(c2, mu2)
    tot[0] += same; tot[1] += diff; unres_all += unres
print(f"lumpable + perturbed systems: {2 * built}; same-block pairs {tot[0]} (all agree on {len(MERS) + len(GEN)} moduli); "
      f"different-block pairs {tot[1]}; never separated: {len(unres_all)}")
for u in unres_all[:5]:
    print("   UNRESOLVED", u)
