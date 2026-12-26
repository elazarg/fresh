# Free motion recovers every closed space of constant curvature

**Theorem.** Give two connected closed Riemannian manifolds ordinary
time and freely moving parts. Suppose **one** has constant sectional
curvature. They have the same finite outcomes exactly when they are
isometric up to scale.

*Proof.* Assume equality of the finite outcomes. By
[WINDINGS](WINDINGS.md#dimension-and-the-cost-of-a-second-route)
the dimensions agree. Circles are similar. In dimension $d\ge2$ both
spaces have constant curvature by [CLOSED](CLOSED.md#many-copies-beside-one-event)
and TIDES. The [space form theorem](https://encyclopediaofmath.org/wiki/Space_forms)
gives the three possible universal covers. WINDINGS handles two
nonpositively curved spaces. The issue here is the round sphere and its
quotients.

The difficulty is that winding many times can give the trivial loop.
Instead we will measure **where** a rotation moves points the least.
Those places form a subsphere. Its dimension tells us a multiplicity in
the rotation matrix. Recovering these dimensions for all group elements
recovers the metric.

## Which spaces need comparison?

Normalize diameters to one. For a spherical space form put
$X=S_R^d/\Gamma$, where $R$ is the radius and the finite group acts freely.
We first separate the sphere and real projective space from the rest.

A diamond on the sphere of duration $T<\pi R$ admits only Minkowski
orders. Indeed take the spatial origin at the bottom and the time origin
at the top. The diamond lies in $|t|+r<\pi R$, with $r$ spatial distance
from that origin. Use the conformal chart of
[STATIC](STATIC.md#concentrating-a-figure-along-the-ray). The chart
domain is causally convex. On any nontrivial spherical quotient, a
diamond with only one admissible lift automatically has $T<\pi R$,
since otherwise every lift is admissible. Such a diamond is again
contractible and has only Minkowski orders.

Thus the bracketed route test of [WINDINGS](WINDINGS.md#dimension-and-the-cost-of-a-second-route)
costs at least one on the round sphere. On a nontrivial quotient it costs
exactly $\min r_X$, by the same two-lift proof and the spherical version
of STATIC. This is one on real projective space, where the deck group
has order two. A free involution of a sphere is necessarily antipodal.

On every other closed space form the cost is strictly less than one.
For nonpositive curvature this follows from WINDINGS, Lemma 2. For a
spherical group of order greater than two the same lemma holds as follows.

- The orbit of a point has average zero, since a nonzero fixed vector is
  impossible. Thus all quotient distances are at most $\pi R/2$.
- Take a farthest $z$ from $x$ at distance $s$. If $s=\pi R/2$, then
  $r_X(z)<s$, since among more than two lifts some two are not antipodal.
  If $s<\pi R/2$ there must be at least three nearest lifts of $x$
  at a lift of $z$. With one or two, a small perpendicular step away
  from their midpoint increases all nearest distances. For two lifts
  move on their bisector away from the normalized sum of their vectors.
  If already at that sum, any tangent step on the bisector works.
  The scalar products with the two lifts are equal and decrease.
  Now lift the minimizing paths starting at $x$. Two of their endpoints
  are strictly less than $2s$ apart. Again $r_X(z)<s$.

So the open set and two successive tests of Lemma 2 are available.

**Sphere versus projective space.** Suppose every experiment in real
projective space could be copied to the sphere. Use the one-sided
limits $F^\pm$ of [WINDINGS](WINDINGS.md#passing-to-a-limit-without-assuming-an-embedding).
For any orthogonal lines $x,y$ in the projective model, the contact
$(t,x)$ to $(t+1,y)$ has the route test inside every strictly enlarged
diamond, by STATIC at the midpoint of the segment between antipodes.
The limiting time from $F^-(t,x)$ to $F^+(t+1,y)$ is therefore at least
one. Take both source times slightly earlier and pass to the limit to
obtain the same lower bound on the two minus images. This uses the
one-sided limits along a vertical line. By contact preservation it is
exactly one. So the images on the sphere are antipodal in space.

Any two lines have a common orthogonal line since $d\ge2$. Consequently
$F^-(t,x)$ is independent of $x$. At any continuity time of its monotone
time coordinate both envelopes agree on the entire slice. A small open
diamond in the target around that common event has only Minkowski orders.
Every sufficiently thin finite mesh of the slice can be placed inside
it. Indeed bracket each point of the slice by two source samples whose
limiting images are inside this diamond, then take a finite subcover by
the corresponding open source diamonds. Their union contains a thin
slab by compactness. Choose the mesh of [CLOSED, Theorem 4](CLOSED.md#the-pattern-of-a-closed-space)
in that slab, perturb it into the dense sample and take a late placement.
This contradicts the theorem.

## A spatial slice identifies the deck groups

It remains to compare spaces with cost less than one. Suppose first
that all outcomes of $X$ occur in $Y$. We can use the
[countable exception argument](WINDINGS.md#only-countably-many-points-can-cost-a-choice-of-lift)
and [slice construction](WINDINGS.md#carrying-a-slice-and-its-journeys-in-one-finite-experiment)
verbatim through the existence of a left inverse up to homotopy.
The needed ingredients were two successive tests opposite each source
point, contractible single-lift target diamonds admitting only Minkowski
orders, and ordinary small normal balls. We verified them above.
In particular $\pi_1X$ injects into $\pi_1Y$. Thus a nonpositively
curved closed space cannot have all its outcomes in a spherical space
form, since its group is infinite. Between spherical spaces with equal
outcomes the two finite groups have equal size, and every one of these
slice injections is an isomorphism.

Write the remaining pair as $X=S_R^d/\Gamma$ and $Y=S_{R'}^d/\Delta$.
For an element of order $k>1$, every complex eigenvalue is a primitive
$k$-th root of unity. Otherwise some nonidentity power fixes a point.
Every displacement on the sphere is at least $2\pi R/k$.
Some power of the same order attains that bound on some unit direction.
Thus for $K$ the largest element order in the group the route test costs
$\pi R/K$. It follows that $R=R'$.

## Keeping track of lifts

Here is a useful strengthening of the slice argument. We get a single
isomorphism $A:\Gamma\to\Delta$ and a map on the covering spacetimes
$$
 L:\mathbb R\times S_R^d\longrightarrow \mathbb R\times S_R^d,
 \qquad L(t,\gamma x)=A(\gamma)L(t,x),
$$
where the groups act on the spatial coordinates. We require only two
properties.

1. A strict reach **upstairs** becomes a weak reach upstairs.
2. The projection of each finite restriction is a limit of placements
   downstairs preserving all its strict comparisons. Use one point
   downstairs for all lifts of the same event.

The map may be discontinuous. In particular we are not using a lifting
theorem for discontinuous maps.

*Construction.* Begin with the countable sample and convergent sequence
of finite placements in WINDINGS. Choose a slice avoiding the countably
many exceptional events. Choose another dense countable family of
events, with places avoiding their spatial projections. Choose a lift
of each of these events. For any finite part of this family we can
enforce all strict reaches between their lifts in one finite construction
as follows.

Join the slice basepoint to each event by a reference path lifting to
the chosen lift from a fixed lift of the basepoint. To request a strict
reach from one chosen lift to a translate of another, take a timelike
path realizing the reach and project it. Together with the reference
paths, one reversed, it gives a based loop spelling the required deck
element. Use left actions, with paths multiplied in traversal order.
There are only finitely many pairs and translates to consider.
Reference paths and timelike paths can avoid the countably many spatial
projections by small perturbations, as in WINDINGS. Flatten the times
of the loops to the chosen slice and attach based homotopies to edge
words there. Thus all these surfaces avoid exceptional events.

Apply the finite bracket construction of WINDINGS to the slice, this
graph of paths and the attached homotopies, keeping common paths and
vertices identified. At its vertices take middle samples arbitrarily
close to the prescribed events, preserving all required strict
comparisons downstairs. On timelike edges choose future causal image
paths. Take the slice mesh fine enough to give a group isomorphism.
Lift the image reference paths starting at one lift of the image
basepoint. Their endpoints specify the image lifts of the vertices.
The attached homotopies ensure that each causal image path ends on
exactly the translate prescribed by that same isomorphism, since the
closed loop with reference paths represents the prescribed group word.
In detail, if the two reference paths are $c_i,c_j$ and the trip is
$b$, the loop $c_i b c_j^{-1}$ represents $\gamma$. Its image lifts
from the chosen target basepoint lift to its $A(\gamma)$ translate.
The last segment must therefore be the $A(\gamma)$ translate of the
reverse lifted image of $c_j$. This fixes the end of the lifted trip.
This gives property 1 for the requested pairs in the finite construction.
Only strict reaches upstairs need this extra path construction.

Exhaust the countable family, normalizing at one sample and including
finite chains of strict misses in the family to bound each fixed image
time. Take a subsequence with constant isomorphism (the groups are
finite) and converging image lifts for every sample. Include all
translates by equivariance. Extend to every event upstairs by the limit
along samples from the strict past, as in WINDINGS. Property 1 passes
to this limit by bracketing. For property 2 approximate finitely many
events simultaneously from the strict past, using translates for their
other lifts. Strict comparisons downstairs persist by openness. Then
take a late finite construction. This proves both properties.

## Making all shortest trips exact together

For $\gamma$ of order $k>2$ let $V_\gamma$ be the real subspace on which
the rotation angles are $\pm 2\pi/k$, i.e. the kernel of
$$
 \gamma+\gamma^{-1}-2\cos(2\pi/k)I.
$$
Write $S(V)$ for the radius-$R$ sphere in $V$, empty for the zero space.
For $x\in S(V_\gamma)$ the distance from $x$ to $\gamma x$ is exactly
$h=2\pi R/k$. All other points have larger displacement, by the
orthogonal decomposition into rotation planes. The corresponding target
subspace is $W_{A\gamma}$.

Write $g_x(t)$ for the time coordinate of $L(t,x)$. It is nondecreasing.
At each such $x$ two successive half trips give
$$
 g_x(t+h)\ge g_x(t)+h .
$$
Indeed $L$ was defined by past limits, so a contact goes to a weak
reach upstairs by approaching both ends from the past with slightly
more time between them. To get the lower bound on **time**, use the
two half trips from $x$ and $\gamma x$ to their common midpoint $w$,
both of duration $h/2$.
Their two starting images at the same time are at least $h$ apart.
Both must reach $L(t+h/2,w)$ weakly. Hence
$g_w(t+h/2)\ge g_x(t)+h/2$. The midpoint is also in $S(V_\gamma)$.
The next half step, from $w$ to $\gamma x$, has the same bound since
$\gamma x$ is the midpoint of $w$ and $\gamma w$. Indeed on $V_\gamma$
the orbit of $x$ lies on a great circle with successive angular steps
$2\pi/k$, as follows from the displayed kernel equation.
This proves the inequality.

Let $P=2\pi R$, a common multiple of all these $h$. Consider
$L(t+nP,x)$ translated back by $nP$ in time. On each $S(V_\gamma)$
its time increases to a finite limit, bounded above by the elapsed
time estimate in WINDINGS applied downstairs via property 2 (the
auxiliary samples can always be included). There is at least one
nonempty such sphere, since the group has more than two elements and
a free involution must be $-I$. Comparison with a point on that sphere
at times $t\pm 2\pi R$ bounds both sides for every other translated
sample by property 1.

Take a diagonal limit on a countable invariant dense set upstairs,
including dense subsets of each nonempty $\mathbb R\times S(V_\gamma)$,
all closed under time shifts by $\pm P$. Again take the two envelopes
$L^-,L^+$ from the strict past and future. Their projections are the
envelopes of a sequence of actual finite placements downstairs, by
property 2 and diagonal approximation. Local lifts agree with those
envelopes since near any event one may approach along timelike chains
in a single covering chart. Both envelopes keep equivariance and send
contacts upstairs to weak reaches.

On the indicated subspheres both envelope times satisfy
$g_x^\pm(t+P)=g_x^\pm(t)+P$, by shifting the limit index by one on the
dense subsphere samples, then approaching from the chosen side there.
Every half step above still costs at least $h/2$. Following the great
circle from $x$ through $w$ to $\gamma x$ and continuing for $2k$ half
steps returns to $x$ and uses time $P$. Thus **all** half steps cost
exactly $h/2$ in the target. The start and its translate are at distance
exactly $h$ by the triangle inequality through the image midpoint.
Consequently
$$
 x\in S(V_\gamma)\quad\Longrightarrow\quad
 \operatorname{space} L^\pm(t,x)\in S(W_{A\gamma})
 \quad\text{for every }t .
$$

## Recovering multiplicities

Choose a time $t_0$ at which no projected envelope jump is timelike.
Only countably many events can have such a jump. Indeed a timelike
jump forces a jump at **every** future contact, since otherwise the
common image there would be null or equal from the lower endpoint and
causally after the upper one. Use the countable dense sites and inverse
function argument of WINDINGS, now with all signs positive. This step
also follows from the countable exception proof for timelike jumps
alone, without any test on routes.

At each point of this slice the time gap between the two envelopes is
therefore at most the target diameter, which is at most $\pi R/2$.
On the covering sphere the two endpoints are causally ordered. Every
nearby minus image on the slice lies spatially in a common open
hemisphere depending on the point. Indeed bracket the point vertically
a little earlier and later. By one-sided convergence the image time
span can be made strictly less than $\pi R$. The whole intervening
diamond upstairs lies in an open spatial hemisphere. To see this, for
spatial endpoints $u,v$ every intermediate $w$ has
$d(u,w)+d(w,v)<\pi R$, so $(u+v)\cdot w>0$.

Fix $\gamma$ with $V_\gamma\ne0$. On $S(V_\gamma)$ the spatial minus
images at $t_0$ give a possibly discontinuous equivariant map to
$S(W_{A\gamma})$. We can make a continuous one. Take a fine finite
cover by small balls centered on this source sphere, including their
cyclic translates. Use continuous weights supported there, positive
in the interiors, depending only on distance to the center. At each
point take the weighted sum of the images of the centers and normalize
it to radius $R$. Choose radii by the Lebesgue number of the hemisphere
neighborhoods above. All active centers have images in a common open
hemisphere, so the sum is never zero. The weights and equivariance of
the center images make the result equivariant.

By [Dold's theorem](https://arxiv.org/abs/0710.0050) a nontrivial finite
group acting freely on two spheres cannot admit an equivariant map from
the larger dimension to the smaller. Apply it to the cyclic group
generated by $\gamma$, acting in the target through $A$. We have proved
$$
 \dim V_\gamma\le\dim W_{A\gamma}.
$$

All these inequalities are equalities. For a fixed element of order
$k>2$, consider its powers by the units modulo $k$, taking one unit
from each pair $\{j,-j\}$. The corresponding $V_{\gamma^j}$ form an
orthogonal decomposition of $\mathbb R^{d+1}$. Indeed every primitive
eigenangle is taken to $\pm 2\pi/k$ by exactly one such pair of
exponents. The same holds on the target side, so the dimensions on both
sides sum to $d+1$. This recovers every angle with its multiplicity.
The identity and any involution were already determined.

The two real orthogonal representations of $\Gamma$ now have the same
character. They are orthogonally equivalent. For example complex
character theory gives an invertible complex intertwiner. A real
linear combination of its real and imaginary parts is invertible since
the corresponding determinant polynomial is not identically zero.
Taking its orthogonal polar factor retains the intertwining relation.
This orthogonal map descends to an isometry of the quotients. Undo the
diameter normalization. The converse follows by scaling time with
distance. $\square$

## When even marked loop lengths agree

Let a generator of the cyclic group of order seven act on the unit
sphere in $\mathbb C^5$ by multiplying each coordinate by a seventh
root of unity. Compare the lists of exponents $(1,1,1,2,3)$ and
$(1,1,2,2,3)$. Both actions are free. Every nonidentity power has
minimum displacement $2\pi/7$ in both actions since all primitive
angles occur up to sign. Both quotient diameters are $\pi/2$, attained
between distinct coordinate axes. Even with the groups identified,
all shortest loop lengths therefore agree.

But the largest real dimension of a minimum displacement subspace
among nonidentity elements is six in the first action and four in
the second. No relabeling of the group can match them. Some finite
outcome distinguishes the spaces.

## Scope

This is a research proof, using [WINDINGS](WINDINGS.md), [STATIC](STATIC.md)
and [CLOSED](CLOSED.md). The geometric input that makes the last step
possible is specific to a round cover. Every eigenangle of a free action
can be turned into the smallest allowed angle by passing to a power.
The argument does not assume a continuous limit of finite experiments.

Run `.venv/bin/python -B observation/physical-memory/spaceforms_check.py`
for finite checks on cyclic quotients. They check the algebra of powers
and the half trips. The passage from finite orders to a single group
identification and the dimension argument are proofs on paper.
