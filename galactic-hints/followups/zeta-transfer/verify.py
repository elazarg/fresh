#!/usr/bin/env python3
"""Exact checks of the finite identities in README.md (Fourier-to-zeta transfers).

RECONSTRUCTION.  README.md, section 9, describes a script `verify.py`; it was not among the files
that arrived on 1 December 2026.  This file was written afterwards by Claude from that
description, as an independent check of the note.  It is not the original script.

Standard library only.  It checks the 2 x 2 identities (1), (3), (5)-(9), their tensor powers as
matrices and as fast transforms up to N = 256, the union-convolution identities (10), (11), the
ranked subset-convolution algorithm of section 7 against direct enumeration, and the
characteristic-two obstruction.  It does not test the Fourier theorem that the note imports.
Run: python verify.py
"""
from fractions import Fraction as Q
from itertools import product


# ---------- fields: rationals, and quadratic extensions F_p[u]/(u^2 - c) ----------
class Fp2:
    __slots__ = ("x", "y", "p", "c")

    def __init__(self, x, y, p, c):
        self.x, self.y, self.p, self.c = x % p, y % p, p, c % p

    def _lift(self, o):
        return o if isinstance(o, Fp2) else Fp2(int(o), 0, self.p, self.c)

    def __add__(self, o):
        o = self._lift(o)
        return Fp2(self.x + o.x, self.y + o.y, self.p, self.c)
    __radd__ = __add__

    def __neg__(self):
        return Fp2(-self.x, -self.y, self.p, self.c)

    def __sub__(self, o):
        return self + (-self._lift(o))

    def __rsub__(self, o):
        return self._lift(o) - self

    def __mul__(self, o):
        o = self._lift(o)
        return Fp2(self.x * o.x + self.c * self.y * o.y, self.x * o.y + self.y * o.x, self.p, self.c)
    __rmul__ = __mul__

    def inv(self):
        n = (self.x * self.x - self.c * self.y * self.y) % self.p      # norm; nonzero for a nonzero element
        assert n, "zero has no inverse"
        ni = pow(n, -1, self.p)
        return Fp2(self.x * ni, -self.y * ni, self.p, self.c)

    def __eq__(self, o):
        o = self._lift(o)
        return (self.x, self.y) == (o.x, o.y)

    def __bool__(self):
        return bool(self.x or self.y)


def inv(a):
    return a.inv() if isinstance(a, Fp2) else 1 / Q(a)


# ---------- 2 x 2 matrices over any of these fields ----------
def mul(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = [[out[i][0] * m[0][j] + out[i][1] * m[1][j] for j in range(2)] for i in range(2)]
    return out


def diag(a, b):
    return [[a, 0], [0, b]]


def same(a, b):
    return all(a[i][j] == b[i][j] for i in range(2) for j in range(2))


H = [[1, 1], [1, -1]]
Z = [[1, 0], [1, 1]]
ZT = [[1, 1], [0, 1]]
P = [[0, 1], [1, 0]]


def check_seed_identities():
    # (1) Z = diag(1/6,1/10) H diag(2,1) H diag(1,3) H diag(1,-5/4)
    assert same(mul(diag(Q(1, 6), Q(1, 10)), H, diag(2, 1), H, diag(1, 3), H, diag(1, Q(-5, 4))), Z)
    # (3) H = Z diag(1,-2) Z^T and Z^T = P Z P;  (5) Z^-1 = diag(1,-1) Z diag(1,-1)
    assert same(mul(Z, diag(1, -2), ZT), H) and same(mul(P, Z, P), ZT)
    assert same(mul(Z, diag(1, -1), Z, diag(1, -1)), diag(1, 1))
    n = finite = 0
    # (6) the parameterised identity, for rational t and in F_9, F_25
    ts = [Q(a, b) for a in range(-6, 7) for b in range(1, 5)]
    ts += [Fp2(1, 1, 3, -1), Fp2(0, 1, 5, 2)]                       # t = 1+u in F_9 ; t = u in F_25
    for t in ts:
        if not (t and (t * t - 1) and (t * t + 1)):
            continue
        DL = diag(inv(2 * (t * t - 1)), inv(2 * (t * t + 1)))
        DR = diag(1, -(t * t + 1) * inv(2 * t))
        middle = mul(H, diag(t, 1), H, diag(t - 1, t + 1), H)
        assert same(middle, [[2 * (t * t - 1), 0], [2 * (t * t + 1), -4 * t]])
        assert same(mul(DL, middle, DR), Z)
        n += 1
        finite += isinstance(t, Fp2)
    assert finite == 2, "both finite-field parameters must satisfy the nonvanishing condition"
    # (7)-(9) dense seeds A_r = [[1,1],[1,r]]
    m = 0
    for r in [Q(a, b) for a in range(-5, 6) for b in range(1, 4)]:
        if r in (0, 1):
            continue
        A = [[1, 1], [1, r]]
        assert same(mul(Z, diag(1, r - 1), ZT), A)                                      # (7)
        for x in [Q(a, b) for a in range(-4, 5) for b in range(1, 3)]:
            ax = (r - 1) * (x + r) * (x + 1)
            bx = (r - 1) * (x * x + (r + 1) * x + r * r)
            cx = -r * x * (r - 1) ** 2
            T = mul(A, diag(x, 1), A, diag(r * (x + r), -(x + 1)), A)
            assert same(T, [[ax, 0], [bx, cx]])                                          # (8)
            if ax and bx and cx:
                assert same(mul(diag(1 / ax, 1 / bx), T, diag(1, bx / cx)), Z)           # (9)
                m += 1
    return n, m


# ---------- tensor powers ----------
def kron(a, b):
    return [[x * y for x in ra for y in rb] for ra in a for rb in b]


def kpow(a, m):
    out = [[Q(1)]]
    for _ in range(m):
        out = kron(out, a)
    return out


def matmul(a, b):
    cols = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in cols] for row in a]


def yates(seed, v):
    """Apply seed^(tensor m) to v (length 2^m), one axis at a time; bit i of the index is axis i."""
    v, n, h = list(v), len(v), 1
    while h < n:
        for i in range(0, n, 2 * h):
            for j in range(i, i + h):
                a, b = v[j], v[j + h]
                v[j] = seed[0][0] * a + seed[0][1] * b
                v[j + h] = seed[1][0] * a + seed[1][1] * b
        h *= 2
    return v


def zeta(v):
    return yates(Z, v)


def mobius(v):
    return yates([[1, 0], [-1, 1]], v)


def check_tensor_powers():
    factors = [diag(Q(1, 6), Q(1, 10)), H, diag(2, 1), H, diag(1, 3), H, diag(1, Q(-5, 4))]
    for m in (1, 2, 3, 4):                                           # all basis vectors: full matrices
        prod = kpow(factors[0], m)
        for f in factors[1:]:
            prod = matmul(prod, kpow(f, m))
        assert prod == kpow(Z, m)
        assert matmul(matmul(kpow(Z, m), kpow(diag(1, -2), m)), kpow(ZT, m)) == kpow(H, m)
    for m in range(1, 9):                                            # fast transforms, N up to 256
        v = [Q((7 * i * i + 3 * i + 1) % 23 - 11, 1 + i % 5) for i in range(2 ** m)]
        w = v
        for f in reversed(factors):                                  # rightmost factor acts first
            w = yates(f, w)
        assert w == zeta(v)
        assert yates(Z, yates(diag(1, -2), yates(ZT, v))) == yates(H, v)        # two zeta calls give H
        assert mobius(zeta(v)) == v


# ---------- convolutions ----------
def check_convolutions():
    for m in range(1, 6):
        n = 2 ** m
        f = [(5 * i * i + i + 2) % 17 - 8 for i in range(n)]
        g = [(3 * i * i * i + 7 * i + 1) % 19 - 9 for i in range(n)]
        union = [0] * n
        disjoint = [0] * n
        for a, b in product(range(n), repeat=2):
            union[a | b] += f[a] * g[b]
            if a & b == 0:
                disjoint[a | b] += f[a] * g[b]
        zf, zg = zeta(f), zeta(g)
        assert zeta(union) == [x * y for x, y in zip(zf, zg)]                     # (10)
        ones = [1] * n
        with_ones = [0] * n
        for a, b in product(range(n), repeat=2):
            with_ones[a | b] += f[a] * ones[b]
        assert with_ones == zeta([2 ** bin(a).count("1") * f[a] for a in range(n)])   # (11)
        # ranked zeta transforms: 3(m+1) transforms and a truncated polynomial product per point
        pc = [bin(s).count("1") for s in range(n)]
        F = [zeta([f[s] if pc[s] == i else 0 for s in range(n)]) for i in range(m + 1)]
        G = [zeta([g[s] if pc[s] == i else 0 for s in range(n)]) for i in range(m + 1)]
        R = [[sum(F[i][s] * G[k - i][s] for i in range(k + 1)) for s in range(n)] for k in range(m + 1)]
        h = [mobius(R[k]) for k in range(m + 1)]
        assert [h[pc[s]][s] for s in range(n)] == disjoint
        dz = [0] * n                                                 # disjoint convolution with g = 1 is zeta
        for a, b in product(range(n), repeat=2):
            if a & b == 0:
                dz[a | b] += f[a]
        assert dz == zf


def check_characteristic_two():
    det_h = H[0][0] * H[1][1] - H[0][1] * H[1][0]
    assert det_h % 2 == 0                      # H is singular mod 2
    assert (-2) % 2 == 0                       # the diagonal in H = Z diag(1,-2) Z^T degenerates mod 2
    assert [[x % 2 for x in row] for row in H] == [[1, 1], [1, 1]]


if __name__ == "__main__":
    n6, n9 = check_seed_identities()
    check_tensor_powers()
    check_convolutions()
    check_characteristic_two()
    print(f"PASS: identities (1),(3),(5); (6) at {n6} parameters incl. F_9 and F_25; (7)-(9) at {n9} pairs (r,x);")
    print("      tensor powers as matrices for m <= 4 and as transforms up to N = 256;")
    print("      union convolution, its g = 1 specialisation, ranked subset convolution for m <= 5;")
    print("      characteristic-two obstruction.")
