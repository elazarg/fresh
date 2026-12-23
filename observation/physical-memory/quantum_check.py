"""Where entanglement can and cannot change a memory model.

1. Mermin-Peres "magic square" as a shared object with two operations, row(r) and col(c).
   Sequential specification: row(r) returns three signs with product +1; col(c) returns three
   signs with product +1 (columns 0, 1) or -1 (column 2); the two answers agree on the shared
   cell.  Either order of the two operations is a legal sequential history, and an operation
   running alone may return any filling of the right parity.
   Checked here: two shared Bell pairs give a correct answer for all nine inputs with
   probability 1 and no communication; no classical strategy does better than 8 of 9.

2. A register-like object: an operation that runs alone has exactly one legal answer.
   Checked here, by linear programming over all no-signalling behaviours of two parties, for
   random two-party specifications with one-bit inputs and outputs (and "absent" as an extra
   input): a no-signalling behaviour meets the specification with certainty exactly when the
   strategy "answer as if alone" does.  (The general proof is three lines; see the notes.)

Run:  .venv/bin/python -B observation/physical-memory/quantum_check.py
"""
from fractions import Fraction
from itertools import product

import numpy as np
import z3

# ---------------------------------------------------------------- 1. magic square

I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]], dtype=complex)
k = np.kron
SQUARE = [[k(X, I2), k(I2, X), k(X, X)],
          [k(I2, Y), k(Y, I2), k(Y, Y)],
          [k(X, Y), k(Y, X), k(Z, Z)]]
COL_SIGN = [1, 1, -1]


def joint_projectors(obs):
    """Projectors onto the joint eigenspaces of three commuting +-1 observables."""
    out = {}
    for signs in product((1, -1), repeat=3):
        P = np.eye(4, dtype=complex)
        for s, O in zip(signs, obs):
            P = P @ (np.eye(4) + s * O) / 2
        if abs(np.trace(P)) > 1e-9:
            out[signs] = P
    return out


def magic_square():
    for r in range(3):
        assert np.allclose(SQUARE[r][0] @ SQUARE[r][1] @ SQUARE[r][2], np.eye(4))
        col = [SQUARE[i][r] for i in range(3)]
        assert np.allclose(col[0] @ col[1] @ col[2], COL_SIGN[r] * np.eye(4))
    # Alice holds qubits 0,1 and Bob 2,3; pair (0,2) and pair (1,3) are each (|00>+|11>)/sqrt 2
    phi = np.zeros(16, dtype=complex)
    for a, b in product(range(2), repeat=2):
        phi[(a << 3) | (b << 2) | (a << 1) | b] = 0.5
    worst = 1.0
    for r, c in product(range(3), repeat=2):
        PA = joint_projectors(SQUARE[r])
        PB = joint_projectors([SQUARE[i][c].T for i in range(3)])   # Bob measures the transposes
        good = total = 0.0
        for sa, A in PA.items():
            for sb, B in PB.items():
                p = float(np.real(phi.conj() @ np.kron(A, B) @ phi))
                total += p
                ok = (np.prod(sa) == 1 and np.prod(sb) == COL_SIGN[c] and sa[c] == sb[r])
                good += p * ok
        assert abs(total - 1) < 1e-9
        worst = min(worst, good)
    assert worst > 1 - 1e-9
    print(f'magic square with two Bell pairs: every input pair answered correctly with probability {worst:.6f}')
    rows = [s for s in product((1, -1), repeat=3) if np.prod(s) == 1]
    cols = [[s for s in product((1, -1), repeat=3) if np.prod(s) == COL_SIGN[c]] for c in range(3)]
    best = max(sum(a[r][c] == b[c][r] for r in range(3) for c in range(3))
               for a in product(rows, repeat=3) for b in product(*cols))
    assert best == 8
    print(f'best classical strategy without communication: {best} of 9 input pairs')


# ---------------------------------------------------------------- 2. solo-deterministic objects

def solo_deterministic():
    """Inputs 0, 1 or None (absent); outputs 0, 1.  A specification gives, for each pair of present
    inputs, a set of allowed output pairs; alone, input x must be answered f(x) (resp. g(y))."""
    ins = (0, 1)
    pairs = list(product((0, 1), repeat=2))
    # explicit LP over all no-signalling behaviours, for random specifications
    rng = np.random.default_rng(0)
    for _ in range(300):
        f = tuple(rng.integers(0, 2, 2)); g = tuple(rng.integers(0, 2, 2))
        allowed = {xy: {pairs[i] for i in range(4) if rng.random() < 0.6} or {pairs[0]}
                   for xy in product(ins, ins)}
        p = {(x, y, a, b): z3.Real(f'p{x}{y}{a}{b}') for x in (0, 1, 2) for y in (0, 1, 2)
             for a in (0, 1) for b in (0, 1)}                         # input 2 = absent
        s = z3.Solver()
        s.add([v >= 0 for v in p.values()])
        for x, y in product(range(3), repeat=2):
            s.add(z3.Sum([p[x, y, a, b] for a, b in pairs]) == 1)
        for x, a in product(range(3), (0, 1)):                        # A's marginal independent of y
            for y in (1, 2):
                s.add(z3.Sum([p[x, y, a, b] for b in (0, 1)]) == z3.Sum([p[x, 0, a, b] for b in (0, 1)]))
        for y, b in product(range(3), (0, 1)):
            for x in (1, 2):
                s.add(z3.Sum([p[x, y, a, b] for a in (0, 1)]) == z3.Sum([p[0, y, a, b] for a in (0, 1)]))
        for x in ins:                                                 # alone: the unique legal answer
            s.add(z3.Sum([p[x, 2, f[x], b] for b in (0, 1)]) == 1)
        for y in ins:
            s.add(z3.Sum([p[2, y, a, g[y]] for a in (0, 1)]) == 1)
        for (x, y), ok in allowed.items():
            s.add([p[x, y, a, b] == 0 for a, b in pairs if (a, b) not in ok])
        ns = s.check() == z3.sat
        solo = all((f[x], g[y]) in allowed[x, y] for x, y in product(ins, ins))
        assert ns == solo, (f, g, allowed)
    print('objects with a unique answer when run alone: a no-signalling behaviour meets the '
          'specification iff "answer as if alone" does (300 random specifications, exact LP)')


if __name__ == '__main__':
    magic_square()
    solo_deterministic()
    print('all checks passed')
