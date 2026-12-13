# Can one participation schedule reveal an entire cooperative game?

A game $v$ assigns a payoff to each coalition, with $v(\varnothing)=0$.
Each player joins independently. We choose positive integer weights $w_i$
once and vary a single parameter $0<t<1$, setting $p_i=t^{w_i}$. For
each player we observe the expected gain from forcing that player in
instead of out. Assume exact response curves throughout.

Which schedules distinguish **all** games? How small can their largest
weight be? With a single observation of expected total payoff at each
$t$, the condition is the classical requirement of distinct subset sums.
Observing marginal contributions changes the additive problem.

## CT1 · A criterion and a hidden trade

Write [Owen's multilinear extension](https://doi.org/10.1287/mnsc.18.5.64)
of the payoff as $F(p)=\sum_{S\ne\varnothing}a_S\prod_{i\in S}p_i$.
Its values at the corners give the game, and every choice of $a$ is possible.
Expected marginal contributions are the partial derivatives of $F$.
After multiplying the $i$th curve by $t^{w_i}$, the vector of observations is

$$
\sum_{s\ge1} t^s \sum_{w(S)=s} a_S \mathbf 1_S,
\qquad w(S)=\sum_{i\in S}w_i .
$$

Recovery holds exactly when the incidence vectors in **each** equal-sum
family are linearly independent. Polynomial coefficients can be read
individually. For example $(1,2,3)$ works despite $1+2=3$.

Two disjoint collisions prevent recovery. Cancel common elements from
each subset equality. For $w(A)=w(B)$ and $w(C)=w(D)$ on four disjoint
nonempty sets, the nonzero multi-affine polynomial
$(p_A-p_B)(p_C-p_D)$ has all derivatives of order one zero on the
schedule, where $p_S=\prod_{i\in S}p_i$.

**The converse fails.** Put nine players in the following array of weights.

$$
\begin{pmatrix}
10001&10010&9989\\
10100&11000&8900\\
9899&8990&11111
\end{pmatrix}
$$

Every row and column sums to 30000. Take the difference of the two games
that count complete rows and complete columns, respectively. In that
difference each derivative on the schedule equals
$t^{30000-w_i}-t^{30000-w_i}=0$. The games disagree on any single row.
Both are monotone with identical grand payoff.

To verify that no two collisions have disjoint supports, let $X$ be a
nonzero ternary matrix (entries $0,\pm1$) orthogonal to the weights.
The array is the constant 10000 plus four perturbations of magnitudes
$1,10,100,1000$. A perturbation adds to $(i,j)$ and $(3,3)$ and
subtracts at $(i,3)$ and $(3,j)$, for $i,j\le2$. Reduction modulo ten
successively forces each mixed difference of $X$ to vanish, since it
lies in $[-4,4]$. Then $\sum X_{ij}=0$ and $X_{ij}=u_i+v_j$ for
integers $u_i,v_j$.

If one sequence is constant the support consists of two entire rows or
two entire columns. Otherwise both sequences have range one since the
total range is at most two. Then $X_{ij}=a_i-b_j$ with binary labels
and equal numbers of ones. Up to negation there is one selected row and
one selected column. The support is their union with the intersection
deleted. Any two of these crosses intersect, including when they share a
row or column. Each meets any two full rows or columns, and the full-line
supports also intersect pairwise. This exhausts the possibilities.

The [exact check](check.py) finds only two deficient sums, 30000 and
60000, each with six vectors of rank five. The second dependency is
the complementary trade. The full invisible space has dimension two.

## CT2 · Cost of marginal information

Let $W(n)$ minimize the largest weight of a recovering schedule. A uniform
random subset has weight of variance at most $nW^2/4$, so at least
three quarters of the $2^n$ subsets lie within $W\sqrt n$ of the mean.
Each integer sum contains at most $n$ subsets by the criterion (sum zero
contains just the empty set). Thus

$$
\frac{3}{4}2^n\le n(2W\sqrt n+1),\qquad W(n)\le 2^{n-1}
$$

by binary weights for the upper bound. Can one achieve $W(n)=o(2^n)$?
A repeated block of weights with a collision fails immediately, even
when scaled to avoid carries. Any saving must avoid independent local
ambiguities. A finite first question is whether nine players are necessary
for the intersecting-support phenomenon above.

## CT3 · How many small weights can be added to a binary schedule?

A tempting attack on CT2 keeps the $k$ weights $2^0,2^1,\ldots,2^{k-1}$
and adds many extra players with weights no greater than $2^{k-1}$.
Even two players with identical large weights could then be useful.
This approach has an exact ceiling.

**Result.** With positive extra weights at most $2^{k-1}$, zero or
one extra always works. Two work precisely when they have the same
2-adic valuation, that is, the same number of trailing binary zeros.
Three or more never work.

First, two nonzero integers $a,b$ of absolute values at most $2^{k-1}$
and different 2-adic valuations have signed binary representations on
disjoint sets of the first $k$ positions. At each step divide even
entries by two. If one entry is odd, subtract $+1$ or $-1$ from it
before dividing, choosing the sign so its quotient is even. This never
requires both current digits to be nonzero. The magnitude bound halves
at every step until the last position, where at most one unit remains.
Negative integers use the same argument.

For two extras of different valuations these representations give
disjoint collisions, one for each extra. With three extras of the same
valuation take the difference of two weights and the third weight.
If the difference is zero the first two players already give a collision
disjoint from the third player's binary expansion. Otherwise the
difference has higher valuation than the third weight, and the same
disjoint-representation argument applies. More extras cannot restore
identification.

Conversely, on a fixed positive sum fiber the bits indicating the extras
determine all other bits uniquely. The constant row of ones lies in
the row span of the incidence matrix by dividing the weighted sum by
the common total. For one extra the constant and its bit distinguish
both possibilities. For two extras, any three corners of the square are affinely
independent. Thus the constant and two bit rows suffice on fibers
with at most three corners. If all four
corners occur, take the binary position $j$ of their common valuation.
The binary remainder at a corner $(u,v)$ is the total minus the two
extra weights times their bits. Its bit $j$ equals $u\oplus v$ or its
complement, because subtracting an odd multiple of $2^j$ toggles that
bit. This fourth row completes a basis on the square. Apply CT1.

Consequently $W(n)\le2^{n-3}$ for $n\ge3$ by adding two unit weights.
The asymptotic question CT2 remains open. The [finite check](check.py)
tests all multisets of up to three extras through five base bits.


[Survey](README.md)
