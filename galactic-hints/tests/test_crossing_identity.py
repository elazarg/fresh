"""Exhaustive check of the 'crossing' identity used in Anthropic's ETH paper (eth/paper.pdf, eq. (12)).

    2 [x = v] [y = u]  =  [x ^ y ^ u ^ v = 0] * ( s(x,y) s(v,u) + s(x,u) s(v,y) )

for 3-bit blocks x, y, u, v, with s(p,q) = (-1)^phi(p,q) and
    phi(p,q) = sum_{1<=i<=j<=3} p_i q_j + q1 p2 p3 + p1 q2 p3 + p1 p2 q3   (eq. (27) of the paper).

Also checks the two facts NOTES.md quotes about it:
  * the left side, as a matrix (x,y) x (u,v) or (x,u) x (y,v), is a permutation matrix of rank 64;
  * each of the two terms on the right has rank 8 in one of the two arrangements, so that a term
    costs 3 + 6 = 9 bits in the two directions together where the crossing costs 6 + 6 = 12;
  * the same sign table gives the classical eight-square identity (sum of 8 squares times sum of
    8 squares = sum of 8 squares of bilinear forms), and its restrictions give the 4- and 2-square ones.
"""
import itertools
import sys
from fractions import Fraction

B = [tuple((n >> k) & 1 for k in range(3)) for n in range(8)]   # 3-bit blocks, p = (p1,p2,p3)


def phi(p, q):
    s = sum(p[i] * q[j] for i in range(3) for j in range(i, 3))
    s += q[0] * p[1] * p[2] + p[0] * q[1] * p[2] + p[0] * p[1] * q[2]
    return s & 1


def sgn(p, q):
    return -1 if phi(p, q) else 1


def xor(*ps):
    return tuple(sum(c) & 1 for c in zip(*ps))


def rank(rows):
    """Rank over Q of an integer matrix given as a list of rows (fraction-free elimination)."""
    m = [[Fraction(a) for a in r] for r in rows]
    r = 0
    for c in range(len(m[0])):
        piv = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(r + 1, len(m)):
            if m[i][c] != 0:
                f = m[i][c] / m[r][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


def main():
    zero = (0, 0, 0)
    R, C, X = {}, {}, {}
    for x, y, u, v in itertools.product(B, repeat=4):
        par = 1 if xor(x, y, u, v) == zero else 0
        R[x, y, u, v] = par * sgn(x, y) * sgn(v, u)          # "row choice"
        C[x, y, u, v] = par * sgn(x, u) * sgn(v, y)          # "column choice"
        X[x, y, u, v] = 1 if (x == v and y == u) else 0      # the crossing
        assert 2 * X[x, y, u, v] == R[x, y, u, v] + C[x, y, u, v], (x, y, u, v)
    print("identity (12): holds at all 4096 settings")

    pairs = list(itertools.product(B, repeat=2))
    rowwise = lambda F: [[F[x, y, u, v] for (u, v) in pairs] for (x, y) in pairs]
    colwise = lambda F: [[F[x, y, u, v] for (y, v) in pairs] for (x, u) in pairs]
    ranks = {name: (rank(rowwise(F)), rank(colwise(F))) for name, F in (("crossing", X), ("R", R), ("C", C))}
    for name, (a, b) in ranks.items():
        print(f"  {name:8s} rank row-wise {a:2d}, column-wise {b:2d}")
    assert ranks["crossing"] == (64, 64)
    assert ranks["R"][0] == 8 and ranks["C"][1] == 8
    # bits in the two directions together: log2 of the product of the two ranks
    assert ranks["R"][0] * ranks["R"][1] <= 8 * 64 and ranks["C"][0] * ranks["C"][1] <= 64 * 8
    print("  each term: 2^3 one way, at most 2^6 the other (9 bits together; the crossing needs 12)")

    # the same signs give sum-of-squares identities:  (sum a_p^2)(sum b_q^2) = sum_k z_k^2,
    # z_k = sum_{p ^ q = k} s(p,q) a_p b_q ; this needs s(p,q) s(p',q') = - s(p,q') s(p',q)
    # whenever p ^ q = p' ^ q' and p != p'.
    def squares_ok(blocks):
        for p, q, p2, q2 in itertools.product(blocks, repeat=4):
            if p != p2 and xor(p, q) == xor(p2, q2):
                if sgn(p, q) * sgn(p2, q2) != -sgn(p, q2) * sgn(p2, q):
                    return False
        return True

    assert squares_ok(B)
    assert squares_ok([b for b in B if b[2] == 0])
    assert squares_ok([b for b in B if b[1] == 0 and b[2] == 0])
    print("eight-, four- and two-square identities from the same sign table: ok")


if __name__ == "__main__":
    main()
    sys.exit(0)
