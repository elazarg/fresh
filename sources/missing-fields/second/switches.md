# Two dense sets of rational experiments

## XB5 · Change the probability of a four-input test

Use four inputs with any probability $0<p<1$ and three otherwise.
Consider the limiting profile on the first half of the optimal path,
so that the symmetry of the second half does not duplicate the answers.
Call a distance **worst** if it maximizes rejection on this half.

* There are one or two worst distances. The probabilities with two
  form a **dense set of rationals**. The limiting barrier has a corner
  at each of them and is differentiable everywhere else.
* A disjoint dense set of rational probabilities has a **unique rational
  worst fraction and a rational limiting barrier**.
* Other rational probabilities have [jointly algebraically independent
  fractions and barriers](independence.md). That family accumulates at zero.

For example, at $p=4/7$ the two worst fractions straddle $7/32$.
At $p=10/11$ the unique fraction is $5/24$ and the barrier is $485/1232$.
At $p=1/3$ the first fraction and barrier are algebraically independent.
The two dense sets imply that no interval of mixing probabilities has
a single analytic formula for the limiting barrier.

## A digit algorithm, including ties

As in the [distance proof](thue_morse.md), use $y=1-4s$ for distance
fraction $s$ and $\lambda=2p/(1+p)$. Maximizing rejection is equivalent
to minimizing
$$
 F_\lambda(y)=y^2/2-\lambda\int_0^y H(u)\,du,\qquad
 H(u)=1/6+D(u)/2 .
$$
Here $D$ reads binary digits as base-four digits. Every minimizer is
interior, nondyadic and satisfies $y=\lambda H(y)$, by the one-sided
derivative argument for the distance theorem. This part of that argument
holds for every $0<\lambda\le1$.

Start at $[0,1]$. In the current binary interval
$I=[l,l+h]$ of length $h=2^{-m}$ with $l=Lh$, let $c=l+h/2$ and set

$$
 H_I=\frac16+\frac{D(l)}2+\frac{h^2}{12},\qquad
 \theta_I=\frac{c}{H_I}.
$$

Go left for $\lambda<\theta_I$, right for $\lambda>\theta_I$ and
follow **both** children for equality. This finds exactly all minimizers.

Indeed almost everywhere $H(c-u)+H(c+u)=2H_I$ by the complementary
digits in the common cell. Consequently for $0<v\le h/2$,
$$
           F_\lambda(c+v)-F_\lambda(c-v)=2v(c-\lambda H_I).
$$
Every discarded point loses to its reflection. At equality the halves
are exact reflections and each contains a minimizer if the parent does.
The midpoint cannot be a minimizer. Compactness gives the conclusion
for each infinite branch.

A tie at depth $m$ requires
$$
 \lambda=\frac{6\cdot 2^m(2L+1)}
 {2\cdot 4^m+6\cdot 4^m D(l)+1}.
$$
The denominator is odd because $4^m D(l)$ is integral. The exponent
of two in the reduced fraction is exactly $m+1$, so the same parameter
can never tie at another depth. Thus a tie is unique in the search
and yields exactly two fractions. To test a rational $\lambda$ for a
tie it suffices to descend to the sole possible depth, if any.
For $p=4/7$ we have $\lambda=8/11$, which first takes two left
branches and ties on $[0,1/4]$. Its midpoint $1/8$ corresponds to
$s=7/32$.

## When does a finite table resolve a tie?

The [finite search](check_digits.py) finds 44 genuine limiting ties
at depths through seven. With 8192 entries only **one** of those
mixtures shows two distinct worst distances on the first half.
The others put the worst step exactly at the midpoint of the split.

There is an exact resolution criterion. At a reachable tie on a cell
of width $h$, suppose the grid spacing $\delta=4/N$ in $y$ satisfies
$\delta\le h/2$. The grid has worst positions strictly on both sides
of the midpoint if and only if

$$
                  12\delta\le\lambda(h^2+2\delta^2).
$$

All earlier strict reflections preserve the grid and confine its
minimizers to this cell. On the right half we have
$H(c+u)-H_I=h^2/24+D(u)/2$ for $0\le u<h/2$. Hence
$$
 F_\lambda(c+\delta)-F_\lambda(c)
  =\delta^2/2-\lambda(h^2\delta/24+\delta^3/12),
$$
using $K(\delta)=\delta^3/6$ for a binary place. A nonpositive
difference suffices by symmetry. If it is positive, then
$\delta>\lambda h^2/12$. At any offset $u\ge2\delta$ within this
half the difference is at least $u^2/2-\lambda h^2u/12>0$ since
$|H-H_I|\le h^2/12$ in the cell except possibly at its endpoint.
Thus the midpoint alone wins in that case.

## Corners are dense

Any two distinct irrational parameters $\lambda_1<\lambda_2$ have
unique distinct minimizers $y_1,y_2$ by the algorithm and the equation
$y=\lambda H(y)$. Their paths first split at an interval whose
threshold lies strictly between the parameters. All common ancestor
decisions remain strict at this threshold. It is therefore a genuine
tie. This proves density, also after the increasing rational change
of variable back to $p$.

The barrier is the maximum over $y$ of continuous affine functions of
$p$, since it is the maximum of the mixture rejection probabilities at
fixed distances. Its right and left derivatives are the largest and
smallest active slopes. For instance compare the maximizing line at
$p$ with one at $p+\epsilon$, then take a convergent subsequence of
maximizing positions as $\epsilon$ decreases to zero. Their limits
maximize at $p$. At a tie the two lines have different slopes by
the reflection identity, since $(1+p)(c-\lambda H_I)$ is affine
with a simple zero. This proves the differentiability assertion.

## Rational positions and heights are dense too

Work in any open parameter interval $J\subset(0,1)$ for $\lambda$.
For irrational $\lambda\in J$ write $y(\lambda)$ for the unique
minimizer. The first split shows that this map is increasing. As $H$
is increasing, for two such parameters
$$
 y(\lambda_2)-y(\lambda_1)\ge(\lambda_2-\lambda_1)/6 .
$$
Thus the image has outer length at least $|J|/6$, by pulling interval
covers back through the inverse, which is 6-Lipschitz.

Choose $m_0$ so large that $\sum_{m\ge m_0}2\cdot 2^{-m}<|J|/6$.
For each level $m\ge m_0$, exclude the points within $h^2$ of any
level-$m$ midpoint. There are $2^m$ such midpoints. The length bound
leaves an image point $y$ outside every exclusion. Preserve its first
$M>m_0$ digits and replace the tail by $010101\ldots$, obtaining
a rational $y'$ one third along its level-$M$ cell.

Set $\lambda'=y'/H(y')$. It is rational, since $D(y')$ is ultimately
periodic in base four, and tends to the original parameter as $M$
increases. This uses continuity of $D$ at the nondyadic $y$. For large
$M$, $\lambda'\in J$ and the finitely many decisions at levels below
$m_0$ remain strict and correct.

At levels $m_0\le m<M$ the distance from $y'$ to each ancestral
midpoint is at least a third of the old distance. Indeed the midpoint
is outside the open level-$M$ cell and $y'$ lies one third along it.
So this distance exceeds $h^2/3$. At levels $m\ge M$ the distance
to the midpoint is $h/6$ by alternation. In either case
$$
 |y'-c|>h^2/12\ \ge\ \lambda' |H(y')-H_I|.
$$
Thus $c-\lambda'H_I$ has the sign of $c-y'$, so the algorithm strictly
selects $y'$ at every level. This proves uniqueness.

Finally $K(y')$ is rational. In the [digit sum for the area](independence.md#encoding-the-area-as-well-as-the-digits),
the prefix $\sum_{j<i} b_j4^{-j}$ equals $D(y')$ minus $4^{-i}$ times
an eventually periodic rational sequence. Each sum therefore reduces
to geometric series. The formulas for $s$, $p$ and the barrier give
rational values for all three.

For the example $y'=1/6=0.0010101\ldots$ we have $D(y')=1/60$,
$\lambda'=20/21$ and $p=10/11$. The distance to the midpoint is
$1/3$ at the root and $h/6$ at every later level. The strict test
above applies throughout. The area sum gives
$K(y')=1/360-(9/10)/504=1/1008$, yielding the stated barrier.

[Exact checks](check_digits.py) · [Survey](README.md) · [Register](../../../research/README.md)
