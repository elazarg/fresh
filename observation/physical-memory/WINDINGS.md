# Free motion recovers closed flat and hyperbolic spaces

**Theorem.** Let $X,Y$ be connected closed Riemannian manifolds of
constant nonpositive sectional curvature. Give them ordinary time
and allow all parts to move freely. They have the same finite outcomes
exactly when they are isometric up to one overall scale.

This covers flat tori of arbitrary shape, flat manifolds with holonomy,
and closed hyperbolic manifolds, including surfaces. The main step is
to recover the **marked length spectrum**. It gives the shortest length
of a loop in each free homotopy class, with a single identification of
the fundamental groups for all loops. The identification tells us how
to multiply loops.

In fact if every outcome of $X$ occurs in $Y$ and the dimensions agree,
there is a group isomorphism $A:\pi_1 X\to\pi_1 Y$ such that
$$
 \frac{\ell_Y(A\gamma)}{\operatorname{diam} Y}
 \le \frac{\ell_X(\gamma)}{\operatorname{diam} X}
 \quad\text{for every }\gamma\in\pi_1 X.
$$

Run two long trips in opposite directions around one loop, with the same
start and end events. Together they measure a length. Include a fine mesh
of a whole spatial slice in the experiment and show how the trips wind
around it. That identifies the loop. The difficulty is that limits of
finite experiments can collapse. Two copies of the
[route test](STATIC.md#a-second-shortest-route) keep enough of the mesh
from collapsing to make the argument work.

## A duration for any closed space

Use the [setting of CLOSED](CLOSED.md#setting), with positive spatial
dimension. Write $p\ll q$ for a strict reach, $p\le q$ for a reach allowing
equality of travel time and elapsed time, and $p\perp q$ for a strict miss
in both directions. A contact has elapsed time exactly the distance.
We may specify only some strict comparisons in a finite experiment.
Perturbing times removes all unspecified contacts while keeping these
comparisons. A partial experiment is possible if one of its finitely many
completions is possible.

**Lemma 1.** For any experiment $P$ with two marked events $a\ll b$, the
finite outcomes give the number
$$
s_X(P;a,b)=\inf\frac{t_b-t_a}{\operatorname{diam}X}.
$$
It is infinite if $P$ is impossible. Other events may lie outside the interval.

Use $k$ copies, reversing time in every second copy, so its marked interval
runs from the copy of $b$ to the copy of $a$. Require the end of each
marked interval to strictly reach the start of the next. Require also
$$
z_0\perp z_1\perp\cdots\perp z_m
$$
(only adjacent misses), with $z_0$ strictly before the first start and
$z_m$ strictly after the last end. Then
$$
s_X(P;a,b)=\inf\{m/k:\text{this experiment is possible}\}.
$$
Indeed, normalize the diameter to one. The marked intervals together take
less than $m$ time. Conversely, take a placement of duration $L$ and its
time reverse. At every join the two endpoints are at the **same place**.
Arbitrarily short positive pauses suffice, even if unmarked parts of
successive copies overlap. Alternate the $z_j$ between diameter endpoints
at intervals just under one. Any integer $m>kL+3$ works with small enough
pauses. Let $k$ grow and $L$ approach the infimum. $\square$

This recovers the cost of a single interval. Repeating only forward copies
gives the [long-run cost](CLOSED.md#many-copies-beside-one-event), which
also charges for getting back to the start.

## Dimension and the cost of a second route

The dimension is determined even among connected closed Riemannian spaces.
By [CLOSED, Theorem 1](CLOSED.md#many-copies-beside-one-event) the outcomes
determine the local orders. In $d+1$ spatial dimensions shrink a fine mesh
of a round $d$-sphere in a Euclidean chart, with the early and late events
of [CLOSED, Theorem 4](CLOSED.md#the-pattern-of-a-closed-space). Use
**chord** distances for the mesh. Face inclusions are strict, and cells
containing opposite points have all early-to-late cross pairs spacelike
for fine enough mesh. These finite inequalities persist on shrinking in a
smooth chart. In a small convex product neighborhood with at most $d$
spatial dimensions the map of that proof into spatial coordinates would
identify two opposite points by Borsuk–Ulam. Their cross pairs forbid it.
So dimension agrees. In dimension one all circles are similar.

From now on suppose $X,Y$ have the same dimension $d\ge2$ and normalize
their diameters to one. Assume only inclusion of outcomes from $X$ to $Y$.
Write $r_X(z)$ for half the distance from a lift of $z$ to its nearest
distinct deck translate. This is the injectivity radius at $z$. Its
minimum is positive by compactness.

In a spacetime diamond $[a,b]=\{w:a\le w\le b\}$ fix a lift of $a$
to the product with the universal cover. A lift of $b$ is **admissible**
if the spatial distance upstairs is at most $t_b-t_a$.
When exactly one lift is admissible, the diamond is a copy of one
closed diamond upstairs, including all internal comparisons.
Indeed every causal path through any of its points must end at that lift.
Two choices of lift of an intermediate point would give two lifts of the
end by appending the same remaining path. Paths through two comparable
points give the same conclusion for their comparison. Projection is a
homeomorphism by compactness. In particular this diamond is contractible,
by the continuously chosen geodesics to its tip. All its strict orders
are Minkowski orders, since the cover is Euclidean or hyperbolic
([STILL](STILL.md#different-people-can-be-called-still)).

Use the fixed quotient experiment $Q_d$ of
[STATIC](STATIC.md#the-two-figures), including the altered triangle for
$d=2$. Add a strict bottom and top $a,b$. Two facts from that construction
are important.

- $Q_d$ cannot occur in Minkowski space of this dimension.
- At any $z$ take a shortest segment from a lift to a nearest translate,
  and let $w$ be the projected midpoint. The test fits in any open
  neighborhood of the light segment from $(t,z)$ to $(t+r_X(z),w)$.
  The small continuation and displacements in STATIC can all be made
  inside that neighborhood.

Consequently
$$
s_X(\widehat Q_d;a,b)=\min_z r_X(z).
$$
Two admissible lifts are necessary and their separation is at least twice
the minimum. Conversely the open diamond with bottom moved a little
earlier and top a little later contains the whole segment. Thus finite
outcomes already measure the shortest nontrivial loop divided by twice
the diameter. We will use the stronger fact that the test can be made
along a shortest loop **at any specified place**.

## Two copies opposite any point

**Lemma 2.** For every $x\in X$ there is an open set of $z$ with
$s=d_X(x,z)>r_X(z)$. In the open interval between $(t-s,z)$ and
$(t+s,z)$ we can run two strictly sequential tests, one copy of
$\widehat Q_d$ and one of its time reverse.

Take a farthest $z$ from $x$. There are at least three minimizing paths.
Indeed lift $z$ and consider the nearest lifts of $x$. With only one
or two, a small step away from a single lift or along the perpendicular
bisector of two increases all these distances (move away from their
midpoint). This uses $d\ge2$ and Euclidean or hyperbolic geometry.
Other lifts have a strict gap. Now lift the same paths starting at a
fixed lift of $x$. Among the distinct lifts of $z$ at distance $s$,
some two are less than $2s$ apart, since they cannot all lie in opposite
directions. This gives $r_X(z)<s$, persisting on an open set by continuity.

Run the route test from $z$ to the midpoint and its time reverse back
to $z$. The slack allows strict enclosing events and a strict join.
Both orientations are impossible upstairs. $\square$

## Passing to a limit without assuming an embedding

Here are details because loss of strictness is the main difficulty. We
will obtain a sequence of actual finite placements in $Y$ and a countable
exceptional set in $\mathbb R\times X$. Around every other event there
will be a fixed open diamond whose image endpoints eventually admit
just one lift. The placements need not converge to a homeomorphism.

Take a countable dense set $E$ of source events, with a fixed
enumeration. Place its first $j$ points in $Y$ keeping every strict reach
and strict miss. Set the time of the first image to zero. For each fixed
sample the image times are bounded eventually. Indeed a finite path of
successive strict misses connects it to the first sample. One can
alternate between two distant places in small time steps, joining at
either end at nearly equal times, and perturb into $E$. Each step costs
less than one. Pass to a diagonal subsequence with limits $f(e)$ for every
$e\in E$.

For any event $p$ take limits of $f(e)$ along a strictly timelike chain
of samples tending to $p$ from its past or its future. Call these $F^-(p)$
and $F^+(p)$. Monotone times bounded by enclosing samples converge and
spatial distances are bounded by the time increments. Interleaving
subsequences proves independence of the chain. The same squeezing works
for arbitrary approaches from the strict past or future. In particular
$$
 F^-(p)\le F^+(p),\qquad
 p\ll q\ \Longrightarrow\ F^+(p)\le F^-(q).
$$
For samples $F^-(e)\le f(e)\le F^+(e)$. Strict misses become pairs with
absolute time difference at most distance, for either choice of sides.
Contacts between distinct events become forward contacts or coincidences
under $F^-$, and likewise under $F^+$. Indeed approach both ends from the
same side, varying the two time offsets to obtain both reaches and misses.

We need just an upper bound on elapsed times. In any finite placement
containing the requisite samples we have
$$
 t'_{e_2}-t'_{e_1} \le (t_{e_2}-t_{e_1})+6
 \qquad (t_{e_2}\ge t_{e_1}).
$$
Indeed, join the first event to one diameter endpoint at equal time,
switching endpoints if needed to obtain a strict miss. Travel by
alternating strict misses between the diameter endpoints, ending at
the second time at an endpoint different from the second place. An
extra step allows the right parity. Join to the second sample and
perturb intermediate events into $E$. This takes at most the stated
number of steps. We can include these auxiliaries for any finite list
of pairs by taking a late enough placement.

## Only countably many points can cost a choice of lift

Call $p$ exceptional if the diamond from $a=F^-(p)$ to $b=F^+(p)$ admits
two or more lifts. A jump means $a\ne b$. At each fixed place there are
only countably many jumps, since their open time intervals are disjoint.

Fix an exceptional $p=(t,x)$. For each $z$ as in Lemma 2 at least one
of $(t-s,z),(t+s,z)$ is a jump. Suppose neither is. The common image
of the future contact is null or equal from $a$ and causally after $b$.
This is impossible if $a\ll b$. Otherwise $a,b$ have two shortest
routes. Such a contact has no nonconstant causal continuation still
null from its start. Both routes followed by the continuation would
have to minimize length, though at least one has a corner. Thus the
future image must be $b$. Likewise the past image must be $a$.

Now put the two bracketed tests of Lemma 2 strictly between those
contacts, using samples by openness. Their limiting bracket endpoints
are causally ordered between $a$ and $b$. Each bracket admits at least
two lifts in the limit. Indeed the finite placements eventually contain
its test, and having at least two admissible lifts is closed since only
finitely many deck translates compete locally. In particular each bracket
has positive duration. But a null journey from $a$ to $b$ cannot contain
even one **proper** subjourney with two shortest routes, by the same
corner argument at the end or the beginning. This is a contradiction.

Choose a fixed countable dense set of places. For each exceptional $p$
we can choose $d+1$ places $z_i$ from it in the open set of Lemma 2
such that all distances are smooth near $x$ and the map
$$
 (u,w)\longmapsto
 \big(u+\epsilon_i d_X(w,z_i)\big)_{i=0}^d
$$
has nonsingular derivative at $p$ for **every** selection of signs.
Indeed the open region in Lemma 2 contains a ball
off the cut locus. Unit directions to that ball range over an open
patch of the sphere. Choose them successively so that even after arbitrary
sign changes they are affinely independent. At each step avoid finitely
many proper affine subspaces, possible since $d\ge2$. This open condition
persists on taking nearby dense places.

For some choice of signs all output coordinates are jump times on the
selected lines. There are countably many choices of sites, signs and
jump times. For each, the nonsingular solutions are isolated by the
inverse function theorem, hence countable. This proves the assertion.

At every other point choose enclosing samples $e\ll p\ll e'$ close
enough that $f(e),f(e')$ admit only one lift. This is possible by the
two envelope limits and closedness of the condition of having at least
two lifts. For all sufficiently late finite placements the corresponding
target diamond still has only one lift. Call $(e,e')$ a usable open
diamond in the source.

## Carrying a slice and its journeys in one finite experiment

Choose $t_0$ outside the countable set of exceptional times, and $x_0$
outside the countable set of their spatial projections. We will use
finitely many pairs of trips starting at $(t_0,x_0)$. In each pair the
two spatial paths are based loops taking the same time $T$ at strictly
less than unit speed. They end at the same event. Following the first
forward and the second backwards gives a spacetime loop. Flatten its
times to $t_0$ to get its spatial loop on the starting slice, keeping the
basepoint fixed.

We can choose piecewise smooth spatial loops avoiding the countable
exceptional projections, with arbitrarily little extra length. For
example use short geodesic polygons with perturbed intermediate vertices.
For each forbidden point, hitting it on an edge has measure zero in
these choices since $d\ge2$. Thus the whole homotopy avoids exceptional
events. On the initial slice, continue the homotopy to any chosen
edge word in a fixed triangulation based at $x_0$ representing the same
group element. The whole slice avoids exceptional events by choice of
$t_0$. This last step simplifies the attachments.

Take the slice together with a cylinder for each homotopy attached
along its edge word. Keep the basepoint fixed on the cylinders.
The image is compact and covered by finitely many usable open diamonds.
Subdivide the slice and cylinders compatibly, respecting the turning
points of the trips and the fixed basepoint. Repeated traversals just
use the same edges again. Equivalently cut each cylinder into a square
and identify both vertical sides to the base vertex. Collapsed edges
map constantly, and one may work with the resulting cells.

Choose a small $\delta>0$ and subdivide so that each cell image has diameter below
$\delta$ in the metric $|\Delta t|+d_X$. For each cell $A$ of dimension
$j$, choose an event in its image and bracket it by two samples
$s_A,l_A$ near the same place at times shifted by $\mp4(j+1)\delta$.
Take sample errors below $\delta/4$. These brackets satisfy
$$
 s_A\ll s_B\ll l_B\ll l_A
 \qquad(B\text{ a proper face of }A).
$$
By a Lebesgue number for the cover, taking $\delta$ small ensures that
each bracket lies strictly inside one usable diamond together with the
cell. At each vertex also take a middle sample inside its bracket,
arbitrarily close to the vertex event. Choose these after the subdivision
so that consecutive samples along each forward trip are strictly ordered.
Use the same sample for a common endpoint.

Take one placement sufficiently far along the final sequence to include
all these samples and cover endpoints. Each target bracket diamond $J_A$
has just one lift, since it lies within a diamond with this property.
It is contractible and contains the face diamonds. Map vertices to their
middle samples, edges to paths in their diamonds and extend over cells
in order of increasing dimension by contractibility. On the trips use
future causal paths along each forward edge, possible by the strict
comparisons. This gives a continuous map into target spacetime respecting
the attached homotopies. Project spatially and write $G:X\to Y$ for
the map on the starting slice.

**Why $G$ has small fibres.** If two points in slice cells $A,B$
have the same image under $G$, their spacetime images are causally
comparable. Thus in one order the placed $s_A$ causally precedes the
placed $l_B$. The source pair cannot have been strictly spacelike.
Their times lie within $4(d+1)\delta+\delta/4$ of $t_0$, so the two
original points are within $(8d+12)\delta$ of each other. This argument
does not need strict comparison of the interpolated images.

**Why $G$ identifies the groups.** A map with sufficiently small fibres
has a left inverse up to homotopy on a neighborhood $U$ of its image.
Embed $X$ smoothly in Euclidean space with a tubular retraction.
For each point of the image choose a neighborhood whose inverse image is
close to a chosen preimage point, possible by compactness and the fibre
bound. Average those chosen points by a partition of unity. Along the
image this average is uniformly close to every corresponding preimage.
Restrict to a neighborhood where the retraction is defined and apply it.
The resulting $H:U\to X$ makes $HG$ homotopic to the identity by retracting
the short straight segments.

Thus $H_d(X;\mathbb Z_2)$ injects into $H_d(U;\mathbb Z_2)$. The former
is nonzero and the latter vanishes for every proper open subset of $Y$,
since all its components are noncompact
([Hatcher, §3.3](https://pi.math.cornell.edu/~Hatcher/AT/ATch3.pdf)).
So $G$ is onto (otherwise choose $U$ avoiding a missed point) and $H$
is defined on $Y$. In particular $G$ has nonzero degree modulo two.
The image of $G_*$ on fundamental groups has finite index. Otherwise $G$
would lift to a connected noncompact cover of $Y$, again killing the
top homology class. Choose basepoint paths so that $H_*G_*=1$.
Then $\ker H_*$ is finite, since its elements lie in distinct cosets of
$\operatorname{im}G_*$. The deck group of $Y$ is torsion-free, since a
finite group of Euclidean or hyperbolic isometries has a fixed point
(the center of its smallest enclosing ball for any orbit). Hence
$G_*:\pi_1 X\to\pi_1 Y$ is an isomorphism.

**What each pair measures.** Include the auxiliary miss chains for
its two endpoint samples when choosing the placement. The elapsed
target time is at most $T+7$, allowing one for sample error. Each
projected trip has length at most this time. By the attached based
homotopy the two trips together represent the image under $G_*$ of the
prescribed word. Thus that image has a **based** representative of
length at most $2T+14$. This holds simultaneously for the finite list.

## One identification for all lengths

Fix generators of $\pi_1(X,x_0)$. Include a trip for each generator
paired with a wait of the same duration at $x_0$. These durations are
fixed throughout. Join a fixed basepoint of $Y$ to $G(x_0)$ by a path
of length at most one, using it for all basepoint changes. The generator
images now have bounded based lengths independent of any other trips.
Only finitely many group elements satisfy such a bound, by discreteness
of the orbit upstairs. Thus only finitely many resulting isomorphisms
are possible.

For each element $\gamma$ of an increasing finite list and each stage
$n$, include trips representing $\gamma^n$ and $\gamma^{-n}$, both
taking time
$$
 T=n\ell_X(\gamma)+C_\gamma .
$$
One can go to a length-minimizing closed geodesic in that class by a
fixed connector realizing the chosen basing, wind $n$ times, and come
back. Allow slack for perturbation and strict travel. The constant
depends only on $\gamma$. Together the trips represent $\gamma^{2n}$.
In a closed Euclidean or hyperbolic space form
$\ell(\alpha^k)=|k|\ell(\alpha)$. A shortest loop lifts to an axis
on which the deck transformation translates, and projecting to the axis
does not increase distances. The identity case is immediate. Hence
$$
 2n\ell_Y(G_*\gamma)\le 2n\ell_X(\gamma)+2C_\gamma+14.
$$
Exhaust the group as $n$ tends to infinity and pass to a constant
subsequence of isomorphisms. Its value $A$ satisfies
$\ell_Y(A\gamma)\le\ell_X(\gamma)$ for every $\gamma$.

Now use both inclusions. For any length bound there are only finitely
many conjugacy classes below it. Indeed, a connector of length at most
one to a shortest representative suffices when we may choose the basing.
The two injections between these finite sets give equal counts. Thus
$A$ carries each such set onto the other and preserves **every** length.
The inverse comparison need not have supplied $A^{-1}$.

## Recovering the metric

The flat and hyperbolic cases cannot mix. The orbit growth with a based
distance bound is polynomial in the Euclidean cover and exponential in
the hyperbolic cover, by covering with translates of a bounded fundamental
domain. This is also the growth type in word length. Generators move a
basepoint by bounded amounts, and subdividing a geodesic into unit steps
and following nearby orbit points gives the converse bound using a
finite generating set. An isomorphism preserves growth type.

- **Flat.** By the [Bieberbach theorems](https://encyclopediaofmath.org/wiki/Space_forms)
  the isomorphism is conjugation by an affine map, and translations
  contain a full lattice. Its linear part preserves the length of every
  lattice vector, hence all inner products by polarization. The affine
  map is an isometry. For tori this just says that an isomorphism of the
  lattices preserving norms extends linearly to an orthogonal map.
- **Hyperbolic.** Apply marked length spectrum rigidity for closed
  negatively curved surfaces (Otal and Croke) or for negatively curved
  locally symmetric spaces in higher dimensions (Hamenstädt and
  Besson–Courtois–Gallot). See [Butt, introduction](https://arxiv.org/abs/2203.12128).
  In dimensions at least three even the group isomorphism suffices up
  to scale by Mostow rigidity.

Undo normalization. Conversely a similarity transports all strict
experiments by scaling time with distance. $\square$

## A pair with the same first measurement

Take two flat tori with first generator $(1,0)$ and second generators
$(1/3,4/3)$ and $(0,7/6)$. Both have shortest loop one and diameter
$\sqrt{85}/12$. The normalized cost of the route test agrees exactly.
From the skew lattice to the rectangle four isomorphisms can avoid
lengthening the two basis vectors. All four lengthen their difference,
whose squared length goes from $20/9$ to $85/36$. In the other direction
even the two basis bounds are impossible. So **each** has a finite
outcome missing from the other. The argument does not give its size.

Run `.venv/bin/python -B observation/physical-memory/tori_check.py`.
It checks these numbers, enumerates the bounded basis images and replays
the contact figure before spreading on both lattices in exact arithmetic.
The compactness, topology and rigidity steps are proofs on paper.

## Where the proof stops

This is a research argument. It relies on the quotient construction in
[STATIC](STATIC.md) and the slice idea of [CLOSED](CLOSED.md). It does
not assume that a limit of the placements is strict, continuous or onto.
The continuous maps are made at finite stages.

The duration argument and dimension comparison apply to all connected
closed Riemannian manifolds of positive dimension. The marked length
argument uses two additional facts. The route test is impossible on the
universal cover but possible twice opposite each point, and long powers
measure the shortest loop in a class. For variable curvature the cover
itself can admit the curvature tests. For a spherical quotient the group
is finite, so lengths of large powers divided by the exponent go to zero.
[SPACEFORMS](SPACEFORMS.md) resolves the spherical case by recovering
rotation multiplicities. [COLLAPSE](COLLAPSE.md) treats variable curvature by
another method, using the criterion of [RECONSTRUCTION](RECONSTRUCTION.md).
