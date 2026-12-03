"""Other bases.   .venv/bin/python algebra/looped-numerals/experiments/base_b.py

Systems  x_v = c_v + sum_w mu_vw * b^(x_w)  for a base b >= 2 (digits below b, carry
b * b^y = b^(y+1)).  A self-contained implementation, independent of lib/looped.py, used to
check that Theorems 1 and 3 and Proposition 2.2 behave the same way for b = 3, 6, 10:

  1  residues by recursion  =  residues of exact big-integer iteration (where that is rigorous)
  2  coarsest stable partition (weights b^st)  <=>  equal infinite parts modulo large moduli
     (the proof separates different blocks modulo b^n - 1 for suitable n; the script counts
     how many pairs the three values of n it tries already separate)
  3  towers with entries powers of b: equal iff the exponent sequences are equal
"""
import random
import sys
from functools import lru_cache
from math import gcd

from sympy import factorint, n_order

random.seed(7)
CAP = 40


def split(m, b):
    """m = mb * m1 with m1 coprime to b and mb built from primes of b."""
    mb = 1
    g = gcd(m, b)
    while g > 1:
        m //= g
        mb *= g
        g = gcd(m, b)
    return mb, m


@lru_cache(maxsize=None)
def order(b, m1):
    if m1 == 1:
        return 1
    n, t = 0, m1 + 1                       # m1 = b^n - 1 ?
    while t % b == 0:
        t //= b
        n += 1
    return n if t == 1 and n > 0 else int(n_order(b, m1))


class Sys:
    def __init__(self, b, ch, const):
        self.b, self.ch, self.const, self.n = b, ch, const, len(ch)
        g = [False] * self.n
        changed = True
        while changed:
            changed = False
            for i in range(self.n):
                if not g[i] and all(g[j] for j in ch[i]):
                    g[i] = changed = True
        self.g = g
        self.val = [None] * self.n
        self.too_big = False                # some ordinary value would need b^(more than CAP)
        for _ in range(self.n):
            for i in range(self.n):
                if g[i] and self.val[i] is None and all(self.val[j] is not None for j in ch[i]):
                    if any(self.val[j] > CAP for j in ch[i]):
                        self.too_big = True
                        self.val[i] = 0
                    else:
                        self.val[i] = const[i] + sum(mu * b ** self.val[j] for j, mu in ch[i].items())
        for i in range(self.n):
            if any(self.g[j] and self.val[j] > CAP for j in ch[i]):
                self.too_big = True
        self.cache = {}

    def st(self, i):
        return self.const[i] + sum(mu * self.b ** self.val[j] for j, mu in self.ch[i].items() if self.g[j])

    def weight(self, counts):
        """sum of counts[e] * b^e as base-b digits (exponent, digit), after carrying."""
        counts = dict(counts)
        out = []
        while counts:
            e = min(counts)
            c = counts.pop(e)
            if c % self.b:
                out.append((e, c % self.b))
            if c // self.b:
                counts[e + 1] = counts.get(e + 1, 0) + c // self.b
        return tuple(out)

    def res(self, m):
        if m not in self.cache:
            b = self.b
            mb, m1 = split(m, b)
            low = [(self.const[i] + sum(mu * pow(b, self.val[j], mb) for j, mu in self.ch[i].items()
                                        if self.g[j])) % mb for i in range(self.n)]
            if m1 == 1:
                out = low
            else:
                r = self.res(order(b, m1))
                inv = pow(mb, -1, m1)
                out = []
                for i in range(self.n):
                    t = (self.const[i] + sum(mu * pow(b, r[j], m1) for j, mu in self.ch[i].items())) % m1
                    out.append(low[i] + mb * (((t - low[i]) * inv) % m1))
            self.cache[m] = out
        return self.cache[m]

    def blocks(self):
        ns = [i for i in range(self.n) if not self.g[i]]
        block = {i: 0 for i in ns}
        k = 1
        while True:
            sigs, new = {}, {}
            for a in ns:
                w = [{} for _ in range(k)]
                for j, mu in self.ch[a].items():
                    if not self.g[j]:
                        e = self.st(j)
                        w[block[j]][e] = w[block[j]].get(e, 0) + mu
                new[a] = sigs.setdefault((block[a], tuple(self.weight(c) for c in w)), len(sigs))
            if len(sigs) == k:
                return block
            k, block = len(sigs), new


def rand_sys(b, k):
    while True:
        ch = [{j: random.randint(1, b) for j in range(k) if random.random() < 0.4} for _ in range(k)]
        s = Sys(b, ch, [random.randint(0, 2) for _ in range(k)])
        if not s.too_big:
            return s


def check_iteration(b):
    """Exact iteration from 0; compare modulo m whenever the elementary criterion applies."""
    checked = 0
    for _ in range(120):
        s = rand_sys(b, random.randint(1, 3))
        xs = [[0] * s.n]
        while max(xs[-1]) < 20000 and len(xs) < 2 * s.n + 8:
            x = xs[-1]
            xs.append([s.const[i] + sum(mu * b ** x[j] for j, mu in s.ch[i].items()) for i in range(s.n)])
        memo = {}

        def stable(t, m):
            if m == 1:
                return True
            if t == 0:
                return False
            if (t, m) not in memo:
                mb, m1 = split(m, b)
                need = max((-(-e // factorint(b)[p]) for p, e in factorint(mb).items()), default=0)
                ok = stable(t - 1, order(b, m1)) if m1 > 1 else True
                for j in range(s.n):
                    ok = ok and (t - 1 >= s.n if s.g[j] else xs[t - 1][j] >= need)
                memo[(t, m)] = ok
            return memo[(t, m)]

        t = len(xs) - 1
        for m in range(2, 150):
            if stable(t, m):
                assert [v % m for v in xs[t]] == s.res(m), (b, s.ch, s.const, m)
                checked += 1
    return checked


def check_equality(b):
    mers = [b ** n - 1 for n in (60, 420, 2520)]
    other = [10 ** 12 + 39, 2 ** 20 * 3 ** 10 * 5 ** 6 * 7 ** 5 * 11 ** 3,
             13 ** 3 * 17 ** 2 * 19 * 23 * 29 * 31 * 37 * 41 * 43 * 47]
    same = diff = by_mers = 0
    for _ in range(250):
        s = rand_sys(b, random.randint(2, 6))
        if random.random() < 0.5 and s.n >= 2:            # plant a carry: b copies of j -> one copy of j + 1
            a, j = random.randrange(s.n), random.randrange(s.n)
            ch = [dict(c) for c in s.ch]
            ch[a][j] = ch[a].get(j, 0) + b
            up = len(ch)
            ch.append(dict(s.ch[j]))
            twin = dict(s.ch[a])
            twin[up] = 1
            ch.append(twin)
            s = Sys(b, ch, s.const + [s.const[j] + 1, s.const[a]])
            if s.too_big:
                continue
        block = s.blocks()
        ns = sorted(block)
        inf = {m: [(r - s.st(i)) % m if not s.g[i] else None for i, r in enumerate(s.res(m))]
               for m in mers + other}
        for a in ns:
            for c in ns:
                if a < c:
                    if block[a] == block[c]:
                        assert all(inf[m][a] == inf[m][c] for m in inf), (b, s.ch, s.const, a, c)
                        same += 1
                    else:
                        assert any(inf[m][a] != inf[m][c] for m in inf), (b, s.ch, s.const, a, c)
                        diff += 1
                        by_mers += any(inf[m][a] != inf[m][c] for m in mers)
    return same, diff, by_mers


def check_towers(b):
    def system(pre, per):
        ks = pre + per
        n = len(ks)
        return [{(i + 1 if i + 1 < n else len(pre)): ks[i]} for i in range(n)]

    def seq(pre, per):
        out = list(pre)
        while len(out) < 24:
            out.extend(per)
        return tuple(out[:24])

    eq = 0
    for _ in range(400):
        p1 = [random.randint(1, 3) for _ in range(random.randint(0, 2))]
        q1 = [random.randint(1, 3) for _ in range(random.randint(1, 3))]
        p2 = [random.randint(1, 3) for _ in range(random.randint(0, 2))]
        q2 = [random.randint(1, 3) for _ in range(random.randint(1, 3))]
        if random.random() < 0.3:
            p2, q2 = p1 + q1, q1 + q1
        c1, c2 = system(p1, q1), system(p2, q2)
        off = len(c1)
        s = Sys(b, c1 + [{j + off: mu for j, mu in c.items()} for c in c2], [0] * (len(c1) + len(c2)))
        block = s.blocks()
        same = block[0] == block[off]
        assert same == (seq(p1, q1) == seq(p2, q2))
        eq += same
    return eq


if __name__ == "__main__":
    for b in (3, 6, 10):
        it = check_iteration(b)
        same, diff, by_mers = check_equality(b)
        tw = check_towers(b)
        print(f"base {b:>2}: residues = exact iteration in {it} cases; {same} pairs in one block agree, "
              f"{diff} pairs in different blocks separated by some modulus tried ({by_mers} of them by b^n - 1, "
              f"n = 60, 420, 2520); towers ok ({tw} equal pairs of 400)")
    s = Sys(10, [{0: 1}], [0])
    r = s.res(10 ** 9 * 7 ** 6)[0]
    print(f"x = 10^x: residue {r % 7 ** 6} modulo 7^6, and {r % 10 ** 9} modulo 10^9")
