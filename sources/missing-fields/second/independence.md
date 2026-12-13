# The positions and heights are algebraically independent

## XB4 · Statement

For each $k\ge0$, use four inputs with probability $1/(2^{k+1}-1)$
and three otherwise. Let $s_k$ be the limiting first worst distance
as a fraction of the truth table, and $r_k$ the limiting optimal
rejection barrier. See [the test, the digit rule and the formulas](thue_morse.md).

**Theorem.** The collection $s_0,r_0,s_1,r_1,\ldots$ is algebraically
independent over $\mathbb Q$. In other words no nonzero polynomial
with rational coefficients in finitely many of these quantities
vanishes. The finite problems use rational data and have rational
answers throughout.

The proof uses one external transcendence theorem. We first derive
the equations for the relevant functions, then prove independence
over the rational function field, then apply Nishioka's theorem at $1/2$.

## Encoding the area as well as the digits

Fix $k$ and write $y=1-4s_k=0.b_1 b_2\ldots$ in binary. Put
$u_{k+i}=1-2b_i$ for $i\ge1$. Its first block at indices $k+1$
through $2k+1$ is all $+1$. Thereafter each $u_n$ produces
$u_{2n}=u_n$ and $u_{2n+1}=-u_n$ for $n\ge k+1$.
Define power series in the open unit disk by

$$
 G_k(z)=\sum_{i\ge k+1}u_i z^i,\qquad
 A_k(z)=\sum_{i>j\ge k+1}u_i u_j z^{i+2j}.
$$

At $z=1/2$ we have
$$
 1-2y=2^k G_k(1/2),\qquad
 K(y)=\frac1{21}-\frac{2^k G_k(1/2)}{12}
                    +\frac{2^{3k} A_k(1/2)}4 .
$$

To verify the second identity, partition $[0,y)$ according to the
first differing digit $i$ with $b_i=1$. The mean of the unread
base-four tail gives

$$
 K(y)=\sum_{i>j\ge1} b_i b_j 2^{-i-2j}
              +\frac16\sum_{i\ge1} b_i 2^{-3i}.
$$

Substitute $b_i=(1-u_{k+i})/2$. The constant is
$1/28+1/84=1/21$. In the double sum the coefficient of
$u_{k+i}$ is $-(2^{-i}-2^{-3i})/12$, using
$\sum_{j<i}4^{-j}=(1-4^{1-i})/3$ and $\sum_{j>i}2^{-j}=2^{-i}$.
The single sum cancels the cubic part.

The [formula for rejection](thue_morse.md#a-stationary-point-that-writes-its-own-digits)
expresses $r_k$ as a polynomial in $y$ plus a nonzero rational
multiple of $K(y)$. Thus our two numbers generate exactly the field
of $G_k(1/2),A_k(1/2)$ over $\mathbb Q$.

## Decoupling the two recursions

Write $a=1-z$, drop the index $k$ on functions temporarily, and use
a subscript $*$ for evaluation at $z^2$. Define

$$
 R=\sum_{i=k+1}^{2k+1} z^i,\qquad
 C=\sum_{k+1\le j<i\le 2k+1}z^{i+2j}
                   -\frac{z^{6k+7}}{1-z^6}.
$$

Separating the first block from the pairs of children gives
$$
 G=aG_*+R,\qquad
 A=a(1-z^2)A_*+aG_*R_*+C .
$$

In the second equation, children of distinct parents contribute the
first term. A child paired with an earlier first-block index contributes
to the second. Two first-block indices give the polynomial in $C$.
The pair $(2n+1,2n)$ contributes $-z^{6n+1}$, producing the last term.

The change of variable
$$
 V=aA-G^2/2+RG
$$
eliminates the mixed term exactly. It is invertible at $1/2$ and gives
$$
             V=a^2 V_*+B,\qquad B=a C+R^2/2 .
$$

Use $X_0=G_0-1$ since $R_0=z$, and $X_k=G_k$ for $k\ge1$.
Returning to indexed notation, for any finite initial segment the
system is

$$
 X_0=aX_{0,*},\qquad
 X_k=aX_{k,*}+R_k\quad(k\ge1),\qquad
 V_k=a^2 V_{k,*}+B_k\quad(k\ge0).
$$

Here $X_0$ is nonzero since its constant term is $-1$.

## Two rational function obstructions

For $m=1,2$ write $L_m f=f(z)-a^m f(z^2)$ on $\mathbb C(z)$.
Its kernel is zero. A nonzero rational function has a finite order
at $z=1$, and substitution of $z^2$ preserves that order while
multiplication by $a^m$ increases it.

If $L_m f$ is polynomial then $f$ is polynomial. A pole at zero
would double in order under substitution and survive. A pole at
one would survive by the order comparison above. Any other nonzero
finite pole would force poles at all its iterated square roots,
an infinite set.

**First obstruction.** No nonzero finite constant combination of
$R_k$ for $k\ge1$ lies in the image of $L_1$. Indeed for largest
index $k$ used, the top two coefficients at degrees $2k+1,2k$ are
equal and nonzero. A polynomial preimage would have degree $k$ and
produce opposite coefficients there.

**Second obstruction.** No nonzero finite constant combination of
$B_k$ for $k\ge0$ lies in the image of $L_2$.

All $B_k$ have the same polar part because their rational tails differ
by polynomials. They are regular at one and have a simple pole at
$-1$. A preimage $f$ cannot have a pole at one by the order
comparison. It cannot have a pole at $-1$ either, since then the
primitive fourth, eighth and higher power-of-two roots of unity
would have to be poles of $f$. The proposed right side is regular
at all those roots. Thus $L_2 f$ is regular at $-1$, forcing the sum
of the coefficients of the combination to vanish.

It remains to consider combinations of $B_k-B_0$ with $k\ge1$.
These are polynomials. In $C_k-C_0$ the finite pair sum has highest
term $z^{6k+1}$ from $(2k+1,2k)$ and no term at degree $6k$.
The difference of the tails adds $\sum_{j=1}^k z^{6j+1}$.
As $4k+2<6k+1$, the top two terms of $B_k-B_0$ are

$$
                     -2z^{6k+2}+2z^{6k+1}.
$$

For largest index $k$ in the combination the ratio of the second
coefficient to the first is $-1$. A polynomial preimage under $L_2$
would have degree $3k$ and give ratio $-2$. This proves the obstruction.

## From the obstructions to independence

Take finitely many indices $0,\ldots,n$. Give the variables for $X$
weight one and those for $V$ weight two. Suppose there is a polynomial
relation $P(z,X,V)$ over $\mathbb C(z)$. Choose one with smallest
leading monomial, ordering first by weighted degree and breaking ties
lexicographically. Normalize that monomial to coefficient one and
let $d$ be its weight. Then $d>0$.

Write $R'=(0,R_1,\ldots,R_n)$ and $B=(B_0,\ldots,B_n)$.
The polynomial identity
$$
           P(z,aX+R',a^2 V+B)=a^d P(z^2,X,V)
$$
follows by minimality. Subtract the two sides and evaluate at the
functions at $z^2$. The result vanishes by the system, and the leading
monomials cancel. A nonzero remainder would yield a smaller relation
at $z$ too. Indeed split its rational coefficients uniquely into
$f(z^2)+zg(z^2)$. The two parities cannot cancel against series
in $z^2$, so each part gives a relation after renaming $z^2$ to $z$.

Write $P_j$ for the weight $j$ part. At weight $d$ every coefficient
is fixed by $z\mapsto z^2$ and hence constant (compare rational
function degrees). At weight $d-1$, dividing out $a^{d-1}$ gives
$$
          L_1 P_{d-1}=-\sum_{k=1}^n R_k\,\partial_{X_k}P_d ,
$$
where $L_1$ acts on coefficients. The first obstruction applied
monomial by monomial forces every indicated derivative to vanish,
and the zero kernel gives $P_{d-1}=0$.

At weight $d-2$, when $d\ge2$, the second-order terms in $R'$ now
vanish. We obtain
$$
          L_2 P_{d-2}=-\sum_{k=0}^n B_k\,\partial_{V_k}P_d .
$$
The second obstruction forces all these derivatives to vanish too.
For $d=1$ no $V$ can occur in $P_d$ anyway. Thus $P_d=X_0^d$.
It contributes nothing to lower weights because its equation has
no additive term. Every remaining lower part vanishes successively
by the same order-at-one argument for $L_m$ with arbitrary $m>0$.
This would give the impossible relation $X_0^d=0$.

## Specializing to a number

Adjoin the constant function 1 to obtain a homogeneous linear
2-Mahler system over $\mathbb Q(z)$. Its power series have rational
coefficients and converge for $|z|<1$. The matrix is triangular
with diagonal entries $1,a,a^2$ with repetitions. Neither the matrix
nor its inverse has a pole at any $(1/2)^{2^j}$ for $j\ge0$.
Thus $1/2$ is a regular algebraic point. By
[Nishioka's theorem, as stated in Adamczewski and Faverjon, Theorem 1.1](https://arxiv.org/pdf/2210.14528#page=2),
the transcendence degree at that point equals the function-field
transcendence degree, namely $2(n+1)$. The two invertible changes of
variables above yield precisely the asserted independence.

[Exact checks](check_digits.py) · [Distance theorem](thue_morse.md) · [Register](../../../research/README.md)
