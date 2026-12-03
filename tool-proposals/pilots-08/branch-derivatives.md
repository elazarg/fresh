# A fat point borrows a derivative

A finite local algebra gives its own test for differential order. Its elements act by multiplication, and it measures an operator by how many commutators with those multiplications are needed to make the operator vanish. Two algebras with the same number of independent elements at every depth can give different answers to a basic question about derivatives. What is the least order needed to take a vanishing element to a unit?

Work over a field $k$ of characteristic zero. Let $R$ be a finite local $k$-algebra with maximal ideal $\mathfrak m\ne 0$ and residue field $k$. Write $M_a$ for multiplication by $a\in R$ and $\operatorname{ad}_a D=[D,M_a]$. A $k$-linear operator $D\colon R\to R$ has order at most $r$ if all $(r+1)$-fold iterated commutators vanish. Define $e(R)$ as the smallest order of an operator $D$ for which $D(f)$ is a unit for some $f\in\mathfrak m$.

If $\mathfrak m^m=0$, then $e(R)\le m$. Choose a linear functional on $R$ extracting one coordinate of $\mathfrak m/\mathfrak m^2$ and regard its output as a scalar in $R$. In the expansion of any $(m+1)$-fold commutator, one can take all multiplication factors from $\mathfrak m$ since scalar multiplications commute with $D$. A term with at least two factors to the right of the functional vanishes because the functional kills $\mathfrak m^2$. Every other term has at least $m$ factors on the left and vanishes as well. Also $e(R)\ge 2$ in characteristic zero. An operator of order at most one differs from a derivation by multiplication by $D(1)$. If a derivation $\delta$ sent a nilpotent $f$ to a unit, applying $\delta$ to $f^n=0$ for the least such $n$ would give $0=n f^{n-1}\delta(f)$, contradicting $f^{n-1}\ne 0$.

## Two branches and a double line

For $m\ge 3$, set

$$
A_m=k[x,y]/(xy,x^m,y^m),\qquad
B_m=k[x,y]/(y^2,(x,y)^m).
$$

Both have Hilbert function $(1,2,\ldots,2)$ through degree $m-1$, and both have Loewy length $m$. Their minimum orders are

$$
e(A_m)=m,\qquad e(B_m)=2.
$$

For $A_m$, suppose $D(f)$ has nonzero constant term for some $f\in\mathfrak m$. The pure powers of $x$ and $y$ form a basis of $\mathfrak m$, so after possibly switching $x$ and $y$, $D(x^a)$ has nonzero constant term for some $1\le a<m$. Evaluate $\operatorname{ad}_x^a\operatorname{ad}_y^{m-1}D$ at $1$ and take the coefficient of $y^{m-1}$. Every term with an $x$ to the left of $D$ has zero such coefficient. If all $x$ factors are to the right, placing a $y$ on the right makes the argument of $D$ zero. The one remaining term is $(-1)^{m-1}y^{m-1}D(x^a)$, with nonzero $y^{m-1}$ coefficient. Thus $\operatorname{ord}D\ge a+m-1\ge m$, and the general upper bound applies.

For $B_m$, use the ambient operator

$$
D=\partial_x\circ(m-E),\qquad E=x\partial_x+y\partial_y.
$$

It preserves $(y^2)$. On a homogeneous polynomial of degree $j$ it acts by $(m-j)\partial_x$, which kills degree $m$ and sends higher degrees into degrees at least $m$. It descends to an operator of order at most two with $D(x)=m-1$. The characteristic-zero lower bound proves equality.

These are fibers of the algebra

$$
k[s,x,y]/(y^2-sx^2,(x,y)^m).
$$

This algebra is finite free as a $k[s]$-module, with basis $1,x,\ldots,x^{m-1},y,xy,\ldots,x^{m-2}y$. Division by the monic relation in $y$ gives the two rows of the basis before truncation and preserves total degree in $x,y$. The family is therefore flat. Over an algebraically closed field, each fiber with $s\ne 0$ has two distinct lines and is isomorphic to $A_m$, while the fiber at $s=0$ is $B_m$. The order drops from $m$ to $2$ in this specialization.

Over an algebraically closed field these are the only two standard graded cases with that Hilbert function. Two degree-one generators present the algebra as a quotient of $k[x,y]$. The Hilbert function forces one independent quadratic relation $q$. Because $k[x,y]/(q)$ already has dimension two in every positive degree, there are no further relations in degrees below $m$. Every homogeneous polynomial of degree at least $m$ vanishes. A nonzero binary quadratic is either the product of two distinct linear forms or a square, giving the two presentations above by linear changes of variables.

## A filtered order-three example

The algebra

$$
C=k[x,y]/(y^2-x^3,(x,y)^4)
$$

has the same Hilbert function $(1,2,2,2)$ in the maximal-ideal filtration, and $e(C)=3$. Reduction by $y^2=x^3$ only raises ordinary degree, so the residue classes of $1,x,y,x^2,xy,x^3,x^2y$ give bases for the filtration quotients when grouped by degree. To check the order, use the weights $x=t^2$ and $y=t^3$. The weighted basis is indexed by $S=\{0,2,3,4,5,6,7\}$, with $t^i t^j=t^{i+j}$ when $i+j\in S$, and zero otherwise.

An operator of weight $-a$ has the form $D(t^j)=c_jt^{j-a}$ for $j,j-a\in S$. Set $c_j=0$ at all other indices. Under $\operatorname{ad}_{t^b}$, an operator of weight $w$ becomes one of weight $w+b$. For each input $j$ and output $j+w+b$ in $S$, its coefficient is

$$
c_{j+b}\,\mathbf 1_{j+b\in S}-c_j\,\mathbf 1_{j+w\in S}.
$$

Extend the coefficient array by zero after each step. Commutators against $x,y$ suffice because these generate $C$ and $[D,M_{uv}]=[D,M_u]M_v+M_u[D,M_v]$. The weight components separate in every one of these equations. To output a nonzero constant from $\mathfrak m$, some component must have weight $-a$ with $a\in S\setminus\{0\}$.

Applying the recurrence for the four third commutators $\operatorname{ad}_x^i\operatorname{ad}_y^{3-i}$ gives the following ranks over $k$.

| $a$ | Allowed coefficient indices | Rank |
|---|---|---:|
| 2 | $2,4,5,6,7$ | 5 |
| 3 | $3,5,6,7$ | 4 |
| 4 | $4,6,7$ | 3 |
| 5 | $5,7$ | 2 |
| 6 | $6$ | 1 |
| 7 | $7$ | 1 |

Thus no order-two operator suffices. For order three at weight $-2$, the five fourth commutators reduce to the two equations $c_2-3c_5-c_6+3c_7=0$ and $3c_4-6c_5-4c_6+6c_7=0$. The coefficients $(c_2,c_4,c_5,c_6,c_7)=(3,4,0,3,0)$ give an order-three operator with $D(x)=3$. The order can take an intermediate value even though the associated graded algebra of $C$ is $B_4$. [Exact rational checker](branch_derivatives_check.py).

## Differential powers

This minimum order is a threshold in the standard differential powers of $\mathfrak m$. By definition $\mathfrak m^{\langle n\rangle}$ consists of those $f$ for which every $k$-linear differential operator of order at most $n-1$ sends $f$ into $\mathfrak m$. The first strict inclusion $\mathfrak m^{\langle n\rangle}\subsetneq\mathfrak m$ occurs at $n=e(R)+1$. See Brenner, Jeffries and Núñez-Betancourt, [Quantifying singularities with differential operators](https://www.sciencedirect.com/science/article/am/pii/S0001870819304608).

For filtered algebras with Hilbert function $(1,2,\ldots,2)$ through degree $m-1$ and associated graded algebra $B_m$, which integers between $2$ and $m$ occur as $e(R)$?
