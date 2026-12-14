"""Equivalence of explicit finite weighted automata over the rationals or a prime field."""

from collections import deque
from fractions import Fraction
from math import isqrt


def compare(left, right, prime=None):
    if prime is not None:
        if (
            type(prime) is not int
            or prime < 2
            or any(prime % i == 0 for i in range(2, isqrt(prime) + 1))
        ):
            raise ValueError("the coefficient modulus must be a prime")

    def norm(x):
        return x if prime is None else x % prime

    def scalar(x):
        if type(x) not in (int, str, Fraction):
            raise ValueError("use integers or exact rational strings for weights")
        x = Fraction(x)
        if prime is None:
            return x
        return x.numerator * pow(x.denominator, -1, prime) % prime

    def read(obj):
        if not isinstance(obj, dict) or not isinstance(obj.get("transitions"), dict):
            raise ValueError("an automaton needs a transitions object")

        def vector(items):
            if not isinstance(items, (tuple, list)):
                raise ValueError("weights must be given as a vector")
            return [scalar(x) for x in items]

        a, b = (vector(obj[key]) for key in ("initial", "final"))
        matrices = {
            k: [vector(row) for row in m] for k, m in obj["transitions"].items()
        }
        if (
            not a
            or len(a) != len(b)
            or any(
                len(m) != len(a) or any(len(r) != len(a) for r in m)
                for m in matrices.values()
            )
        ):
            raise ValueError("inconsistent automaton dimensions")
        if any(not isinstance(k, str) for k in matrices):
            raise ValueError("symbols must be strings")
        return a, b, matrices

    def dot(v, w):
        return norm(sum(x * y for x, y in zip(v, w)))

    def advance(v, m):
        if m is None:
            return [0] * len(v)
        return [dot(v, column) for column in zip(*m)]

    a, b, am = read(left)
    c, d, cm = read(right)
    n = len(a)
    alphabet = sorted(am.keys() | cm.keys())
    queue = deque([((), a + c)])
    pivots = {}
    basis_words = []
    while queue:
        word, row = queue.popleft()
        left_weight, right_weight = dot(row[:n], b), dot(row[n:], d)
        if left_weight != right_weight:
            return dict(
                equal=False,
                witness=list(word),
                left=str(left_weight),
                right=str(right_weight),
                basis_words=basis_words,
            )
        reduced = row.copy()
        for i, basis in sorted(pivots.items()):
            factor = reduced[i]
            if factor:
                reduced = [norm(x - factor * y) for x, y in zip(reduced, basis)]
        pivot = next((i for i, x in enumerate(reduced) if x), None)
        if pivot is None:
            continue
        inv = (
            Fraction(1, reduced[pivot])
            if prime is None
            else pow(reduced[pivot], -1, prime)
        )
        pivots[pivot] = [norm(x * inv) for x in reduced]
        basis_words.append(list(word))
        for sym in alphabet:
            nxt = advance(row[:n], am.get(sym)) + advance(row[n:], cm.get(sym))
            queue.append((word + (sym,), nxt))
    return dict(equal=True, basis_words=basis_words)
