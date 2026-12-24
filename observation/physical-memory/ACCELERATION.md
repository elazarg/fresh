# Can register reads detect negative curvature?

**Yes, with stationary parts.** [BEND](BEND.md) gives a program of
55 ordinary reads and writes on seven initially zero bits, run by
four threads, or 57 operations with three threads. The 171-operation
version below has larger timing gaps at small scales.
On a connected, complete smooth Riemannian manifold without boundary,
there is a placement and a schedule in which every read returns 1
**if and only if some tangent two-plane has negative sectional curvature**.
When there is such a plane, arbitrarily small placements near it work.

A shorter **45-operation** program works in the hyperbolic plane and
fails in every Euclidean dimension. This answers the question about
[steady acceleration](MOTION.md). [COMPACT.md](COMPACT.md#the-hyperbolic-plane-with-40-operations)
shortens this one to 40, and [ORDERS](ORDERS.md#hyperbolic-space-with-29-or-23-operations) has one of 29.
No size is claimed minimal.

Use the [ladder's rules](LADDER.md) with all parts fixed, symmetric
delays equal to distances, distinct landing times per register,
strict program order and local forwarding. No landing orders, final
values, source tags or times are observed. The negative results allow
all seven registers to be placed independently of their writers.

## How the bits measure a triangle

Call the threads $A,B,C$ and one register $O$. Write $r_i=d(i,O)$
and $D_{ij}=d(i,j)$. For each ordered pair of different threads
there is one more bit $X_{ij}$. We concatenate three blocks, one for
each cyclic pair $AB,BC,CA$. Concatenation orders only the operations
on each thread. A block for $ij$ with parameters $p,q$ forces

$$
qD_{ij}>p r_i.
$$

It costs $3p+6q$ operations. There are two kinds of comparisons.

1. Thread $i$ writes 0 to $O$ and reads 1 there, $p$ times in
   succession, possibly with other addresses interleaved. Thread $j$
   supplies $p$ writes of 1. **Each write-read pair costs more than
   $2r_i$** in issue time. A pending own write would give 0. To see 1
   the view must include a landing strictly after that 0. This bound
   holds even if the 1 came from another block.
2. Make $2q$ links numbered $h=0,\ldots,2q-1$. In even links
   $(s,t)=(i,j)$, in odd links $(s,t)=(j,i)$. Thread $s$ writes 0
   to $X_{st}$ at $u_h$ and later reads 1 there. Thread $t$ writes 1
   there at $w_h$. On each auxiliary bit the local write-read pairs
   occur in **decreasing** link index, as do the remote writes.
   Every new local 0 must be followed in landing order by a fresh 1
   for its read. The preceding read's 1 was already visible before
   that 0 was even issued. There are exactly $q$ ones for $q$ reads,
   so the pairing is forced by FIFO. In particular

   $$
   u_h+d(s,X_{st})<w_h+d(t,X_{st}),\qquad u_h-w_h<D_{ij}
   $$

   by the triangle inequality. An earlier *issue* at the remote
   thread is possible because its write travels farther.

Place $u_0$ after the last centre read, each $w_h$ before $u_{h+1}$
and $w_{2q-1}$ before the first centre 0. Each comparison is on
one thread. Telescoping gives

$$
2p r_i < u_0-w_{2q-1}\le \sum_h(u_h-w_h)<2qD_{ij}.
$$

Here is the entire 45-operation program. Use `x` for $X_{ij}$, `y`
for $X_{ji}$. A token `Wx0` writes 0 to `x` and `Rx1` reads 1 from it.
Execute the first row twice, for $AB$ and $BC$, then the second for $CA$.

| $p,q$ | Thread $i$ | Thread $j$ |
|---|---|---|
| $2,1$ | `Wy1 WO0 RO1 WO0 RO1 Wx0 Rx1` | `WO1 WO1 Wx1 Wy0 Ry1` |
| $3,2$ | `Wy1 WO0 RO1 WO0 Wy1 Wx0 Rx1 RO1 WO0 RO1 Wx0 Rx1` | `WO1 Wx1 Wy0 Ry1 WO1 WO1 Wx1 Wy0 Ry1` |

## Why Euclidean placements fail

Let $a_i$ be the vector from $O$ to thread $i$. For positive weights
$b_i$ with sum $W$, expansion of the squares gives

$$
\sum_{ij=AB,BC,CA} b_i b_j D_{ij}^2
 = W\sum_i b_i r_i^2-\left\|\sum_i b_i a_i\right\|^2.
$$

The three blocks contradict this as soon as each $b_j (p/q)^2\ge W$.
For the short program take $(b_A,b_B,b_C)=(2,1,1)$. Explicitly,

$$
2D_{AB}^2+D_{BC}^2+2D_{CA}^2 >
8r_A^2+4r_B^2+\tfrac92r_C^2 \ge 4(2r_A^2+r_B^2+r_C^2).
$$

The same obstruction holds in every complete Riemannian manifold
of nonnegative sectional curvature. Choose one minimizing geodesic
from $O$ to each thread and take its initial vector for a unit time
journey. By [Toponogov's hinge comparison, part B](https://www.lehman.edu/faculty/rbettiol/gc_teaching/2023math82000/meyer.pdf#page=15),
$D_{ij}\le\|a_i-a_j\|$. The identity in the tangent space therefore
still gives the required upper bound. Zero radii cause no problem.

## A schedule for all the constructions

Place $X_{st}$ at $s$. Suppose the side in a block is
$L=D_{ij}=(p/q)r_i+\delta$ for $\delta>0$. Put $e=\delta/16$ and
$F=2r_i+4e$. The following times define the program by sorting each
thread, then forgetting the times. Run the blocks far enough apart
that all signals from each have arrived before the next starts.

| Operations | Issue times |
|---|---|
| Centre step $0\le k<p$, write 0, write 1, read 1 | $kF,\ kF+r_i-r_j+e,\ kF+2r_i+2e$ |
| Link $h$, write 0, write 1, read 1 | $u_h=pF-h(L-4e),\ w_h=u_h-L+2e,\ u_h+3e$ |

The centre 1 lands $e$ after the 0 and the read sees past it by
another $e$. At a link the 1 lands at $u_h+2e$. Successive links
using that bit are separated by $2(L-4e)>3e$. The first local link
write is $2e$ after the final centre read, each next local link write
is $2e$ after the previous remote issue, and
$w_{2q-1}=(4p-24q-2)e<0$ for our ratios. This verifies the joins.
Accidental ties between different addresses may be broken by an
arbitrarily small perturbation. All required physical comparisons
are strict. In particular one can separate coincident registers and
threads slightly if necessary.

## Steady acceleration realizes the short program

In flat spacetime set signal speed to one and take
$T=z\sinh\eta,\ Z=z\cosh\eta,\ Y=y$ with $z>0$. Keep each part at
fixed $(z,y)$. Its proper acceleration is $1/z$ and its proper time
advances at rate $z$ per unit $\eta$. A rigidly accelerating system
uses different proper accelerations at different heights. Setting
the [Rindler interval](https://arxiv.org/pdf/1307.5618#page=6)
including the transverse displacement to zero gives the delay $d$
in the common coordinate $\eta$,

$$
\cosh d=1+\frac{(z-z')^2+\|y-y'\|^2}{2zz'}.
$$

These are hyperbolic distances. In one space dimension the coordinate
$\log z$ makes them ordinary line distances. In two, put $O$ at $(1,0)$
and take three rays at angles $120^\circ$ to one another. At radius $r$
in direction $v=(\cos\theta,\sin\theta)$ use
$z=1/(\cosh r-v_1\sinh r)$ and $y=zv_2\sinh r$.
Substitution gives, with $S=r_i+r_j$,

$$
\cosh D_{ij}=\tfrac34\cosh S+\tfrac14\cosh(r_i-r_j).
$$

Take $(r_A,r_B,r_C)=(16,18,20)$. Each side is between $S-1/2$ and $S$,
since $\cosh(S-1/2)<(3/4)\cosh S$ for $S\ge 2$.
Thus the excesses over $(32,36,30)$ lie in
$(3/2,2),(3/2,2),(11/2,6)$ respectively. Throughout these intervals
the schedule gives exactly the short program printed above. Local
time differences are affine in the excess, so checking the two ends
per block suffices.

The observable here is the **optical distance** in a specified family
of stationary trajectories. The ambient spacetime in this example is
flat. Other distance models also pass, including a tree with three
branches of the indicated radii. With unrestricted motion the Rindler
trajectories themselves give an ordinary flat realization. With
stationary Euclidean positions even a [uniform wind](MOTION.md#steady-motion)
cannot help, since it acts by a linear distortion and clock offsets.

## One fixed program detects a negative sectional curvature

To work at arbitrarily small scales we want a flat configuration
where all three bounds are exactly tight. Take the following triangle
and its weighted centre in the Euclidean plane.

| Point | Coordinates | Weight | Distance to centre | Side to next | $p/q$ |
|---|---|---:|---:|---:|---:|
| $A$ | $(-18,0)$ | 16 | 28 | 63 | $9/4$ |
| $B$ | $(0,27\sqrt5)$ | 16 | 49 | 63 | $9/7$ |
| $C$ | $(18,0)$ | 49 | 16 | 36 | $9/4$ |

Now $W=81$, and $b_j(p/q)^2=81$ in each
block. The lengths of the blocks are $51,69,51$. Define the **one
fixed program** by the schedule above with the displayed radii and
$\delta=1/100$ on each side. The same local orders work independently
for every $0<\delta\le 1/100$ on each side. The checker verifies strict
order at the upper endpoint and weak order at zero, which suffices
by affinity. The zero endpoint itself is excluded.

Suppose a two-plane at $o$ has sectional curvature $K<0$. Identify
the vectors $a_i$ from the weighted centre to the corners with
vectors in that plane. Place $O$ at $o$ and the threads at
$\exp_o(t a_i)$ for small positive $t$. Radial distances are exactly
$t r_i$. The [normal-coordinate distance expansion](https://brice.loustau.eu/ressources/book.pdf#page=35)
gives

$$
D_{ij}(t)^2=t^2\|a_i-a_j\|^2
 -\frac{K}{3}t^4\|a_i\wedge a_j\|^2+O(t^5).
$$

No pair of vectors is collinear. After dividing distances by $t$,
all three sides therefore have strictly positive excess tending to
zero. The fixed program works by the schedule, with all times scaled
back by $t$. The converse is the hinge argument above. This proves
the characterization. In physical units the available timing gaps
in this construction shrink as $t^3$.

## Why the shape matters

For comparison, fix a hyperbolic equilateral placement, the three
angles at $O$ equal to $120^\circ$, radius $r$, and the auxiliary
bits at their respective local threads. Let $L$ be the common side.
On **this apparatus**, as $r\to0$, the minimum number of operations
for an outcome impossible in every Euclidean placement is
$\Theta(1/r)$, even allowing full tagged observations for the lower
bound. Here $r$ is in units of the curvature radius.

Indeed $\cosh L=1+\tfrac32\sinh^2r$, hence
$x=L/r=\sqrt3(1+r^2/24+O(r^4))$. Compare with the Euclidean
equilateral apparatus at $x_0=\sqrt3$. Each table entry divided by
$r$ is $0,1$ or $x$. By the [fixed-table cycle criterion](FORWARD.md#why-seven-is-the-last-size-with-no-advantage-from-motion)
a difference on $n$ operations requires a sign change of $a+bx$ with
integers $a,b$ and $0<|b|\le 2n$. That puts a rational $m/k$ with
$k\le 2n$ between $\sqrt3$ and $x$. Since $m^2-3k^2\ge1$ and $x<2$,
$x-\sqrt3>1/(4k^2)$. This proves the lower bound. Projecting away
tags or landing order cannot improve it.

For the upper bound iterate $(p,q)\mapsto(2p+3q,p+2q)$ from $(2,1)$.
Then $p^2-3q^2=1$, so $p/q-\sqrt3=1/(q^2(p/q+\sqrt3))$.
Denominators grow by a bounded factor. The first ratio below $x$ has
$q=O(1/r)$. Use it in all three blocks with equal weights. The
schedule gives a binary test of $9p+18q$ operations. The contrast
with the fixed 171 operations comes from whether the Euclidean
equality can be attained with rational thresholds.

## Reproduction

    .venv/bin/python -B observation/physical-memory/acceleration_check.py --show

The [checker](acceleration_check.py) prints the two programs and
replays them in rational arithmetic with the ladder simulator.
It checks the interval endpoints, the weighted coefficients, the
flat triangle and three examples from the equilateral family.
The comparison theorem and distance expansion enter only in the proof.
