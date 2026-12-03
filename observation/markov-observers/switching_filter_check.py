"""Recover real phase axes and independently multiply their two-by-two matrices."""

from math import comb

import numpy as np
from numpy.polynomial import Polynomial
import sympy as sp


def recover_schedule(order):
    x, w = sp.symbols("x w")
    primitive = sp.integrate((1 - x**2) ** (order - 1), x)
    response = sp.Poly(primitive / primitive.subs(x, 1), x)
    length = response.degree()
    lifted = sp.Poly(
        sum(
            coefficient * (1 + w) ** j * w ** ((length - j) // 2) / 2**j
            for (j,), coefficient in response.terms()
        ),
        w,
    )
    residual = sp.Poly(w**length, w) - lifted**2
    off_circle = residual.exquo(sp.Poly((w - 1) ** (2 * order), w))
    roots = np.array([complex(root) for root in off_circle.nroots(n=30)])
    interior = [root for root in roots if abs(root) < 1]
    assert len(interior) == length - order
    root_factor = Polynomial.fromroots(interior)
    repeated_factor = Polynomial([comb(order, j) * (-1) ** (order-j)
                                  for j in range(order + 1)])
    b = root_factor * repeated_factor
    b = b / b(-1)
    assert np.max(np.abs(b.coef.imag)) < 1e-11
    b = b.coef.real
    a = np.array([float(lifted.nth(j)) for j in range(length + 1)])
    coeffs = np.array([[[a[j], b[j]], [-b[length-j], a[length-j]]]
                       for j in range(length + 1)])

    peeled = []
    identity = np.eye(2)
    for _ in range(length):
        # The right singular vector with smaller singular value spans the kernel.
        _, singular_values, right = np.linalg.svd(coeffs[0])
        assert singular_values[-1] < 2e-10
        projection = np.outer(right[-1], right[-1])
        complement = identity - projection
        assert np.linalg.norm(coeffs[-1] @ complement) < 2e-10
        coeffs = coeffs[:-1] @ complement + coeffs[1:] @ projection
        peeled.append(2 * projection - identity)
    assert np.linalg.norm(coeffs[0] - identity) < 2e-9
    return response, peeled[::-1]


def check(order):
    response, axes = recover_schedule(order)
    evaluate = sp.lambdify(response.gens[0], response.as_expr(), "numpy")
    for eta in (0.09, 0.41, 0.65, 0.32j, 0.85j, 1.47j, 2.2j):
        product = np.eye(2)
        for axis in axes:
            product = product @ (np.cosh(eta) * np.eye(2) + np.sinh(eta) * axis)
        assert abs(np.trace(product) / 2 - evaluate(np.cosh(eta))) < 2e-9
    print(f"order {order}, {len(axes)} phases, trace verified")


if __name__ == "__main__":
    for order in (2, 4, 6, 8):
        check(order)
