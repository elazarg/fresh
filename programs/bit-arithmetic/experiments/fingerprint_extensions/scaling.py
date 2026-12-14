"""Reproduce exact probe counts for Boolean lanes, independent words, and ternary digits."""
from functools import reduce
from itertools import combinations, product
import json
from math import comb
import operator
from pathlib import Path
import sys

TOPIC = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TOPIC / "tools"))
from rulecheck import names_of, parse
from word_fingerprints import packed_compare, uniform


def packed_equal(lhs, rhs, width):
    return packed_compare(parse(lhs), parse(rhs), width)["equal"]


def independent_atoms():
    # Ten syntactic inputs; the two values used by the arithmetic may be prescribed freely.
    def atoms(words):
        return reduce(operator.xor, words[:5]), reduce(operator.and_, words[5:])
    assert {atoms(bits) for bits in product((0, 1), repeat=10)} == set(product((0, 1), repeat=2))
    simplex = [(a, b) for a in range(3) for b in range(3-a)]
    for a,b in simplex:
        assert atoms((a,0,0,0,0,b,b,b,b,b)) == (a,b)
    # Integer interpolation weights in this order: 0, e1, e2, 2e1, e1+e2, 2e2.
    probes = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    def row(x,y):
        return (1,x,y,x*x,x*y,y*y)
    for x,y in product(range(16), repeat=2):
        xx, xy, yy = comb(x,2), x*y, comb(y,2)
        weights = (1-x-y+xx+xy+yy, x-2*xx-xy, y-2*yy-xy, xx, xy, yy)
        assert tuple(sum(w*v for w,v in zip(weights,col)) for col in zip(*(row(*p) for p in probes))) == row(x,y)
    return len(simplex)


def ternary():
    # Eight non-background digit patterns amongst two trits. Store their position indicators.
    r, base = 8, 3
    pairs = tuple(combinations(range(r), 2))
    def point(entries):
        t = [0]*r
        for i, value in entries:
            t[i] = value
        return tuple(t)
    pts = [point([])] + [point([(i,1)]) for i in range(r)] + [point([(i,base)]) for i in range(r)]
    pts += [point([(i,1),(j,base)]) for i,j in pairs]
    def normalized(t):
        tails = [x*(x-1) for x in t] + [t[i]*t[j] for i,j in pairs]
        assert all(v % base == 0 for v in tails)
        return [1,*t,*[v//base for v in tails]]
    # Unit determinant modulo three for the normalized basis certifies all powers of three.
    matrix = [normalized(t) for t in pts]
    for col in range(len(matrix)):
        pivot = next(i for i in range(col,len(matrix)) if matrix[i][col] % base)
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        inv = pow(matrix[col][col], -1, base)
        for i in range(col+1,len(matrix)):
            k = matrix[i][col]*inv % base
            matrix[i] = [(a-k*b) % base for a,b in zip(matrix[i],matrix[col])]
    for digits in product(range(9), repeat=4):
        t = [0]*r
        for j,c in enumerate(digits):
            if c: t[c-1] += base**j
        normalized(t)
    return len(pts)


if __name__ == "__main__":
    rows = [json.loads(line) for line in (TOPIC / "out/cvc5_rare_bv.jsonl").read_text().splitlines()]
    inside = [r for r in rows if all(uniform(parse(r[s])) for s in ("lhs","rhs"))]
    assert all(1 << len(names_of(parse(r["lhs"]), parse(r["rhs"]))) <= 64 for r in inside)
    assert all(packed_equal(r["lhs"],r["rhs"],64) for r in inside)
    assert not packed_equal(" & ".join(f"x{i}" for i in range(10)), "0", 64)
    print(f"Stored cvc5 instances: {len(inside)} of {len(rows)} proved with one 64-bit input tuple each.")
    print(f"Ten-input, two-independent-atom quadratic: {independent_atoms()} probes.")
    print(f"Two trits, quadratic combinations of digitwise functions: {ternary()} certified probes.")
