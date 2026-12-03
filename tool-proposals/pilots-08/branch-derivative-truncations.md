# Differential order on truncated plane branches

Let $k$ be a field of characteristic zero. For a finite local $k$-algebra $R$ with nonzero maximal ideal $\mathfrak m$ and residue field $k$, let $e(R)$ be the least order of a $k$-linear differential operator sending an element of $\mathfrak m$ to a unit. Write $\operatorname{ad}_zD=[D,M_z]$, where $M_z$ is multiplication by $z$. Order at most $r$ means that every $(r+1)$-fold multiplication commutator vanishes. This measures the first drop in the standard differential-power filtration. [The graded examples and differential powers](branch-derivatives.md).

For integers $m,s\ge3$, put $R_{m,s}=k[x,y]/(y^2-x^s,(x,y)^m)$. Then
$$
e(R_{m,s})=
\begin{cases}
2,&m\le s,\\
3,&s<m<2s,\\
4,&2s\le m.
\end{cases}
$$
The associated graded algebra is $B_m=k[x,y]/(y^2,(x,y)^m)$ throughout. Consequently the threshold can increase by two while the associated graded algebra remains fixed. If $k$ is algebraically closed, these cases also give every possible threshold among local algebras with associated graded algebra $B_m$.

## Upper bounds

Reduction by $y^2=x^s$ increases ordinary degree. The residue classes $x^i$ for $0\le i<m$ and $x^iy$ for $0\le i<m-1$ give the two rows of a basis, and the classes of degree at least $d$ span $\mathfrak m^d$. If $s\ge m$ the algebra is $B_m$, which has $e(B_m)=2$ by the operator $\partial_x(m-x\partial_x-y\partial_y)$ from the graded calculation.

In the untruncated curve algebra with $x$ inverted, let $E=2x\partial_x+sy\partial_y$ be the Euler derivation, and let $\sigma$ act by $x\mapsto x$, $y\mapsto -y$. The two rows $x^iy^\epsilon$ have Euler weights $2i+\epsilon s$, with $\epsilon\in\{0,1\}$. For the upper bound four take $D=x^{-1}P(E)$, where
$$
P(z)=z(z-2m)(z-s)(z-s-2m+2).
$$
The roots $0,s$ prevent negative powers from occurring on the two untruncated rows. The roots $2m,s+2m-2$ ensure that the two lowest basis monomials in the truncation ideal still land in that ideal. Hence $D$ descends to $R_{m,s}$. On the localization it has order at most four by the differential-order product rule, and restriction and descent preserve this bound. Its value at $x$ is $P(2)\ne 0$.

Suppose $s<m<2s$. Choose a nonzero polynomial $A(z)=z(z-2m)(uz+v)$ with $A(s)=A(s+2m-2)$. This condition is one homogeneous linear equation in $u,v$. A nonzero solution has $A(2)\ne0$, since a polynomial of this form vanishing at $2$ would be proportional to $z(z-2m)(z-2)$, which has rational values of opposite sign at $s$ and $s+2m-2$. Set $c=A(s)/2$ and $P=A-c$. The operator
$$
D=x^{-1}\bigl(P(E)+c\sigma\bigr)
$$
has coefficients $A$ on the first row and $A-2c$ on the second. The same four boundary conditions show that the combined operator descends. On the localization the polynomial term has order at most three. All fourth commutators of the parity term involving $x$ vanish since it commutes with multiplication by $x$ and multiplication commutators commute with one another. The fourth commutator against $y$ alone is a scalar multiple of $x^{-1}y^4\sigma=x^{2s-1}\sigma$, which vanishes on the truncation because $2s-1\ge m$. Testing against the generators suffices by the commutator product rule. Thus the descended operator has order at most three and $D(x)=A(2)\ne 0$.

## A finite-difference reduction

Use Euler weight together with row parity as a $\mathbb Z\times\mathbb Z/2$ grading. This distinguishes individual basis monomials even when $s$ is even. Each homogeneous component of an operator of order at most $r$ has order at most $r$, since commutation with homogeneous multiplications shifts degrees by their degrees. If an operator sends some element of $\mathfrak m$ to a unit, it has a homogeneous component sending some basis monomial of $\mathfrak m$ to a nonzero scalar.

On any row with $L$ input indices and $L'$ output indices, such a homogeneous component has the form $x^iy^\epsilon\mapsto C_i x^{i-d}y^{\epsilon'}$. Extend the coefficients by zero wherever the input or output basis monomial is missing. In the cases below $d\ge0$ and $L'+d\ge L$. The condition $\operatorname{ad}_x^{r+1}D=0$ implies that the sequence $C_i$ on $0\le i<L'+d$ agrees with a polynomial in $i$ of degree at most $r$. Indeed, on any window $i$ through $i+r+1$ inside this interval the $(r+1)$st forward difference is the coefficient of the commutator where its input and output exist. If the input is missing, every coefficient of the window is zero. If its output index is negative, all coefficients are again zero. Polynomial interpolation by finite differences gives the claim in characteristic zero. This polynomial vanishes at the first $d$ indices and the last $L'+d-L$ indices. In particular, whenever the number of these forced roots exceeds $r$, that row is zero.

For escape from $x^a$, the two rows have $d=a$ and $L'=L$, so there are $2a$ roots on each row. With $r\le3$ the only possible escape of this type is from $x$. For escape from $x^ay$, the odd input row has $d=a$ and $L'=L+1$, with $2a+1$ roots. The even input row has $d=a+s$ and $L'=L-1$, with $2(a+s)-1$ roots, so it vanishes for $r\le3$. The odd input can only escape from $y$ or $xy$.

## Lower bounds

We rule out order $r=2$ when $m>s$ and order $r=3$ when $m\ge2s$. Order at most one cannot send a nilpotent to a unit in characteristic zero, because any such operator differs from a derivation by a multiplication and a derivation applied to the least vanishing power $f^n$ gives $n f^{n-1}D(f)$ after removing that multiplication.

First consider escape from $x$. Let the two coefficient polynomials in Euler weight $z$ be $A(z)$ and $B(z)$, of degree at most $r$, and put $P=(A+B)/2$ and $Q=(A-B)/2$. The finite-difference reduction supplies roots $A(0)=A(2m)=B(s)=B(s+2m-2)=0$. The operator is the descent of $x^{-1}(P(E)+Q(E)\sigma)$, with these roots ensuring descent exactly as in the upper bounds.

Write $T_h$ for the shift $z\mapsto z+h$ and $\Delta_h=T_h-1$. For $p+q=r+1$, the first term of the commutator $\operatorname{ad}_x^p\operatorname{ad}_y^qD$ is zero, since its coefficient is $\Delta_2^p\Delta_s^qP$. The parity term has coefficient, up to sign, $\Delta_2^p(T_s+1)^qQ$ and multiplication factor $x^{p-1}y^q$. These formulas follow from $E M_z=M_z(E+h)$ for a monomial $z$ of weight $h$, and $\sigma M_y=-M_y\sigma$.

For $r=2$ test the commutators at $1$ with $q=1,2,3$. Their monomial factors are $xy,x^s,x^{s-1}y$, all present because $m>s$. For $r=3$ test $q=1,2,3,4$, with factors $x^2y,x^{s+1},x^sy,x^{2s-1}$, all present because $m\ge2s$ and $s\ge3$. In each list $p$ starts at $r$ and decreases to zero. When $\deg Q\le p$, evaluation of $\Delta_2^p(T_s+1)^qQ$ detects its degree-$p$ coefficient with nonzero multiplier $2^{p+q}p!$. Induction down the list forces $Q=0$. Then $A=B=P$ has four distinct roots and degree at most three, contradicting escape from $x$.

For escape from $x^ay$, the even coefficient is zero and we write the odd coefficient polynomial in Euler weight as $B(z)$. The operator descends from $x^{-a}y^{-1}$ times the operator acting by $B(z)$ on odd monomials and by zero on even monomials. Here $y$ is invertible in the localization because $y^2=x^s$. The forced zero blocks from the finite-difference reduction ensure preservation of the untruncated ring and its truncation ideal.

Test $\operatorname{ad}_x^{r+1-q}\operatorname{ad}_y^q$ at $1$. For $q=1$ the coefficient is $\Delta_2^r B(s)$ and the multiplier is $x^{r-a}$. For $q=2$ the coefficient is $-2\Delta_2^{r-1}B(s)$ and the multiplier is $x^{r-1-a}y$. Both multipliers are present for $a=0,1$ in the ranges under consideration. Thus $\deg B\le r-2$. When $r=2$ this leaves no nonzero polynomial with even one boundary root. When $r=3$, the case $a=1$ has three roots and is also excluded. For $r=3,a=0$, test the commutator with $q=3$ and one $x$ multiplication. Its multiplier is $x^{s+1}$, present when $m\ge2s$, and the coefficient is $\Delta_2(B(z+3s)+3B(z+s))$ evaluated at $z=0$. This forces a linear $B$ to be constant, and the remaining boundary root forces it to vanish. The coefficients in these tests are just the alternating binomial commutator sum, with only odd numbers of right-hand $y$ factors contributing.

## Normal form

Assume $k$ is algebraically closed. If a finite local algebra has $\operatorname{gr}_{\mathfrak m}R\simeq B_m$, lift the two generators to obtain a surjection from $k[[x,y]]$. Its kernel contains $(x,y)^m$ and an element $f=y^2+\text{terms of degree at least three}$ lifting the quadratic initial relation. Since $\operatorname{gr}(k[[x,y]]/(f))$ is $k[x,y]/(y^2)$, the quotient by $(f,(x,y)^m)$ has the same length as $R$ and is therefore $R$. The graded assertion follows from multiplicativity of initial forms in the polynomial domain.

Formal Weierstrass preparation in $y$ makes $f$ a unit times $y^2+b(x)y+c(x)$ with $b\in(x)^2$ and $c\in(x)^3$. Completing the square gives $y^2-g(x)$ with $g\in(x)^3$. If $g=0$ or has order at least $m$, the truncation is $B_m$. Otherwise $g=x^su(x)$ for $3\le s<m$ and a unit $u(x)$, and scaling $y$ by a square root of the unit gives $R_{m,s}$. These changes preserve $(x,y)^m$. Thus the displayed three-case formula classifies the thresholds with this associated graded algebra. As $s$ varies, order three occurs for every $m\ge4$, and order four occurs for every $m\ge6$.

The filtered case with two distinct tangent lines follows from the same argument. Start with quadratic initial relation $y^2-x^2$. The completed square then gives $g$ of order two, and scaling by a square root of its unit part reduces to $y^2=x^2$. Changing to $u=y-x$ and $v=y+x$ gives the truncated two-branch algebra $A_m$, with order $m$. Together with the graded classification, this accounts for every filtered local algebra over the given field with Hilbert function $(1,2,\ldots,2)$ through degree $m-1$.

## The internal quotient profile

At fixed Loewy length $m$, the sequence $\bigl(e(R/\mathfrak m^j)\bigr)_{2\le j\le m}$ determines the isomorphism type of a filtered local algebra with this Hilbert function over an algebraically closed field of characteristic zero. We start at $j=2$ because $R/\mathfrak m=k$ has no nonzero maximal ideal and the escape order is undefined there. The $j=2$ quotient has square-zero nonzero maximal ideal, so its order is $2$ by the elementary upper and lower bounds.

For $R_{m,s}$ with $3\le s<m$, the quotient at depth $j$ is $R_{j,s}$ for $j\ge3$. Its profile first exceeds $2$ at $j=s+1$, when it equals $3$. The profile for $B_m$ is constantly $2$, since every quotient is a shorter double line. The two-line type $A_m$ has $e(A_m/\mathfrak m^j)=j$ for $j\ge3$, so its first jump is at $j=3$. Hence the first jump, or its absence, recovers the normal form.

A small independent commutator calculation checks both parities and both boundaries of the formula. [Exact rational checker](branch_derivative_truncations_check.py).
