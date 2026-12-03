"""Checks for lib/looped.py.  Run:  .venv/bin/python algebra/looped-numerals/tests/test_looped.py

A  residues against exact big-integer iteration (independent of the profinite recursion)
B  equality theorem: same block <=> infinite parts agree modulo everything tried;
   different blocks are separated by a Mersenne modulus 2^n - 1
C  the named examples (tower, collision, one-plus) and the canonical membership graph
D  arithmetic (add, mul, exp2) against residues
E  number-theoretic statements of NOTES.md section 6
F  towers with entries powers of two (Proposition 2.2); the contraction of Remark 1.3
"""
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from looped import System, bits, collision, one_plus, ord2, order_chain, tower  # noqa: E402

random.seed(20261130)


def random_system(k, max_mult=2, max_const=3, density=0.4):
    ch = []
    for _ in range(k):
        d = {}
        for j in range(k):
            if random.random() < density:
                d[j] = random.randint(1, max_mult)
        ch.append(d)
    return System(ch, [random.randint(0, max_const) for _ in range(k)])


# ----------------------------------------------------------------------------- A
def exact_iterates(s, max_bits=300_000):
    """x(0) = 0, x(t+1) = F(x(t)) in ordinary integers, for as long as the numbers fit."""
    xs = [[0] * len(s)]
    while True:
        x = xs[-1]
        if max(x) > max_bits or len(xs) > 2 * len(s) + 8 or (len(xs) > 1 and x == xs[-2]):
            break
        xs.append([s.const[i] + sum(mu << x[j] for j, mu in s.ch[i].items()) for i in range(len(s))])
    return xs


def stable(s, xs, t, m, memo):
    """True if x(t) is certainly congruent to the limit modulo m, by the elementary fact that
    2^x mod m, for x >= v_2(m), depends only on x modulo the order of 2 modulo the odd part."""
    if m == 1:
        return True
    if t == 0:
        return False
    key = (t, m)
    if key not in memo:
        a = (m & -m).bit_length() - 1
        odd = m >> a
        g = s.grounded()
        ok = stable(s, xs, t - 1, ord2(odd), memo) if odd > 1 else True
        for j in range(len(s)):
            if g[j]:
                ok = ok and t - 1 >= len(s)          # grounded values have settled
            else:
                ok = ok and xs[t - 1][j] >= a        # large enough for the 2-part to vanish
        memo[key] = ok
    return memo[key]


def test_A():
    checked = 0
    for trial in range(300):
        s = random_system(random.randint(1, 4), max_mult=2, max_const=2, density=0.5)
        xs = exact_iterates(s)
        t = len(xs) - 1
        memo = {}
        for m in range(2, 400):
            if stable(s, xs, t, m, memo):
                assert xs[t][0:len(s)] and all(
                    xs[t][i] % m == s.residue(i, m) for i in range(len(s))), (s.ch, s.const, m)
                checked += 1
    print(f"A  residues agree with exact iteration in {checked} (system, modulus) cases")
    assert checked > 3000


# ----------------------------------------------------------------------------- B
MERSENNE_N = [2520, 5040, 27720, 55440]
OTHER = [10 ** 12, 3 ** 12 * 5 ** 6 * 7 ** 4, 2 ** 20 * 3 ** 5 * 11 * 13 * 17 * 19 * 23, 1000003 * 999983]


def infinite_part(s, a, m):
    return (s.residue(a, m) - s.st(a)) % m


def disguise(s):
    """Add a node that is some node a rewritten by a carry or by duplicating a child:
    its value must equal that of a."""
    a = random.randrange(len(s))
    d = dict(s.ch[a])
    kids = [j for j, mu in d.items() if mu]
    if not kids:
        return None
    j = random.choice(kids)
    if d[j] >= 2 and random.random() < 0.7:          # 2 * 2^x_j = 2^(x_j + 1)
        up = s.node(dict(s.ch[j]), s.const[j] + 1)
        d[j] -= 2
        d[up] = d.get(up, 0) + 1
    else:                                            # a copy of j is the same number as j
        twin = s.node(dict(s.ch[j]), s.const[j])
        d[j] -= 1
        d[twin] = d.get(twin, 0) + 1
    return a, s.node(d, s.const[a])


def separated(s, a, b):
    """Some modulus tells the infinite parts of a and b apart.  The proof of Theorem 2 picks
    2^n - 1 with n depending on the pair; the four fixed n usually suffice, small moduli
    cover the rest."""
    if any(infinite_part(s, a, 2 ** n - 1) != infinite_part(s, b, 2 ** n - 1) for n in MERSENNE_N):
        return True
    return any(infinite_part(s, a, m) != infinite_part(s, b, m) for m in OTHER + list(range(3, 3000, 2)))


def test_B():
    # the referee's example: different blocks, equal modulo 2^n - 1 for the four fixed n
    s = System([{0: 1}, {0: 2}, {1: 2}], [33, 0, 0])
    assert s.block_of(0) != s.block_of(2)
    assert all(infinite_part(s, 0, 2 ** n - 1) == infinite_part(s, 2, 2 ** n - 1) for n in MERSENNE_N)
    assert infinite_part(s, 0, 47) != infinite_part(s, 2, 47) and separated(s, 0, 2)
    same = diff = planted = 0
    for trial in range(400):
        s = random_system(random.randint(2, 7), max_mult=random.choice([1, 2, 3]),
                          max_const=2, density=random.choice([0.25, 0.4, 0.6]))
        pairs = [disguise(s) for _ in range(3)]
        g = s.grounded()
        for pr in pairs:
            if pr and not g[pr[0]]:
                assert s.equal(*pr), (s.ch, s.const, pr)
                planted += 1
        ns = [i for i in range(len(s)) if not g[i]]
        for a in ns:
            for b in ns:
                if a >= b:
                    continue
                if s.block_of(a) == s.block_of(b):
                    for m in OTHER + [2 ** n - 1 for n in MERSENNE_N[:2]]:
                        assert infinite_part(s, a, m) == infinite_part(s, b, m), (s.ch, s.const, a, b)
                    same += 1
                else:
                    assert separated(s, a, b), ("not separated", s.ch, s.const, a, b)
                    diff += 1
    print(f"B  equality theorem: {planted} planted coincidences found; {same} pairs in one block "
          f"agree modulo everything tried; {diff} pairs in different blocks separated by some modulus")
    assert planted > 300 and same > 300 and diff > 300


# ----------------------------------------------------------------------------- C
def test_C():
    s, t = tower()
    assert s.residue(t, 10 ** 9) == 432948736
    for m in (3, 5, 17, 257, 65537):                       # Fermat primes: T = 1
        assert s.residue(t, m) == 1
    root, graph = s.canonical(t)
    assert graph == {root: (root,)}                        # T = {T}

    s, n = collision()
    u, v, w = n["u"], n["v"], n["w"]
    assert s.equal(u, v) and not s.equal(u, w) and s.difference(w, u) == 1
    for m in OTHER:
        assert s.residue(u, m) == s.residue(v, m) == (s.residue(w, m) - 1) % m
    ru, gu = s.canonical(u)
    rw, gw = s.canonical(w)
    assert gu[ru] == (rw,) and set(gw[rw]) == {0, rw}      # u = {M},  M = {0, M}
    s2, m_ = one_plus()
    big, off = s.merged(s2)
    assert big.equal(w, m_ + off)                          # w is the number M = 1 + 2^M

    # a = {a, b}, b = {a}: both bisimilar to Omega = {Omega}, yet three different numbers
    s = System.from_sets([[0, 1], [0], [2]])
    assert not s.equal(0, 1) and not s.equal(0, 2) and not s.equal(1, 2)
    assert len(s.blocks()) == 3
    assert len({s.residue(i, 7) for i in range(3)}) == 3
    # a graph with a symmetry has no injective decoration: x = {x, y}, y = {x, y}
    s = System.from_sets([[0, 1], [0, 1]])
    assert s.equal(0, 1)
    root, graph = s.canonical(0)
    assert len(graph[root]) == 1                           # as a set it has ONE element
    print("C  tower, collision, canonical graphs: ok")


# ----------------------------------------------------------------------------- D
def test_D():
    n = 0
    for trial in range(200):
        s = random_system(random.randint(1, 5))
        k = len(s)
        a, b = random.randrange(k), random.randrange(k)
        p, q, e = s.add(a, b), s.mul(a, b), s.exp2(a)
        for m in OTHER[:3] + [2 ** 2520 - 1, 720720]:
            r = s.residues(m)
            assert r[p] == (r[a] + r[b]) % m
            assert r[q] == (r[a] * r[b]) % m
        g = s.grounded()
        assert g[p] == (g[a] and g[b]) and g[e] == g[a]
        if not g[a] and not g[b]:
            assert s.st(p) == s.st(a) + s.st(b) and s.st(q) == s.st(a) * s.st(b)
        n += 1
    # T * T = 2^(2T),  2T = 2^(T+1),  T^2 = {{ {0,T} }}
    s, t = tower()
    tt = s.mul(t, t)
    two_t = s.add(t, t)
    assert s.equal(tt, s.exp2(two_t))
    root, graph = s.canonical(tt)
    (x,) = graph[root]
    (y,) = graph[x]
    assert set(graph[y]) == {0, s.canonical(t)[0]}
    print(f"D  arithmetic consistent with residues in {n} random cases; T*T = {{{{{{0,T}}}}}}")


# ----------------------------------------------------------------------------- E
def in_D(p, memo={}):
    """p in D  <=>  ord_p(2) = 2d with d odd and every prime factor of d in D."""
    from sympy import factorint
    if p not in memo:
        e = ord2(p)
        memo[p] = e % 4 == 2 and all(in_D(q) for q in factorint(e // 2))
    return memo[p]


def test_E():
    from sympy import primerange
    s, mm = one_plus()
    s2, t = tower()
    for p in primerange(3, 3000):
        r = s.residue(mm, p)
        assert (r == 0) == in_D(p), p
        if r == 0:                                          # then divisible by every power
            assert s.residue(mm, p ** 8) == 0
        fermat = ord2(p) & (ord2(p) - 1) == 0               # order of 2 is a power of two
        assert (s2.residue(t, p) == 1) == fermat, p
    d = [p for p in primerange(3, 3000) if in_D(p)]
    assert d[:3] == [3, 19, 163]
    assert s.residue(mm, 3 ** 40 * 19 ** 20 * 163 ** 10) == 0
    assert s.residue(mm, 2 ** 64) == 1
    # T - 1 is divisible by 641 (a factor of F_5) exactly once
    assert s2.residue(t, 641) == 1 and s2.residue(t, 641 ** 2) != 1
    print(f"E  M = 1 + 2^M vanishes exactly at D = {d[:6]}... (primes < 3000 checked); "
          "T = 1 exactly at primes with ord_p(2) a power of two")


# ----------------------------------------------------------------------------- F
def tower_system(pre, per):
    """Infinite tower a_1^a_2^... with a_i = 2^k_i, exponents k = pre followed by per repeated.
    Node i is Z_i = k_i * 2^Z_(i+1), so the tower is 2^Z_0."""
    ks = list(pre) + list(per)
    n, loop = len(ks), len(pre)
    return System([{(i + 1 if i + 1 < n else loop): ks[i]} for i in range(n)])


def test_F():
    def seq(pre, per, length=24):
        out = list(pre)
        while len(out) < length:
            out.extend(per)
        return tuple(out[:length])

    cases = eq = 0
    for trial in range(1500):
        a = ([random.randint(1, 3) for _ in range(random.randint(0, 3))],
             [random.randint(1, 3) for _ in range(random.randint(1, 3))])
        b = ([random.randint(1, 3) for _ in range(random.randint(0, 3))],
             [random.randint(1, 3) for _ in range(random.randint(1, 3))])
        if random.random() < 0.3:                      # the same sequence written differently
            b = (a[0] + a[1], a[1] + a[1])
        s, off = tower_system(*a).merged(tower_system(*b))
        same = s.equal(0, off)
        assert same == (seq(*a) == seq(*b)), (a, b)
        cases += 1
        eq += same
    # distance: 2^x is a strict contraction for d(x, y) = 1 / (least m with x != y mod m)
    def least(x, y, top):
        return next((m for m in range(1, top) if (x - y) % m), top)
    for trial in range(2000):
        top = 400
        L = 1
        from math import lcm
        for m in range(1, top):
            L = lcm(L, m)
        x, y = random.randrange(L), random.randrange(L)
        if random.random() < 0.7:
            y = x + random.choice([1, 2, 6, 12, 60, 420, 840]) * random.randrange(1, 50)
        if x == y:
            continue
        d0 = least(x, y, top)
        def e(z, m):
            a = (m & -m).bit_length() - 1
            odd = m >> a
            return ((pow(2, z, odd) * pow(1 << a, -1, odd)) % odd) << a if odd > 1 else 0
        d1 = next((m for m in range(1, top) if e(x, m) != e(y, m)), top)
        assert d1 > d0 or d0 == top
    print(f"F  towers of powers of two: equal as numbers iff equal as sequences ({cases} pairs, {eq} equal); "
          "2^x strictly increases the least distinguishing modulus")


if __name__ == "__main__":
    test_C()
    test_A()
    test_B()
    test_D()
    test_E()
    test_F()
    print("all ok")
