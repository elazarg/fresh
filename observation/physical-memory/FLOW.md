# What reversing all the clocks tells us

In flat spacetime, suppose a collection of observers measures constant
signal delays. A loop that is faster one way detects a failure of
synchronization. **If there is no such loop, reversing all the clocks
about the same reading is a reflection.** Two reflections advance all
the clocks. The geometry of the delays follows from the two directions
involved in those reflections.

This gives a proof of the curvature assertion in
[STILL, Theorem 4](STILL.md#who-finds-flat-space), including the delays
between distant observers. One dense open patch suffices. There is no
assumption of a smooth family of observers.

## Statement

Work in Minkowski space with $d\ge2$ spatial dimensions. As in
[DENSE](DENSE.md), assume continuous clock readings over the whole real
line on continuous future timelike paths. All direct light signals arrive
and each directed delay is constant. Assume the occupied events are dense
in some nonempty open set. Identify observers at zero round trip.

**Theorem.**

1. Advancing every clock by $s$ acts on **all** occupied events by one
   conformal flow, even if a loop is faster one way.
2. If all loops take the same time in both directions, reset the clocks
   to make the delays symmetric. The resulting table is the distance
   table of a subset of Euclidean $d$-space or of hyperbolic $d$-space of
   a single curvature $-\lambda^2<0$. The Euclidean case requires
   parallel straight paths.

Here the flow is defined on conformally compactified spacetime. It stays
in physical spacetime on every occupied orbit. The conclusion concerns
a subset with distances measured in the whole model space. It does not
require shortest paths between the observers to be occupied.

## Put two extra coordinates on an event

Use spacetime dimension $D=d+1$ and signature $(-,+,\ldots,+)$. Write

$$
L(X)=(1,X,X^2/2),\qquad
(a,X,b)\cdot(c,Y,e)=X\cdot Y-ae-bc .
$$

The larger space has two negative directions. Each $L(X)$ is null and
$L(X)\cdot L(Y)=-(X-Y)^2/2$. Scalar multiples describe the same event.
Thus light contact becomes orthogonality. This is the usual
[conformal compactification, §3](https://arxiv.org/abs/0706.3055).

**Local fact.** A smooth conformal map $H$ of a connected open patch into
spacetime comes from a single linear isometry $A$ of the larger space,
with $AL(X)$ a positive multiple of $L(H(X))$.

Here is a derivation. If $H^*\eta=\psi^{-2}\eta$ with $\psi>0$, put
$Z=\psi L(H)$. Then $Z_i\cdot Z_j=\eta_{ij}$ for derivatives in flat
coordinates. Hence $Z_{ij}$ is normal to all $Z_k$ by differentiating
the constant metric. In the two-dimensional normal space choose the
unique null $N$ with $N\cdot Z=1$. Since $Z_{ij}\cdot Z=-\eta_{ij}$,

$$
Z_{ij}=-\eta_{ij}N+h_{ij}Z .
$$

Differentiating $Z_{ij}\cdot Z_k=0$ and exchanging derivatives gives
$Z_{ij}\cdot Z_{kl}=Z_{il}\cdot Z_{kj}$. Contracting in $i,j$ gives
$(D-2)h_{kl}+\operatorname{tr}(h)\eta_{kl}=0$. Thus $h=0$ for $D\ge3$.
Commuting third derivatives now gives $N$ constant. At a base event the
frames $Z,Z_i,N$ and the corresponding frame for $L$ have identical
inner products. The isometry taking the latter frame to the former gives
$Z=AL$ by the second derivative formula. This also proves uniqueness
with the positive sign.

## From one dense patch to every observer

Write $O$ for the occupied events and $V$ for the interior of its closure.
A common advance $T_s$ preserves all timelike, lightlike and spacelike
comparisons on $O$, since all delays are constant. It is well defined
even at coincidences, which entail zero round trip. Each path maps to
itself continuously. [The extension argument in DENSE](DENSE.md#filling-the-gaps)
therefore gives a homeomorphism on $V$. Indeed its image is open and
contained in the closure of $O$, and the inverse extends too. The maps
compose there by density. They are [smooth and conformal](DENSE.md#why-unlimited-time-matters).

Fix one connected component $U$ of $V$. It contains an occupied event.
Its whole path stays in $U$ by continuity and invariance of $V$. Thus
$T_s$ preserves $U$. The local fact gives a linear isometry $A_s$ there.
The same argument works for a clock reversal when that reverses the
order, by composing with a reversal of physical time for the extension.

**Why this determines distant events.** For any occupied $z$ outside
$U$, a light ray from $z$ meets the path just chosen, so the light cone
of $z$ cuts $U$ in an open piece of the cone. The image of the piece
under $T_s$ is lightlike to $T_s z$. Indeed approach each contact within
$U$ by occupied events on both the timelike and spacelike sides. The
image is in the closure of both relations. This works for reversal too.

The lifts of that piece span $L(z)^\perp$. Translate $z$ to zero.
Up to a scalar, the points are
$(1,r(1,n),0)$ with $r$ in an interval and $n$ in an open patch of
the unit sphere. No affine hyperplane contains such a patch of the
sphere when $d\ge2$. Taking differences in $r$ proves the span claim.
It follows that $L(T_s z)$ is proportional to $A_s L(z)$, because both
are orthogonal to the same hyperplane. This proves the common action
on all the observers, without any density assumption outside $U$.

The positive lifts on $U$ give $A_{s+t}=A_s A_t$. They are continuous
in $s$. For example, choose a basis of lifts of occupied points in $U$
with no two lightlike. Such points exist by density and the fact that
$L$ of an open set spans the larger space. Their normalized images
$L(T_s X)$ vary continuously. The pairwise inner products give all
products of the positive rescaling factors, hence the factors themselves.
Thus $A_s=\exp(sK)$ for a skew-adjoint $K$. To see differentiability,
$M=\int_0^\epsilon A_r\,dr$ is invertible for small $\epsilon>0$ and
$A_s M=\int_s^{s+\epsilon} A_r\,dr$ is differentiable. Differentiate
the group law at zero. This proves part 1.

## Reversal is a reflection

Reset clocks as in [DENSE](DENSE.md#two-descriptions-of-an-occupied-event)
to make the delays symmetric. On each path let $R_b$ send reading $t$ to $2b-t$.
Symmetry of the delays means this reverses all causal comparisons.
As above it is induced by a linear isometry $B_b$ on the larger space.
The positive lift on $U$ makes $B_b^2=I$.

Choose the point $p$ of reading $b$ on the occupied path in $U$. It is
fixed, and $B_b L(p)=L(p)$ by positivity and the involution. For every
occupied $X$, the two points $X,R_b X$ lie on one timelike path.
By density the displacement is causal or zero throughout $U$.
Differentiating at $p$ gives

$$
(dR_b-I)v\text{ is causal or zero for every }v.
$$

Indeed use $X=p+\epsilon v$ and take a limit. A linear space consisting
of causal vectors and zero in ordinary spacetime has dimension at most
one, since a two-dimensional space contains a nonzero vector of zero
time component.

In the lift, the tangent space at $p$ is $L(p)^\perp/\mathbb R L(p)$.
The derivatives of $L$ give this identification and $B_b$ acts on the
quotient by $dR_b$. Its $-1$ eigenspace is perpendicular to $L(p)$ and
injects into the quotient, since $L(p)$ is fixed. Thus that eigenspace
has dimension at most one. It cannot be zero since $R_b$ moves points
of the path. **Each $B_b$ is a reflection.**

Now $T_s=R_{s/2}R_0$. So $A_s-I$ has rank at most two, and the same
holds for $K$ by taking the derivative at zero. Its rank is exactly
two since a nonzero alternating form has even rank. The plane
$P=\operatorname{im} K$ contains a negative vector. For occupied $X$
in $U$ and $s\ne0$ the vector $(A_s-I)L(X)$ belongs to $P$ and has
square $-2A_sL(X)\cdot L(X)<0$ by strict timelike separation.

## Three possible planes

Take a negative unit vector $e$ in $P$ and a perpendicular second
direction $f$ in $P$. Since $K$ is skew and has image $P$, it is a
scalar multiple of
$v\mapsto(f\cdot v)e-(e\cdot v)f$. This follows by viewing the map
as a bivector in the one-dimensional space $\bigwedge^2 P$.
There are three possibilities.

**Two negative directions.** The flow rotates in $P$ and fixes
$P^\perp$. It is periodic. A whole period is available on every clock,
contradicting strict advance on a timelike path.

**One negative and one null direction.** Absorb the scalar into $f$,
so $K v=(f\cdot v)e-(e\cdot v)f$. Every occupied lift has nonzero
product with $f$. Otherwise the orbit changes only by multiples of $f$
and all pairs on it are lightlike or equal. Normalize each lift $Y$ to
$f\cdot Y=-1$. Shift the clock on each path so $e\cdot Y=0$ at its
origin. This is possible since the derivative of $e\cdot Y$ is one.
Choose a null $g$ perpendicular to $e$ with $g\cdot f=-1$. The orbits
are then

$$
Y_i(t)=g+x_i-te+\tfrac12(\|x_i\|^2-t^2)f,
\qquad x_i\perp e,f,g .
$$

The space of the $x_i$ is Euclidean of dimension $d$. Orthogonality
between two lifts says $|t-s|=\|x_i-x_j\|$. These are the two contacts
of the two paths. Since both the previous and the new clocks put their
midpoint at the sending time, the new offsets all coincide. Thus the
symmetric delays are precisely those distances.

Why are the physical paths parallel? Let $I=(0,0,1)$ in the original
coordinates of the lift. No $Y_i(t)$ can be perpendicular to $I$, since
its first coordinate cannot vanish. If $I\cdot f\ne0$, then $I$ itself,
up to scale, has the displayed form for some $x,t$. Every complete path
has a light contact with that event, a contradiction. If $I\cdot f=0$
but $I\cdot e\ne0$, the linear function $I\cdot Y_i(t)$ has a zero.
Thus $I$ is perpendicular to both $e$ and $f$. As it is null, it is
proportional to $f$ by positive definiteness of the remaining spatial
directions. Now all the lifts have the same first coordinate and the
quadratic term varies only in the last coordinate. Projecting to
physical spacetime gives parallel straight paths.

**One negative and one positive direction.** Normalize $f^2=1$ and let
$\lambda>0$ be the magnitude of the scalar, choosing the sign of $e$
as needed. The flow is a boost on $P$. The projection of an occupied
lift onto $P$ is spacelike. Indeed, if it is $v$, the inner product
of the lift with its time translate equals
$v^2(\cosh(\lambda s)-1)$. This is positive for small nonzero $s$ by
strict timelike separation and continuity of the lift. Scale each lift
and shift each clock to write

$$
Y_i(t)=f\cosh(\lambda t)+e\sinh(\lambda t)+w_i,
\qquad w_i\in P^\perp,\quad w_i^2=-1 .
$$

Light contact says $\cosh(\lambda(t-s))=-w_i\cdot w_j$. All the
$w_i$ are on the same sheet of the unit hyperboloid because each pair
has a contact. Again the contact midpoints force all extra clock shifts
to agree. The symmetric delays are
$\lambda^{-1}\operatorname{arcosh}(-w_i\cdot w_j)$, exactly the distances
in the hyperboloid model. This proves part 2. $\square$

For clarity, any Euclidean embedding of the symmetric table in the
given dimension already forces parallel motion by the second half of
[DENSE](DENSE.md#filling-the-gaps). That argument starts from the
embedding and physical density. It does not require a choice between
the two models in advance.

## Unlimited readings in a bounded region

The same hyperbolic distances work even when the physical paths stay
inside a bounded diamond. In units with $\lambda=1$, write a point of
the hyperboloid as $(c,x)$ with $c=\sqrt{1+\|x\|^2}$. At clock reading
$t$ put this observer at the physical event

$$
(T,X)=\frac{(\sinh t,x)}{c+\cosh t}.
$$

Indeed take a negative unit vector $u$ in $P^\perp$ and $w=cu+x$ in
the boost formula. Use $u-f$ as the null direction at infinity and
$(u+f)/2$ for the origin. Normalizing the lift divides by $c+\cosh t$,
giving exactly these coordinates. Equivalently the squared separation
of two physical events is

$$
\frac{2(cc'-x\cdot x'-\cosh(t-t'))}
     {(c+\cosh t)(c'+\cosh t')}.
$$

Thus the light contacts still measure hyperbolic distance. Each path
is future timelike since $T$ increases and distinct readings on one
path have negative squared separation. All events satisfy
$|T|+\|X\|<1$. As the clock runs from $-\infty$ to $\infty$, the path
goes from one tip of the diamond to the other. **Unlimited clock
readings do not require unlimited physical time.**

## Scope

Time reversal here is a symmetry **after synchronization** of these
constant delays. The six laws alone do not make an individual world
time reversible. The common flow in part 1 is also available without
synchronization. Then the reflection argument need not apply, as a
turntable illustrates. [WIND](WIND.md) lists all the flows that occur.

The projective model and the classification of a rotation, translation
and boost on these planes are classical. The point of the argument is
the implication from clock comparisons to a single plane, including
when the clocks are only continuous and most events are unoccupied.
This is a proof on paper. No priority claim is made.

Run `.venv/bin/python -B observation/physical-memory/flow_check.py`.
It checks the three reflection products, the rank obstruction for a
turn, 247 interval comparisons including the diamond chart, and the
recovery of a source from six light contacts in five frames. The
examples use rational arithmetic in two spatial dimensions. They do
not test the extension or classification theorems in general.
