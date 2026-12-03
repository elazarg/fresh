# Changing the measurement depth without changing the tangent controls

A specimen stores a state in the algebra $A_N=k[x,y]/(x^2,y^N)$ over a field $k$. The readout $\lambda$ extracts the coefficient of $xy^{N-1}$. At each step an operator can multiply the state by either $1+u$ or $1+y$. These are reversible transformations, since $u$ and $y$ are nilpotent. Count forward applications of the two controls, and permit linear combinations of readouts from separately prepared copies of the state.

With $u=x$, identifying an arbitrary state takes $N$ steps. With $u=x+y^b$, a choice of $b$ on the order of $\sqrt{N}$ brings that depth down to $2\sqrt{2N}+O(1)$. A truncated exponential lift achieves $2\sqrt N+O(1)$ in characteristic zero, within one step of the lower bound from counting tests. All of these controls have the same first-order action on the maximal-ideal filtration when $b\ge 2$. The algebra, readout, and tangent classes of the controls are fixed, but the finite-depth spaces of available tests change.

## Readout rank and length

Let $F_d(u,y)$ be the span of $u^q y^j$ with $q+j\le d$. This is also the span of $(1+u)^q(1+y)^j$ with $q+j\le d$. Expanding either family by the binomial theorem expresses it in terms of the other without increasing the degree. The pairing $(a,s)\mapsto\lambda(as)$ is perfect. In the monomial basis, the dual of $x^i y^j$ is $x^{1-i}y^{N-1-j}$. Thus the dimension of the available tests equals $\dim F_d(u,y)$ and the unseen differences are its annihilator under this pairing.

For $u=x$, the monomials have degrees $j$ and $j+1$, respectively. The rank is $\min(N,d+1)+\min(N,d)$ and the last coordinate arrives at depth $N$. The associated graded algebra for the maximal ideal has one dimension in degrees $0$ and $N$ and two dimensions in degrees $1,\ldots,N-1$. Its graded dimension depends only on $A_N$. The increasing spaces $F_d$ come from forward applications of the specific controls.

## Exact rank after a monomial recalibration

Assume $2\le b<N$ and put $u=x+y^b$. Give $x$ weight $b$ and $y$ weight $1$. At weight $t$, write $t=bQ+r$ with $0\le r<b$. The probes at weight $t$ have the form
$$
u^q y^{t-bq}=y^t+qxy^{t-b},\qquad 0\le q\le Q.
$$
For $q=0$ the second term is absent, and both terms are interpreted in the quotient. The cost is $t-(b-1)q$. At fixed weight the probes therefore enter in the order $Q,Q-1,\ldots,0$, starting at depth $s=Q+r$, with an additional $b-1$ steps per probe.

| Weight | Dimension contributed to $F_d$ |
|---|---|
| $0\le t<b$ | $\mathbf 1_{d\ge t}$ |
| $b\le t<N$ | $\mathbf 1_{d\ge s}+\mathbf 1_{d\ge s+b-1}$ |
| $N\le t<N+b$ | $\mathbf 1_{d\ge s+(b-1)\mathbf 1_{Q=0\text{ in }k}}$ |

Summing the column gives the complete rank profile. At the two-coordinate weights, two successive rows $(1,Q)$ and $(1,Q-1)$ have determinant $-1$, so the second arrival works in every characteristic. In the final range only the $x$ coordinate survives. Its first coefficient is $Q$ and its second is $Q-1$. If $Q$ vanishes in $k$, then $Q\ge 2$ as an integer, and the second coefficient is nonzero.

### An observation that distinguishes characteristics

Take $N=bQ$ with $Q\ge 2$. The complete rank is first attained at depth $Q+2b-3$ if $Q$ survives in $k$, and at $Q+2b-2$ otherwise. The maximum second arrival among two-coordinate weights occurs at $t=N-1$. The maximum in the last range occurs at $t=N+b-1$. These two weights give the stated depths, including the tie for $b=2$ when $Q$ survives.

At depth $Q+b-1$ all $b$ final-range directions are available if $Q$ survives. If the characteristic divides $Q$, only the first of those directions is available. Thus there is an exact rank discrepancy of $b-1$ at that depth, although complete identification differs by only one step. For the state $1$, which pairs with the last weight $xy^{N-1}$ alone, first detection is delayed by $b-1$ steps in the resonant characteristic.

## Best asymptotic depth for a monomial lift

For $2\le b<N$, the table gives the upper bound
$$
D_N(b)\le \lfloor N/b\rfloor+2b-1.
$$
Indeed $Q\le\lfloor N/b\rfloor+1$ on the support, $r\le b-1$, and a second arrival costs $b-1$ extra. If $2b\le N$, use the last weight before $b\lfloor N/b\rfloor$. Its two directions require
$$
D_N(b)\ge \lfloor N/b\rfloor+2b-3.
$$
For $b>N/2$ the weight $b-1$ alone gives depth at least $b-1$. Consequently the minimum over monomial lifts, including the unshifted calibration, is $2\sqrt{2N}+O(1)$, uniformly over fields. The upper bound uses an integer nearest $\sqrt{N/2}$. The lower bound uses $N/b+2b\ge2\sqrt{2N}$ when $2b\le N$ and the linear lower bound otherwise.

For any two forward controls, the number of commutative monomials at depth $d$ is at most $\binom{d+2}{2}$. The necessary condition $\binom{d+2}{2}\ge 2N$ gives a lower bound of $2\sqrt N-O(1)$ for arbitrary lifts. In particular a single monomial lift achieves the optimal order, with a factor of $\sqrt{2}$ between its leading constant and the dimension bound.

The least spanning depth is the length of a generating set in the established terminology. General length results study bounds in terms of algebraic invariants. Here the comparison fixes the specimen and its tangent controls, and measures how changing a lift affects the entire rank profile. [Markova, *Upper bound for the length of commutative algebras*](https://www.mathnet.ru/php/archive.phtml?jrnid=sm&option_lang=eng&paperid=7531&wshow=paper)

## An exponential lift within one step of optimal

For $u=x+f(y)$ with $f\in y^2 k[y]$, the rank problem is a paired value and first-derivative interpolation problem. A polynomial $P(U,Y)$ of total degree at most $d$ contributes the pair
$$
\bigl(P(f(y),y),\ \partial_U P(f(y),y)\bigr)\pmod{y^N}.
$$
This identity uses only $x^2=0$ and works in every characteristic.

Let $d_0$ be the least integer with $\binom{d_0+2}{2}\ge 2N$. In characteristic zero, the lift
$$
f(y)=\sum_{i=2}^{N-1}\frac{y^i}{i!}
$$
achieves full rank by depth $d_0+1$. The proof also works in characteristic $p$ when $p\ge N$ and $p>d_0+1$.

Write $E=e^y\pmod{y^N}$, defined by the finite sum through degree $N-1$. Replacing $U$ by $Z-1-Y$ preserves total degree. Now $Z$ evaluates to $E+x$. After multiplying the second component of each pair by the unit $E$, the spanning vectors are $(y^j E^q,qy^j E^q)$ for $q+j\le d$. The coefficients of $E^q$ through degree $N-1$ are $q^i/i!$ by the multinomial theorem, also in the stated positive characteristics.

An arbitrary linear functional on these pairs has the form
$$
(A,B)\longmapsto \sum_{i=0}^{N-1}(a_i[y^i]A+b_i[y^i]B).
$$
Set $F(T)=\sum_i a_iT^i/i!$ and $G(T)=\sum_i b_iT^i/i!$. Applying the functional to a spanning vector gives $F^{(j)}(q)+qG^{(j)}(q)$, since differentiation lowers $T^i/i!$ to $T^{i-j}/(i-j)!$. A functional that vanishes on the image therefore makes $F+qG$ divisible by $(T-q)^{d-q+1}$ at each $q=0,\ldots,d$. For orders $j\ge N$, the condition is automatic because $F$ and $G$ have degree below $N$.

The Wronskian $W=F'G-FG'$ is unchanged when $F$ is replaced by $F+qG$. If the latter has a zero of multiplicity $d-q+1$ at $q$, the Wronskian has a zero of multiplicity at least $d-q$. The nodes are distinct in the stated characteristics. The combined factors have degree
$$
\sum_{q=0}^d(d-q)=\binom{d+1}{2}.
$$
At $d=d_0+1$ this is at least $2N$, while a nonzero $W$ has degree at most $2N-4$ for $N\ge2$. The highest-degree terms cancel if both input polynomials have degree $N-1$. Hence $W=0$.

If $G=0$, the vanishing conditions give more zeros than the degree of $F$ permits unless $F=0$. If $G\ne0$, the identity $W=0$ implies $F=cG$ for some scalar $c$. To see this, reduce the ratio to coprime numerator and denominator. Each divides its own derivative and hence has zero derivative. In characteristic zero this forces constants, as it also does in characteristic $p$ when their degrees are below $p$. For all but possibly one node, $c+q\ne 0$, so $G$ itself has the prescribed multiplicities. Their sum is at least $\binom{d+1}{2}\ge 2N$, since omitting a node costs at most $d+1$ zeros. This contradicts $G\ne0$. There is no nonzero annihilating functional, proving full rank. The case $N=1$ already has full rank at depth one using $x$.

For this explicit lift, the bound leaves at most one step between the minimum possible depth and the achieved depth. Full rank at $d_0$ for all $N$ remains open in this note. For fixed small characteristic, factorial denominators can vanish and the nodes can coincide, so the all-field monomial bound remains the available construction here.

The [rank checker](ruler_depth.py) constructs the original control products by repeated multiplication and compares their row ranks with the monomial formula over the rationals and three prime fields. It also checks that the exponential lift attains the exact dimension bound at $N=10$ over the rationals and over the field of order 11.
