# Only regions of constant curvature can be shrunk

**Theorem 1.** Let $X,Y$ be connected closed Riemannian manifolds of the same dimension
$d\ge2$, with ordinary time and freely moving parts. Suppose $X$ does **not** have constant
sectional curvature. If every finite outcome of $X$ occurs in $Y$, then $X$ and $Y$ are
isometric up to one overall scale.

[SPACEFORMS](SPACEFORMS.md) treats a space of constant curvature, using equality of the
outcomes. Finite outcomes determine the [dimension](WINDINGS.md#dimension-and-the-cost-of-a-second-route).
So this answers the question of [RECONSTRUCTION](RECONSTRUCTION.md):

**Corollary 2.** Two connected closed Riemannian manifolds with ordinary time have the same
finite outcomes in free motion exactly when they have the same shape, up to scale.

**Corollary 3.** Among closed spaces of the same dimension, no space has strictly more outcomes
than a space whose curvature is not constant.

The idea. RECONSTRUCTION shows that it is enough to find placements of larger and larger
experiments in which no open region of $\mathbb R\times X$ shrinks to a point or to a piece of
a light ray. Suppose one shrinks. Magnify it. The target, magnified around a light ray, looks
like a **plane wave** (Penrose's limit, 1976). If the magnified picture does not shrink
anywhere, the region is a piece of a plane wave up to clocks. A plane wave moves one way at the
speed of light. A static region looks the same with time reversed. So the region has no wave in
it and its curvature is constant. The work is to choose a magnification that does not
shrink anything. Then the remaining regions of constant curvature are held open by light from
the others.

## Setting

Use the notation of [WINDINGS](WINDINGS.md#a-duration-for-any-closed-space): $p\ll q$ for a
strict reach, $p\perp q$ for a strict miss, $p\le q$ for a weak reach. Let $E$ be a countable dense set of events of
$\mathbb R\times X$ in general position, containing the short intervals $a_i\ll b_i$ of RECONSTRUCTION. Its members are called samples. Let $\Phi_n$ place the first
$n$ of them in $\mathbb R\times Y$, keeping every $\ll$ and $\perp$. The margin of
$a\ll b$ in the target is $t'_b-t'_a-d_Y(x'_a,x'_b)$. The margin of an interval is at least the
sum of the margins of successive parts. We pass to subsequences freely.

In a small convex region of a spacetime the light cones are as in Minkowski space
qualitatively. Two events on a common light ray are joined by that ray only. If $p\le q\le r$
and $p,r$ are null related, then $q$ is on the ray from $p$ to $r$.

## One coordinate cannot see a cone

This is where $d\ge2$ enters.

**Lemma 4 (sweeping).** Let $V$ be a small open set of events, $g$ a real function on the
samples in $V$, and $\mathcal Y$ an open set of events. Suppose every sample $y\in\mathcal Y$
has a number $c(y)\in[-\infty,\infty]$ with
$$
 z\ll y\Rightarrow g(z)\le c(y),\qquad z\perp y\Rightarrow g(z)\ge c(y)
 \qquad(z\in V).
$$
Then $g$ is constant near each $z_0\in V$ that lies on the past light cone of a point of $\mathcal Y$.

*Proof.* Near $z_0$ the past cones of nearby members of $\mathcal Y$ are close to half spaces
$\{h_\theta\le c\}$ in normal coordinates, where $h_\theta(\zeta)=-\langle\theta,\zeta\rangle$ and $\theta$ is a future null vector.
All $\theta$ near some $\theta_0$ occur, with all $c$ near zero. Since $d\ge2$ there is a spacelike
$\delta$ with $h_{\theta_0}(\delta)=0$. Nearby $\theta_1,\theta_2$ give
$h_{\theta_1}(\delta)>0>h_{\theta_2}(\delta)$, and the same signs for all $\delta'$ in a neighborhood
$\Delta$ of $\delta$. Fix a small $\epsilon$. If two samples near $z_0$ differ by a member of
$\epsilon\Delta$, one cone contains the first and misses the second, and another does the opposite.
So $g$ agrees on them. Any two samples close enough to $z_0$ both differ by members of
$\epsilon\Delta$ from a common third sample. $\square$

The same holds with past and future exchanged. For finitely many samples $z$ only finitely
many $y$ are used. The proof looks only at the cones near $z_0$. So in $\mathbb R\times X$ the members of $\mathcal Y$
may also be far away. If the place of the member that has $z_0$ on its cone is on the cut locus of the place of $z_0$, move it slightly
along the cone of $z_0$ to one that is not.

## A thin diamond is a plane wave

Let $A_n\ll B_n$ be events of $\mathbb R\times Y$ in a small convex region with margin
$\mu_n\to0$. Let $\delta_n$ be their spatial distance and $T_n$ the elapsed time, so
$\mu_n=T_n-\delta_n$. Put $\nu_n=T_n+\delta_n$. Take coordinates along the shortest
path from one place to the other: arc length $s$ and $d-1$ transverse coordinates $z$, parallel
along the path. Put the origin at $A_n$ and use any initial spatial
direction if the spatial tips coincide. Pass to a subsequence with convergent base frames,
translating target times as needed. With $\kappa_s(z,z)$ the curvature term $R(z,\gamma',\gamma',z)$ the metric is
$$
 -dt^2+\big(1-\kappa_s(z,z)+O(|z|^3)\big)ds^2+O(|z|^2)\,ds\,dz+\big(1+O(|z|^2)\big)dz^2 .
$$
Set $t-s=\mu_n\hat u$, $t+s=\nu_n\hat v$, $z=\sqrt{\mu_n\nu_n}\,\hat z$ and divide the
metric by $\mu_n\nu_n$. As $\mu_n\to0$ (it is enough that $\mu_n\nu_n\to0$, since $\mu_n\le\nu_n$) it converges with all derivatives on bounded sets to
$$
 \hat g=-d\hat u\,d\hat v+d\hat z^2-\tfrac{\nu^2}{4}\,\kappa_{\nu\hat v/2}(\hat z,\hat z)\,d\hat v^2,
 \qquad \nu=\lim\nu_n .
$$
This is a plane wave, and flat space if $\nu=0$. For the general background see
[Blau, Frank and Weiss on Fermi coordinates](https://arxiv.org/abs/hep-th/0603109).
The diamonds $J(A_n,B_n)$ stay in a fixed box and converge to the diamond
from $(0,0,0)$ to $(1,1,0)$. The Lorentz length of $J(A_n,B_n)$, the square root of
$\mu_n\nu_n$, is one in the new units. [CONE_LIMITS](CONE_LIMITS.md) gives the bounds
and checks the convergence of the causal comparisons, including for the case
$\nu=0$. We use just a short strip of the plane wave, before any refocusing.

**Events far outside.** Let $y_n$ be events of the small region and let $J_\infty$ be a limit of their pasts
$J^-(y_n)$ on bounded sets in the new coordinates. If $y_n$ stays bounded this is $J^-(Y)$ for a
limit $Y$. If $y_n$ escapes every bounded box and $J_\infty$ is neither empty nor everything, then $J_\infty$ is the past side of a
**null hyperplane**. In flat $\hat g$ this is $\{h_k\le c\}$. In a curved plane wave it is
$\{\hat v\le c\}$.

*Proof.* Use the [escaping apex estimate](CONE_LIMITS.md#escaping-apex).
The signed squared interval divided by a positive normalization has a nonzero limiting
gradient at the boundary. If $\nu=0$ its Hessian tends to zero. Otherwise the limit
depends only on $\hat v$ with derivative bounded away from zero. This proves the
two half-space descriptions. $\square$

If $y_n$ stays away from $P\in\partial J_\infty$, a [further magnification](CONE_LIMITS.md#a-second-magnification)
about centers tending to $P$ gives an affine threshold with the limiting normal,
possibly with infinite offset. Call the null generator direction $k$ at $P$ the
**direction** of $y_n$ there. If $J_\infty\subset J'_\infty$ for two such sequences and
$P$ is on both boundaries, the boundaries are tangent there. So the directions agree. In particular
if $P<e$ and $e\in J_\infty$ then $e$ is on the ray from $P$ in direction $k$.

## The smallest diamond around an experiment

**Theorem 5.** Let $D$ be an open diamond of $\mathbb R\times X$ and $\Phi_n$ placements of the
first $n$ samples of its closure, including the ends, in $\mathbb R\times Y$. If the margin of
the ends tends to zero, then $X$ has constant curvature on the places under $D$.

The elapsed time of the images is bounded by $\operatorname{diam}Y$ plus
the margin of the ends. The margin of every smaller interval tends to zero too. So it is enough to find one open set of
places under $D$ where the curvature is constant. Then there are such places under every
part of $D$. The scalar curvature has zero derivative on a dense set, so it is constant, and by
continuity the whole curvature tensor is that of constant curvature. The projection
of $D$ is connected. Each of its places can be joined to the bottom place
along a minimizing path while keeping the sum of distances to the two tips
strictly below the available time.

Split $D$ into finitely many successive intervals, more than the bounded target time requires. One of them has images in a small
convex region for infinitely many $n$. So assume all images of $D$ lie in one
small convex region $C$ of the target, and that $D$ is small enough to be nearly flat.

**The slab.** Choose a small spatial ball $T$ near the middle of $D$. Leave room in $D$
for a cylinder extending several diameters of $T$ in space and in both time directions.
Take $\eta$ much smaller than the radius of $T$. Use a finite maximal $\eta/10$-separated net in $T$,
and samples within $\eta/100$ of the two events $(\pm\eta,x_i)$ at each net point.
Call these two sets the lower and upper samples, with union $Z$. We can keep each set
pairwise spacelike by taking the time errors small compared with the minimum separation.
Take $O$ to be the union of the **open** diamonds from lower to upper samples, and $\bar Z$
to consist of $Z$ and the samples in $O$.

In particular $O$ consists of the intervals $L(x)<t<H(x)$ where
$$
 L(x)=\min_{a\text{ lower}}(t_a+d_X(x_a,x)),\qquad
 H(x)=\max_{b\text{ upper}}(t_b-d_X(x_b,x)).
$$
Both functions are 1-Lipschitz. The projection $B=\{L<H\}$ contains $T$,
and $O$ contains $(-\eta/2,\eta/2)\times T$. It is connected since
each diamond meets a vertical fibre over $T$ near its lower tip
(choose all sampled places in $T$), and all these fibres meet the central cylinder. In particular $B$ is connected.

For any $z\in O$ the part of $O$ spacelike to $z$ is also connected. Its projection is
$B\setminus\{x_z\}$, connected since $d\ge2$. Indeed at any such place the vertical
interval intersects $(t_z-d_X(x_z,x),t_z+d_X(x_z,x))$ by the two Lipschitz bounds.
The resulting intervals have continuous endpoints, so their midpoints give a continuous
section. In any connected open region the samples are connected by finite zigzags of
strict reaches. Locally two nearby samples have a common later sample, and a path can
be covered by finitely many such neighborhoods. Tips in $Z$ spacelike to $z$ can join
this graph by one step into their own diamond.

**The frame.** Among diamonds $J(p,q)$ in a slightly larger convex region that contain $\Phi_n(Z)$ take one whose Lorentz length
is within a factor $1+1/n$ of the infimum. The infimum is positive since $Z$ contains strict
reaches. It tends to zero, since $\Phi_n(Z)$ lies between the images of the
ends of $D$. The ends $p_n,q_n$ need not be images of anything. This is the point of the
construction: any frame spanned by two samples could be dominated by one of them.

Use the coordinates of $J(p_n,q_n)$. The images of $\bar Z$ are bounded. Let $f$ be their limit.
Strict reaches become weak ones, and if $z\perp z'$ then $f(z),f(z')$ are not strictly related. For
other samples $y$ of $D$ pass diagonally so their images converge or escape every
bounded box, and their past and future cones have the limits above. Write $J_\infty(y)$
for the limiting past, or the limiting future for a probe from the past. For a future
probe, if
$z\ll y$ then $f(z)\in J_\infty(y)$, and if $z\perp y$ then $f(z)$ is not in its interior.

**Minimality.** $f(Z)$ is not contained in one null line. Otherwise take the first and
last points on the piece containing $f(Z)$, moving the first slightly to its timelike
past and the last slightly to its timelike future. The new open diamond contains the
finite set and its Lorentz length can be made less than one half by continuity of the
squared interval. The same works for a singleton. These tips are admissible competitors
for large $n$. Before displacement the extreme points are limits of samples in $C$,
and the coordinate maps back to original units have uniformly bounded derivatives
on this box. Thus a sufficiently small displacement fits in the reserved larger
region (use nested causally convex regions). The strict inclusions persist and the
length in frame units stays below, say, $3/4$. This contradicts near minimality.

Say that $y$ **crosses** an open set $V$ if it lies on the future or past light cone of a member of $V$.

## No two directions at one point

**Lemma 6 (corners).** Let $f=P$ on the samples in a neighborhood $V$ of an event $z$. There are no two open sets
$\mathcal Y_1,\mathcal Y_2$ of events, each meeting the light cone of $z$ (future or past), such that the images of
their samples stay away from $P$ and have constant directions $k_1$ and $k_2$ at $P$ along different lines.

*Proof.* All these samples may be taken to cross $V$ near $z$, so $P$ is on the boundary of their
$J_\infty$. We need **the same** finite set $S$ with three connected undirected
graphs. The first joins strictly comparable samples. For each $i=1,2$ the other graph joins two
samples if cones from $\mathcal Y_i$ separate them both ways as in Lemma 4.

Take a tiny closed coordinate ball inside $V$ about $z$. At each point $p$ of the ball, for each of
the three graphs choose a sample inside the ball adjacent to every sample in a relative neighborhood
of $p$. For comparability take a short timelike step of either sign. For separation use the open
set of step directions of Lemma 4 or its negative. At a boundary point each of these symmetric
open sets of directions contains a strictly inward direction. Take the step short, perturb its end
to an interior sample and shrink the neighborhood. Strictness permits using the same two
separating cones on that neighborhood. Shrink to a common neighborhood for the three graphs.

Take a finite subcover. Include in $S$ the three chosen neighbors for each member of the cover,
one interior sample in each member, and one in each nonempty pairwise overlap. In each graph all
members of $S$ in a given neighborhood are connected via its chosen neighbor in $S$. The overlap
graph is connected because the ball is connected. This includes the chosen neighbors themselves,
each of which is in the ball and hence covered. Thus all three graphs are connected. Only finitely
many separating cones are needed. Let
$$
 \epsilon_n=\max_{s,s'\in S}|\Phi_n(s)-\Phi_n(s')| ,
$$
measured in the new coordinates. It is positive and tends to zero. Magnify by $1/\epsilon_n$ around one member of $S$.
The metric tends to a flat one, and $S$ has a limit $f_1:S\to\mathbb R^{1,d}$ that is not
constant. The second magnification uses just the metric frozen at $P$. In particular a
causal comparison stays weakly causal, since the signed squared intervals converge
smoothly near the diagonal with quadratic term given by that metric. For every
separating cone take a subsequence as in the boundary estimate above.
Up to reversing inequalities for future cones its limiting side is $\{h_{k_i}\le c(y)\}$.
Both kinds of sample occur, so the threshold is finite. The two opposing separations on each
edge force equality of $h_{k_i}\circ f_1$ on that edge. Thus both functions are constant on $S$. If $s\ll s'$ in $S$ then
$f_1(s')-f_1(s)$ is zero or a future causal vector, and it is orthogonal to the null vectors $k_1,k_2$. A causal
vector orthogonal to a null vector is a multiple of it. So the step is zero, and $f_1$ is constant.
This is a contradiction. $\square$

Directions are locally constant where they are defined. Indeed if $y$ and $y'$ are close to each other and to the future
cone of $z$, some $y''$ slightly after both crosses $V$, and the three directions agree by the
inclusion of pasts. Also if $y$ stays away from $P$, so does every later $y'$ crossing $V$.
Otherwise the past of $y$ would limit to a subset of the past cone with apex $P$.
This is impossible for a smooth boundary through $P$ with nonzero normal, since its
tangent half-space cannot lie in a pointed cone. Reverse time for past probes.

## The slab does not go to a point anywhere

**Lemma 7.** $f$ is not constant on the samples of any open subset of $O$.

*Proof.* Suppose $f=P$ near a sample $z\in O$. Let $y$ be a sample just outside the light cone of $z$ that crosses near
$z$ and stays away from $P$. If $y$ is on the future side, so do all samples in an open set of later events that meets the cone
of $z$. So by Lemma 6 all such $y$, on either side, have directions along one null line $\ell$ through $P$.

*Claim: if $w\in\bar Z$ and $w\perp z$ then $f(w)\in\ell$.* If there is no such $y$ that stays away from $P$, then
$f(w)=P$, and we put $\ell=\{P\}$. Take a sample $y\gg w$ just outside the future cone of $z$ and a sample $x\ll w$ just outside
its past cone. For instance use place $x_w$ and times just inside
the interval $t_z\pm d_X(x_z,x_w)$, then perturb to samples. The room left around
the slab keeps these probes in $D$, and they can be made to cross $V$ as close to $z$
as necessary. So $f(w)$ is in the limiting past of $y$ and in the
limiting future of $x$. Each of $y,x$ tends to $P$, or to another point of $\ell$, or is
unbounded with a null hyperplane through $P$ containing $\ell$. In the first cases $f(w)$ lies on $\ell$, since it is between two events one of
which is on $\ell$ and the other on $\ell$ or infinitely far along it. If both are
unbounded, $f(w)$ lies on the hyperplane $H\supset\ell$, which is the same for both. For **each** member of $\bar Z$ spacelike to $z$ the same two-probe argument
has given membership in $\ell$ or in this same $H$. Join $w$ to a sample near $z$
spacelike to $z$ by a zigzag in that set, using the slab argument above. All images
lie in $H$. A weak reach within $H$ stays on one generator. Starting at $P$, the
entire zigzag therefore stays on $\ell$.

By minimality some $w\in Z$ has $f(w)\notin\ell$. Then $w$ is strictly related to $z$, since samples are in
general position. Say $z\ll w$, the other case being the same. Choose a small ball $T'$ of radius $20\eta$ inside $T$ at distance
greater than $20\eta$ from both places $x_z,x_w$. This is possible by our choice
of scale. Put $R=(-\eta/2,\eta/2)\times T'$. Every point of $R$ is spacelike to
both $z$ and $w$.
We know $f(R)\subset\ell$. If $\ell=\{P\}$ put $P'=P$ and skip the next step. Take samples $y\gg w$ crossing $R$. Let $\ell\cap J_\infty(y)$ end at the parameter $c(y)$ of $\ell$. The
points of $\ell$ before it are interior points of $J_\infty(y)$. Otherwise $\ell$ would be a generator of the boundary, with no
interior point of $J_\infty(y)$ on it before $c(y)$. But there is a sample $v\ll w$ in $O$ with
$v\perp z$, close to $z$. Here $f(v)\in\ell$ and $f(v)\le f(w)\notin\ell$, so the points of $\ell$ before $f(v)$ are strictly
before $f(w)\in J_\infty(y)$. So Lemma 4 applies to the parameter of $\ell$ on $R$. Every event of $R$ is on the
past cone of some $y\gg w$. For $p\in R$ take $y$ at place $x_w$ and
time $t_p+d_X(x_p,x_w)$. This is inside the larger cylinder in $D$. Hence $f$ is a constant $P'\in\ell$ on $R$.

Now choose $z',z''\in R$ far from each other, from $z$ and from $w$ compared to $\eta$. Apply the claim to
each. It gives null lines $\ell',\ell''$ through $P'$ containing the images of all members of $\bar Z$ unrelated to
$z'$ or to $z''$. Both contain $f(w)\ne P'$, so $\ell'=\ell''$. Every member of $Z$ is unrelated to $z'$ or to
$z''$. So $f(Z)\subset\ell'$, against minimality. $\square$

## Nor to a light ray

**Lemma 8.** $f$ does not map the samples of any open subset of $O$ into one null line.

*Proof.* Suppose $f(V)\subset\ell$. Let $y\in\bar Z$ cross $V$, say from the future, and suppose
$f(y)\notin\ell$. For samples $y'\gg y$ close to $y$ let $\ell\cap J_\infty(y')$ end at $c(y')$. As before the points of $\ell$ before $c(y')$ are interior in
$J_\infty(y')$, since some $v\ll y$ in $V$ has $f(v)\le f(y)\notin\ell$. So Lemma 4 makes $f$ constant
near some event of $V$, against Lemma 7. Hence $f(y)\in\ell$ for **all** $y\in\bar Z$ that cross $V$. Those in $O$ fill an open set
containing $V$. Repeat with this set. Broken light paths inside $O$ reach all of $O$.
Indeed, in the product one can make small vertical steps by going out and back along
a short spatial geodesic at light speed. One can also make small spatial steps at
fixed time by going forward in time for half the distance and backward for the rest.
Thus the equivalence classes are open and $O$ is connected. Each tip in $Z$ also
has a light contact in $O$. From a lower tip take the future contact over a neighboring
net point at distance between $\eta/5$ and $\eta/2$, and reverse time for an upper tip.
Such a point exists by the net property, and the contact lies in the neighboring
pair's open diamond even with the sample errors. So $f(Z)\subset\ell$, against minimality. $\square$

## What remains is a plane wave

*End of the proof of Theorem 5.* For samples $a\ll b$ in $O$ close to each other the limits satisfy $f(a)\ll f(b)$. Otherwise all
samples between them would go to one null segment. The arguments of
[RECONSTRUCTION](RECONSTRUCTION.md#from-finite-placements-to-strict-comparisons-everywhere) are local and
apply in $O$. For the one-sided limits, $\hat u+\hat v$ is a time coordinate on the fixed
frame box with spatial speeds bounded in these coordinates, since the original region
was chosen small. One may also bracket all chains inside the limiting frame diamond.
Thus monotone times give converging causal chains as before. Strict misses stay strict,
there are no jumps, and $f$ extends to a continuous injective map
$F$ of $O$ into the plane wave $\hat g$ that keeps and reflects $\ll$. It is open by invariance of domain. So
locally it is conformal (Hawking, King and McCarthy 1976, Malament 1977). To use
the chronology theorem on open regions take a small causally convex target
neighborhood inside the image of a causally convex source neighborhood. Its preimage
there is causally convex too, by preservation of chronology for intermediate points.

So $O$, a piece of the static spacetime $\mathbb R\times X$, is conformal to a piece of a
plane wave.

- If $d=2$, a plane wave $-dudv+dz^2-\kappa(v)z^2dv^2$ has zero Cotton tensor. So $O$ is conformally flat.
- If $d\ge3$, the conformal curvature $W$ of a plane wave has only the components $W_{vivj}=A_{ij}$, with $i,j$ transverse. If
  $A\ne0$ the null direction $\partial_u$ is the only one with $W(k,\cdot,\cdot,\cdot)=0$. But reversing
  time at an event of $O$ is an isometry. It moves every null direction. So $W=0$ and $O$ is
  conformally flat.

A product $\mathbb R\times X$ is conformally flat only where $X$ has constant curvature. $\square$

By compactness, over a region without open pieces of constant curvature every short interval contains a finite experiment
whose margin in $\mathbb R\times Y$ is bounded below. The region carries its own
ruler. Regions of constant curvature do not. A piece of flat space can be shrunk.

## Holding the remaining regions open

*Proof of Theorem 1.* Let $G\subset X$ be the open set of places with a neighborhood of constant
curvature, and $U$ the complement of its closure. If $U$ were empty, $G$ would be dense. Then the
scalar curvature would have zero derivative on a dense set, so be constant, and the curvature
tensor would be that of a space of constant curvature everywhere. So $U$ is not empty.

Normalize diameters to one and take any limit $f$ of placements $\Phi_n$ as in RECONSTRUCTION, now without any
magnification. By Theorem 5 no short interval over $U$ has limiting margin zero. So as above $f$ extends over $\mathbb R\times U$ to a continuous
injective open map $F$ into $\mathbb R\times Y$ that keeps $\ll$ and $\perp$.

Suppose an interval over $G$ has limiting margin zero. Pass to a part $V$ of it whose images take less time than the injectivity radius of $Y$. Then
$f(V)$ lies in one null segment $\ell$. Every $z\in V$ is on the past cone of events $y=(t,x)$ with $x\in U$, at time
$t=t_z+d(x_z,x)$. Leave out those $y$ for which $F(y)$ is on the extension of $\ell$. There are still such $y$ off the ray. Indeed, work on a patch
of the cone with $x$ off the cut locus of $x_z$. It is a $d$-manifold and $F$ is a
homeomorphism onto an open set. A whole patch cannot map into a curve for $d\ge2$
(for example a small circle in the patch cannot embed in a line). The extended ray
is closed and embedded since its time coordinate is the ray parameter. For the others the points of $\ell$ in the past of $F(y)$ form an initial segment whose earlier points are strictly before
$F(y)$. Take $x$ off the cut locus of $x_z$. As $x$ and $t$ vary, the past cones near $z$ have all directions
near a given one. So Lemma 4 applies, and $f$ is a constant $P$ on an open part of $V$. Now all $y$ in some open subset of $\mathbb R\times U$ cross this
part. So $F(y)$ lies on the boundary of the future of $P$, which is the graph $t=t_P+d_Y(y_P,\cdot)$. This set has
no interior, but $F$ is open. This is a contradiction.

The places of $U\cup G$ are dense, so every open interval of $\mathbb R\times X$ contains one over $U$ or over $G$. Hence
all margins have positive limits. Take half of the limit as $c_i$ for the chosen interval $a_i\ll b_i$. By the
[theorem of RECONSTRUCTION](RECONSTRUCTION.md#one-countable-experiment-would-suffice), statement 3, $X$ and $Y$ are isometric after
normalization. $\square$

*Proof of the corollaries.* If one of the two spaces has constant curvature, apply SPACEFORMS. Otherwise
apply Theorem 1. For Corollary 3 the theorem gives equal shapes from one inclusion. $\square$

## Which regions can be shrunk

The final obstruction uses static time reflection. The preceding local argument also
works for a smooth source in a sufficiently small causally convex coordinate neighborhood,
keeping the same target and hypothesis of shrinking margins. For clarity, three local
replacements for product coordinates are needed.

- Use a timelike coordinate flow and spacelike time slices. On shrinking the chart
  the cones are uniformly as close to flat as desired. Arrival times on nearby
  verticals are continuous graphs, smooth away from the apex. Use these graphs
  in place of $t_a\pm d(x_a,x)$ for the slab and its probes. The strict numerical
  slack in the net and tip construction allows these perturbations.
- The punctured projection argument uses transitivity. A lower tip strictly
  before $z$ reaches each point of its future cone strictly, and an upper tip
  strictly after $z$ is strictly after its past cone. Thus each vertical interval
  over the projection away from $x_z$ still meets the spacelike part.
- Broken light paths still have open accessibility classes. Flow for small
  signed parameters along $d+1$ smooth local null vector fields spanning the
  tangent space. Choose geodesic fields by transporting initial null directions
  along the null geodesics from a transverse slice. The inverse function theorem
  applies to the successive flows. The countability argument for jumps likewise
  uses the local arrival graphs, with independent differentials obtained by
  choosing affinely independent null directions.

This gives a piece conformal to a plane wave in every open part in this setting.
Conversely a plane wave shrinks onto the light ray $u=z=0$
by $(u,v,z)\mapsto(\lambda^2u,v,\lambda z)$, which multiplies its metric by $\lambda^2$.

This is about a region with all its experiments at once. A single finite experiment can fit at every size in a region
that is not a plane wave. The 43 events of [TIDES](TIDES.md) do, wherever there are tides. Denser and denser
experiments cannot all be shrunk if some open part has no open piece conformal to
a plane wave.

## What is new and what is not

- Known: Penrose's limit, that the order of events determines the spacetime up to clocks
  (Hawking, King and McCarthy, Malament), the conformal curvature of plane waves, and the
  corresponding fact for conformal maps of closed Riemannian manifolds, that a
  sequence of them can concentrate only on the round sphere (Obata, Ferrand).
- From [RECONSTRUCTION](RECONSTRUCTION.md): one countable experiment suffices, and the only
  obstacle is collapse.
- We believe new: Theorem 5 for finite experiments, the smallest diamond as a frame, and Theorem 1.

This is a research proof. Review led to revisions of the cone estimates,
the finite construction in Lemma 6 and the slab argument. No person has refereed it. Run
`.venv/bin/python -B observation/physical-memory/collapse_check.py`. It checks the limit
metric, the curvature statements, Lemma 4 on explicit cones and the three graphs
of Lemma 6 on a common finite example. The limits of finite placements are proofs on paper.

## Not settled

1. How large must an experiment be that separates two given closed spaces? The proof gives no bound.
2. Closed universes whose shape changes with time. A plane wave gives no contradiction
   without the symmetry in time, and the target estimates here assume a static product.

The former third question has a [positive answer](EQUATOR.md). The round sphere can have
strictly fewer outcomes than a variable-curvature metric of the same dimension.
