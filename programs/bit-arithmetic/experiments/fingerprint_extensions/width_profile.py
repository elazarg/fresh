"""First failing word width and a witness for polynomial MBA, optionally under per-bit guards."""
import argparse
import ast
from dataclasses import asdict, dataclass
from functools import lru_cache
from itertools import product
import json
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from mbatool import MBA, p_add, p_deg, p_eval
from rulecheck import ev, names_of, parse
from universal import universal_points


@dataclass
class Profile:
    first_failure: int | None
    witness: dict | None
    probes: int
    allowed_patterns: int


def bit_table(node, parser):
    if isinstance(node, ast.Name):
        return parser.tt[node.id]
    if isinstance(node, ast.Constant) and type(node.value) is int and node.value == 0:
        return 0
    if isinstance(node, ast.UnaryOp):
        if isinstance(node.op, ast.Invert):
            return parser.full ^ bit_table(node.operand, parser)
        if isinstance(node.op, ast.USub) and isinstance(node.operand, ast.Constant) and node.operand.value == 1:
            return parser.full
    if isinstance(node, ast.BinOp):
        a, b = bit_table(node.left, parser), bit_table(node.right, parser)
        if isinstance(node.op, ast.BitAnd): return a & b
        if isinstance(node.op, ast.BitOr): return a | b
        if isinstance(node.op, ast.BitXor): return a ^ b
    raise ValueError("guard operands must be uniform bitwise functions")


def guard_mask(tree, parser):
    if not isinstance(tree, ast.Compare) or len(tree.ops) != 1 or not isinstance(tree.ops[0], ast.Eq):
        raise ValueError("expected a bitwise equality in each guard")
    return parser.full ^ (bit_table(tree.left, parser) ^ bit_table(tree.comparators[0], parser))


@lru_cache(maxsize=None)
def nodes(r, d):
    if r == 0 or d == 0:
        return ((0,) * r,)
    if d == 1:
        return ((0,) * r,) + tuple(tuple(int(i == j) for i in range(r)) for j in range(r))
    if r == 1:
        return tuple((i,) for i in range(d+1))
    # The existing table generator enumerates exponent tuples before filtering by degree.
    if comb(r+d, d) > 1000 or (d+1)**r > 1_000_000:
        raise ValueError("outside experiment table budget")
    return universal_points(r, d)[0]


def profile(lhs, rhs, guards=()):
    trees = [ast.parse(expr.strip(), mode="eval").body for expr in (lhs, rhs, *guards)]
    names = sorted({n.id for tree in trees for n in ast.walk(tree) if isinstance(n, ast.Name)})
    if len(names) > 8:
        raise ValueError("outside experiment variable budget")
    parser = MBA(names)
    allowed = parser.full
    for tree in trees[2:]:
        allowed &= guard_mask(tree, parser)
    colours = [c for c in range(parser.M) if allowed & (1 << c)]
    if not colours:
        return Profile(None, None, 0, 0)
    diff = p_add(parser.poly(lhs), parser.poly(rhs), -1)
    return polynomial_profile(parser, diff, colours)


def polynomial_profile(parser, diff, colours, suffix=(), low_bits=0):
    if not diff:
        return Profile(None, None, 0, len(colours))
    low_terms = parser.minterms(suffix, low_bits)
    nodeset = nodes(len(colours)-1, p_deg(diff))
    first = witness = None
    for node in nodeset:
        terms = [0] * parser.M
        terms[colours[0]] = -1 - sum(node)
        for c, t in zip(colours[1:], node):
            terms[c] = t
        delta = p_eval(diff, [(v << low_bits) + low for v, low in zip(terms[1:], low_terms)])
        if delta:
            width = (delta & -delta).bit_length()
            if first is None or width < first:
                first = width
                mask = (1 << width) - 1
                witness = {v: (((sum(t for c, t in enumerate(terms) if c & (1 << i)) << low_bits)
                                + (suffix[i] if low_bits else 0)) & mask)
                           for i, v in enumerate(parser.vars)}
    return Profile(first, witness, len(nodeset), len(colours))


def low_mask_profile(lhs, rhs, bits=1):
    """Split input suffixes to handle nonnegative literal masks smaller than 2**bits."""
    a, b = parse(lhs), parse(rhs)
    names = names_of(a, b)
    if bits < 1 or bits > 8 or bits*len(names) > 8:
        raise ValueError("outside suffix enumeration budget")
    parser = MBA(names)
    colours = list(range(parser.M))
    best = None
    total = 0
    for suffix in product(range(1 << bits), repeat=len(names)):
        env = dict(zip(names, suffix))
        class Specialize(ast.NodeTransformer):
            def visit_BinOp(self, node):
                # Construct a new node so no suffix can mutate the next one's input.
                left, right = self.visit(node.left), self.visit(node.right)
                if isinstance(node.op, (ast.BitAnd, ast.BitOr, ast.BitXor)):
                    for mask, value in ((left, right), (right, left)):
                        if not isinstance(mask, ast.Constant) or not 0 <= mask.value < 1 << bits:
                            continue
                        lo = ev(value, env, bits)
                        if isinstance(node.op, ast.BitAnd):
                            return ast.Constant(lo & mask.value)
                        new_lo = (lo | mask.value) if isinstance(node.op, ast.BitOr) else (lo ^ mask.value)
                        if new_lo == lo:
                            return value
                        return ast.BinOp(value, ast.Add(), ast.Constant(new_lo - lo))
                return ast.BinOp(left, node.op, right)

            def visit_UnaryOp(self, node):
                return ast.UnaryOp(node.op, self.visit(node.operand))

        specialize = Specialize()
        polynomials = [parser.poly(ast.unparse(specialize.visit(t.body))) for t in (a,b)]
        diff = p_add(polynomials[0], polynomials[1], -1)
        p = polynomial_profile(parser, diff, colours, suffix, bits)
        total += p.probes
        if p.first_failure is not None and (best is None or p.first_failure < best.first_failure):
            best = p
    return Profile(best.first_failure if best else None, best.witness if best else None, total, parser.M)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lhs")
    parser.add_argument("rhs")
    parser.add_argument("--guard", action="append", default=[], help="repeat for a conjunction")
    parser.add_argument("--low-mask-bits", type=int, help="use an unguarded suffix split for small literal masks")
    args = parser.parse_args()
    if args.low_mask_bits is not None and args.guard:
        parser.error("the suffix-split experiment accepts unguarded expressions only")
    result = (profile(args.lhs, args.rhs, args.guard) if args.low_mask_bits is None
              else low_mask_profile(args.lhs, args.rhs, args.low_mask_bits))
    print(json.dumps(asdict(result)))

