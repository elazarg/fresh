"""Referee check for invisible_group_flips.md on small NONABELIAN groups of odd order
(Codex's checker only walks one orbit on the group of order 21).

Uses only the reflection criterion (site a is silent  <=>  s(a x^-1 a) = -s(x) for x != a),
which is re-verified here against the raw pair readings on random configurations.
For candidate silent sets {e,b} and {e,b,c} (left translation makes e WLOG) the
constraints "x and R_a(x) carry opposite signs" are solved by union-find with parity:
  * every pair {e,b} must be feasible, with exactly 2^(k+1) solutions where k is the number
    of inversion-paired T_b-orbits off <b>   (T_b(x) = b x b);
  * every triple {e,b,c} must be infeasible.
Runs in a few seconds."""
import random
from itertools import product


def semidirect(p, q, r):
    """Z_p x| Z_q with (i,j)(k,l) = (i + r^j k, j + l), r of order q mod p."""
    assert pow(r, q, p) == 1 and r % p != 1
    els = list(product(range(p), range(q)))
    mul = lambda x, y: ((x[0] + pow(r, x[1], p) * y[0]) % p, (x[1] + y[1]) % q)
    return els, mul


def heisenberg3():
    els = list(product(range(3), repeat=3))
    mul = lambda x, y: ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3, (x[2] + y[2] + x[0] * y[1]) % 3)
    return els, mul


def z9z3():
    els = list(product(range(9), range(3)))
    mul = lambda x, y: ((x[0] + pow(4, x[1], 9) * y[0]) % 9, (x[1] + y[1]) % 3)
    return els, mul


def table(els, mul):
    idx = {g: i for i, g in enumerate(els)}
    n = len(els)
    M = [[idx[mul(a, b)] for b in els] for a in els]
    e = next(i for i in range(n) if all(M[i][j] == j for j in range(n)))
    inv = [next(j for j in range(n) if M[i][j] == e) for i in range(n)]
    # associativity spot check and nonabelian check
    rng = random.Random(1)
    for _ in range(300):
        a, b, c = (rng.randrange(n) for _ in range(3))
        assert M[M[a][b]][c] == M[a][M[b][c]]
    assert any(M[a][b] != M[b][a] for a in range(n) for b in range(n))
    return M, e, inv


class Parity:
    def __init__(self, n):
        self.p = list(range(n)); self.d = [0] * n; self.ok = True; self.comp = n
    def find(self, x):
        path = []
        while self.p[x] != x:
            path.append(x); x = self.p[x]
        acc = 0
        for y in reversed(path):
            acc ^= self.d[y]; self.d[y] = acc; self.p[y] = x
        return x
    def par(self, x):
        self.find(x); return self.d[x] if self.p[x] != x else 0
    def differ(self, x, y):
        rx, ry = self.find(x), self.find(y)
        px, py = self.par(x), self.par(y)
        if rx == ry:
            if px == py: self.ok = False
            return
        self.p[rx] = ry; self.d[rx] = px ^ py ^ 1; self.comp -= 1


def check(name, els, mul):
    M, e, inv = table(els, mul)
    n = len(els)
    R = [[M[M[a][inv[x]]][a] for x in range(n)] for a in range(n)]
    # criterion vs raw readings on random configurations
    rng = random.Random(7)
    for _ in range(40):
        s = [rng.choice((-1, 1)) for _ in range(n)]
        if rng.random() < 0.7:           # plant silence at a random site to exercise both branches
            a = rng.randrange(n)
            for x in range(n):
                y = R[a][x]
                if x < y: s[y] = -s[x]
        read = lambda t: [sum(t[x] * t[M[x][g]] for x in range(n)) for g in range(n)]
        base = read(s)
        for a in range(n):
            t = s[:]; t[a] = -t[a]
            assert (read(t) == base) == all(s[R[a][x]] == -s[x] for x in range(n) if x != a)

    def system(sites):
        uf = Parity(n)
        for a in sites:
            for x in range(n):
                if x != a and x < R[a][x]:
                    uf.differ(x, R[a][x])
        return uf

    pairs = triples = 0
    for b in range(n):
        if b == e: continue
        uf = system([e, b])
        assert uf.ok, (name, "pair infeasible", b)
        # predicted count: T_b orbits off <b>, paired by inversion
        seen = set(); orbits = 0; line = set()
        x = e
        while x not in line:
            line.add(x); x = M[x][b]
        for x in range(n):
            if x in seen or x in line: continue
            y = x; orbits += 1
            while y not in seen:
                seen.add(y); y = M[M[b][y]][b]
        assert orbits % 2 == 0 and uf.comp == orbits // 2 + 1, (name, b, uf.comp, orbits)
        pairs += 1
        for c in range(b + 1, n):
            if c == e: continue
            assert not system([e, b, c]).ok, (name, "three silent sites possible", b, c)
            triples += 1
    print(f"{name}: order {n}, {pairs} pairs feasible with 2^(k+1) solutions, {triples} triples all infeasible")


if __name__ == "__main__":
    check("Z7:Z3", *semidirect(7, 3, 2))
    check("Heis(3)", *heisenberg3())
    check("Z9:Z3", *z9z3())
    check("Z13:Z3", *semidirect(13, 3, 3))
    check("Z11:Z5", *semidirect(11, 5, 4))
    check("Z19:Z3", *semidirect(19, 3, 7))
