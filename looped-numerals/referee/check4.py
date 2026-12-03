"""(iv) section 6; (v) Corollary 1.2; Remark 1.3."""
import sys, random
from math import lcm, gcd
from sympy import primerange, factorint, isprime
from ref import S, ord2, v2, crt

_D = {}


def in_D(p):
    if p not in _D:
        e = ord2(p)
        _D[p] = (e % 4 == 2) and all(in_D(q) for q in factorint(e // 2))
    return _D[p]


def sec62(bound=5000):
    M = S([1], [{0: 1}])
    Dl = []
    for p in primerange(3, bound):
        r5 = M.res(p ** 5)[0]
        r1 = M.res(p)[0]
        assert r1 == r5 % p
        d = in_D(p)
        if d:
            assert r5 == 0, p
            Dl.append(p)
        else:
            assert r1 != 0, p
    assert M.res(2 ** 64)[0] == 1
    print(f"6.2: M = 0 mod p^5 exactly for p in D, M != 0 mod p otherwise, all odd p < {bound}; D there = {Dl}")
    # exact valuations for a non-member with ord = 2d, d odd (but a factor of d outside D) and Wieferich primes
    for p in (1093, 3511):
        print(f"      Wieferich prime {p}: in D? {in_D(p)}, ord={ord2(p)}, ord mod p^2={ord2(p*p)}, M mod p = {M.res(p)[0]}")
    D6 = [p for p in primerange(3, 10 ** 6) if in_D(p)]
    print(f"      D below 10^6: {len(D6)} primes; first {D6[:12]}")
    assert D6[:10] == [3, 19, 163, 571, 1459, 8803, 9137, 17497, 41113, 52489]
    # primitive prime factors of 2^(3^k)+1
    for k in range(2, 6):
        n = 2 ** (3 ** k) + 1
        prim = [p for p in factorint(n) if ord2(p) == 2 * 3 ** k]
        assert prim and all(in_D(p) for p in prim)
    print("      primitive prime factors of 2^(3^k)+1, k=2..5, all lie in D")
    # n | M iff all prime factors of n in D : test n < 4000
    for n in range(1, 4000):
        div = M.res(n)[0] == 0
        pred = all(p != 2 and in_D(p) for p in factorint(n)) if n > 1 else True
        assert div == pred, n
    print("      n | M iff all prime factors of n in D: n < 4000 ok")


def sec61(bound=200000):
    T = S([0], [{0: 1}])
    hits = []
    for p in primerange(3, bound):
        r = T.res(p)[0]
        assert r != 0
        e = ord2(p)
        pw = e & (e - 1) == 0
        assert (r == 1) == pw, p
        if r == 1:
            v = 1
            while T.res(p ** (v + 1))[0] == 1:
                v += 1
            # Fermat number containing p
            j = e.bit_length() - 2
            F = 2 ** (2 ** j) + 1
            w = 0
            while F % p ** (w + 1) == 0:
                w += 1
            assert v == w
            hits.append((p, v, j))
    print(f"6.1: T = 1 mod p exactly for (p, v_p(T-1), Fermat index) = {hits}, p < {bound}")


def sec63():
    print("6.3: zeros of N = c + k 2^N (N = 0 mod p^8), odd p < 200, 0 <= c < 6, 1 <= k < 6:")
    for c in range(0, 6):
        for k in range(1, 6):
            s = S([c], [{0: k}])
            zeros = [p for p in primerange(3, 200) if s.res(p ** 8)[0] == 0]
            if zeros:
                print(f"      c={c} k={k}: {zeros}")
            assert not zeros or c == k


def cor12():
    def nspow(z, L):
        a = v2(L)
        odd = L >> a
        return crt(0, 1 << a, pow(2, z, odd) if odd > 1 else 0, odd)

    closed = [L for L in range(1, 3001) if L % ord2(L >> v2(L)) == 0]
    extra = [2520, 5040, 9072, 17160, 55440, 65520, 2 ** 10 * 3 ** 5, 4 * 5 ** 5, 18 * 19 * 27, 100000]
    bad = 0
    tested = 0
    for L in closed + extra:
        assert L % ord2(L >> v2(L)) == 0, L
        img = {(z - nspow(z, L)) % L for z in range(L)}
        tested += 1
        if len(img) != L:
            bad += 1
            print("NOT a permutation mod", L)
    print(f"Cor 1.2: z -> z - 2^z permutes Z/L for all {len(closed)} order-closed L <= 3000 and {len(extra)} larger ones; failures {bad}")
    # the inverse is given by the solver with constant c
    rnd = random.Random(3)
    for L in (60, 2520, 9072, 100000):
        for _ in range(200):
            c = rnd.randrange(L)
            z = S([c], [{0: 1}]).res(L)[0]
            # note: S treats c as an ordinary constant; the residue of the solution mod L depends on c mod L only
            assert (z - nspow(z, L)) % L == c
    print("         solver output for x = c + 2^x is the preimage of c (800 random cases)")
    # non-closed moduli: is the naive map (well-defined on representatives 0..L-1) ever a non-permutation?
    nonperm = [L for L in range(1, 400) if L % ord2(L >> v2(L)) and len({(z - nspow(z, L)) % L for z in range(L)}) != L]
    print(f"         (for comparison) non-closed L < 400 where representatives 0..L-1 do not give a permutation: {nonperm[:15]} ...")


def rem13():
    # worst-case Lipschitz ratio of z -> 2^z for d = 1/min{m: x != y mod m}
    worst = 0
    rows = []
    Lc = 1
    for M in range(2, 400):
        # Lc = lcm(1..M-1)
        Lc = lcm(Lc, M - 1)
        f = factorint(M)
        if len(f) != 1:
            continue
        mp = 3
        while Lc % ord2(mp) == 0:
            mp += 2
        assert mp > M
        ratio = M / mp
        rows.append((M, mp, round(ratio, 3)))
        worst = max(worst, ratio)
    print("Rem 1.3: (M, least m separating 2^x,2^y when x-y = lcm(1..M-1)) first rows:", rows[:10])
    print(f"         sup over prime powers M < 400 of d(2^x,2^y)/d(x,y) = {worst}")
    # random test of the stated claim
    rnd = random.Random(1)
    Lbig = 1
    for m in range(1, 200):
        Lbig = lcm(Lbig, m)

    def least(x, y):
        for m in range(2, 200):
            if (x - y) % m:
                return m
        return None

    def pw(z, m):
        a = v2(m); odd = m >> a
        return crt(0, 1 << a, pow(2, z, odd) if odd > 1 else 0, odd)

    viol = 0
    for _ in range(20000):
        x = rnd.randrange(Lbig)
        M = rnd.choice([2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 25, 27, 32, 49, 64, 81])
        base = 1
        for m in range(1, M):
            base = lcm(base, m)
        y = x + base * rnd.randrange(1, 10 ** 6)
        d0 = least(x, y)
        if d0 is None:
            continue
        d1 = next((m for m in range(2, 2000) if pw(x, m) != pw(y, m)), None)
        if d1 is not None and d1 <= d0:
            viol += 1
    print(f"         random pairs: violations of strictness {viol}")


if __name__ == "__main__":
    which = sys.argv[1:] or ["62", "61", "63", "12", "13"]
    if "62" in which:
        sec62()
    if "63" in which:
        sec63()
    if "12" in which:
        cor12()
    if "13" in which:
        rem13()
    if "61" in which:
        sec61()
