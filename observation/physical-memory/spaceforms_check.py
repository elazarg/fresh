#!/usr/bin/env python3
"""Finite checks for SPACEFORMS.md on cyclic actions on odd-dimensional spheres."""
from cmath import exp
from itertools import combinations_with_replacement
from math import acos, gcd, pi, sqrt


def units(k):
    return [j for j in range(1, k//2+1) if gcd(j, k) == 1]


def angle(j, k):
    return min(j % k, (-j) % k)


def smallest(k, weights, power):
    """Complex coordinate indices with the smallest allowed rotation for this order."""
    divisor = gcd(k, power)
    return tuple(i for i, w in enumerate(weights) if angle(power*w, k) == divisor)


def dimensions(k, weights):
    return tuple(2*len(smallest(k, weights, j)) for j in range(1, k))


def powers(k, weights):
    for j in range(1, k):
        order = k//gcd(j, k)
        # The unit powers of the element, up to inversion, separate the planes.
        indices = [i for a in units(order) for i in smallest(k, weights, j*a)]
        assert sorted(indices) == list(range(len(weights)))
        recovered = []
        for a in units(order):
            recovered += [angle(pow(a, -1, order), order)]*len(smallest(k, weights, j*a))
        original = [angle(j*w, k)//gcd(j, k) for w in weights]
        assert sorted(recovered) == sorted(original)


def arc(x, y):
    dot = sum((a.conjugate()*b).real for a, b in zip(x, y))
    return acos(max(-1, min(1, dot)))


def trips(k, weights, j):
    order = k//gcd(k, j)
    active = smallest(k, weights, j)
    if order <= 2 or not active:
        return 0
    h = 2*pi/order
    x = tuple(complex((i+1) if i in active else 0) for i in range(len(weights)))
    norm = sqrt(sum(abs(z)**2 for z in x))
    x = tuple(z/norm for z in x)
    start = x
    turn = tuple(exp(2j*pi*((w*j) % k)/k) for w in weights)
    for _ in range(2*order):
        y = tuple(a*b for a, b in zip(x, turn))
        norm = sqrt(sum(abs(a+b)**2 for a, b in zip(x, y)))
        w = tuple((a+b)/norm for a, b in zip(x, y))
        assert abs(arc(x, y)-h) < 1e-9
        assert abs(arc(x, w)-h/2) < 1e-9 and abs(arc(y, w)-h/2) < 1e-9
        x = w
    assert all(abs(a-b) < 1e-9 for a, b in zip(x, start))
    return 1


def main():
    count = half = 0
    for k in range(3, 25):
        for weights in combinations_with_replacement(units(k), 3):
            powers(k, weights)
            count += 1
            if k <= 12:
                half += sum(trips(k, weights, j) for j in range(1, k))
    print(f'{count} cyclic actions on the 5-sphere, orders 3 through 24, all powers recovered')
    print(f'{half} midpoint circuits checked numerically')

    # The order and even every marked minimum displacement agree, since every
    # angle occurs. The multiplicities distinguish the actions under every
    # automorphism of the deck group. Both diameters are pi/2 on unit covers.
    k = 7
    x, y = (1, 1, 1, 2, 3), (1, 1, 2, 2, 3)
    assert all(min(angle(j*w, k) for w in x) == min(angle(j*w, k) for w in y) == 1
               for j in range(1, k))
    assert all(dimensions(k, x) != dimensions(k, [a*w for w in y]) for a in range(1, k))
    print('Order 7 on the 9-sphere: equal minimum displacements, distinct multiplicities')


if __name__ == '__main__':
    main()
