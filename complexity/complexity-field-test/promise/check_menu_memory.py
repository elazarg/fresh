"""TM34–35. Check tree coefficients, implementation and changing sign biases."""
from itertools import product
from math import ceil, exp, prod
import numpy as np


def tree(k, L):
    p, a, m = [0.5], [], []
    for i in range(k+1):
        n = ceil((1 if i == k else L)/p[-1])
        m.append(n)
        a.append(n*p[-1]/(1-p[-1]))
        p.append((1-p[-1])**n)
    return m, p, a


def coefficients():
    for k, L in product((1, 2, 4, 10, 20), (2, 3, 4, 6, 8)):
        m, p, a = tree(k, L)
        G = prod(a)
        mass, linear = 1/(8*G), 1
        for i, n in enumerate(m):
            assert p[i] <= .5 and p[i+1] >= exp(-2*(L+1))
            mass = np.expm1(n*np.log1p(mass*p[i]/(1-p[i])))
            linear *= -n*p[i]/(1-p[i])
        assert mass <= 1 and p[-1] >= exp(-3)
        assert np.isclose(linear, (-1)**(k+1)*G, rtol=1e-12)
    print("TM34: 25 absolute coefficient and derivative checks")


def evaluate(means, fanins):
    probs = (1+means)/2
    for n in fanins:
        probs = (1-probs.reshape(-1,n)).prod(axis=1)
    return probs.item()


def stream(bits, fanins):
    # state zero is active, i+1 skips through the end of level i
    spans = np.cumprod(fanins)
    state = 0
    for pos, bit in enumerate(bits, 1):
        for i, span in enumerate(spans):
            if state > i+1:
                continue
            hit = state == i+1 or bit
            if pos % span:
                state = i+1 if hit else 0
                break
            bit = not hit
            state = 0
    return bit


def width():
    rng = np.random.default_rng(34)
    for m in ([2,2,2], [3,2], [2,2,2,2]):
        for bits in product((0,1), repeat=prod(m)):
            assert stream(bits,m) == evaluate(2*np.array(bits)-1,m)
    m = tree(2,2)[0]
    for _ in range(150):
        bits = rng.random(prod(m)) < rng.uniform(.1,.9)
        assert stream(bits,m) == evaluate(2*bits.astype(int)-1,m)
    print("TM34: streaming skip states agree with batch gates")


def changing():
    rng = np.random.default_rng(35)
    for N, s, k, b in product((4,8),(1,2,4),(1,2),(-1,1)):
        m, p, a = tree(k,2)
        G = prod(a)
        grid = (np.arange(8*N)+.5)*np.pi/(4*N)
        modes = np.cos(np.outer(np.arange(N),grid)).reshape(N,s,-1).mean(axis=1)
        y = rng.choice([-1,1],(prod(m),N))
        x = rng.integers(N,size=len(y))
        y[np.arange(len(y)),x] = b
        mus = np.einsum('ij,ijk->ik',y,modes[abs(np.arange(N)-x[:,None])])/(2*N)
        assert np.max(abs(mus)) <= 3/s
        np.testing.assert_allclose(mus.mean(axis=1),b/(2*N),atol=1e-13)
        eta = .0001*min(1,s/G)
        gain = b*(-1)**(k+1)*np.mean([evaluate(eta*row,m)-p[-1] for row in mus.T])
        assert gain >= p[-1]*eta*G/(4*N)
    print("TM35: 24 changing streams, averaging over every residue")


if __name__ == "__main__":
    coefficients()
    width()
    changing()
