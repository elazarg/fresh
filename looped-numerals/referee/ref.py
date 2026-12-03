"""Referee's independent implementation. Does NOT import lib/looped.py."""
import math
from sympy import factorint


def v2(m):
    return (m & -m).bit_length() - 1


_fac = {}


def fac(n):
    if n not in _fac:
        _fac[n] = factorint(n)
    return _fac[n]


_ord = {}


def ord2(mp):
    """multiplicative order of 2 mod odd mp (own implementation)."""
    if mp == 1:
        return 1
    if mp in _ord:
        return _ord[mp]
    lam = carmichael(mp)
    o = lam
    for q in fac(lam):
        while o % q == 0 and pow(2, o // q, mp) == 1:
            o //= q
    _ord[mp] = o
    return o


def carmichael(mp):
    lam = 1
    for p, k in fac(mp).items():
        t = (p - 1) * p ** (k - 1)
        lam = lam * t // math.gcd(lam, t)
    return lam


def phi(mp):
    t = 1
    for p, k in fac(mp).items():
        t *= (p - 1) * p ** (k - 1)
    return t


EXPO = {"ord": ord2, "lam": carmichael, "phi": phi}


def crt(r1, m1, r2, m2):
    # m1, m2 coprime
    if m1 == 1:
        return r2 % m2
    if m2 == 1:
        return r1 % m1
    inv = pow(m1, -1, m2)
    return (r1 + m1 * (((r2 - r1) * inv) % m2)) % (m1 * m2)


class TooBig(Exception):
    pass


class S:
    """system x_v = c_v + sum_w mu[v][w] * 2^(x_w)."""

    def __init__(self, c, mu, cap_bits=1 << 18):
        self.n = n = len(c)
        self.c = list(c)
        self.mu = [{w: k for w, k in row.items() if k} for row in mu]
        g = [False] * n
        order = []
        changed = True
        while changed:
            changed = False
            for v in range(n):
                if not g[v] and all(g[w] for w in self.mu[v]):
                    g[v] = True
                    order.append(v)
                    changed = True
        self.g = g
        self.val = {}
        for v in order:
            x = self.c[v]
            for w, k in self.mu[v].items():
                if self.val[w] > cap_bits:
                    raise TooBig
                x += k << self.val[w]
            self.val[v] = x
        self.U = [v for v in range(n) if not g[v]]
        self.st = {}
        for a in self.U:
            x = self.c[a]
            for w, k in self.mu[a].items():
                if g[w]:
                    if self.val[w] > cap_bits:
                        raise TooBig
                    x += k << self.val[w]
            self.st[a] = x
        self.cache = {}

    # ---- residues -------------------------------------------------------
    def res(self, m, mode="ord"):
        key = (m, mode)
        if key in self.cache:
            return self.cache[key]
        n = self.n
        if m == 1:
            r = [0] * n
        else:
            a = v2(m)
            mp = m >> a
            pa = 1 << a
            r2 = [(self.val[v] if self.g[v] else self.st[v]) % pa for v in range(n)]
            if mp == 1:
                r = r2
            else:
                e = EXPO[mode](mp)
                assert e < mp
                re = self.res(e, mode)
                r = []
                for v in range(n):
                    ro = self.c[v]
                    for w, k in self.mu[v].items():
                        ro += k * pow(2, re[w], mp)
                    r.append(crt(r2[v], pa, ro % mp, mp))
        self.cache[key] = r
        return r

    def res_mersenne(self, n, mode="ord"):
        """residues mod 2^n - 1 (order of 2 is n)."""
        re = self.res(n, mode)
        M = (1 << n) - 1
        out = []
        for v in range(self.n):
            x = self.c[v]
            for w, k in self.mu[v].items():
                x += k << re[w]
            out.append(x % M)
        return out

    def Y(self, m, mersenne=False, mode="ord"):
        """infinite parts x_a - st(a) mod m for ungrounded a."""
        if mersenne:
            M = (1 << m) - 1
            r = self.res_mersenne(m, mode)
        else:
            M = m
            r = self.res(m, mode)
        return {a: (r[a] - self.st[a]) % M for a in self.U}

    # ---- coarsest stable partition ---------------------------------------
    def blocks(self):
        U = self.U
        blk = {a: 0 for a in U}
        nb = 1 if U else 0
        while True:
            sigs = {}
            for a in U:
                w = {}
                for b, k in self.mu[a].items():
                    if not self.g[b]:
                        d = w.setdefault(blk[b], {})
                        d[self.st[b]] = d.get(self.st[b], 0) + k
                sigs[a] = (blk[a], frozenset((C, sparse(d)) for C, d in w.items()))
            names = {}
            new = {}
            for a in U:
                new[a] = names.setdefault(sigs[a], len(names))
            if len(names) == nb:
                return new
            blk, nb = new, len(names)

    def weight(self, a, C):
        d = {}
        for b, k in self.mu[a].items():
            if b in C:
                d[self.st[b]] = d.get(self.st[b], 0) + k
        return sparse(d)

    def is_stable(self, part):
        """part: list of sets partitioning U."""
        for B in part:
            B = list(B)
            for C in part:
                w0 = self.weight(B[0], C)
                for a in B[1:]:
                    if self.weight(a, C) != w0:
                        return False
        return True


def sparse(d):
    """binary normal form (frozenset of bit positions) of sum d[e] * 2^e."""
    pend = dict(d)
    out = []
    while pend:
        e = min(pend)
        c = pend.pop(e)
        if c & 1:
            out.append(e)
        if c >> 1:
            pend[e + 1] = pend.get(e + 1, 0) + (c >> 1)
    return frozenset(out)


def set_partitions(xs):
    xs = list(xs)
    if not xs:
        yield []
        return
    first, rest = xs[0], xs[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [p[i] | {first}] + p[i + 1:]
        yield [{first}] + p


def join(p, q, U):
    parent = {a: a for a in U}

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for part in (p, q):
        for B in part:
            B = list(B)
            for a in B[1:]:
                parent[find(a)] = find(B[0])
    cl = {}
    for a in U:
        cl.setdefault(find(a), set()).add(a)
    return list(cl.values())
