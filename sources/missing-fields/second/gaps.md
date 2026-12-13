# How many irreducible generations produced a population?

Start from one ancestor. In each generation every individual reproduces
independently with the same law. Allow the law to change between generations.
Assume a positive bounded number of children. Write the probability generating
polynomial as $P(z)=\sum p_j z^j$. Conditioning on the first generation
gives composition in chronological order, outermost first.

Discard the identity $z$. Call a law **atomic** if it cannot be split into
two nonidentity laws. Let $L(P)$ be the set of lengths of complete atomic
factorizations. Finite degree bounds the length by $\log_2\deg P$.
The [first survey](../clocks.md) used composition to compare clocks.
Here we want the entire ambiguity in the number of hidden steps.

**BR1.** For every $n\ge1$ there is a rational law with exactly two atomic
factorizations, of lengths $2$ and $n+2$. Every factor in both histories
has positive probability at **every** size from one to its degree. The
uniqueness assertion allows competitors with missing sizes and real probabilities.

For instance there is a population law consistent with two or twelve
irreducible generations, excluding every count in between. An ordinary
complex polynomial always has equal complete decomposition lengths by
[Ritt's first theorem](https://academic.oup.com/jlms/article-abstract/62/1/127/877287).
The difference here comes from the signs of coefficients at intermediate steps.

## Building the two histories

Put $M=2^n$, $\epsilon=2^{-8M}$ and choose a sufficiently small positive
rational $\tau$. Define

$$
A=D=(z+z^2)/2,\quad C=\tau z+(1-\tau)z^2,\quad H_i=C^{\circ i},
$$

$$
V=z+z^2-\epsilon z^3+z^4+z^5+z^6+z^7+z^8,\qquad B=V/(7-\epsilon).
$$

Here $H_0=z$. The signed polynomial $B$ has one forbidden coefficient.
Consider the chain

$$
P=A\circ B\circ H_n\circ D.
$$

* $A\circ B$ has full support. Multiply by $2(7-\epsilon)^2$ to get
  $(7-\epsilon)V+V^2$. At $\epsilon=0$ every coefficient of degrees
  1 through 16 is at least one, including degree three from $1+2$.
  Each coefficient changes by at most $10\epsilon$.
* $B\circ H_i$ is forbidden for every $0\le i\le n$. At $\tau=0$
  the coefficient at $3\cdot 2^i$ is strictly negative. Continuity
  keeps all these finitely many signs.
* $B\circ H_n\circ D$ has full support, as shown below.

Thus one can absorb $B$ into the preceding generation or combine it with
**all** the following generations.

### Why absorption from the right works

Set $G=H_n\circ D$. At $\tau=0$, $G=D^M$. The supports $[jM,2jM]$
for $j=1,2,4,5,6,7,8$ cover $[M,16M]$. On the negative term's support
$[3M,6M]$, either $D^{2M}$ or $D^{4M}$ contributes at least $2^{-4M}$,
exceeding $\epsilon$. Strict positivity on $[M,16M]$ persists for small
positive $\tau$.

Below degree $M$ the limiting coefficients vanish. To compare their rates,
start with $h$ ancestors and track generation sizes $x_0=h,\ldots,x_n=j$
before applying $D$. Each step satisfies $x_{i-1}\le x_i\le 2x_{i-1}$.
The order in $\tau$ of its path probability counts single-child events,
in total

$$
\sum_{i=1}^n (2x_{i-1}-x_i)
=2h+\sum_{i=1}^{n-1} x_i-j.
$$

For $1\le j\le M$ the one-ancestor minimum is attained by
$x_i=\lceil j/2^{n-i}\rceil$, the smallest counts able to reach $j$.
Three ancestors need at least four extra single-child events by this
formula, if they can reach $j$ at all. There is no cancellation of leading
terms. Hence $[z^j]H_n^3=O(\tau^4)[z^j]H_n$ as $\tau\downarrow0$.
Substitution of $D$ preserves this comparison up to degree $M-1$ by
nonnegativity and zero constant term. So $G$ alone dominates
$\epsilon G^3$ there. All required signs hold simultaneously. Halving
$\tau$ from $1/2$ until the three tests pass gives a terminating algorithm.

## Ruling out every other cut

For a polynomial $P$ of degree $N$ over the complex numbers, normalize
a right factor $R$ of degree $d$ to be monic with constant term zero.
In the Laurent series at infinity, taking the branch with leading
coefficient one,

$$
(P/\operatorname{lc}P)^{d/N}=R+\text{constant}+O(1/R).
$$

Indeed $P$ is a polynomial in $R$. Taking just the positive powers of
$z$ therefore determines $R$ uniquely. If right factors of degrees
$d_1\mid d_2$ exist, the bigger is a polynomial in the smaller. Expand
the same series for $d_2$ in the smaller factor, starting at the integral
power $d_2/d_1$, and discard nonpositive powers. For probability laws
the normalization $R(0)=0,R(1)=1$ fixes the remaining scaling uniquely.

Here $N=32M$ is a power of two. Each boundary of the displayed chain gives
a polynomial right factor. Any extra boundary would have to lie inside
$B$, since every other factor has degree two. By the divisibility argument
it would refine that interval, giving a decomposition of $B$ after
cancelling the common right suffix. But $V$ admits neither of the following.

* A monic inner quartic is forced to be
  $R=z^4+z^3/2+3z^2/8+5z/16$. Degree four in $V=R^2+aR$ gives
  $a=35/64$. The cubic coefficient would be $65/128$.
* A monic inner quadratic must be $R=z^2+z/4$. In
  $V=R^4+aR^3+bR^2+cR$, degree six gives $a=5/8$ and degree five
  would have coefficient $17/32$.

Consequently each stochastic stage is exactly an interval of the chain.
The interval containing $B$ either contains $A$, in which case atomicity
forces it to be $A\circ B$, or starts at $B$, in which case the sign
tests force it to extend through $D$. The remaining quadratics are atomic.
This proves both completeness and uniqueness of the two histories.

## Follow-up

The [general realization theorem](generations.md) solves the subsequent
length-set question and allows multiplicities. This degree-$32M$ construction
remains useful for measuring the cost of a large gap.

[Exact examples](check.py) · [Survey](README.md)
