# Negative curvature in 55 operations

A straight line seems an unlikely place to start a curvature test.
But a small bend can cancel the leading flat error in three comparisons
at once. Curvature then decides all three.

**Result.** With parts at rest, the following outcome is possible in
a connected complete smooth Riemannian manifold without boundary
exactly when some tangent two-plane has negative sectional curvature.
The positive examples can be arbitrarily small. Four threads use seven
bits, all initially zero. Each read asks for 1. Only values are seen.

```
A  WBA1 WO0 WCA1 WAC0 RO1 WO0 RAC1 RO1 WO0 RO1 WAB0 RAB1 WCA1 WAC0 RAC1
B  WCB1 WO0 WAB1 WBA0 RBA1 RO1 WO0 WCB1 WBC0 RBC1 RO1 WO0 RO1 WBC0 RBC1
C  WAC1 WO0 WBC1 WCB0 RO1 WO0 RCB1 WAC1 WCA0 RCA1 RO1 WO0 RO1 WCA0 RCA1 WBC1 WCB0 RCB1
H  WO1 WO1 WO1 WO1 WO1 WO1 WO1
```

For example, WBA1 writes 1 to the bit BA. The three main threads
reuse replies from the helper H. Without sharing, three threads and
57 operations suffice. Both numbers are [minimal for the specified
comparison method](#lower-bound-for-three-comparisons). The minimum
over unrestricted programs is open. If the landing orders are observed too, ten
of the reads are not needed and [45 operations](ORDERS.md#negative-curvature-with-45-operations) remain.

## The comparisons

Use the centre steps and directed links of
[ACCELERATION](ACCELERATION.md#how-the-bits-measure-a-triangle).
Let $a,b,c$ be the distances of A, B, C to the bit O. The program forces

$$
AB>3a,\qquad BC>3b/2,\qquad CA>3c/2.
$$

Indeed, for each cyclic pair $i,j$ keep the three WO0, RO1 pairs on
$i$ and the links on the bits $ij,ji$. These are precisely the local
orders for three centre round trips against $2q$ links, where
$q=1,2,2$ respectively. Each write of 0 followed by a read of 1
takes more than twice the radius, regardless of who supplied the 1.
Each link gains less than the distance between the threads by the
triangle inequality. On each link bit the alternating local writes
and reads require all its remote 1s in order. Adding along the loop
gives the stated inequality. This works for arbitrary placements of
all the bits.

The weights $4,1,4$ give an immediate contradiction in nonnegative
curvature. The [weighted variance and hinge bound](ACCELERATION.md#why-euclidean-placements-fail)
and the comparisons would give

$$
9(4a^2+b^2+4c^2)\ \ge\ 4AB^2+4BC^2+16CA^2
\ >\ 9(4a^2+b^2+4c^2).
$$

Equality in flat space is attained at signed positions $1,4,-2$
on a line through O. Exactly on the line every curvature looks flat.

## Bend the line

Fix a tangent two-plane with curvature $K<0$. Use a length scale
$t>0$, an angle $s=t^2$, and $x=s^2$. In polar coordinates take

| Thread | Radius in units of $t$ | Direction |
|---|---:|---:|
| A | $1$ | $0$ |
| B | $4-2x/3$ | $s$ |
| C | $2-x/6$ | $\pi+s/2$ |

Place the threads by the exponential map at O. Until the end divide all
lengths and times by $t$. In the flat tangent plane the three squared
sides are

$$
9+O(x^2),\qquad 36-12x+O(x^2),\qquad 9-3x/2+O(x^2).
$$

These agree through first order in $x$ with the **squares** of the
three thresholds. The squared areas of the parallelograms on consecutive
radius vectors are $16x,16x,x$ up to $O(x^2)$.

For vectors $u,v$ in this plane, the
[normal-coordinate expansion](ACCELERATION.md#one-fixed-program-detects-a-negative-sectional-curvature)
for the rescaled squared distance is

$$
\frac{d(\exp_O(tu),\exp_O(tv))^2}{t^2}
=\|u-v\|^2-\frac K3 t^2\|u\wedge v\|^2+O(t^3 s^2).
$$

The factor $s^2$ in the remainder matters. Squared distance is smooth
near the diagonal, and after removing $t^2$ the expansion has a smooth
$t^3$ remainder coefficient in $(t,s)$. For every small $t$, at $s=0$
the two points lie on the same radial geodesic. The formula is exact
there, and the first derivatives in $s$ agree by first variation
(the variation is transverse). Taylor expansion in $s$ gives the
extra factor. No uniform estimate at widely separated points is needed.

Thus the leading corrections to the squared thresholds are
$(-K/3)t^6$ times $16,16,1$. The flat error is $O(t^8)$ and the remaining
error is $O(t^7)$. All three side excesses $\delta_i=D_{ij}-3r_i/q$
are positive and $o(x)$, where $r_i$ denotes the corresponding radius.
The price of the shorter program is precision. In physical units the
side excesses here are of order $t^7$, compared with $t^3$ for the
[171-operation example](ACCELERATION.md#one-fixed-program-detects-a-negative-sectional-curvature).

## One fixed order

All times below serve only to witness the displayed program.
The helper sits at O and bit $ij$ sits at thread $i$. Number the
threads A, B, C by $i=0,1,2$. Take $0<x\le1/100$ and
$0<e\le x/10000$ so small that $100e<\delta_i<1/10$ for every side.

* For $k=0,1,2$ set $v=k(2r_i+10e)$. The local zero is issued at
  $v-r_i+(i+1)e$, the helper's 1 at $v+4e$ and the local read at
  $v+r_i+5e$. The three helper writes for $k=0$ are a **single**
  write. The other six are separate. Even the nearly coincident
  centres at times near 4 and 8 are separated by $x/3+10e$ and
  $x/3-10e$ in absolute value, leaving room for all the operations.
* For $h=0,\ldots,2q-1$ the local and remote threads alternate,
  starting with $i$ local. Put $L=3r_i/q$ and
  $u=5r_i+30e-h(L+90e)$. The local zero is issued at $u$, the
  remote 1 at $u-L-100e$ and the local read at $u+1/10$.
  The 1 lands between the zero and the read. Each remote issue
  precedes the next local zero, the final remote issue precedes the
  first centre zero, and the first link starts after the third centre
  read.

All thread orders and the order of centre landings and views are
affine comparisons in $(x,e)$. The checker verifies the weak orders
at the three vertices of the parameter triangle and the strict
orders required at its upper corner. Every point with $e>0$ gives
that corner positive weight. It also replays the seven bits directly.
Multiply times back by $t$.

For the version without sharing use the [original block schedule](ACCELERATION.md#a-schedule-for-all-the-constructions)
with $p=3$ and $q=1,2,2$, three separate replies per block. The checker
verifies that one choice of local orders works for all
$0<x\le1/100$, $0<\delta_i\le x/100$ by checking the vertices
and a strict replay. This covers the same small placements.

## Lower bound for three comparisons

Here is the precise class. Take three cyclic comparisons
$D_{i,i+1}>\lambda_i r_i$, $\lambda_i=p_i/q_i$ positive rational.
Require these inequalities alone to exclude every flat placement,
and require arbitrarily small realizations in the hyperbolic plane.
Use $p_i$ successive centre write-read pairs and $2q_i$ three-operation
links per comparison as in ACCELERATION. We allow arbitrary interleaving
and shared centre replies. The other operations are counted separately.
A different encoding or extra constraints can evade this bound.

### Which ratios can work?

A necessary condition is

$$
\sum_i \lambda_i^{-2}=1.
$$

To see why, consider the vectors of three slacks
$F_i=\|v_i-v_{i+1}\|^2-\lambda_i^2\|v_i\|^2$ in arbitrary Euclidean
dimension. They form a convex cone by orthogonal direct sum and
scaling. It misses the open positive orthant. Separating the two
cones gives weights $w_i\ge0$, not all zero, for which
$-\sum w_i F_i$ is a positive semidefinite quadratic form, applied
coordinate by coordinate. Its matrix $M$ has diagonal
$w_i(\lambda_i^2-1)-w_{i-1}$ and off-diagonal $M_{i,i+1}=w_i$.
All weights are positive, since a zero would force the preceding
weight to vanish by the diagonal bound.

**The matrix must have rank one.** Normalize a sequence of shrinking
hyperbolic realizations by their largest radius $t$. In normal
coordinates at the centre the vectors $v_i$ are bounded, with one of
norm one. The difference between each rescaled squared side and its
flat value is a smooth function with second derivatives in the vectors
bounded by $O(t^2)$ on bounded sets. This follows by differentiating
the smooth Taylor expansion used above. The difference and its first
derivatives vanish at collinear triples through the origin, by first
variation. The estimates are uniform by homogeneity of the hyperbolic
plane.

If $M$ had rank at least two, every triple in its coordinatewise
kernel would be collinear, since every coordinate column would be
a multiple of the same vector or zero. At distance $d$ from this
kernel the weighted flat deficit is at least $c d^2$ for a fixed
$c>0$, by the smallest positive eigenvalue. The curvature correction
is at most $C t^2 d^2$ by Taylor expansion from the projection to
the kernel. This cannot make the weighted sum strictly positive
for small $t$, even if $d$ tends to zero.

Write $M=bb^T$ with positive entries in $b$. The off-diagonals give
$w_i=b_i b_{i+1}$ and the diagonals give
$\lambda_i^2 b_{i+1}=\sum b_j$. This proves the condition.

Without sharing the cost is $\sum(3p_i+6q_i)$. Even with sharing the
cost is at least $\sum(2p_i+6q_i)+\max p_i$, since one thread's
successive replies must be distinct. Enumerating positive integers
under the respective budgets 57 and 55 leaves only $(3,1),(3,2),(3,2)$
up to permutation, even allowing unreduced fractions. This proves the
57 bound. To prove 55 we must still rule out saving three replies.

### Why seven replies are necessary

For these ratios, every sequence of shrinking realizations approaches
the same flat equality up to rotation and scale. In the limit the
weighted centroid is zero and all comparisons are tight. For example,
$\sum_j b_j D_{ij}^2=9r_i^2+\sum_j b_j r_j^2$ at the centroid
with weights $(4,1,4)$. The outgoing side contributes $9r_i^2$,
so the other side's contribution is independent of $i$. This fixes
the radii in ratio $1:4:2$, with A and B on one ray and C opposite.

Normalize by A's radius $t$ and write the directions as
$0,s,\pi+z$ with $s,z\to0$. Put $g^2=s^2+z^2$. Curvature corrections
to squared sides are $O(t^2 g^2)$, by the same transverse estimate
as above. The centroid identity implies that each positive squared
excess and the squared norm of the weighted vector sum are
$O(t^2 g^2)$. The transverse component gives
$b\sin s-4c\sin z=O(tg)$, where $b,c$ again denote radii.
Hence $z=s/2+o(s)$ and $g=O(|s|)$. Exact collinearity is impossible.

Expanding the AB and CA equalities up to $o(s^2)$ now gives

$$
(b-1)^2+b s^2=9+o(s^2),\qquad
(1+c)^2-c z^2=9c^2/4+o(s^2).
$$

Thus $b=4-2s^2/3+o(s^2)$ and $c=2-s^2/6+o(s^2)$.
Every side excess is $o(s^2)$. Around each comparison loop the
total extra slack is at most $2q_i\delta_i$. Consequently the
three reply landings for a thread occur at a common offset plus
$0,2r_i,4r_i$, up to $o(s^2)$. Indeed each reply lands after its
zero and is in view at its read. Each gap, including the time
between successive pairs, is bounded by that same total slack.

Draw a bipartite graph joining each of the three threads to the
three writes supplying its replies. A simple cycle would give
$m a+n b+l c=o(s^2)$ by subtracting the times of the shared
landings around it, with integers of absolute value at most two,
not all zero. Pass to a subsequence with fixed coefficients.
The constant and quadratic terms require

$$
m+4n+2l=0,\qquad 4n+l=0.
$$

Only the zero triple works. The graph is therefore a forest for
sufficiently small placements. Its nine edges require at least ten
vertices, hence at least seven reply writes. This proves the bound
$18+30+7=55$.

## Check

    .venv/bin/python -B observation/physical-memory/acceleration_check.py --show

The [checker](acceleration_check.py) verifies the flat coefficients,
integer search, timing comparisons and read values. As an independent
check, it bounds the hyperbolic cosine rule using rational Taylor
intervals at scales $1/10,1/100,1/1000$. At all three scales the
rescaled side excesses lie between $t^6/50$ and $t^6$. It replays all
eight corners of each resulting box. The general curvature expansion
and the lower-bound argument rely on the proofs above.
