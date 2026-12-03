"""What a recursion does to a finite saving ("crack"), for TRANSFER.md, section 2.

A. Constant gain per level.  If one level multiplies the cost exponent by rho and raises the size
   to the power a, then e = (log N)^(-alpha) with alpha = log(1/rho)/log(a).  Anthropic's ETH paper,
   section 2.7, goes through three settings; we recompute its three alphas.

B. The gain itself grows by a factor g per level (g = 1 is case A).  With s = -log e:
       s(level l) = c (g^l - 1)/(g - 1),     l = log_a log N,
   so s = c ((log N)^kappa - 1)/(g - 1) with kappa = log g / log a.  We print where a slightly
   expanding crack (g a little above 1) first doubles the saving of g = 1.

C. Growth by a factor (1 + c/m) at step m gives a power m^c.  The 9/4 upper bound is of this kind:
   Lemma 5.1 of OpenAI's 2 October paper has H_a >= (1 + 1/(3(a-1))) H_(a-1), D_a = (3a-1) H_a / 2.
   We check the product against a^(1/3)/Gamma(4/3), and that using k = 2j+1 alternating sectors in
   place of 3 gives the same slope 2 D_a/(3a-1) for every j (so more sectors do not widen it).

D. The parity predictor and Chebyshev acceleration use the same number.  With D_s a sum of s random
   signs, x^s = E[T_|D_s|(x)] exactly, so truncating at |D_s| <= d approximates x^s on [-1,1] within
   P(|D_s| > d); and a polynomial of degree d in x_1+...+x_s equals the parity x_1...x_s except on
   that same fraction P(|D_s| > d) of the cube.

E. The same decomposition for other Kronecker powers, at l = 8: a random diagonalisable 2x2 matrix,
   and the shear whose power is the zeta (subset-sum) transform.

Usage:  python crack.py
"""
import math
from fractions import Fraction


def part_a():
    print("A. constant gain: alpha = log(1/rho)/log(a)   (ETH paper, section 2.7)")
    for name, rho, a, quoted in (("eight-square pieces, first balancing", 11 / 12, 16, "about 0.03"),
                                 ("eight-square pieces, one level squares K", 11 / 12, 2, "about 0.125"),
                                 ("graded operators, one level squares K", 2 ** -0.5, 2, "1/2")):
        print(f"   {name:42s} rho={rho:.4f} a={a:2d}  alpha={math.log(1/rho)/math.log(a):.4f}  (paper: {quoted})")


def part_b():
    print()
    print("B. gain multiplied by g per level, size squared per level (a = 2), c = 1")
    print("      g     kappa=log2 g   class of the saving e(N)                    level where s is twice the g=1 value")
    for g in (0.5, 1.0, 1.01, 1.05, 1.2, 2.0, 4.0):
        kappa = math.log2(g)
        if g < 1:
            cls, cross = "bounded: a constant factor, a barrier", "-"
        elif g == 1:
            cls, cross = "(log N)^-c", "-"
        else:
            cls = ("exp(-(log N)^kappa): between the two" if kappa < 1 else
                   "N^-c: a new exponent" if kappa == 1 else
                   "beyond any power of N: hits the trivial bound")
            l = 1
            while (g ** l - 1) / ((g - 1) * l) < 2:
                l += 1
            cross = f"l = {l}, i.e. log2 N = 2^{l}"
        print(f"   {g:5.2f}   {kappa:10.4f}     {cls:44s}  {cross}")


def part_c():
    print()
    print("C. growth (1 + c/m) at step m gives m^c;  the 9/4 proof has c = 1/3")
    H = Fraction(1)
    for a in range(2, 4097):
        H *= 1 + Fraction(1, 3 * (a - 1))
        if a in (8, 64, 512, 4096):
            D = Fraction(3 * a - 1, 2) * H
            print(f"   a={a:5d}  H_a / (a^(1/3)/Gamma(4/3)) = {float(H) / (a ** (1/3) / math.gamma(4/3)):.5f}"
                  f"   log D_a / log a = {math.log(float(D)) / math.log(a):.4f}")
    # k = 2j+1 alternating sectors (j+1 plain blocks of second length h, j transposed ones of length
    # h+a-1):  P(a, k h + j(a-1)) >= k P(a,h).  With h = a and concavity this gives
    # Delta_(a,a) >= (k-1) D_a / (B - a), B = k a + j (a-1).  The slope is the same for every j.
    for a in (2, 5, 17):
        slopes = {Fraction(2 * j, (2 * j + 1) * a + j * (a - 1) - a) for j in range(1, 8)}
        assert slopes == {Fraction(2, 3 * a - 1)}, slopes
    print("   k = 3, 5, ..., 15 sectors: slope (k-1)/(B-a) = 2/(3a-1) in every case (checked exactly)")
    for label, f in (("c/m^1.5 (summable)", lambda m: 1 + 1 / (3 * m ** 1.5)),
                     ("c/(m ln m)", lambda m: 1 + 1 / (3 * m * math.log(m + 1)))):
        p, out = 1.0, []
        for m in range(1, 10 ** 6 + 1):
            p *= f(m)
            if m in (10 ** 2, 10 ** 4, 10 ** 6):
                out.append(f"{p:.4f}")
        print(f"   for comparison, steps 1 + {label}: product at m = 1e2, 1e4, 1e6: {', '.join(out)}")


def cheb(k, x):
    return math.cos(k * math.acos(x))


def part_d():
    print()
    print("D. x^s = E[T_|D_s|(x)];  truncation error <= P(|D_s| > d) = exceptional fraction of the parity predictor")
    s = 40
    pmf = {s - 2 * k: math.comb(s, k) / 2 ** s for k in range(s + 1)}
    worst = max(abs(x ** s - sum(p * cheb(abs(k), x) for k, p in pmf.items()))
                for x in [i / 500 - 1 for i in range(1001)])
    print(f"   s = {s}: max over a grid of |x^s - E T_|D|(x)| = {worst:.2e}   (identity, up to rounding)")
    assert worst < 1e-9
    print("      d    sup|x^s - p_d(x)| on grid    P(|D_s| > d)    2exp(-d^2/2s)")
    for d in (4, 8, 12, 16, 20):
        tail = sum(p for k, p in pmf.items() if abs(k) > d)
        err = max(abs(x ** s - sum(p * cheb(abs(k), x) for k, p in pmf.items() if abs(k) <= d))
                  for x in [i / 500 - 1 for i in range(1001)])
        print(f"   {d:4d}    {err:12.3e}              {tail:10.3e}      {2 * math.exp(-d * d / (2 * s)):10.3e}")
        assert err <= tail + 1e-12


def part_e(l=8):
    """Does the predictor decomposition carry over from the Hadamard case to other Kronecker powers?

    (i)  Diagonalisable A: yes, by the same window argument on the l+1 eigenvalue classes.
    (ii) The shear U = [[1,0],[1,1]], whose power is the zeta (subset-sum) transform: also yes, with
         the same rank, for a different reason.  The error has entries only at pairs y < x with
         |x| - |y| > d; such a pair has |y| < (l-d)/2 or |x| > (l+d)/2, so the rank is at most the
         number of those low columns plus the number of those high rows, the binomial tail again.
    """
    import numpy as np
    print()
    print(f"E. Kronecker powers A^(x){l} (size {2 ** l}): rank of  A^(x)l - p(S),  p of degree d in S = sum of local terms")
    rng = np.random.default_rng(1)
    I2 = np.eye(2)

    def local_sum(Bm):
        S = np.zeros((2 ** l, 2 ** l))
        for j in range(l):
            M = np.array([[1.0]])
            for i in range(l):
                M = np.kron(M, Bm if i == j else I2)
            S += M
        return S

    def kron_power(A):
        M = np.array([[1.0]])
        for _ in range(l):
            M = np.kron(M, A)
        return M

    # (i) a random diagonalisable A = V diag(l1, l2) V^-1, with B = V diag(1,-1) V^-1
    V = rng.normal(size=(2, 2))
    l1, l2 = 1.3, -0.7
    A = V @ np.diag([l1, l2]) @ np.linalg.inv(V)
    Bm = V @ np.diag([1.0, -1.0]) @ np.linalg.inv(V)
    S, T = local_sum(Bm), kron_power(A)
    print("   diagonalisable A:      d   rank(A^(x)l - p(S))   2^l P(|D_l| > d)")
    for d in (2, 4, 6):
        ks = [k for k in range(l + 1) if abs(l - 2 * k) <= d]            # the window of weights
        xs = np.array([l - 2 * k for k in ks], dtype=float)
        ys = np.array([l1 ** (l - k) * l2 ** k for k in ks])
        coef = np.polyfit(xs, ys, len(ks) - 1)                            # p(l-2k) = l1^(l-k) l2^k on the window
        P = np.zeros_like(S)
        for c in coef:                                                    # Horner in the matrix S
            P = P @ S + c * np.eye(2 ** l)
        r = np.linalg.matrix_rank(T - P, tol=1e-6 * np.abs(T).max())
        outside = sum(math.comb(l, k) for k in range(l + 1) if abs(l - 2 * k) > d)
        print(f"                       {d:4d}   {r:10d}            {outside:10d}")
        assert r == outside
    # (ii) the shear U = [[1,0],[1,1]] (zeta transform): U^(x)l = exp(S), S a sum of commuting nilpotents
    N = np.array([[0.0, 0.0], [1.0, 0.0]])
    S, T = local_sum(N), kron_power(np.array([[1.0, 0.0], [1.0, 1.0]]))
    print("   shear (zeta transform): d   rank(U^(x)l - sum_(k<=d) S^k/k!)")
    for d in (2, 4, 6):
        P, term = np.zeros_like(S), np.eye(2 ** l)
        for k in range(d + 1):
            P += term
            term = term @ S / (k + 1)
        r = np.linalg.matrix_rank(T - P, tol=1e-9)
        outside = sum(math.comb(l, k) for k in range(l + 1) if abs(l - 2 * k) > d)
        print(f"                       {d:4d}   {r:10d}            (binomial tail {outside})")
        assert r == outside
    print("   Same ranks in both cases: what is used is that the cube sits in its middle layers.")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()
