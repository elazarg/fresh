"""A table of the first looped numbers.   .venv/bin/python algebra/looped-numerals/experiments/garden.py

Each nonstandard looped number is  s + Y  with s ordinary and Y given by a matrix W of
natural numbers (Y_k = sum_l W[k][l] * 2^Y_l, Y = Y_0).  The table lists the numbers with
matrices of size 1 and 2 and small entries, their last decimal digits, their residues
modulo a few primes, and the set of positions of their 1 bits (their "elements").
"""
import os
import sys
from itertools import product

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from looped import System, digits  # noqa: E402


def picture(s, a):
    """The membership graph of x_a in braces, nonstandard numbers named a, b, c, ..."""
    root, graph = s.canonical(a)
    names, order, todo = {}, [], [root]
    while todo:
        x = todo.pop(0)
        if isinstance(x, int) or x in names:
            continue
        names[x] = "abcdefghijklmnopqrstuvwxyz"[len(names)]
        order.append(x)
        todo.extend(graph[x])

    def nm(x):
        return str(x) if isinstance(x, int) else names[x]

    return "; ".join(f"{names[x]} = {{{', '.join(nm(e) for e in graph[x])}}}" for x in order)


def minimal(W):
    s, r = System.from_matrix(W)
    _, V, _ = s.matrix_form(0)
    return len(V) == len(W)


def line(W, s_part=0):
    s, r = System.from_matrix(W, s_part)
    res = " ".join(f"{s.residue(r, p):>2}" for p in (3, 5, 7, 11, 13))
    return f"{s_part} + {str(W):<18} ...{digits(s.residue(r, 10 ** 18), 10, 18)}   {res}   {picture(s, r)}"


if __name__ == "__main__":
    print("s + matrix               last 18 decimal digits     mod 3  5  7 11 13   elements (a is the number itself)")
    for k in range(1, 5):
        print(line([[k]]))
    print(line([[1]], 1), "   <- T + 1")
    print(line([[2]], 1), "   <- M = 1 + 2^M")
    seen = 0
    for a, b, c, d in product(range(3), repeat=4):
        W = [[a, b], [c, d]]
        if b == 0 or (c, d) == (0, 0) or not minimal(W):
            continue
        print(line(W))
        seen += 1
    print(f"({seen} minimal 2x2 matrices with entries below 3)")
