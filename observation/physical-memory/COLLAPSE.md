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
along the path. With $\kappa_s(z,z)$ the curvature term $R(z,\gamma',\gamma',z)$ the metric is
$$
 -dt^2+\big(1-\kappa_s(z,z)+O(|z|^3)\big)ds^2+O(|z|^2)\,ds\,dz+\big(1+O(|z|^2)\big)dz^2 .
$$
Set $t-s=\mu_n\hat u$, $t+s=\nu_n\hat v$, $z=\sqrt{\mu_n\nu_n}\,\hat z$ and divide the
metric by $\mu_n\nu_n$. As $\mu_n\to0$ (it is enough that $\mu_n\nu_n\to0$, since $\mu_n\le\nu_n$) it converges with all derivatives on bounded sets to
$$
 \hat g=-d\hat u\,d\hat v+d\hat z^2-\tfrac{\nu^2}{4}\,\kappa_{\nu\hat v/2}(\hat z,\hat z)\,d\hat v^2,
 \qquad \nu=\lim\nu_n .
$$
This is a plane wave, and flat space if $\nu=0$. In these coordinates the diamonds
$J(A_n,B_n)$ stay bounded. Indeed a place on a causal path between the ends has total distance
at most $\delta_n+\mu_n$ from the two ends, which by comparison with a sphere bounds $|z|$ by a multiple of
$\sqrt{\mu_n\nu_n}$, and then $s$ up to a multiple of $\mu_n$. They converge to the diamond from
$(0,0,0)$ to $(1,1,0)$. The Lorentz length of $J(A_n,B_n)$, the square root of
$\mu_n\nu_n$, is one in the new units.

**Events far outside.** Let $y_n$ be events of the small region and let $J_\infty$ be a limit of their pasts
$J^-(y_n)$ on bounded sets in the new coordinates. If $y_n$ stays bounded this is $J^-(Y)$ for a
limit $Y$. If $y_n$ is unbounded and $J_\infty$ is neither empty nor everything, then $J_\infty$ is the past side of a
**null hyperplane**. In flat $\hat g$ this is $\{h_k\le c\}$. In a curved plane wave it is
$\{\hat v\le c\}$.

*Proof.* Along the null ray from $y_n$ back to a bounded boundary point $P_n$ the cone has a
transverse second fundamental form $B$ solving a Riccati equation with the curvature of $Y$. In
the original units, with affine parameter $t$, the ray has small length and the curvature is bounded.
So $\frac1{2\rho}\le B\le\frac2\rho$ at parameter distance $\rho$ from $y_n$, a statement that
does not depend on the scaling of $\rho$. In the new units $\rho\to\infty$ and $B\to0$. In flat space a null
hypersurface with $B=0$ is a hyperplane. If $\nu>0$, a ray whose direction at $P_n$ has a
$\hat v$ component bounded below has bounded length, as its original length is at least
a multiple of $\nu_n\rho$. So the limiting direction is $\partial_{\hat u}$ at every boundary
point. $\square$

The same bound shows that if $y_n$ stays away from $P\in\partial J_\infty$, the boundary of $J^-(y_n)$ near $P$ is a hypersurface
with bounded second derivatives. At scales $\epsilon_n\to0$ around $P$ it is a null hyperplane $\{h_k=c\}$ up to an error $O(\epsilon_n^2)$. Call $k$ the
**direction** of $y_n$ at $P$. If $J_\infty\subset J'_\infty$ for two such sequences and
$P$ is on both boundaries, the boundaries are tangent there. So the directions agree. In particular
if $P<e$ and $e\in J_\infty$ then $e$ is on the ray from $P$ in direction $k$.

## The smallest diamond around an experiment

**Theorem 5.** Let $D$ be an open diamond of $\mathbb R\times X$ and $\Phi_n$ placements of the
first $n$ samples of its closure, including the ends, in $\mathbb R\times Y$. If the margin of
the ends tends to zero, then $X$ has constant curvature on the places under $D$.

The margin of every smaller interval tends to zero too. So it is enough to find one open set of
places under $D$ where the curvature is constant. Then there are such places under every
part of $D$. The scalar curvature has zero derivative on a dense set, so it is constant, and by
continuity the whole curvature tensor is that of constant curvature.

Split $D$ into finitely many successive intervals, more than the bounded target time requires. One of them has images in a small
convex region for infinitely many $n$. So assume all images of $D$ lie in one
small convex region $C$ of the target, and that $D$ is small enough to be nearly flat.

**The slab.** Choose a ball $T$ of places under the middle of $D$, small compared to $D$, and
$\eta$ much smaller than $T$. Let $Z$ be a finite set of samples close to $(\pm\eta,x_i)$ with
$x_i$ filling $T$ finely, and let $O$ be the interior of the union of the diamonds between
members of $Z$. So $O$ is a thin connected slab. Write $\bar Z$ for $Z$ and the samples in $O$.
We may use samples of $D$ far above and below $O$.

**The frame.** Among diamonds $J(p,q)$ in a slightly larger convex region that contain $\Phi_n(Z)$ take one whose Lorentz length
is within a factor $1+1/n$ of the infimum. The infimum is positive since $Z$ contains strict
reaches. It tends to zero, since $\Phi_n(Z)$ lies between the images of the
ends of $D$. The ends $p_n,q_n$ need not be images of anything. This is the point of the
construction: any frame spanned by two samples could be dominated by one of them.

Use the coordinates of $J(p_n,q_n)$. The images of $\bar Z$ are bounded. Let $f$ be their limit.
Strict reaches become weak ones, and if $z\perp z'$ then $f(z),f(z')$ are not strictly related. For
other samples $y$ of $D$ the image converges or is unbounded, and we use $J_\infty(y)$. If
$z\ll y$ then $f(z)\in J_\infty(y)$, and if $z\perp y$ then $f(z)$ is not in its interior.

**Minimality.** $f(Z)$ is not contained in one null line. Otherwise a thin diamond of Lorentz
length less than one half contains a neighborhood of the relevant piece of it, and eventually $\Phi_n(Z)$.

Say that $y$ **crosses** an open set $V$ if it lies on the future or past light cone of a member of $V$.

## No two directions at one point

**Lemma 6 (corners).** Let $f=P$ on the samples in a neighborhood $V$ of an event $z$. There are no two open sets
$\mathcal Y_1,\mathcal Y_2$ of events, each meeting the light cone of $z$ (future or past), such that the images of
their samples stay away from $P$ and have constant directions $k_1$ and $k_2$ at $P$ along different lines.

*Proof.* All these samples may be taken to cross $V$ near $z$, so $P$ is on the boundary of their
$J_\infty$. Choose a finite set $S$ of samples in a tiny closed ball around $z$ that is connected by strict reaches within $S$
and also by the short steps used in Lemma 4, for both sets $\mathcal Y_i$. For the steps take $\epsilon$ in Lemma 4 much smaller than the ball.
Every point of the ball has a neighborhood whose samples all differ by such steps from one other sample in the ball. Near the edge use a step
that points slightly inwards. Take finitely many of these neighborhoods covering the ball, with these other samples and one sample in
each overlap. Finally add one sample after all of these. Only now choose the finitely many $y$. Let
$$
 \epsilon_n=\max_{s,s'\in S}|\Phi_n(s)-\Phi_n(s')| ,
$$
measured in the new coordinates. It is positive and tends to zero. Magnify by $1/\epsilon_n$ around one member of $S$.
The metric tends to a flat one, and $S$ has a limit $f_1:S\to\mathbb R^{1,d}$ that is not
constant. The cone of each $y\in\mathcal Y_i$ becomes a half space $\{h_{k_i}\le c(y)\}$, or everything, or nothing. By Lemma 4 for the
functions $h_{k_i}\circ f_1$ both are constant on $S$. If $s\ll s'$ in $S$ then
$f_1(s')-f_1(s)$ is zero or a future causal vector, and it is orthogonal to the null vectors $k_1,k_2$. A causal
vector orthogonal to a null vector is a multiple of it. So the step is zero, and $f_1$ is constant.
This is a contradiction. $\square$

Directions are locally constant where they are defined. Indeed if $y$ and $y'$ are close to each other and to the future
cone of $z$, some $y''$ slightly after both crosses $V$, and the three directions agree by the
inclusion of pasts. Also if $y$ stays away from $P$, so does every later $y'$ crossing $V$, since
$P\le f(y)\le f(y')$ in the bounded case.

## The slab does not go to a point anywhere

**Lemma 7.** $f$ is not constant on the samples of any open subset of $O$.

*Proof.* Suppose $f=P$ near a sample $z\in O$. Let $y$ be a sample just outside the light cone of $z$ that crosses near
$z$ and stays away from $P$. If $y$ is on the future side, so do all samples in an open set of later events that meets the cone
of $z$. So by Lemma 6 all such $y$, on either side, have directions along one null line $\ell$ through $P$.

*Claim: if $w\in\bar Z$ and $w\perp z$ then $f(w)\in\ell$.* If there is no such $y$ that stays away from $P$, then
$f(w)=P$, and we put $\ell=\{P\}$. Take a sample $y\gg w$ just outside the future cone of $z$ and a sample $x\ll w$ just outside
its past cone. They exist since $w\perp z$. So $f(w)$ is in the limiting past of $y$ and in the
limiting future of $x$. Each of $y,x$ tends to $P$, or to another point of $\ell$, or is
unbounded with a null hyperplane through $P$ containing $\ell$. In the first cases $f(w)$ lies on $\ell$, since it is between two events one of
which is on $\ell$ and the other on $\ell$ or infinitely far along it. If both are
unbounded, $f(w)$ lies on the hyperplane $H\supset\ell$, which is the same for both. Now join $w$ to samples near $z$ unrelated to $z$ by a
chain of successive strict reaches among members of $\bar Z$ unrelated to $z$. This is possible
since a thin slab without the past and future of one event is connected for $d\ge2$. Each
strict reach goes to a weak reach within $H$, hence along a null line of $H$. The chain starts at
$P$, so all of it is on $\ell$.

By minimality some $w\in Z$ has $f(w)\notin\ell$. Then $w$ is strictly related to $z$, since samples are in
general position. Say $z\ll w$, the other case being the same. Let $R$ be the part of $O$ that is outside the past and future of $z$ and
outside the past of $w$, or rather its component that contains all of $O$ over places farther than $10\eta$ from $z$.
We know $f(R)\subset\ell$. If $\ell=\{P\}$ put $P'=P$ and skip the next step. Take samples $y\gg w$ crossing $R$. Let $\ell\cap J_\infty(y)$ end at the parameter $c(y)$ of $\ell$. The
points of $\ell$ before it are interior points of $J_\infty(y)$. Otherwise $\ell$ would be a generator of the boundary, with no
interior point of $J_\infty(y)$ on it before $c(y)$. But there is a sample $v\ll w$ in $O$ with
$v\perp z$, close to $z$. Here $f(v)\in\ell$ and $f(v)\le f(w)\notin\ell$, so the points of $\ell$ before $f(v)$ are strictly
before $f(w)\in J_\infty(y)$. So Lemma 4 applies to the parameter of $\ell$ on $R$. Every event of $R$ is on the
past cone of some $y\gg w$, as it is not in the past of $w$. Hence $f$ is a constant $P'\in\ell$ on $R$.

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
containing $V$. Repeat with this set. Broken light paths inside $O$ reach all of $O$ and then all of
$Z$ in finitely many steps. So $f(Z)\subset\ell$, against minimality. $\square$

## What remains is a plane wave

*End of the proof of Theorem 5.* For samples $a\ll b$ in $O$ close to each other the limits satisfy $f(a)\ll f(b)$. Otherwise all
samples between them would go to one null segment. The arguments of
[RECONSTRUCTION](RECONSTRUCTION.md#from-finite-placements-to-strict-comparisons-everywhere) are local and
apply in $O$: strict misses stay strict, there are no jumps, and $f$ extends to a continuous injective map
$F$ of $O$ into the plane wave $\hat g$ that keeps and reflects $\ll$. It is open by invariance of domain. So
it is a conformal map onto an open set (Hawking, King and McCarthy 1976, Malament 1977).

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
$t=t_z+d(x_z,x)$. Leave out those $y$ for which $F(y)$ is on the extension of $\ell$. They lie on a curve, since $F$ is injective, and others near the same cone
remain. Indeed the preimage of the extended ray under $F$ is closed, and has no interior since $F$ is open. For the others the points of $\ell$ in the past of $F(y)$ form an initial segment whose earlier points are strictly before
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

Theorem 5 used that the source is static only at the end. For any smooth spacetime region that can be shrunk the
proof gives a piece conformal to a plane wave in every open part. Conversely a plane wave shrinks onto the light ray $u=z=0$
by $(u,v,z)\mapsto(\lambda^2u,v,\lambda z)$, which multiplies its metric by $\lambda^2$.

This is about a region with all its experiments at once. A single finite experiment can fit at every size in a region
that is not a plane wave. The 43 events of [TIDES](TIDES.md) do, wherever there are tides. Denser and denser
experiments in such a region cannot all be shrunk.

## What is new and what is not

- Known: Penrose's limit, that the order of events determines the spacetime up to clocks
  (Hawking, King and McCarthy, Malament), the conformal curvature of plane waves, and the
  corresponding fact for conformal maps of closed Riemannian manifolds, that a
  sequence of them can concentrate only on the round sphere (Obata, Ferrand).
- From [RECONSTRUCTION](RECONSTRUCTION.md): one countable experiment suffices, and the only
  obstacle is collapse.
- We believe new: Theorem 5 for finite experiments, the smallest diamond as a frame, and Theorem 1.

This is a research proof. A second AI model tried to refute it and found gaps that are now filled. No person has refereed it. Run
`.venv/bin/python -B observation/physical-memory/collapse_check.py`. It checks the limit
metric, the curvature statements, and Lemma 4 on explicit cones. The limits of finite placements are proofs on paper.

## Not settled

1. How large must an experiment be that separates two given closed spaces? The proof gives no bound.
2. Closed universes whose shape changes with time. The proof of Theorem 5 then still gives a piece of a plane wave, but
   without the symmetry in time this is no contradiction. The bounds on elapsed time are missing too.
3. Can a closed space of constant curvature have strictly fewer outcomes than another closed space of the same
   dimension?
