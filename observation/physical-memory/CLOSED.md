# In a closed universe the results do show local curvature

[UNIVERSAL](UNIVERSAL.md) shows that the complete list of finite results need not tell
whether light cones are bent anywhere. Its example is an infinite space with infinitely many
handles. **In a closed universe the list does tell.** The trick is one event that has nothing
to do with a long row of experiments.

Two events with no signal between them are never far apart in time if space is closed. If the
largest distance is $D$, a signal crosses any distance in time $D$. So whatever is unrelated
to one event $z$ happens within time $D$ of it. Let a thousand copies of an experiment run one
after another, all unrelated to $z$. They share a time of $2D$, so at least one of them was
short. A short experiment is also small. If any number of copies is possible beside one event,
the experiment is possible at any size.

| World: time and a space $N$ | Do all finite results together show if light cones are bent somewhere? |
|---|---|
| $N$ closed | yes, below |
| $N$ complete and infinite | [not in general](UNIVERSAL.md) |

No single result shows it in either case. Every finite list of possible results is also
[possible](UNIVERSAL.md#from-distances-to-every-order) in some complete hyperbolic space,
closed if $d=2$, and there no light cone is bent.

## Setting

$N$ is a connected closed Riemannian manifold of dimension $d$, with distance $d_N$ and
diameter $D$. The world is $\mathbb R\times N$ with metric $-dt^2+h_N$, and parts move freely.
By [PATTERNS](PATTERNS.md#statements) its outcomes are those of its finite orders of events:
$(s,x)$ is before $(t,y)$ if $t-s>d_N(x,y)$, and no pair lies on a common light ray. An order
is **local** in $N$ if it occurs in every neighbourhood of some event.

For a finite order $\sigma$ let $\hat\sigma$ be $\sigma$ with a first and a last event added.
Let $\sigma[k]$ be $k$ copies of $\hat\sigma$, each completely before the next, and one more
event $z$ that is unrelated to all of them.

## Many copies beside one event

**Theorem 1.** $\sigma$ is local in $N$ exactly when $\sigma[k]$ occurs in $\mathbb R\times N$
for every $k$.

*Proof.* Let $\sigma$ occur in every neighbourhood of $(0,p)$. Put $z$ at time 0 at another
place $q$. Everything near $p$ in the time between $-d_N(p,q)/2$ and $d_N(p,q)/2$ is unrelated
to $z$. The world does not change with time, so $k$ small copies fit there one after another.

Conversely let $\sigma[k]$ occur. All its other events are less than $D$ from $z$ in time.
So some copy of $\hat\sigma$ lasts less than $2D/k$. It lies between its first and its last
event, so it stays within distance $2D/k$ of its first place. Shift it to start at time 0. As
$k$ grows, some subsequence of these places converges to a point $p$, since $N$ is compact.
Every neighbourhood of $(0,p)$ then contains a copy. $\square$

So for closed spaces the global results determine the local ones.

**Corollary 2.** Let $d\ge2$ and let $\sigma$ be the [order of TIDES](TIDES.md), with 43 events
if $d=3$ and 54 if $d=2$. The spacetime $\mathbb R\times N$ is conformally flat exactly when
some $\sigma[k]$ does not occur. Of two closed spaces of equal dimension with the same outcomes,
either both have constant curvature or neither has.

*Proof.* If some light cones are bent, $\sigma$ is local by TIDES, Theorems 2 and 3. If not,
every event has a neighbourhood like one in Minkowski space, and $\sigma$ does not occur there.
Now use Theorem 1. For the last sentence, $\mathbb R\times N$ is conformally flat exactly when
$N$ has constant curvature ([STATIC](STATIC.md#reduction-to-constant-curvature)). $\square$

The number $k$ depends on the space. In a flat torus with shortest loop $s$ whatever lasts
less than $s/4$ looks like Minkowski space, so $\sigma[k]$ does not occur for $k\ge8D/s$. In a
three-dimensional torus with one short loop and long other loops, a
[larger $k$ does occur](CYLINDER.md). So a single result never proves that light cones are
bent. It takes the knowledge that *every* $k$ is possible.

**Proposition 3 (time without a clock).** For a finite order $\sigma$ that occurs in
$\mathbb R\times N$ let $T_k$ be the infimum time in which $k$ copies of $\hat\sigma$ can run
one after another in $\mathbb R\times N$, and $\eta(\sigma)=\lim T_k/k$. The outcomes of $N$
determine $\eta(\sigma)/D$ for every $\sigma$. It is zero exactly for the local orders.

*Proof.* Two runs can follow each other after a pause of at most $D$, so
$T_{j+k}\le T_j+T_k+D$ and the limit exists. Consider $k$ copies in a row together with events
$z_0,\dots,z_m$, each unrelated to the next, with $z_0$ before all copies and $z_m$ after all.
If this occurs, then $T_k\le mD$. If $T_k<(m-3)D$ it does occur: let the $z_j$ alternate
between two places at distance $D$, at intervals slightly shorter than $D$. So the ratios
$k/m$ that are possible for large $m$ are, up to the limit, those below $D/\eta(\sigma)$. If
$\eta(\sigma)=0$ some copies are as short as we like, and compactness makes $\sigma$ local as
before. Small copies of a local order at one place give $\eta(\sigma)=0$. $\square$

Alternating a test with its time reverse gives the [infimum duration of a single
marked interval](WINDINGS.md#a-duration-for-any-closed-space), in the same units.

## The pattern of a closed space

**Theorem 4.** Let $d\ge1$. For every closed $N$ of dimension $d$ there is a finite order that
occurs in $\mathbb R\times N$, and in no sufficiently small neighbourhood of any event of any
smooth spacetime with $d$ dimensions of space. It also occurs in no $\mathbb R\times N'$ where
$N'$ is complete, simply connected, of dimension $d$ and without positive curvature. Minkowski
space is an example.

*Proof.* *The order.* Take a triangulation of $N$ with cells of diameter below $\delta$, and a
point $a_A$ in every cell $A$, vertices and edges included. For a cell of dimension $k$ let
$T_A=2(k+1)\delta$. Its two events are $s_A=(-T_A,a_A)$ and $l_A=(T_A,a_A)$. Move the points a
little if some pair lies on a light ray. If $A'$ is a face of $A$, then $s_A$ is before
$s_{A'}$ and $l_{A'}$ before $l_A$. If $s_A$ is before $l_B$, then
$d_N(a_A,a_B)<4(d+1)\delta$.

*A map.* Let the order occur in a region $U$ where a causal curve from $x$ to $y$ can be
chosen for every $x\le y$ in $U$, continuously in $x,y$ and constant for $x=y$, and with a
continuous map $\pi:U\to\mathbb R^d$ such that two events with the same image are causally
related. In a small neighbourhood that is convex, also for causal curves, geodesics and
spatial coordinates do this, and in $\mathbb R\times N'$ geodesics and the space
$N'\cong\mathbb R^d$. Write $J_A$ for all events of $U$ between the images of $s_A$ and $l_A$.
It contains $J_{A'}$ for every face, and it can be contracted to the image of $l_A$ along the
chosen curves. So we can define a continuous $G:N\to U$ with $G(A)\subset J_A$ for all cells,
first on vertices, then on edges and so on.

*Two places meet.* Suppose $\pi G(x)=\pi G(y)$ with $x\in A$ and $y\in B$. Then
$G(x)\le G(y)$, say. So the image of $s_A$ is before that of $l_B$, hence $s_A$ is before
$l_B$, and $d_N(x,y)<(4d+6)\delta$. So all points of $N$ with the same image under
the continuous map $\pi G:N\to\mathbb R^d$ are close together. For small $\delta$ this is
impossible. A map with small enough fibres can be followed by a map from its image $K$ back to
$N$ so that the composition is homotopic to the identity. Then $H^d(N;\mathbb Z_2)\ne0$ would
embed into $\check H^d(K;\mathbb Z_2)$, which is zero for a compact subset of $\mathbb R^d$.
For a sphere the Borsuk–Ulam theorem is enough, as two opposite points have the same image.
$\square$

For spheres coarse cells suffice. The square on a circle gives 16 events and the octahedron on
$S^2$ gives 52. The second order occurs in $\mathbb R\times S^2$ and in no small region with
two dimensions of space, curved or not.

**Corollary 5.** No closed space allows every finite order. In UNIVERSAL a different closed
surface is needed for every request, or an infinite one.

*Proof.* By Theorem 4 some order $\sigma$ is not local in $N$. So some $\sigma[k]$ does not
occur. $\square$

## With all events the shape is determined

**Theorem 6.** Let $N,N'$ be closed connected Riemannian manifolds of dimension $d\ge2$. If a
bijection between all events of $\mathbb R\times N$ and of $\mathbb R\times N'$ keeps "before"
in both directions, then $N'$ is a rescaling of $N$.

*Proof.* Such a map is a smooth conformal map (Hawking, King and McCarthy 1976, Malament 1977).
Let $K=a\,\partial_t+b$ be the image in $\mathbb R\times N$ of the time direction of
$\mathbb R\times N'$, with $b$ tangent to $N$. It is a conformal Killing field, which means
$\partial_t b=\nabla a$ and $L_bh=2(\partial_ta)h$. Differentiate the second by $t$ and use
the first:
$$
\operatorname{Hess}a=(\partial_t^2a)\,h .
$$
The trace gives $\partial_t^2a=\Delta a/d$, so $a$ is a sum of eigenfunctions of
$\Delta$ that oscillate in time. Each frequency $\omega$ gives a function $u$ on $N$ with
$\operatorname{Hess}u=-\omega^2u\,h$. If one of these with $\omega>0$ is not zero, $N$ is a
round sphere by Obata's theorem (1962). Then $\mathbb R\times N'$ is conformally flat, so $N'$
has constant curvature. It is closed and simply connected, so it is a round sphere too.

Otherwise $a=\alpha+\beta t$. As $K$ always points to the future, $\beta=0$ and $\alpha>0$.
Then $b$ does not depend on time, and is a Killing field of $N$. The time $t'$ of the other
world satisfies $dt'=K^\flat/g(K,K)$, whose value on $b$ is $-|b|^2/(\alpha^2-|b|^2)$. The
integral over $N$ of the derivative of a function along a Killing field is zero. So $b=0$. The
map takes lines of rest to lines of rest and $h_N=\alpha^2h_{N'}$. $\square$

At rest, [finite results are enough](COMPLETE.md#closed-spaces) for the same conclusion.
With free motion, [one countable dense experiment](RECONSTRUCTION.md) suffices.
Even finite results suffice if [either space has constant curvature](SPACEFORMS.md).

## What is new and what is not

- **Known.** That "before" fixes a spacetime up to a local factor. Obata's theorem. That maps
  with small fibres keep the topology. Conformal fields of products are a classical subject,
  and Theorem 6 may well be known.
- **New as far as our search shows.** The row of copies beside one event and what follows from
  it, and the finite orders of closed spaces. The search was short. No person has refereed the
  proofs.

## Checks

Run `.venv/bin/python -B observation/physical-memory/closed_check.py` (about 1 second).

- In $\mathbb R\times S^2\times S^1$, a closed universe with tides, it places 1, 3 and 6 copies
  of the 43-event order beside one event, up to 271 events, and tests the relations inside a
  copy, between copies and with $z$.
- It builds the orders of $S^1$ and $S^2$ from the square and the octahedron, and tests the
  relations used in the proof. The first has order dimension above two, so it does not fit
  on an open line. For $S^2$ the impossibility rests on the proof.

## Not settled

1. Do two closed spaces of variable curvature with the same finite outcomes in free
   motion have the same shape? [RECONSTRUCTION](RECONSTRUCTION.md) gives an equivalent
   question about limits of finite placements.
2. The same for closed universes that change with time. There the events unrelated to one
   event can go on for ever, and the argument fails.
