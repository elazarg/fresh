"""Numerical checks of TM26–28, including clustered menu angles."""
from itertools import product

import numpy as np


def angles(N):
    return (np.arange(4*N)+0.5)*np.pi/(4*N)


def localization():
    N = 256
    n = N//8
    D = 4*(n-1)
    L = 2*D+1
    l = np.arange(-D, D+1)
    d = np.arange(1, D+1)
    t = 2*np.pi*l/L
    a = np.array([1.])
    for _ in range(4):
        a = np.convolve(a, np.ones(n)/n)
    mass = a@a
    c = np.correlate(a, a, 'full')[D+1:]/mass
    s = d/(D+1)
    assert np.all(1-c >= s**2/4)

    def vectors(u):
        return np.exp(1j*np.outer(np.arange(n), u))/np.sqrt(n)

    # Check deterministic bounds for all corners of the hidden box.
    basis = np.exp(-1j*np.outer(d, t))-1
    weights = 1e-4/(1.+abs(l))**4
    weights[l == 0] = 0.
    assert np.all(abs(basis.real)@weights <= s**2/100)
    assert np.all(abs(basis.imag)@weights <= s/100)
    z = weights*np.cos(7*l+1.)
    h = basis@z
    origin = vectors([0])[:, 0]
    grid = vectors(t)
    A = origin@grid
    F = abs(A)**8/mass
    assert abs(F.mean()-1) < 1e-12
    centers = 2*np.pi*np.arange(n)/n
    checks = 0
    for indices in ([1], [8, 9], [318, 319, 320], [1, 526, 970]):
        menu = angles(N)[indices]
        signed = np.r_[menu, -menu]
        # Shift a fixed orthonormal basis to avoid repeated factorizations.
        fixed, _ = np.linalg.qr(vectors(signed))
        energies = []
        for u in centers:
            span = fixed*np.exp(-1j*u*np.arange(n))[:, None]
            p = span@(span.conj().T@origin)
            energy = np.vdot(p, p).real
            energies.append(energy)
            Q = abs(A)**6 * abs(p.conj()@grid)**2/mass
            if Q.mean() > .5:
                continue
            R = (Q-Q.mean()*F)/(1-Q.mean())
            assert abs(R.mean()) < 1e-12
            assert np.max(abs(R)*(1+abs(l))**6/L) <= 1e6*energy+1e-10
            delta = 2*R/L
            # Check polynomial identities irrespective of box overlap.
            moved = h+basis@delta
            transform = 2*np.cos(np.outer(menu, d))
            first = 1+transform@np.real((c+h)*np.exp(-1j*d*u))
            second = -1+transform@np.real((-c+moved)*np.exp(-1j*d*u))
            np.testing.assert_allclose(first, second, atol=1e-10)
            checks += 1
        np.testing.assert_allclose(np.mean(energies), len(signed)/n, atol=1e-12)
    assert checks >= 80
    print('TM26–27 projection traces, box bounds and', checks, 'menu couplings')


def clipping():
    # Exhaust all pairs of agreeing blocks at N=2, all ordered menus
    # of size 2, and all sign transcripts on the repeated pair.
    N = q = 2
    r = N*q
    blocks = []
    for x, y in product(range(N), product([-1, 1], repeat=N)):
        scores = np.cos(np.outer(angles(N), np.arange(N)-x))@y
        assert abs(scores.mean()-y[x]) < 1e-12
        assert (scores**2).mean() <= 2*N
        blocks.append((y[x], scores))
    menus = np.array(list(product(range(4*N), repeat=q)))
    votes = np.array(list(product([-1, 1], repeat=r)))
    W = votes.sum(axis=1)*2*N/r
    B = 1+2*N/q+4*N*N/r
    for (b, first), (label, second) in product(blocks, repeat=2):
        if b != label:
            continue
        mean = np.stack([v[menus].mean(axis=1) for v in (first, second)*2],
                        axis=1)/(2*N)
        probs = np.prod((1+votes[None, :, :]*mean[:, None, :])/2, axis=2)
        law = probs.mean(axis=0)
        np.testing.assert_allclose(law@W, b, atol=1e-12)
        assert law@(W**2) <= B
        assert b*(law@np.clip(W/(2*B), -1, 1))/2 >= 1/(8*B)
    print('TM28 clipped votes on all agreeing pairs at N=2')


if __name__ == '__main__':
    localization()
    clipping()
