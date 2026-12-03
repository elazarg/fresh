"""Exact characteristic-polynomial and weight checks for nested Gauss rules."""
from sympy import Poly, QQ, Rational, Symbol

x = Symbol("x")


def constant(value):
    return Poly(value, x, domain=QQ)


def characteristic(diagonal, bonds):
    p, q = constant(0), constant(1)
    for index, value in enumerate(diagonal):
        bond = bonds[index - 1] if index else 0
        p, q = q, constant(x - value) * q - bond**2 * p
    return q


def numer(diagonal, bonds):
    return characteristic(diagonal[1:], bonds[1:])


def moments(diagonal, bonds, degree):
    state = [1] + [0] * (len(diagonal) - 1)
    result = []
    for _ in range(degree + 1):
        result.append(state[0])
        next_state = [value * entry for value, entry in zip(diagonal, state)]
        for i, bond in enumerate(bonds):
            next_state[i] += bond * state[i + 1]
            next_state[i + 1] += bond * state[i]
        state = next_state
    return result


def extension_family(regime):
    diagonal, bonds = [0, 3], [2]
    n = len(diagonal)
    for level in range(1, 4):
        a = Rational(1, 2**(4*n))
        b = a
        if regime == "retain":
            b *= 2**level
        if regime == "move":
            a *= 2**level
        old_p = characteristic(diagonal, bonds)
        old_q = numer(diagonal, bonds)
        new_diagonal = diagonal + [-1] + diagonal[::-1]
        new_bonds = bonds + [a, b] + bonds[::-1]
        new_p = characteristic(new_diagonal, new_bonds)
        new_q = numer(new_diagonal, new_bonds)
        factor = new_p.exquo(old_p)
        assert new_p.gcd(new_p.diff()).degree() == 0
        if level == 1:
            # The first seed has center -1 and the other node 4.
            assert factor.count_roots(-2, 0) == 2
            assert factor.count_roots(3, 5) == 1
        ratio = b**2 / (a**2 + b**2)
        # At each old root the spectral weight is Q/P'; test all roots at once.
        assert (new_q - ratio * old_q * factor).rem(old_p).is_zero
        assert moments(diagonal, bonds, 2*n - 1) == moments(new_diagonal, new_bonds, 2*n - 1)
        diagonal, bonds = new_diagonal, new_bonds
        n = len(diagonal)
    return n


def nesting_without_reflection():
    left, left_bonds = [0, 3], [2]
    p, q = characteristic(left, left_bonds), numer(left, left_bonds)
    diagonal = [0, 3, -1, 0, 3]
    bonds = [2, 1, 1, 2]
    pp, qq = characteristic(diagonal, bonds), numer(diagonal, bonds)
    pp.exquo(p)
    ratios = [qq(lam) * p.diff()(lam) / (pp.diff()(lam) * q(lam)) for lam in [-1, 4]]
    assert ratios == [Rational(4, 5), Rational(1, 5)]
    return ratios


if __name__ == "__main__":
    for regime in ("halve", "retain", "move"):
        print(f"{regime}: nested rules verified through {extension_family(regime)} nodes.")
    print("Nonreflected isospectral extension retains weight ratios", nesting_without_reflection())
