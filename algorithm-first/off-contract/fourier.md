# The radix-two FFT with an arbitrary twiddle

This follows up the independent brainstorm. Fix $n=2^d\ge2$ and a commutative ring with identity $1\ne0$. Enter any ring element $w$ in the frequency parameter of the ordinary forward decimation-in-time Cooley–Tukey algorithm. Recurse on even and odd coefficients with $w^2$. For $0\le r<n/2$ combine as $E_r+w^r O_r$ and $E_r-w^r O_r$, always using the literal subtraction in the lower output. No division is required. [Cooley and Tukey](https://www.ece.ucdavis.edu/~bbaas/281/papers/CooleyTukey.1965.pdf)

**Exact classification.** If $w^{n/2}=-1$, every row $k$ evaluates the input polynomial at $w^k$. Otherwise only row zero computes its intended evaluation on all inputs. Among all possible evaluation points, exactly rows $0$ and $n/2$ still evaluate a polynomial at a single point, respectively $1$ and $-1$. These points can coincide in characteristic two. This statement quantifies over every input polynomial of degree below $n$. Particular polynomials can agree at further rows.

**What every row does.** Write $j=\sum_{h=0}^{d-1} j_h 2^h$. For each output $k$, the coefficient multiplying input $j$ is the product of $u_h$ over the set bits of $j$, where
$$
 q_h=\left\lfloor k/(n/2^{h+1})\right\rfloor,\qquad
 e_h=2^h\big(k\bmod(n/2^{h+1})\big),\qquad
 u_h=(-1)^{q_h}w^{e_h}.
$$
Indeed an even/odd split contributes its signed twiddle precisely when that coefficient takes the odd branch. The recursive output index is reduced modulo the new transform length, and the recursive root is squared. Hence every row evaluates the multilinear polynomial with monomials $\prod_{h:j_h=1}X_h$ at the explicit tuple $(u_0,\ldots,u_{d-1})$.

For an intended evaluation one needs $u_h=w^{2^h k}$ on each single-bit monomial, and these tests suffice by the product formula. Since $2^hk=e_h+(n/2)q_h$, the stated root condition suffices. Conversely if $k>0$, the highest-bit test gives $w^{(n/2)k}=(-1)^k$, forcing $w$ to be a unit. As $h$ increases, $q_h$ reads successively longer binary prefixes of $k$, so one of the $q_h$ is exactly 1. At that test cancel $w^{e_h}$ to obtain $w^{n/2}=-1$. For a potential evaluation at an arbitrary ring element, its value on the monomial $X$ forces the point to equal $u_0$. In the first half $u_0=w^k$. Row $k+n/2$ is precisely row $k$ with all odd input coefficients negated. Therefore success at an arbitrary point in the second half is equivalent to success in the corresponding first-half row, with the evaluation point negated. This gives the two named exceptions.

**Invertibility is a separate contract.** Each butterfly $(e,o)\mapsto(e+w^r o,e-w^r o)$ has determinant $-2w^r$. Composing the layers gives an invertible linear transform for $n\ge4$ exactly when 2 and $w$ are units. This follows because a product of ring elements is a unit exactly when every factor is, and the top layer includes $r=0,1$. For $n=2$ only the unit condition on 2 is needed. For example $w=1$ over the rationals gives a perfectly invertible Walsh–Hadamard transform, with reversed frequency bits in the character indexing. Only two of its rows for $n\ge4$ are univariate evaluations. This is a direct consequence of the classical butterfly factorization. Historical priority for the row-by-row formulation is unassessed.

The [checker](check_fourier.py) compares the literal program with every possible evaluation point in small rings, including composite moduli and characteristic two. Testing on monomials suffices by linearity.
