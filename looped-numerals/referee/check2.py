"""(ii) Theorem 3: coarsest stable partition vs equality of infinite parts modulo many moduli."""
import random, sys, itertools
from multiprocessing import Pool
from ref import S, TooBig, set_partitions, join, sparse

MERS = [2520, 5040, 27720, 55440, 720720, 1441440]
GEN = [10 ** 30, 3 ** 40 * 5 ** 3, 2 ** 64 * 3 ** 20 * 5 ** 10 * 7 ** 5, 1000003 * 999983, 2 ** 61 - 1,
       97 ** 8 * 101 ** 3]


def check_system(c, mu, brute=True):
    """returns (same_pairs, diff_pairs, problems)"""
    try:
        s = S(c, mu)
    except TooBig:
        return (0, 0, [], 0)
    U = s.U
    if len(U) < 2:
        return (0, 0, [], 0)
    blk = s.blocks()
    probs = []
    # brute-force all partitions for tiny U: stable ones closed under joins, coarsest = refinement
    nb = 0
    if brute and len(U) <= 5:
        stable = [p for p in set_partitions(U) if s.is_stable(p)]
        nb = len(stable)
        canon = lambda p: frozenset(frozenset(B) for B in p)
        st_set = {canon(p) for p in stable}
        for p in stable:
            for q in stable:
                if canon(join(p, q, U)) not in st_set:
                    probs.append(("join not stable", c, mu, p, q))
        coarsest = min(stable, key=len)
        ref = {}
        for a in U:
            ref.setdefault(blk[a], set()).add(a)
        if canon(coarsest) != canon(list(ref.values())):
            probs.append(("refinement != coarsest", c, mu))
    Ym = {n: s.Y(n, mersenne=True) for n in MERS[:2]}
    same = diff = 0
    for a, b in itertools.combinations(U, 2):
        if blk[a] == blk[b]:
            same += 1
            for n in MERS:
                if n not in Ym:
                    Ym[n] = s.Y(n, mersenne=True)
                if Ym[n][a] != Ym[n][b]:
                    probs.append(("SOUNDNESS FAIL", c, mu, a, b, "mersenne", n))
            for m in GEN:
                y = s.Y(m)
                if y[a] != y[b]:
                    probs.append(("SOUNDNESS FAIL", c, mu, a, b, m))
        else:
            diff += 1
            sep = False
            for n in MERS:
                if n not in Ym:
                    Ym[n] = s.Y(n, mersenne=True)
                if Ym[n][a] != Ym[n][b]:
                    sep = True
                    break
            if not sep:
                probs.append(("NOT SEPARATED (possible completeness failure)", c, mu, a, b))
    return (same, diff, probs, nb)


def fam2():
    for mu in itertools.product(range(4), repeat=4):
        for c in itertools.product(range(3), repeat=2):
            yield (list(c), [{0: mu[0], 1: mu[1]}, {0: mu[2], 1: mu[3]}])


def fam3():
    for mu in itertools.product(range(3), repeat=9):
        for c in itertools.product(range(2), repeat=3):
            yield (list(c), [{j: mu[3 * i + j] for j in range(3)} for i in range(3)])


def fam3b():
    # 3 nodes, mu in {0,1,2,4}, c in {0,3}; sample
    rnd = random.Random(5)
    for _ in range(40000):
        mu = [rnd.choice([0, 0, 1, 2, 3, 4, 8]) for _ in range(9)]
        c = [rnd.choice([0, 0, 1, 2, 3, 5]) for _ in range(3)]
        yield (c, [{j: mu[3 * i + j] for j in range(3)} for i in range(3)])


def rand_sys(rnd):
    n = rnd.randint(2, 7)
    p = rnd.choice([0.25, 0.4, 0.6])
    c = [rnd.choice([0, 0, 0, 1, 2, 3, 6]) for _ in range(n)]
    mu = [{w: rnd.choice([1, 1, 1, 2, 3, 4]) for w in range(n) if rnd.random() < p} for _ in range(n)]
    # plant coincidences
    for _ in range(rnd.randint(0, 3)):
        kind = rnd.choice(["dup", "carry", "shift"])
        v = rnd.randrange(len(c))
        if kind == "dup":
            c.append(c[v]); mu.append(dict(mu[v]))
        elif kind == "shift":
            # node w = v + 1 ; node a = 2*2^v + stuff ; node b = 2^w + same stuff
            c.append(c[v] + 1); mu.append(dict(mu[v]))
            w = len(c) - 1
            base = {u: k for u, k in mu[rnd.randrange(len(c))].items()}
            a = dict(base); a[v] = a.get(v, 0) + 2
            b = dict(base); b[w] = b.get(w, 0) + 1
            cc = rnd.choice([0, 1, 5])
            c.append(cc); mu.append(a)
            c.append(cc + rnd.choice([0, 0, 2])); mu.append(b)
        else:
            # replace a self-referential structure: x = {x, y} style carry: new node t = 2^t' where t' has same eqn as v plus 1
            c.append(c[v] + 1); mu.append(dict(mu[v]))
            w = len(c) - 1
            c.append(0); mu.append({v: 2})
            c.append(0); mu.append({w: 1})
    return (c, mu)


def blowup(rnd):
    """build a system from a quotient matrix W by splitting blocks with random standard parts."""
    k = rnd.randint(1, 3)
    W = [[rnd.choice([0, 0, 1, 2, 3, 5, 8, 12]) for _ in range(k)] for _ in range(k)]
    for i in range(k):
        if not any(W[i]):
            W[i][rnd.randrange(k)] = rnd.randint(1, 6)
    nodes = []  # (block, shift)
    for C in range(k):
        for _ in range(rnd.randint(1, 3)):
            nodes.append((C, rnd.choice([0, 0, 1, 2, 3])))
    c = [sh for (_, sh) in nodes]
    mu = []
    for (C, sh) in nodes:
        row = {}
        ok = True
        for C2 in range(k):
            tgt = W[C][C2]
            members = [i for i, (B, _) in enumerate(nodes) if B == C2]
            # random decomposition tgt = sum mu_w 2^(shift_w)
            rem = tgt
            for _ in range(20):
                if rem == 0:
                    break
                i = rnd.choice(members)
                unit = 1 << nodes[i][1]
                if unit <= rem:
                    t = rnd.randint(1, rem // unit)
                    row[i] = row.get(i, 0) + t
                    rem -= t * unit
            if rem:
                ok = False
        if not ok:
            return None
        mu.append(row)
    return (c, mu, [B for (B, _) in nodes])


def famrand(seed, count):
    rnd = random.Random(seed)
    for _ in range(count):
        yield rand_sys(rnd)


def work(args):
    return check_system(*args)


def run(name, gen, chunk=200):
    same = diff = cnt = nstable = 0
    probs = []
    with Pool(6) as pool:
        for (s_, d_, p_, nb) in pool.imap_unordered(work, gen, chunksize=chunk):
            same += s_; diff += d_; cnt += 1; nstable += nb
            probs.extend(p_)
    print(f"{name}: {cnt} systems, same-block pairs {same}, different-block pairs {diff}, "
          f"stable partitions enumerated {nstable}, problems {len(probs)}")
    for p in probs[:10]:
        print("   ", p)
    return probs


def run_blowup(count=3000):
    rnd = random.Random(77)
    bad = 0
    done = 0
    merged_more = 0
    for _ in range(count):
        r = blowup(rnd)
        if r is None:
            continue
        c, mu, B = r
        s = S(c, mu)
        blk = s.blocks()
        done += 1
        # planted partition must be stable hence refine pi*
        for a in range(len(c)):
            for b in range(a):
                if B[a] == B[b] and blk[a] != blk[b]:
                    bad += 1
        same, diff, probs, nb = check_system(c, mu, brute=len(c) <= 5)
        if probs:
            print("blowup problem", probs[:3])
            bad += 1
    print(f"blow-up systems: {done}, violations {bad}")


if __name__ == "__main__":
    which = sys.argv[1:] or ["fam2", "fam3", "fam3b", "rand", "blowup"]
    if "fam2" in which:
        run("exhaustive n=2 (mu<4, c<3)", fam2())
    if "fam3" in which:
        run("exhaustive n=3 (mu<3, c<2)", fam3(), chunk=500)
    if "fam3b" in which:
        run("sampled n=3 larger weights", fam3b())
    if "rand" in which:
        run("random with plants n<=7(+plants)", famrand(11, 20000))
    if "blowup" in which:
        run_blowup()
