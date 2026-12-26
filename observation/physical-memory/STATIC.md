# Which complete spaces give the Minkowski outcomes with free motion?

Give a connected complete Riemannian $d$-manifold $N$ without boundary
ordinary time, with metric $-dt^2+h_N$ on $\mathbb R\times N$.
Let all parts move freely at less than signal speed. Write $d\ge2$.

**Theorem.** The following are equivalent.

1. Every finite outcome here is possible in Minkowski space of the same dimension.
2. The two worlds have exactly the same finite outcomes.
3. $N$ is Euclidean space or simply connected hyperbolic space, up to scale.

Thus two quite different geometries survive the comparison, but no
nontrivial space-form quotient survives. This settles comparison with
Minkowski space for complete static products. A spacetime conformal to
one of these products on the **whole** product has the same finite orders.
It leaves the question open for general spacetimes and restricted time intervals.

**Corollary.** Within this class a finite list of forbidden orders
suffices to recognize the Minkowski outcomes. At most three orders
suffice for each $d$, and at most two for $d\ge3$. This is a restricted
answer to the [short rules question](AXIOMS.md#the-question-that-is-left).
The ambient class is much smaller than the class of all worlds in
[FLAT](FLAT.md#sparse-obstructions).

## Reduction to constant curvature

For any pair of events, the first reaches the second strictly when the
elapsed time exceeds spatial distance. Completeness allows a shortest
path. Thus any chain in a strict finite placement can be followed by
a timelike path, extended at rest at both ends. We may compare orders by
[PATTERNS](PATTERNS.md#statements) and [HORIZONS](HORIZONS.md#statements).

Every small normal neighborhood admits all finite Minkowski orders
by shrinking strict placements. Euclidean space and ordinary hyperbolic
space admit exactly these orders by [STILL](STILL.md#different-people-can-be-called-still).
This proves the easy implications.

Suppose 1 holds. By [TIDES, Corollary 4](TIDES.md#what-follows) the
product must be conformally flat. Hence $h_N$ has constant sectional
curvature. In spatial dimension two the time-time component of the
Schouten tensor is half the Gaussian curvature, so the vanishing
Cotton tensor forces its gradient to vanish. For $d\ge3$ the
time-space components of the Weyl tensor force
$\operatorname{Ric}_h=\operatorname{Scal}_h h/d$. The spatial components
then give the constant-curvature formula for the Riemann tensor, with
curvature constant by the contracted Bianchi identity.

By the [space-form theorem](https://encyclopediaofmath.org/wiki/Space_forms),
it remains to exclude the round sphere and every nontrivial quotient
of a simply connected model. The two exclusions below use only finite
strict comparisons. They do not depend on the curvature expansion in TIDES.

## The sphere

Take $n=d+2$ simultaneous signals at the vertices of a regular simplex
on the unit sphere $S^d$. For every nonempty proper subset $A$ of
the vertices, the normalized sum of its vertices has positive inner
product with the vertices in $A$ and negative with the others. Put a
listener there at time $\pi/2+\epsilon$ and a sender there at time
$-\pi/2-\epsilon$. For sufficiently small positive $\epsilon$, the
listener hears exactly $A$ and the sender reaches exactly $A$ among
the signals. All senders reach all listeners since the diameter is $\pi$.

**Impossible in Minkowski space.** Call the signal events $(t_i,x_i)$.
There are coefficients $\lambda_i$, not all zero, with
$\sum\lambda_i=0$ and $\sum\lambda_i x_i=0$. Thus

$$
F(t,x)=\sum_i\lambda_i\big((t-t_i)^2-\|x-x_i\|^2\big)
$$

is affine in $t$ alone. The subset of positive coefficients gives a
strictly positive value, both at its sender and at its listener. The
negative subset gives strictly negative values at both. Here all missed
signals are spacelike to the corresponding probes. An affine function
cannot take both signs among the early times and both again among
strictly later times. This excludes the sphere.

## A second shortest route

Let $N=\widetilde N/\Gamma$ be a nontrivial quotient of one of the
three simply connected models. Fix a point $p$ upstairs, a nearest
distinct image $p'$ under $\Gamma$, and a shortest segment from $p$ to
$p'$ of length $2a$. A nearest image exists since the orbit is discrete
and closed and bounded closed balls are compact. Put $q$ at its midpoint.

Use the events $P=(0,p)$ and $Q=(a,q)$ upstairs. Their projections have
two shortest light routes. Every interior point of the spatial segment
$pq$ has $p$ as its unique closest image of $p$, by the triangle
inequality and the choice of $p'$. Every **proper** subsegment of $pq$
is the unique minimizing route in the quotient. Indeed another route of
equal length could replace that subsegment in a minimizing path from
$p$ to $q$. A minimizer cannot have a corner, so agreement on the
remaining nonempty segment forces agreement throughout. The same
uniqueness also follows for the lift representing this route. The
strict gap to the other images persists near the endpoints of each
proper subsegment by proper discontinuity.

Continue the original light ray a little beyond $Q$. From $P$ the
direct lifted route is still null, but its projection is now strictly
timelike related to the projected $P$. The route via $p'$ is shorter.

The aim is to use this change on **just one** pair of a finite figure.
The following construction keeps every other required comparison
away from a change of route.

## Concentrating a figure along the ray

A neighborhood of the lifted segment, including a small continuation,
has conformal Minkowski coordinates that give the correct causal
comparisons upstairs. For Euclidean space this is immediate. For
hyperbolic space use the future cone coordinates of STILL. For the
unit sphere $a\le\pi/2$. Center coordinates in time and space at the
middle of the lifted segment. In $|t|+r<\pi$ use polar coordinates
$T\pm R=\tan((t\pm r)/2)$, keeping the angular direction. This
conformal diamond is causally convex since it is a chronological
interval. In each case the lifted ray becomes part of a null line.

Take a finite flat figure with a designated null pair $F,G$.
Use coordinates $u=t+x_1$, $v=t-x_1$ and transverse position $w$,
so the metric is $-du\,dv+\|dw\|^2$. Suppose

- $u(G)$ is the unique maximum, and
- every event other than $F,G$ with $u\le u(F)$ is strictly before $G$.

Normalize $u(F)=0$, $u(G)=1$ by an increasing affine change, rescaling
$v$ inversely. A null rotation and translations can set $v=w=0$ at
both endpoints without changing $u$. Explicitly, after translating $F$
to zero use $w'=w-cu$, $v'=v-2c\cdot w+\|c\|^2u$ with $c=w(G)$.

For $0<\beta<1$ use
$$
(u,v,w)\longmapsto
\left(\frac{u}{1-\beta u},\ v+\frac{\beta\|w\|^2}{1-\beta u},
\ \frac{w}{1-\beta u}\right).
$$
Each squared interval is divided by the product of the two positive
denominators. Multiply the new $u$ by $1-\beta$, the new $v$ by
$\eta>0$ and the new $w$ by $\sqrt{(1-\beta)\eta}$. This again preserves
all causal signs. Align the resulting unit null segment with $PQ$ in
the chart, by a time-oriented similarity.

Take $\beta$ close enough to one. Every longitudinal coordinate except
the last now lies close to the start. Those originally strictly between
0 and 1 are still strictly between. Fix this $\beta$ and take $\eta$
sufficiently small. The transverse and opposite null coordinates tend
to zero. For pairs excluding $G$ all points are near $P$, where no
other image competes. For pairs with $G$ and an interior longitudinal
coordinate use the strict gaps on the corresponding proper subsegments.
The remaining pairs with $G$, except $F,G$, were already strictly
timelike and stay so after projection. All choices concern only
finitely many pairs.

Finally lengthen the target segment slightly along its ray by changing
the aligning similarity. All strict gaps to other images that we need
persist. Thus **all** original contacts except $F,G$ remain contacts,
all originally strict relations persist, and $F$ now strictly reaches
$G$ in the quotient.

## The two figures

**For $d\ge3$** take the flat figure of [TIDES, Theorem 2](TIDES.md#three-or-more-dimensions-of-space).
Choose $F=x_{d+1}$ at spatial position $-e_1$, and the other unit
vectors in general position. Take $G=y_4$ with rapidity of strictly
largest absolute value. Then $u(F)=-1$ and $u(G)=\cosh\eta_4$ bracket
all other marks strictly. The construction changes just the last
light contact to a reach. Spread the marks as in TIDES. This gives
the variant where all copies of $x_{d+1}$ reach all copies of $y_4$.
The same flat linear dependence proof rules it out, since it forces
a zero product and now every summand is strictly positive.

**For $d=2$** use the incidence figure of [TIDES, Theorem 3](TIDES.md#two-dimensions-of-space)
with a different triangle. Use
$$
U=(-1/20,-6/5),\qquad V=(-1/5,3/5),\qquad W=(0,0).
$$
Keep the flashes at times $-1,1$. Of the two points at distance one
from $V,W$ take $f=(-1,0)$ and $e=(4/5,3/5)$ at time zero. The four
other intersections of unit circles have first coordinates strictly
between $-1$ and $1$ by the ordinary chord formula. No point is on
all three circles, since neither $e$ nor $f$ is at distance one from
$U$. All three side lengths are less than two. Hence the only contacts
are the prescribed 24. For $F=f$ and $G=6$ we have $u(F)=-1$ and
$u(G)=1$. Only the three earlier flashes have $u\le-1$, and all
three strictly precede $G$. Thus this figure works too.

In both cases the remaining contacts have independent gradients at each
spreading step, as in TIDES. The conformal transformations preserve that
independence, and projection near each retained contact uses its unique
shortest lift. The strict final reach persists under sufficiently small
spreading. In the plane the flat contradiction uses just the 23 groups
of signs, the final sign, and the noncontacts of $e$ with 1 and $a$
with 5. It does not need the other comparisons to agree with the
equilateral version. This excludes every nontrivial quotient and
finishes the theorem. $\square$

## Why only a few orders are required

Use the local order from TIDES, the sphere order above and the quotient
order obtained by spreading the last figure. In the quotient argument,
choose generic displacements for each group of copies once in the flat
reference coordinates. Carry them along by the conformal map. The
unchanged contacts use the original lifts, so their local signs are
unchanged. Comparisons within each group stay fixed too, since the map
is conformal and the displacements can avoid null differences. The
sizes of the displacements may have to shrink from quotient to quotient.
Only the designated contact has changed before spreading. Thus these
are fixed orders for the given dimension.

For $d\ge3$ use the positive last sign also in the local test. In
[TIDES, Theorem 2](TIDES.md#three-or-more-dimensions-of-space), the
dependence coefficients have both signs, so one can select the last
point to give a positive defect. The same order then covers both the
local and the quotient cases. No minimality is claimed.

## Scope

This uses completeness of the spatial metric and the whole time axis.
It makes no claim about a finite time slab, incomplete spatial domains,
or general spacetimes without a static product description. The
classification is a research proof, without a claim of priority.

Run `.venv/bin/python -B observation/physical-memory/static_check.py`.
On the flat cylinder it checks that exactly the designated contact
becomes a reach, out of 24 contacts in two spatial dimensions and 16
in three. The plane triangle in the check has a slightly different
$U$ to make all coordinates rational. The checker also verifies the
sphere subset signs for four through eleven signals. The general
quotient argument and the reduction via TIDES are proofs on paper.
