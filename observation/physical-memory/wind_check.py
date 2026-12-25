#!/usr/bin/env python3
"""Checks for WIND.md: which one-parameter groups of conformal maps move people slower than signals for unlimited time."""
import itertools, math
import numpy as np

rng = np.random.default_rng(5)
exp = lambda A: np.linalg.matrix_power(sum((np.linalg.matrix_power(A / 64, k) / math.factorial(k) for k in range(12)), np.zeros_like(A)), 64)

# --------------------------------------------------- the blocks of a skew map, with form G: K'G + GK = 0
def split(A):                                                               # E + E* with K = (A, -A'), signature (n, n)
    n = len(A); Z = np.zeros((n, n)); return np.block([[A, Z], [Z, -A.T]]), np.block([[Z, np.eye(n)], [np.eye(n), Z]])
def chain(n, sign):                                                         # one nilpotent block of odd size n
    return np.eye(n, k=-1), np.array([[sign * (-1) ** i if i + j == n - 1 else 0 for j in range(n)] for i in range(n)], float)
J = np.array([[0, -1.], [1, 0]]); O, I2 = np.zeros((2, 2)), np.eye(2)
def turn(w, sign): return w * J, sign * I2
def spun(w, m, sign):                                                       # turning by w tensored with a nilpotent block of size m
    N, G = chain(m, 1) if m % 2 else (np.eye(2, k=-1), np.array([[0, 1.], [-1, 0]]))
    return np.kron(np.eye(m), w * J) + np.kron(N, I2), sign * np.kron(G, I2 if m % 2 else J)
def blocks():
    r = lambda a, b: rng.uniform(a, b)
    return {'line+': (np.zeros((1, 1)), np.eye(1)), 'line-': (np.zeros((1, 1)), -np.eye(1)), 'turn+': turn(r(.2, 2), 1), 'turn-': turn(r(.2, 2), -1),
            'boost': split(np.array([[r(.3, 1.2)]])), 'nil3+': chain(3, -1), 'nil3-': chain(3, 1), 'nil5': chain(5, 1), 'nil22': split(np.array([[0, 1.], [0, 0]])),
            'boost2': split(np.array([[1, 1.], [0, 1]])), 'spiral': split(r(.3, 1) * I2 + r(.3, 1.5) * J), 'spun2': spun(r(.3, 1.5), 2, 1), 'spun3': spun(r(.3, 1.5), 3, 1)}
def signature(G): e = np.linalg.eigvalsh(G); return int((e < 0).sum()), int((e > 0).sum())

def allowed(names):
    """The answer of the theorem."""
    n = sorted(x for x in names if x not in ('line+', 'turn+'))
    return n in (['nil3-'], ['boost', 'line-'], ['boost', 'boost'], ['boost', 'nil3+'], ['nil5'], ['boost2'])

def lightlike(G, m):
    """Random null vectors for the form G."""
    e, V = np.linalg.eigh(G); a, b = rng.normal(size=(m, (e < 0).sum())), rng.normal(size=(m, (e > 0).sum())) * np.exp(rng.normal(0, 1.2, size=(m, (e > 0).sum())))
    a /= np.linalg.norm(a, axis=1)[:, None]; b /= np.linalg.norm(b, axis=1)[:, None]; w = np.hstack([a, b]) / np.sqrt(abs(e)); return w @ V.T

def groups():
    names = list(blocks()); sig = {k: signature(G) for k, (K, G) in blocks().items()}; seen = yes = 0
    for D in (3, 4, 5):
        for r in range(1, D + 3):
            for c in itertools.combinations_with_replacement(names, r):
                if tuple(map(sum, zip(*(sig[x] for x in c)))) != (2, D): continue
                parts = [blocks()[x] for x in c]; n = D + 2; K, G = np.zeros((n, n)), np.zeros((n, n)); i = 0
                for k, g in parts: j = i + len(k); K[i:j, i:j] = k; G[i:j, i:j] = g; i = j
                assert abs(K.T @ G + G @ K).max() < 1e-12
                Y = lightlike(G, 6000); ok = np.ones(len(Y), bool); size = (Y ** 2).sum(1)
                grid = list(np.arange(1, 241) * .1) + [2 * math.pi / abs(k[1, 0]) for x, (k, g) in zip(c, parts) if x == 'turn-']
                for s in grid:
                    g = np.einsum('ij,ij->i', Y @ G, Y @ exp(s * K).T); ok &= g > 1e-9 * size
                assert ok.any() == allowed(c), (D, c, ok.sum()); seen += 1; yes += allowed(c)
    print(f'  {seen} kinds of flows in 2, 3 and 4 dimensions of space: {yes} move people in some region forever slower than signals, as listed')

# --------------------------------------------------- the same in spacetime, coordinates (t, x, y), signals 45 degrees
def null(u, v, y): return np.array([(u + v) / 2, (v - u) / 2, y])
def rot(a): return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
def lorentz(K1, s): return exp(s * K1)
R3 = np.array([[0, 0, 0], [0, 0, -1.], [0, 1, 0]]); B3 = np.array([[0, 1., 0], [1, 0, 0], [0, 0, 0]]); P3 = R3 + np.array([[0, 0, 1.], [0, 0, 0], [1, 0, 0]])
def hyper(p): r, a = p; return np.array([math.cosh(r), math.sinh(r) * math.cos(a), math.sinh(r) * math.sin(a)])
PATHS = {
    'parallel': (lambda p, s: np.array([s, *p]), lambda: rng.uniform(-.5, .5, 2)),
    'turntable': (lambda p, s: np.array([s, *(rot(.8 * s) @ p)]), lambda: rng.uniform(-.5, .5, 2)),
    'flying apart': (lambda p, s: math.exp(s) * hyper(p), lambda: (rng.uniform(0, .6), rng.uniform(0, 6))),
    'apart and turning': (lambda p, s: math.exp(s) * lorentz(.6 * R3, s) @ hyper(p), lambda: (rng.uniform(0, .6), rng.uniform(0, 6))),
    'apart and pushed': (lambda p, s: math.exp(s) * lorentz(.5 * B3, s) @ hyper(p), lambda: (rng.uniform(0, .6), rng.uniform(0, 6))),
    'apart and sliding': (lambda p, s: math.exp(s) * lorentz(.4 * P3, s) @ hyper(p), lambda: (rng.uniform(0, .6), rng.uniform(0, 6))),
    'cusp': (lambda p, s: null(p[0] + s, 2 * (p[0] ** 2 / 2 + p[1]) * s + p[0] * s * s + s ** 3 / 3, p[0] ** 2 / 2 + p[1] + p[0] * s + s * s / 2), lambda: (rng.uniform(-.5, .5), rng.uniform(.4, 1.5))),
    'doubling': (lambda p, s: null(p[0] + s, (p[1] ** 2 / 2 + 1) * math.exp(2 * s), p[1] * math.exp(s)), lambda: (rng.uniform(-.5, .5), rng.uniform(-.7, .7))),
}
def square(X, Y): Z = Y - X; return Z[1] ** 2 + Z[2] ** 2 - Z[0] ** 2
def arrive(path, a, s, b):
    """First clock reading at which person b can have news of person a at reading s."""
    X = path(a, s); late = lambda t: (lambda Y: Y[0] > X[0] and square(X, Y) < 0)(path(b, t)); lo, hi = s - 1, s + 1
    while late(lo): lo -= 1
    while not late(hi): hi += 1
    for _ in range(60):
        m = (lo + hi) / 2
        if late(m): hi = m
        else: lo = m
    return hi
def people():
    for name, (path, pick) in PATHS.items():
        worst = 0
        for _ in range(12):
            a, b, c = pick(), pick(), pick()
            for s in (-1.5, 0, 1.2): assert square(path(a, s), path(a, s + .01)) < 0 and square(path(a, s), path(a, s + 3)) < 0
            for x, y in ((a, b), (b, c)):
                d = [arrive(path, x, s, y) - s for s in (-1.5, -.3, .8)]; assert max(d) - min(d) < 1e-5, (name, d)
            go = lambda *w: sum(arrive(path, x, 0, y) for x, y in zip(w, w[1:])); worst = max(worst, abs(go(a, b, c, a) - go(a, c, b, a)))
        still = name in ('parallel', 'flying apart'); assert (worst < 1e-5) == still, (name, worst)
        print(f'  {name}: constant delays, loops {"equal" if still else f"differ by up to {worst:.2f}"}')

if __name__ == '__main__':
    print('all flows'); groups(); print('the same as people in a plane'); people(); print('ok')
