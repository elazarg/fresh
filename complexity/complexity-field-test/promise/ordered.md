# A comparison against a mixture

**TM10, partial result on TM9.** For every fixed $w\ge2$,
the [private comparison problem](comparisons.md) requires

$$
\ln(2r)\ge c_w N^{2/(w^2-2)}.
$$

In particular three states need $\exp(\Omega(N^{2/7}))$
comparisons, improving the [general bound](repetition.md)
with exponent $1/4$. Four states have lower exponent $1/7$
and [upper exponent](amplifiers.md) $1/2$. The argument works
for any word problem with $N$ ordered prefixes at a common cut
where each prefix after the first has a suffix separating it
from **all** earlier ones, giving one here and zero there.

The idea is to buy room for approximation by mixing earlier
prefixes before comparing to a new one. Safety on every legal
input implies safety on any such distribution. We can therefore
count increases in volume of a convex body instead of counting
disjoint balls around all the prefixes.

## A geometric bound

Suppose $z_1,\ldots,z_m$ lie in a fixed ball in dimension $d$.
For $0<\tau<1$, if every point after the first has distance
greater than $\tau$ from the convex hull of its predecessors,
then

$$
m=O_d(\tau^{-(d+1)/2}),
$$

where the constant can depend on the ball. Enlarge the convex
hull at each step by adding the closed unit ball. Project the
new point onto the old hull. In the outward direction from the
projection, the unit ball about the new point adds at least a
cap of height $\tau$ beyond the enlarged old hull's support
plane. This cap has volume at least $c_d\tau^{(d+1)/2}$.
Indeed at depths between $\tau/2$ and $\tau$ its cross section
has radius at least $\sqrt{\tau/2}$. In dimension one just
use the interval of length $\tau$. The enlarged hulls are nested
and stay in a fixed ball, proving the bound.

## Apply this inside each choice of tree and scales

Use the [TM8 tree](repetition.md#matching-the-effect-of-a-transition)
at the incoming one law $\mu$ with $\rho=1/(100r)$ smoothing.
Partition all $N$ prefix matrices according to their row
maxima, maximum spanning tree with row labels and dyadic
edge scales $s_e$. Omit the rounded net transfers. For fixed
$w$ this leaves $O_w((\ln(2r))^{w-1})$ classes.

Within one class the reference law $b$ and the rooted subtrees
$S_e$ agree. Map the matrices in their original order into
dimension $d=w-1$ by

$$
z_e(X)=\frac{(\mu X-b)(S_e)}{s_e}.
$$

The coordinates are bounded by $2w^2$ by the cut property in
TM8. Apply the geometric bound with $\tau=\eta/w$. Unless

$$
N\le C_w(\ln(2r))^{w-1}\eta^{-w/2},
\tag{1}
$$

some prefix $X'$ has its image within $\tau$ of a convex
combination of earlier images from the same class. Let $X$
be the corresponding mixture of the earlier smoothed matrices.
The map $z$ is affine on this class with the fixed coordinates.
Every recorded tree edge in $X$ still has mass at least $s_e$,
and the selected row maxima remain maxima. The tree need no
longer be maximal in the mixture. Only the lower bounds on
its edge weights are needed for routing.

Route the subtree discrepancies as in TM8. Each transfer
changes by at most $\eta s_e/w$, so we obtain a stochastic
$Z$ with $\mu Z=\mu X'$ and $|Z_{ij}-X_{ij}|\le\eta X_{ij}$.

## Keep the streams legal

Use $X'$ on the one stream. On the zero stream draw from the
mixture forming $X$, independently of all machine coins.
Use the same suffix on both streams. For comparisons with
one symbol $x'$ the threshold $x'-1$ works for every earlier
symbol. Iterate with the incoming one law computed in advance.
All word mixtures can be fixed before the calculation runs.
The zero stream's mean transitions really are $X$ followed
by the suffix, because the draws are independent across blocks.
Its support consists entirely of legal zero inputs.

The [coin reduction of TM8](repetition.md#one-biased-coin-per-block)
now applies without change. Its external ingredient is
[Steinberger’s Theorem 1](https://doi.org/10.1109/CCC.2013.33).
Taking $\eta$ a small fixed multiple of
$(\ln(2r))^{-(w-2)}$ forces (1), so the power of $\ln(2r)$ is

$$
w-1+\frac{w(w-2)}2=\frac{w^2-2}2.
$$

This proves the claim. $\square$

[Exact tests](check_ordered.py) apply the routing to mixtures
of two earlier matrices including cases where both are too far
away individually. The proof used only the distance of a new
point from a previous hull. For comparisons, **both** sides of
each cut can be mixed. Does separation of every prefix hull from
the corresponding suffix hull force a shorter sequence?
