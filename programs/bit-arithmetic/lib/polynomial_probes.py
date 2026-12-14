"""Exact modular probes for arithmetic expressions with integer coefficients."""

import ast
from itertools import product
from math import prod


class OutsideFragment(ValueError):
    """The syntax or size exceeds the checker implemented here."""


def parse(expr):
    return ast.parse(expr.strip(), mode="eval").body


def variables(node):
    return sorted({n.id for n in ast.walk(node) if isinstance(n, ast.Name)})


def evaluate(node, env):
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return node.value
    if isinstance(node, ast.Name):
        return env[node.id]
    if isinstance(node, ast.UnaryOp):
        a = evaluate(node.operand, env)
        if isinstance(node.op, ast.USub):
            return -a
        if isinstance(node.op, ast.UAdd):
            return a
        if isinstance(node.op, ast.Invert):
            return -1 - a
    if isinstance(node, ast.BinOp):
        a, b = evaluate(node.left, env), evaluate(node.right, env)
        if isinstance(node.op, ast.Add):
            return a + b
        if isinstance(node.op, ast.Sub):
            return a - b
        if isinstance(node.op, ast.Mult):
            return a * b
    raise OutsideFragment("expected an integer polynomial over +, -, *, and complement")


def support(node, limit):
    """A conservative set of monomials, before any coefficient cancellations."""
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return {()} if node.value else set()
    if isinstance(node, ast.Name):
        return {(node.id,)}
    if isinstance(node, ast.UnaryOp):
        terms = support(node.operand, limit)
        if isinstance(node.op, ast.Invert):
            return terms | {()}
        if isinstance(node.op, (ast.USub, ast.UAdd)):
            return terms
    if isinstance(node, ast.BinOp):
        a, b = support(node.left, limit), support(node.right, limit)
        if isinstance(node.op, (ast.Add, ast.Sub)):
            terms = a | b
        elif isinstance(node.op, ast.Mult):
            if len(a) * len(b) > limit:
                raise OutsideFragment("product exceeds monomial budget")
            terms = {tuple(sorted(x + y)) for x in a for y in b}
        else:
            raise OutsideFragment("expected an arithmetic operator")
        if len(terms) > limit:
            raise OutsideFragment("too many monomials")
        return terms
    raise OutsideFragment("expected an integer polynomial")


def probe_plan(left, right, names, limit):
    terms = support(left, limit) | support(right, limit)
    if len(terms) > limit:
        raise OutsideFragment("combined monomial budget exceeded")
    if all(len(set(t)) == len(t) for t in terms):
        # The subset-incidence matrix on any family of squarefree supports is unitriangular.
        return sorted({tuple(int(n in t) for n in names) for t in terms}), terms
    points = set()
    for term in terms:
        bounds = [term.count(n) + 1 for n in names]
        if prod(bounds) > limit:
            raise OutsideFragment("Newton table exceeds probe budget")
        points.update(product(*(range(n) for n in bounds)))
        if len(points) > limit:
            raise OutsideFragment("Newton table exceeds probe budget")
    return sorted(points), terms


def compare(lhs, rhs, modulus, limit=16384):
    if type(modulus) is not int or modulus < 1:
        raise ValueError("modulus must be positive")
    a, b = parse(lhs), parse(rhs)
    names = sorted(set(variables(a)) | set(variables(b)))
    points, _ = probe_plan(a, b, names, limit)
    for i, p in enumerate(points, 1):
        env = dict(zip(names, (v % modulus for v in p)))
        if (evaluate(a, env) - evaluate(b, env)) % modulus:
            return dict(equal=False, probes=i, witness=env)
    return dict(equal=True, probes=len(points))
