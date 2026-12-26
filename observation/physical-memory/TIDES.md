# Testing conformal curvature in arbitrarily small regions

Let every part move as it likes. What can programs then see of spacetime itself?

**Whether the light cones are bent.** With three dimensions of space there is one fixed
arrangement of 43 events, some before others and some not. It never fits in Minkowski space. It
fits, at any small size, in every spacetime whose light cones cannot be straightened by a
change of coordinates. In empty space, without a cosmological constant, that means: wherever
there is gravity at all. No clock, ruler or known distance is used, and no signal has to
arrive at an exact moment.

**Locality matters.** The conclusion concerns which tests can be run inside
arbitrarily small causally convex neighborhoods. Untimed reads alone cannot
enforce that restriction. Even a [flat cylinder](CYLINDER.md) admits these
43 events globally. The [complete global outcome set](UNIVERSAL.md) can
agree between spacetimes that differ in local conformal flatness.

| In a small region | Do programs see it? |
|---|---|
| steady acceleration, expansion of space, a closed or hyperbolic space of constant curvature | no |
| the inside of a star of uniform density | no |
| tides around a mass, a gravitational wave | yes |
| a signal speed that varies from place to place | yes, apart from special profiles |

The first two rows are spacetimes whose light cones can be straightened. Programs see tides
and do not see the density of matter.

That light signals can show this with finitely many exact coincidences is a theorem of
Nenashev and Baranovskii ([PRIOR](PRIOR.md#curvature)). What is added here is a method that
replaces exact coincidences by strict before and after. It turns their theorem into one
finite order, and so into one program.

## Setting

**Spacetimes** are smooth and strongly causal, with $d$ space dimensions. An event is
*after* another if a path slower than signals leads from the second to the first.
Two events are *unrelated* if neither can signal the other. A finite order **occurs** in a
spacetime if its elements can be placed at events so that "less than" becomes "before" and
all other pairs are unrelated. No pair lies on a common light ray.

Every finite order has a [program](HORIZONS.md#statements) with a specified binary
outcome exactly where the order occurs in the arrival-map model. Give each element
its own thread. Each element needs a single marked event, so the same tests
work for parts at rest when stationary paths cover all the events.

A spacetime is **conformally flat** if near every event its light cones become those of flat
spacetime in suitable coordinates. For $d\ge3$ this holds exactly when the Weyl tensor is
zero, for $d=2$ when the Cotton tensor is zero, and for $d=1$ always.

## Halving

Write an event $p=(t,x)$ of flat spacetime as the vector
$P=(1,\ |x|^2-t^2,\ t,\ x)\in\mathbb R^{d+3}$, with the product

$$
P\cdot Q=-\tfrac12(P_0Q_1+P_1Q_0)-P_tQ_t+P_x\cdot Q_x=\tfrac12\bigl((t-t')^2-|x-x'|^2\bigr).
$$

It is positive when one event is after the other, zero on a common light ray and negative
for unrelated events.

**Lemma 1.** Let $W_1,\dots,W_k$ be vectors. Let there be $2^k$ events $v_s$, one for every
list $s$ of $k$ signs, such that $V_s\cdot W_i$ has the sign $s_i$. Then

1. some combination $V=\sum c_sV_s$ with all $c_s>0$ has $V\cdot W_i=0$ for every $i$,
2. $W_1,\dots,W_k$ are linearly independent,
3. if $V_s\cdot Z$ has the same sign for all $s$, then $V\cdot Z$ has it too.

*Proof.* 1. Pair the vectors that differ in the last sign. A positive combination of the two
is zero on $W_k$ and keeps the other signs. Repeat with $2^{k-1}$ vectors. 2. If
$\sum c_iW_i=0$, take $s_i$ to be the sign of $c_i$ where $c_i\ne0$. Then
$0=\sum c_iV_s\cdot W_i>0$ unless all $c_i$ are zero. 3. Clear. $\square$

So a few events around a light cone, on all sides of it, do the work of one event exactly on
it. Arguments that use only linear algebra of events on common light rays become arguments
about finite orders.

## Three or more dimensions of space

**The order.** Take three elements $y_1,y_2,y_3$. For $i=1,\dots,d+1$ take eight elements
$x_{i,s}$, one for each list $s$ of three signs. Take $2^d$ elements $z_r$, one for each list
$r$ of $d$ signs. The relations are

* $x_{i,s}<y_j$ when $s_j=+$,
* $x_{i,s}<z_r$ when $i\le d$ and $r_i=+$,

and no others. In particular $x_{d+1,s}$ is unrelated to every $z_r$. For $d=3$ there are
$3+32+8=43$ elements.

**Theorem 2.** Let $d\ge3$. This order never occurs in Minkowski space with $d$ space
dimensions. It occurs in every spacetime with $d$ space dimensions that is not conformally
flat, in any neighbourhood of an event where the Weyl tensor is not zero.

*Proof, flat spacetime.* By Lemma 1 combine the eight $x_{i,s}$ to a vector $X_i$ with
$X_i\cdot Y_j=0$ for the three $j$. The $Y_j$ are independent, so the vectors with this
property form a space of dimension $d$. The products $Z_r\cdot X_i$ with $i\le d$ still have
the signs $r_i$. So the lemma applies again. It gives a combination $Z$ of the $Z_r$ with
$Z\cdot X_i=0$ for $i\le d$, and shows that $X_1,\dots,X_d$ are independent. They span the
space, which contains $X_{d+1}$. Hence $Z\cdot X_{d+1}=0$. But $Z_r\cdot X_{d+1,s}<0$ for all
$r$ and $s$, so $Z\cdot X_{d+1}<0$. Contradiction.

*Proof, curved spacetime.* **An exact coincidence.** In flat spacetime take
$x_i=(0,\omega_i,0)$ with $\omega_i$ on the unit sphere of $\mathbb R^{d-1}$, for $i\le d+1$,
and $y_j=(\cosh\eta_j,0,\sinh\eta_j)$ for $j\le4$. All $4(d+1)$ pairs lie on common light
rays. In general position there are, up to a factor, unique numbers $a_i\neq0$ and $b_j\ne0$
with $\sum a_iX_i=0$ and $\sum b_jY_j=0$. Both lists contain both signs, because the first
coordinates of the vectors are 1.

**A small copy.** Let the Weyl tensor $C$ be nonzero at $m$. Changing the metric by a factor
does not change the order. So in suitable coordinates at $m$ the metric is
$\eta+h+O(|x|^3)$, where $h$ is quadratic in the coordinates and depends linearly on $C$.
Shrink the figure by a factor $\rho$ and measure in units of $\rho$. The metric becomes
$\eta+\rho^2h+O(\rho^3)$. With $k=y-x$ the product $X\cdot Y$ is replaced by

$$
\Phi(x,y)=X\cdot Y-\tfrac12\rho^2\int_0^1h_{x+sk}(k,k)\,ds+O(\rho^3),
$$

which has the same meaning for signals near $m$. Keep $y_1,y_2,y_3$. Move each $x_i$ by
$O(\rho^2)$ until its three $\Phi(x_i,y_j)$ are zero, then $y_4$ until
$\Phi(x_i,y_4)=0$ for $i\le d$. This is possible because the conditions are independent. In
$\sum a_ib_j\Phi(x_i,y_j)$ the effect of all these moves cancels to this order, by the two
relations. Only one term is left:

$$
a_{d+1}b_4\,\Phi(x_{d+1},y_4)=-\tfrac12\rho^2D+O(\rho^3),\qquad
D=\sum_{i,j}a_ib_j\int_0^1h(k_{ij},k_{ij})\,ds .
$$

**It is not zero.** Turn and boost the figure in all ways. The tensors $C$ for which $D=0$ for
all these figures form a space that Lorentz transformations preserve. The Weyl tensors
have no such subspaces apart from zero and everything. For the wave
$h=(x_1^2-x_2^2)(dt-dz)^2$ the figure above gives

$$
D=\tfrac13\sum_ia_i(\omega_{i1}^2-\omega_{i2}^2)\ \sum_jb_je^{-2\eta_j},
$$

and both sums are nonzero for suitable points, since $\omega_1^2-\omega_2^2$ is not a
combination of $1,\omega$ on the sphere, nor $e^{-2\eta}$ of $1,\cosh\eta,\sinh\eta$. So the
space is zero, and some figure at $m$ has $D\ne0$.

**The sign.** Because the $a_i$ have both signs, a choice of which point is called
$x_{d+1}$ makes $\Phi(x_{d+1},y_4)$ negative.

**Spreading.** Replace $y_4$ by $2^d$ events near it, on all sides of the light cones of
$x_1,\dots,x_d$. Then replace each $x_i$ by eight events, much closer to it, on all sides of
the cones of $y_1,y_2,y_3$. At most $d$ independent conditions are involved each time, and
there is a spacelike hyperplane of $d$ dimensions on which they stay independent. The copies
can be taken in it, so they are mutually unrelated. The last pair keeps its sign. $\square$

## Two dimensions of space

Nenashev and Baranovskii found the figure for this case. Take their equilateral
triangle $U,V,W$ of side one. The three places in the plane
flash at the times $-1$ and $1$: events 1 and 2 at $U$, 3 and 4 at $V$, 5 and 6 at $W$. At time
0 the two points at distance 1 from both $U$ and $V$ give events $a,b$, those for $U,W$ give
$c,d$, and those for $V,W$ give $e,f$. So there are 12 events and 24 pairs on common light rays:
$a,b$ with $1,2,3,4$; $c,d$ with $1,2,5,6$; $e,f$ with $3,4,5,6$.

Build it in the sequence $a,b,1,2,3,4,c,d,5,e,6,f$. Every event has to meet at most three
earlier light cones, and only the last pair $f,6$ is left over. Spread every event that meets
$k$ cones into $2^k$ copies as before, and let the last pair be related in all copies or in
none. This gives two orders of
$2+16+8+4+8+8+8=54$ events. The relations of the other pairs are those of the figure.

**Theorem 3.** Neither order occurs in Minkowski space with two space dimensions. Both can be
realized near any point of nonzero Cotton tensor, with a fixed generic
choice of how to spread the copies. Thus a single 54-event order suffices.

*Proof.* Flat spacetime, in $\mathbb R^5$. Halving gives vectors with the first 23 products
exactly zero. By Lemma 1 the pairs $A,B$; $1,2$; $3,4$; $C,D$ are independent, and $5,6$ are
too, since the copies of $f$ lie on both sides of $5$ and on one side of $6$. The vectors
orthogonal to $A$ and $B$ form a space of dimension 3 containing the planes
$\langle1,2\rangle$ and $\langle3,4\rangle$, which therefore share a vector $w\neq0$. In the
same way $\langle1,2\rangle$ and $\langle5,6\rangle$ share $w'\ne0$. Both $w$ and $w'$ are
orthogonal to $E$. But $E\cdot1\ne0$, so only one direction in $\langle1,2\rangle$ is
orthogonal to $E$, and $w$ is a multiple of $w'$. Now $F$ is orthogonal to $3,4$, hence to
$w=\alpha5+\beta6$, and to $5$. Here $\beta\neq0$, because otherwise $5$ would be orthogonal
to $A$, and it is not. So $F\cdot6=0$. In both orders all products of the last pair have one
strict sign. Contradiction.

*Curved spacetime.* Use [Nenashev and Baranovskii, equations (42) and
(83)](https://arxiv.org/pdf/2312.03487#page=12). Choose their frame with
$Y_{tt}\ne0$. Their perturbed figure meets 23 of the conditions. The last
squared interval in their sign convention is

$$
\tfrac{\sqrt3}{2}\epsilon^5(Y_{tt}+O(\epsilon)).
$$

Reflect one **spatial** coordinate of the frame and repeat the same
construction with the same numerical starting coordinates. Equation (42)
changes sign, since each term contains the reflected index once. Time
orientation stays fixed. Thus either sign can be obtained in the *same*
spacetime. For a single test choose the spacelike sign.

Spread the events in reverse construction order, so each new group of
copies has much smaller displacements than the groups whose signs it
must preserve. The specified two or three cone gradients at each step
are independent. In the limiting flat figure these are distinct null
directions, any three of which are independent in spacetime dimension
three. For three conditions, choose a displacement in each open sign
region, avoiding null differences between any two displacements. Fix
these choices once in the reference frame. Some copies in the group may
be related. All their comparisons persist for small enough figures by
strictness, in either reflected frame. All pairs not among the original
24 contacts already have strict separations. This fixes the same two
orders throughout, differing only on the last group of pairs. $\square$

## What follows

**Corollary 4.** Let $M$ have $d\ge2$ space dimensions. If every outcome possible in $M$ is
possible in flat spacetime with $d$ space dimensions, then $M$ is conformally flat.
Conversely, around every event of a conformally flat $M$ there is a region that allows exactly
the outcomes of flat spacetime.

The local converse holds because a conformal chart contains a small causally convex
diamond, and [a diamond has all flat
outcomes](MOTION.md#size-and-extent). Together with [flat space is the least
world](MOTION.md#flat-space-is-the-least-world-of-its-dimension): only conformally flat worlds
have the fewest outcomes, and for $d\ge3$ every other smooth world allows one and the same
further outcome.

This does not contradict [FLAT](FLAT.md), which shows that no finite list of forbidden results
picks out flat space among all families of histories. Among smooth spacetimes, for the local
question, one forbidden order suffices in each spatial dimension $d\ge2$. The global converse
fails by [CYLINDER](CYLINDER.md). If space is closed,
[many copies beside one event](CLOSED.md) turn the local question into a global one.

**Corollary 5 (a signal speed that depends on the place).** Let signals in a region of
$\mathbb R^d$, $d\ge2$, have the speed $c(x)$, and let the parts move freely. In small regions
they have the outcomes of a constant speed exactly when the lengths $|dx|/c(x)$ describe a
space of constant curvature. So an outcome can show that the speed is not constant.
[PATTERNS](PATTERNS.md#statements) had left this open.

That a static world $\mathbb R\times N$ is conformally flat exactly when $N$ has constant
curvature is known. Two profiles that hide are $c=x_1$, the slowing of light for an
[accelerated observer](OPTICAL.md), and $c=1+|x|^2$, Maxwell's fish-eye lens. Free parts in
small regions do not see them. Parts that are known to be at rest do: the lengths are those of
hyperbolic space and of a sphere, and [55 operations](BEND.md) and [17 operations](MINIMAL.md)
show these curvatures in any small region. Knowing who is at rest is information that free
motion lacks.

**Proposition 6 (local plane-wave limits).** Near a light ray every spacetime looks, after
suitable stretching, like a plane wave by Penrose's limit (1976). For a sufficiently
short segment inside a causally convex normal neighborhood, strict finite
configurations in the corresponding local limit carry over to the spacetime.
If $d\ge3$ and the spacetime is
not conformally flat, some limit is a plane wave that is not conformally flat either.

*Sketch.* The stretched metrics are constant multiples of the metric of the spacetime, pulled
back to thinner and thinner tubes around a piece of the ray, and they converge to the wave
with their derivatives. A constant factor changes no order. The relations of a finite order
are strict, so by the usual limit-curve arguments they survive before the limit is reached,
with the tube taken as a world on its own. To conclude the same for the ambient
spacetime one must control outside routes, for example by working in a causally
convex normal neighborhood and restricting to a sufficiently short segment.
The wave is conformally flat exactly when
$C(k,\cdot,k,\cdot)=0$ along the ray, where $k$ is its direction. The Weyl tensors with this
property for every $k$ form an invariant subspace, hence zero. $\square$

This local argument does not give inclusion for an arbitrary global extension of the wave.

## What is new and what is not

- **Known.** Conformal flatness and its tensors. The two configurations of light rays, their
  closing in flat spacetime, and that they fail to close exactly in spacetimes that are not
  conformally flat, for two and three space dimensions (Nenashev and Baranovskii 2023).
  Penrose limits. The vectors in $\mathbb R^{d+3}$.
- **New as far as our search shows.** Halving; the finite orders and that one of them works
  for all non-conformally-flat spacetimes of a given dimension, the extension to
  more than three space dimensions, the corollaries about programs and
  the reading of Penrose limits. For the global question, [UNIVERSAL](UNIVERSAL.md)
  shows that one conformally flat spacetime can contain all finite orders.

## Checks

```
.venv/bin/python -B observation/physical-memory/tides_check.py   # about 5 seconds
```

- **43 events in a gravitational wave.** The metric
  $-du\,dv+dx^2+dy^2+\varepsilon(x^2-y^2)du^2$ solves Einstein's equations in empty space
  exactly, and its travel times have a formula. For two strengths the 43 events are placed and
  all 903 pairs have the relation asked for.
- **54 events with two space dimensions,** in $-du\,dv+dx^2+\varepsilon x^3du^2$ for three
  values of $\varepsilon$. Both orders appear at each strength by reflecting the figure. Travel
  times are computed numerically on two grids that agree.
- **Halving.** For copies in Minkowski space the last product comes out within $10^{-11}$ of
  zero, although no copy lies on a light cone.
- **First-order response.** Not zero for the changes above, and zero for changes that keep the
  metric conformally flat.

The impossibility in flat spacetime rests on the proofs. No person has read them.

## Not settled

1. When two spacetimes have the same global outcomes. Corollary 4 gives a necessary
   condition for equality with Minkowski space and a local converse.
   [STATIC](STATIC.md) settles equality with Minkowski space for complete static
   products. Even among conformally flat spacetimes, [both extremes](UNIVERSAL.md)
   are possible.
2. The least number of events. 43 and 54 come from the method.
