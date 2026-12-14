"""Exact binary-word comparison by packed truth tables and realizable arithmetic intermediates."""

import ast
from itertools import product
from math import comb, prod

from rulecheck import ev, names_of, parse
from polynomial_probes import OutsideFragment, evaluate, probe_plan
from digit_equivalence import quadratic_columns
from universal import universal_points


def uniform(n):
    if isinstance(n, ast.Expression):
        return uniform(n.body)
    if isinstance(n, ast.Name):
        return True
    if isinstance(n, ast.Constant):
        return type(n.value) is int and n.value == 0
    if isinstance(n, ast.UnaryOp):
        if isinstance(n.op, ast.Invert):
            return uniform(n.operand)
        return (
            isinstance(n.op, ast.USub)
            and isinstance(n.operand, ast.Constant)
            and n.operand.value == 1
        )
    return (
        isinstance(n, ast.BinOp)
        and isinstance(n.op, (ast.BitAnd, ast.BitOr, ast.BitXor))
        and uniform(n.left)
        and uniform(n.right)
    )


def batches(names, patterns, lanes=64):
    for start in range(0, patterns, lanes):
        size = min(lanes, patterns - start)
        env = {
            v: sum((((start + j) >> i) & 1) << j for j in range(size))
            for i, v in enumerate(names)
        }
        yield start, size, env


def packed_compare(a, b, lanes=64):
    if type(lanes) is not int or lanes <= 0:
        raise ValueError("lane count must be positive")
    if not uniform(a) or not uniform(b):
        raise OutsideFragment("outside uniform bitwise fragment")
    names = names_of(a, b)
    for start, size, env in batches(names, 1 << len(names), lanes):
        mismatch = ev(a, env, size) ^ ev(b, env, size)
        if mismatch:
            assignment = start + (mismatch & -mismatch).bit_length() - 1
            witness = {v: (assignment >> j) & 1 for j, v in enumerate(names)}
            return dict(
                equal=False,
                method="packed",
                probes=start // lanes + 1,
                width=1,
                witness=witness,
            )
    return dict(
        equal=True, method="packed", probes=((1 << len(names)) + lanes - 1) // lanes
    )


def extract(node, atoms):
    if isinstance(node, ast.Constant):
        return node
    if isinstance(node, ast.UnaryOp) and not names_of(node):
        if isinstance(node.op, (ast.USub, ast.UAdd, ast.Invert)):
            return ast.Constant(evaluate(node, {}))
    if uniform(node):
        key = ast.dump(node)
        if key not in atoms:
            atoms[key] = (f"v{len(atoms)}", node)
        return ast.Name(atoms[key][0], ast.Load())
    if isinstance(node, ast.UnaryOp) and isinstance(
        node.op, (ast.USub, ast.UAdd, ast.Invert)
    ):
        return ast.UnaryOp(node.op, extract(node.operand, atoms))
    if isinstance(node, ast.BinOp) and isinstance(
        node.op, (ast.Add, ast.Sub, ast.Mult)
    ):
        return ast.BinOp(extract(node.left, atoms), node.op, extract(node.right, atoms))
    raise OutsideFragment(
        "operator or bitwise operand outside word-polynomial fragment"
    )


def component_images(atoms, limit):
    groups = []
    for i, node in enumerate(atoms):
        names = set(names_of(node))
        members = [i]
        for old, indices in groups.copy():
            if names & old:
                groups.remove((old, indices))
                names.update(old)
                members.extend(indices)
        groups.append((names, members))
    result = []
    for names, indices in groups:
        names = sorted(names)
        masks = [atoms[i] for i in indices]
        patterns = 1 << len(names)
        all_images = 1 << len(indices)
        witnesses = {}
        # Constructive surjectivity can finish even for a large component.
        # Otherwise enumerate every input pattern before using a restricted image.
        for assignment in [0, patterns - 1] + [1 << i for i in range(len(names))]:
            env = {v: (assignment >> i) & 1 for i, v in enumerate(names)}
            image = sum(ev(n, env, 1) << j for j, n in enumerate(masks))
            witnesses.setdefault(image, assignment)
            if len(witnesses) == all_images:
                break
        if len(witnesses) < all_images:
            if patterns > limit:
                raise OutsideFragment("joint Boolean image exceeds pattern budget")
            for start, size, env in batches(names, patterns):
                vals = [ev(n, env, size) for n in masks]
                for bit in range(size):
                    image = sum(((v >> bit) & 1) << j for j, v in enumerate(vals))
                    witnesses.setdefault(image, start + bit)
        result.append((names, indices, witnesses))
    return result


def constrained_points(images, count, degree, limit):
    q = prod(len(w) for _, _, w in images)
    if q > limit or comb(q - 1 + degree, degree) > limit:
        raise OutsideFragment("restricted intermediate table exceeds probe budget")
    patterns = []
    for local in product(*(w for _, _, w in images)):
        sig = sum(
            ((s >> i) & 1) << slot
            for s, (_, slots, _) in zip(local, images)
            for i, slot in enumerate(slots)
        )
        patterns.append(sig)
    patterns.sort()
    bg, *rest = patterns

    def point(terms):
        # Infinite background bits represent the all-ones word at every width.
        return tuple(sum(t for sig, t in terms if (sig >> i) & 1) for i in range(count))

    if degree <= 2:
        for low, high in quadratic_columns(q, degree):
            yield point([(bg, -4), (patterns[low], 1), (patterns[high], 2)])
    else:
        yield point([(bg, -1)])
        if not rest:
            return
        if len(rest) == 1:
            for i in range(1, degree + 1):
                yield point([(bg, -1 - i), (rest[0], i)])
            return
        if degree > 5 or (degree + 1) ** len(rest) > 1_000_000:
            raise OutsideFragment("restricted lattice exceeds generation budget")
        for xs in universal_points(len(rest), degree)[0]:
            if any(xs):
                yield point([(bg, -1 - sum(xs)), *zip(rest, xs)])


def lift(point, width, images):
    env = {}
    for names, indices, patterns in images:
        words = [0] * len(names)
        for bit in range(width):
            sig = sum(((point[idx] >> bit) & 1) << i for i, idx in enumerate(indices))
            assignment = patterns[sig]
            for i in range(len(names)):
                words[i] |= ((assignment >> i) & 1) << bit
        env.update(zip(names, words))
    return env


def compare(lhs, rhs, width=None, limit=16384):
    if width is not None and (type(width) is not int or width < 1):
        raise ValueError("width must be positive")
    a, b = parse(lhs).body, parse(rhs).body
    names = names_of(a, b)
    if uniform(a) and uniform(b) and (1 << len(names)) <= limit:
        result = packed_compare(a, b)
        if not result["equal"] and width is not None:
            result["width"] = width
        return result
    atoms = {}
    left, right = extract(a, atoms), extract(b, atoms)
    labels = [v for v, _ in atoms.values()]
    probes, terms = probe_plan(left, right, labels, limit)
    images = component_images([n for _, n in atoms.values()], limit)
    independent = all(len(vals) == 1 << len(indices) for _, indices, vals in images)
    if not independent:
        probes = constrained_points(
            images, len(labels), max(map(len, terms), default=0), limit
        )
    method = "independent" if independent else "restricted"
    best, best_point, used = None, None, 0
    for used, pt in enumerate(probes, 1):
        env = dict(zip(labels, pt))
        delta = evaluate(left, env) - evaluate(right, env)
        if delta:
            first = (delta & -delta).bit_length()
            if width is None and (best is None or first < best):
                best, best_point = first, pt
            if width is not None and first <= width:
                best, best_point = width, pt
                break
    if best is not None:
        witness = lift(best_point, best, images)
        if ev(a, witness, best) == ev(b, witness, best):
            raise ArithmeticError("intermediate counterexample did not lift")
        return dict(
            equal=False,
            method=method,
            atoms=len(labels),
            probes=used,
            width=best,
            witness=witness,
        )
    return dict(equal=True, method=method, atoms=len(labels), probes=used)
