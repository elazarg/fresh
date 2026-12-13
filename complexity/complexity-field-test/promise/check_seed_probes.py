"""Finite checks for TM20–22. Uses only the Python standard library."""
from cmath import exp
from itertools import combinations, product
from math import comb, cos, pi, prod, sin


def grid(n):
    return [(j+0.5)*pi/(4*n) for j in range(4*n)]


def convolve(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def probe_check(n=4):
    angles = grid(n)
    # Nonconstant cosine modes have zero average on the grid.
    for x, table in product(range(n), product((-1, 1), repeat=n)):
        values = []
        for t in angles:
            p = sum(a*cos((i-x)*t) for i, a in enumerate(table))
            expected = sum(a*f(x*t)*f(i*t) for i, a in enumerate(table)
                           for f in (cos, sin))/(2*n)
            assert abs(expected-p/(2*n)) < 1e-14
            values.append(p)
        assert abs(sum(values)/len(values)-table[x]) < 1e-14
    # Check all N-subsets are information sets by the cosine Vandermonde.
    for subset in combinations(angles, n):
        determinant = prod(cos(a)-cos(b) for a, b in combinations(subset, 2))
        assert abs(determinant) > 1e-15
    print("TM20 four-state means, uniform bias and", comb(4*n, n), "subsets")


def kernel_check(h=12, d=4):
    # Small shape parameters to check the kernel identities directly.
    a = [1]
    for _ in range(d):
        a = convolve(a, [1]*h)
    coeff = [sum(v*u for v, u in zip(a, a[k:])) for k in range(len(a))]
    assert coeff[0]*len(a) >= h**(2*d)
    assert max(coeff) == coeff[0]
    u = pi/3
    for theta in grid(64):
        def kernel(t):
            return abs(sum(exp(1j*t*j) for j in range(h)))**(2*d)/coeff[0]
        shifted = (kernel(theta-u)+kernel(theta+u))/2
        expanded = 1+2*sum(v*cos(k*u)*cos(k*theta)/coeff[0]
                           for k, v in enumerate(coeff) if k)
        assert abs(shifted-expanded) < 1e-11
        if abs(theta-u) >= 2*pi/h:
            assert shifted <= len(a)*2**(-2*d)
    print("TM21 integer convolution and shifted kernel checked")


def translation_check(n=16):
    angles = grid(n)
    s = n//4+1
    eps = 1e-12
    for menu in combinations(angles, 2):
        points = [exp(1j*sign*t) for t in menu for sign in (-1, 1)]
        delta = [0]*4
        for i, z in enumerate(points):
            basis = [2*eps*cos(menu[i//2])*z**(-s)]
            for j, other in enumerate(points):
                if i != j:
                    basis = convolve(basis, [-other/(z-other), 1/(z-other)])
            delta = [x+y for x, y in zip(delta, basis)]
        assert max(abs(x.imag) for x in delta) < 1e-17
        assert sum(map(abs, delta)) <= 8*eps*(4*n)**3
        for t in menu:
            effect = sum(x.real*cos((s+i)*t) for i, x in enumerate(delta))
            assert abs(effect-2*eps*cos(t)) < 1e-17
    print("TM21 matched all", comb(4*n, 2), "two-probe menus")


if __name__ == '__main__':
    probe_check()
    kernel_check()
    translation_check()
