"""TM29–31, TM33. Numerical checks for residues, common zeros and reweighted menus."""
from itertools import product
from math import log2
import numpy as np


def vote():
    count = 0
    for N in (2,4):
        grid = (np.arange(8*N)+.5)*np.pi/(4*N)
        for b in (-1,1):
            rows = []
            for x, y in product(range(N), product((-1,1),repeat=N)):
                if y[x] == b:
                    rows.append(np.asarray(y) @ np.cos(np.outer(np.arange(N)-x,grid))/(2*N))
            for s in (1,2,4,8,16):
                if s > 4*N:
                    continue
                mus = np.array(rows).reshape(len(rows),s,-1).mean(axis=1)
                np.testing.assert_allclose(mus.mean(axis=1), b/(2*N),atol=1e-14)
                assert np.max((mus**2).mean(axis=1)) <= 1/(N*s)+1e-14
                for t in {1,min(s*s,3),s*s}:
                    for alpha in (1/(8*np.sqrt(t)), 2*np.pi/np.ceil(16*np.pi*np.sqrt(t))):
                        terms = np.cos(alpha)+1j*np.sin(alpha)*mus
                        # All ordered pairs, alternating to produce t blocks.
                        signed = b*(terms[:,None,:]**((t+1)//2)*terms[None,:,:]**(t//2)).imag.mean(axis=2)
                        assert np.min(signed) >= np.sqrt(t)/(80*N)
                        count += signed.size
    print("TM29, TM33: alternating streams and voting budgets",count)


def shifts():
    N = 512
    n = N//8
    D = 4*(n-1)
    L = 2*D+1
    g = (np.arange(4*N)+.5)*np.pi/(4*N)
    l = np.arange(-D,D+1)
    t = 2*np.pi*l/L
    d = np.arange(1,D+1)
    def vec(x):
        return np.exp(1j*np.outer(np.arange(n),x))/np.sqrt(n)
    def basis(x):
        return np.linalg.qr(vec(np.r_[x,-x]))[0]
    fixed = basis(g[[100, 509, 1417]])
    origin = vec([0])[:,0]
    grid = vec(t)
    A = origin@grid
    freq = np.exp(-1j*np.outer(d,t))
    tests = 0
    for js in ([100,147,148],[42,1800],[124,125,126]):
        menu = g[js]
        other = basis(menu)
        energies = []
        for u in 2*np.pi*np.arange(n)/n:
            offset = np.exp(-1j*u*np.arange(n))[:,None]
            h = fixed*offset
            w = origin-h@(h.conj().T@origin)
            m = other*offset
            p = m@(m.conj().T@w)
            energies.append(np.vdot(p,p).real)
            if np.linalg.norm(w-origin) > .25:
                continue
            def profile(a, times):
                v = vec(times)
                return abs(origin@v)**6*abs(a.conj()@v)**2
            f = abs(A)**6*abs(w.conj()@grid)**2
            z = f.mean()
            f /= z
            c = freq@f/L
            assert np.all(abs(c) <= 1-(d/(D+1))**2/4+1e-11)
            zero = g[[100,509,1417]]
            assert max(profile(w,np.r_[zero,-zero]-u)) < 1e-19
            q = abs(A)**6*abs(p.conj()@grid)**2/z
            if q.mean() > .5:
                continue
            correction = (q-q.mean()*f)/(1-q.mean())
            assert abs(correction.mean()) < 1e-12
            moved = freq@(2*correction)/L
            change = np.exp(-1j*d*u)
            cosine = 2*np.cos(np.outer(menu,d))
            np.testing.assert_allclose(1+cosine@(c*change).real,
                                      -1+cosine@((moved-c)*change).real,atol=1e-9)
            tests += 1
        assert np.mean(energies) <= 2*len(js)/n+1e-12
    assert tests > 50
    print("TM30: common zeros and corrections",tests)


def entropy():
    for K in (2,4,8,16,32):
        for i in range(1,50):
            a = np.arange(1,4*K+1,dtype=float)**(-i/12)
            a /= a.sum()
            tail = a[K:].sum()
            H = -a@np.log2(a)
            assert 2*H >= tail*log2(K/tail)
    print("TM31: entropy tails on 245 distributions")


if __name__ == "__main__":
    vote()
    shifts()
    entropy()
