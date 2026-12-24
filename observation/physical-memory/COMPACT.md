# How small can the geometric tests be?

[SHORT](SHORT.md) finds the shortest programs for motion and a horizon.
[GEOMETRY](GEOMETRY.md#eleven-operations-with-read-values-alone) gives
the first dimension threshold. Leaving the line takes nine operations
with final values and eleven with read values alone. For the larger
problems below, the numbers are upper bounds over arbitrary programs.
Two methods also have matching lower bounds within their scope.

| What the program tells apart | Before | Now | Status |
|---|---:|---:|---|
| Some positive curvature, or none (complete, simply connected) | 164 | **35** | proved both ways |
| A closed loop, or a space of nonpositive curvature without one | 96 | **35** | the same program |
| 3-space from the plane | 55 | **35**, or 34 with moving threads | proved, the plane fails even with motion |
| The round sphere from the plane | 98 | **35**, or 34 with moving threads | the same program |
| 3-space from the plane, everything at rest | 180 | **35** | the same program |
| 3-space from the round sphere | 55 | **40**, or 39 with moving threads | [proved](#three-dimensions-and-not-a-sphere), the sphere fails even with motion |
| 4-space from 3-space | 100 | **90**, or 85 with moving threads | proved, 3-space fails even with motion |
| The hyperbolic plane from Euclidean space of any dimension | 45 | **40** | proved, since reduced to [29](ORDERS.md#hyperbolic-space-with-29-or-23-operations) |
| A network from Euclidean space of any dimension | 242 | **206** with moving threads, 217 at rest | rests on Meyer's theorem |
| Some negative curvature, or none | 171 | **55** | [minimum for three ratio comparisons](BEND.md#lower-bound-for-three-comparisons) |

For stationary parts [MINIMAL](MINIMAL.md) subsequently reduced the first
two bounds to 17 and 19. The 17 also work for the sphere and for a
network against all Euclidean dimensions. It also extended
the plane lower bound through thirteen. [RING](RING.md) gives the exact
thresholds for a circle, eleven with final values and twelve with read
values alone. For the subset tests we have [exact minima](#how-many-operations-does-the-subset-argument-need)
even with extra relays. The two programs of size 35 use different
arguments. The subset lower bound applies only to the dimension test.

The rules are those of [the ladder](LADDER.md). Only the returned values are observed. In the
35- and 40-operation curvature programs the writes to a register carry different values, up to
six and twelve of them. The dimension programs write each register once.
The [55-operation curvature program](BEND.md) reuses seven bits.

## Why the old programs were long

With parts at rest, an outcome is possible exactly when the sum around every loop of forced
comparisons is negative. The sum contains one thread-register distance for every operation the
loop uses ([COMPLETE.md](COMPLETE.md#statements)). So a program that states a separate inequality for each side of a figure,
with ratios such as $9/4$, pays for every unit of every ratio.

There are two ways to save. Choose a figure whose critical ratios are small, and let one
operation serve several loops.

One loop is never enough. Distances in a Euclidean space, a sphere, a hyperbolic space or a
tree are averages of *cuts*, where a cut puts every part at one of two places. This is Crofton's
formula, which measures a distance by the hyperplanes that separate its ends. If a loop sum is negative for the average, it is
negative for some cut. So each single loop can be satisfied with all parts at two points, and
only a conflict between loops can tell these spaces apart.

## Positive curvature with 35 operations

[MINIMAL](MINIMAL.md) has a later test with 17 operations and a shorter proof.

Three threads $A,B,C$ and three registers $x,y,z$. `Wx3` writes 3 to $x$ and `Rx3` reads 3.

```
A  Ry1 Wy2 Ry3 Rx0 Wy4 Wz1 Wy6 Rz2 Rx3 Wz3 Rz4 Rx5
B  Rx1 Ry0 Wx2 Rx3 Ry1 Wx5 Rz1 Wz2 Ry3 Wx6 Wz4
C  Wy1 Wx1 Wy3 Wx3 Ry4 Wx4 Wy5 Ry6 Rx5 Rz0 Rx6 Rz1
```

**Theorem 1.** Let the parts be at rest in a complete, simply connected Riemannian manifold.
Some placement and schedule return these values if and only if some tangent plane has positive
sectional curvature. The outcome is impossible in every CAT(0) space.

**The figure.** Think of a regular hexagon with corners $A,z,B,x,C,y$ in this order. Each thread
is opposite its own register ($A$ and $x$, $B$ and $y$, $C$ and $z$). Put
$D_A=d(A,x)$ and likewise $D_B,D_C$ for the three long diagonals. Put $e_{AB}=d(A,y)+d(B,x)$,
the sum of two opposite sides, and likewise $e_{BC},e_{CA}$.

**Lemma.** For any six points of a CAT(0) space,

$$
D_A^2+D_B^2+D_C^2\le e_{AB}^2+e_{BC}^2+e_{CA}^2 .
$$

*Proof.* In Euclidean space let $v_A=x-A$ and so on. Then
$v_A+v_B=(x-B)+(y-A)$, so $|v_A+v_B|\le e_{AB}$, and

$$
|v_A+v_B|^2+|v_B+v_C|^2+|v_C+v_A|^2=|v_A|^2+|v_B|^2+|v_C|^2+|v_A+v_B+v_C|^2 .
$$

In a CAT(0) space apply Reshetnyak's majorization to the closed hexagon $A,z,B,x,C,y$. It gives
a convex hexagon in the plane with the same sides and with diagonals at least as long. $\square$

**The program forces the opposite.** Eleven loops of the program, listed in the checker, give
eleven strict linear inequalities between the nine distances, such as

$$
3\,d(B,x)+d(A,y)<D_A+D_B,\qquad 3\,d(A,y)+d(B,x)<D_A+D_B .
$$

$D_A^2+D_B^2+D_C^2-e_{AB}^2-e_{BC}^2-e_{CA}^2$ equals a sum of 32 terms with positive rational
coefficients. Nineteen are products of two of these slacks, or of a slack and a distance. The
other thirteen are squares. One product of two slacks occurs, so the difference is strictly
positive. This contradicts the lemma. A computer found the identity. The checker expands both
sides exactly.

**Positive curvature allows it.** In the flat regular hexagon the diagonals are 2 and the sides 1.
There every loop sum is zero or negative. Shorten all sides equally, by anything up to a half,
and all loop sums become negative. Let a plane at $o$ have curvature $K>0$ and take six vectors of length $t$ in
it, $60°$ apart. The hexagon $\exp_o(tv_i)$ has diagonals exactly $2t$ and sides
$t(1-Kt^2/8+O(t^3))$. For small $t$ the common first-order defect decides the sign of every loop
that is zero in the flat hexagon. $\square$

**Loops.** Six evenly spaced points on a circle have diagonals 3 and sides 1, so the program also
runs around a closed geodesic, for instance on a flat torus. This replaces the 96-operation
program of [POSITIVE.md](POSITIVE.md#loops), and simple connectivity cannot be dropped.

## Dimension with 35 operations

Take the 14 subsets of $\{1,2,3,4\}$ other than the empty and the full set, ordered by inclusion.
The program makes an event for each subset so that one event can signal another exactly when
the first subset is contained in the second.

- **Single elements.** Thread $i$ writes $x_i$. The event is the landing.
- **Pairs.** A thread reads $x_i=1$ and $x_j=1$ and writes $y_{ij}$. The event is the issue of
  this write.
- **Triples.** A thread sees the three pairs inside the triple and then misses the remaining
  $x_l$. The event is this last read.

The four misses are enough. If $S$ is not contained in $T$, take $l\in S$ outside $T$. If event $S$ could
signal event $T$, then $x_l$ would be visible at the event of the triple without $l$, which
missed it.

On separate threads this is $4+18+16=38$ operations. A thread that has finished a pair can go
on to a triple containing it and skip one read. Doing this for all four triples gives 34. With
everything at rest it works for three, which gives 35, and the stored placements in 3-space and
on the sphere run it. For all four at rest [no placement exists](#how-symmetry-limits-thread-sharing).

**Theorem 2.** For every $d\ge1$, the nonempty proper subsets of $d+2$ elements cannot be events
of $d$-dimensional Euclidean space with inclusion as the order of possible signals.

*Proof.* Let $p_l$ be the event of $\{l\}$ and $T_l$ the event of the complement of $l$. Write
$Q(u)=|{\rm space}|^2-{\rm time}^2$ and $h_l(q)=Q(q-p_l)-Q(q-T_l)$, which is an affine function
of the event $q$. Let $q_S$ be the event of $S$. If $l\in S$ then $p_l$ can signal $q_S$ and
$q_S,T_l$ are unrelated, so $h_l(q_S)<0$. If $l\notin S$ it is the other way round and
$h_l(q_S)>0$.

The $d+2$ vectors $T_l-p_l$ lie in $d+1$ dimensions, so $\sum\lambda_l(T_l-p_l)=0$ for some
$\lambda\ne0$. Then $H=\sum\lambda_lh_l$ is constant.

- *Both signs occur.* Let $P$ and $N$ be the indices with $\lambda_l>0$ and $\lambda_l<0$. Every
  term of $H(q_P)$ is negative or zero and every term of $H(q_N)$ is positive or zero, and
  neither sum vanishes. $H$ is not constant.
- *One sign, say $\lambda\ge0$.* Pick $m$ with $\lambda_m>0$ and let
  $\Lambda=\sum_{l\ne m}\lambda_l$. Then
  $\sum_{l\ne m}\lambda_l\big[(T_l-p_m)+(T_m-p_l)\big]=(\Lambda-\lambda_m)(T_m-p_m)$. If
  $\Lambda>0$, the left side is a sum of future signal directions and is not zero. The right
  side is zero or points between unrelated events. If $\Lambda=0$ then $T_m=p_m$. Both are
  impossible. $\square$

The proof is about events, so threads and registers may move as they like. For $d=2$ the
theorem is due to Sidney, Sidney and Urrutia (1988), whose smallest order that is not an order
of discs is exactly this one. The higher cases may well be known too. For $d=3$, five elements give a
program of 90 operations that runs at rest in 4-space, or 85 with motion.

**Hyperbolic space is no better.** Parts at rest in the hyperbolic plane are parts that fly apart from
one event in flat spacetime, each with its own clock. A signal connects two events in one picture exactly
when it does in the other. So the theorem also holds in $d$-dimensional hyperbolic space, and the 35 are impossible in
the hyperbolic plane.

### Three dimensions and not a sphere

The 35 run on the round sphere as well as in 3-space. Add one write and four reads, and they
no longer run on the sphere. A single thread writes the four single elements, but first it writes
to a new register $w$. The thread of each triple ends with one more read, of $w$.

```
Z  Ww1 Wx1 Wx2 Wx3 Wx4
each triple  ...  Rx_l=0  Rw=0
```

**Theorem.** These 40 operations are impossible on the round sphere, even with moving threads and
registers. They run at rest in 3-space, and so in small pieces of every space of three or more dimensions.
More generally let $n=d+2$ elements give $N$ operations against $\mathbb R^d$. Then $N+1+n$ are
impossible on the $d$-dimensional round sphere too. This is 96 for $d=3$.

*Proof.* Let $o$ be the event where Z writes $w$, and let $w^*$ be an event on the line of $w$ just before this
write lands. Since landings are first arrivals, $o$ cannot signal $w^*$. Every event of a subset
comes after $o$. Every one can signal a triple, and no triple has seen $w$ land. So for $w^*$ close enough to the landing,
no event of a subset comes after $w^*$. None comes before $w^*$ either, since then $o$ would. So **all of them are
unrelated to one event**.

On the sphere the events unrelated to a given event form a copy of flat spacetime of the same
dimension, with the same possible signals. (This is the standard picture of flat spacetime inside the static universe whose space is
a sphere. The given event is its point at infinity.) So the subsets would be events of the plane, against Theorem 2.

In 3-space keep the stored placement of the 35. Put Z anywhere and $w$ so far away that its landing is
seen only much later. $\square$

The earlier way to separate 3-space from the sphere was the [test with five writers](DIMENSION.md#every-pair-seen-first),
which has 55 operations. The proof there is that five countries cannot all touch.

**All Euclidean spaces at once.** Six elements fail in every dimension
([Meyer 2026](https://arxiv.org/abs/2610.02329)), which was the basis of the 242-operation
program in [GEOMETRY.md](GEOMETRY.md#a-network-execution-impossible-in-every-euclidean-dimension).
There too, one thread can serve a whole chain of subsets and skip one read per step. The sizes
from two to five are covered by 20 chains, which saves 36 reads. Each thread moves along its chain on
the cube network. At rest exactly 25 reads can be saved by this method.

## The hyperbolic plane with 40 operations

[ORDERS](ORDERS.md#hyperbolic-space-with-29-or-23-operations) has a later test with 29 operations, or 23
if the landing orders are observed too.

The registers are a centre $O$ and $X_{ij}$ for each ordered pair of threads, as in
[ACCELERATION.md](ACCELERATION.md#how-the-bits-measure-a-triangle). `--show` prints the program.
Let $a,b,c$ be the distances of $A,B,C$ from $O$. Three loops force

$$
AB>2a,\qquad BC>2b,\qquad 3\,CA>5c-a .
$$

With the triangle inequality these give $a<b<c$, so the last right side is positive. In Euclidean
space the identity in ACCELERATION.md with weights $8,6,5$ reads

$$
48\,AB^2+30\,BC^2+40\,CA^2\le19\,(8a^2+6b^2+5c^2).
$$

But by the three inequalities, nine times the left side minus nine times the right side is more
than $100(2a-c)^2+45c^2+54b^2$, which is positive. As in ACCELERATION.md the same argument covers
every complete manifold of nonnegative curvature. In the hyperbolic plane, distances
16, 18, 20 at $120°$ work.

## Nothing below eleven

**Theorem 3.** Let everything be at rest with symmetric delays. An outcome of at most ten
operations that is possible in some metric space is possible in the plane.

The reduction is that of [SHORT.md](SHORT.md#what-needs-enumeration). In a smallest
counterexample every operation lies on a loop. It has at least three threads and three
registers that matter, since distances from two points to any others can be copied into the
plane whenever they satisfy the triangle inequality. The enumeration then goes through all
executions, landing orders included. If every loop sum is negative at equal distances, put all
threads at one point and all registers at another. Otherwise the program finds a metric or
shows that none exists, and for each metric case it finds points in the plane.

| Operations | Possible with motion | Not settled by equal distances | Metric but not in the plane |
|---:|---:|---:|---:|
| 6 | 23 | 13 | 0 |
| 7 | 491 | 315 | 0 |
| 8 | 23,973 | 16,897 | 0 |
| 9 | 550,599 | 408,420 | 0 |
| 10 | 14,197,327 | 11,022,609 | 0 |

The counts are for executions with at least three threads that do more than one operation and at
least three registers. The later [search through thirteen](MINIMAL.md#the-lower-bound)
narrows the ranges at rest to 14–17 for positive curvature, 14–35 for a third dimension
and 14–29 for the hyperbolic plane.

## How many operations does the subset argument need?

**Theorem 4.** The following are exact minima for forcing the subset
order by paths and missed writes with one write per cell. The lower
bound allows extra cells, relays, and arbitrary sharing of threads.
It does not require the particular program above.

| Elements | Separate threads | Minimum with motion | Minimum at rest | Spaces attaining both minima |
|---:|---:|---:|---:|---|
| 4 | 38 | 34 | 35 | Euclidean 3-space and the round sphere |
| 5 | 100 | 85 | 90 | Euclidean 4-space |
| 6 | 242 | 206 | 217 | Cube networks |

This answers the placement question about 34. **No symmetric stationary
metric** can run that program. The lower bound for 35 uses symmetry of
distances alone. Other ways of distinguishing the spaces remain open.

### What counts as forcing the order

Use the positive graph with a vertex at each issue and each landing,
edges between successive issues along each thread, from each write to its landing, and from a
landing to each external read that sees it. A hit by the writer itself
adds no edge from the landing, because of forwarding.

Mark a vertex for each nonempty proper subset of $[n]$. For each cover
$A\subset B$ (one new element), require a positive path from the mark of
$A$ to the mark of $B$. For each $i$ require a read that misses a write
whose landing reaches the singleton mark $i$, with that read reachable
from the mark of $[n]$ minus $i$. Here paths may have length zero.
These conditions force all noninclusions by transitivity. They are the
proof used for the dimension and network tests. We do not assume every
geometric obstruction has this form.

Move the singleton marks back to the missed landings and the top marks
forward to the corresponding reads. This preserves the paths. An
intermediate mark at a landing can move back to its write issue, since
the landing has only one incoming edge. The intermediate and top marks
are now all on threads.

### Why a relay cannot save another read

Label every vertex by the set of singleton marks that reach it. Labels
only grow along paths. The mark of $S$ has label exactly $S$, by the
misses. A write and its landing have the same label, except possibly
at the singleton marks themselves.

* There are at least $2^n-2-n$ writes. Count the $n$ singleton landings.
  From every intermediate mark $S$, paths must reach two incomparable
  covers of $S$. They cannot both continue solely in thread order.
  In particular there is a write labelled $S$. Indeed the first branch
  towards those covers must have label $S$, and on a thread a branch
  requires a write. If the branch is at a landing, its write has that
  same label.
* There are $n$ distinct misses, one at each top mark.
* Start with one hit per cover, $n(2^{n-1}-2)$ in all. The only possible
  savings are covers whose two marks lie on the same thread, with
  neither mark a singleton.

For the last count, choose a path for each cover $A\subset B$. Its
labels change just once, from $A$ to $B$. If the change is a hit,
charge that read to this cover. It identifies the two labels uniquely.
Otherwise the change is a thread step on some thread $L$.

1. If the mark of $A$ is a singleton landing or lies off $L$, charge
   the last hit by which the path entered $L$ before that step. This
   hit stays within label $A$. Two such charges cannot use the same
   hit, since the first step leaving label $A$ on $L$ fixes $B$.
2. Otherwise, if the mark of $B$ is off $L$, the path leaves $L$
   after the step by a write, its landing and a hit. Charge this
   first hit. It stays within label $B$. Its source fixes the
   sending thread, and the first step entering label $B$ on that
   thread fixes $A$.
3. The remaining paths have both marks on $L$ and save one hit.

Charges within the same label from steps 1 and 2 cannot collide.
The former are downstream of its mark and the latter upstream. In
step 1 the hit is strictly after the mark, even when the mark is a
landing. This proves the count without assuming a particular way of
routing the messages.

### How symmetry limits thread sharing

With motion, the marks of sizes 2 through $n-1$ on each thread form
a chain. At least $\binom n{\lfloor n/2\rfloor}$ threads are needed
for the middle layer. Each chain saves at most its size minus one.
The symmetric chains in the checker attain this bound. Thus the
savings are $6,15,36$ for $n=4,5,6$.

At rest consider the saved covers between sizes $k$ and $k+1$, for
$2\le k\le n-2$. They form a matching, since two marks of the same
size cannot share a thread. Write $A_i\subset B_i$ for the saved
pairs, at positions $x_i$ and times $s_i<t_i$.

If $A_i\subset B_j$ with $i\ne j$, then $A_j$ is not contained in
$B_i$. Otherwise the two different sets $B_i,B_j$ would both equal
$A_i\cup A_j$. Thus there is a signal one way and a miss the other,

$$
t_j-s_i\ge d(x_i,x_j)>t_i-s_j,
\qquad s_i+t_i<s_j+t_j .
$$

Order the pairs by $s_i+t_i$. In the incidence matrix of $k$-sets
against $(k+1)$-sets, the matched rows and columns now form an upper
triangular submatrix with ones on its diagonal. Its size is at most
the rank over the field of two elements.

That rank is $\binom{n-1}{k}$. Columns for sets containing $n$ form
an identity on the rows omitting $n$. Every other column $B$ is the
sum modulo two of the columns obtained by replacing one member of
$B$ by $n$. Each row containing $n$ occurs twice or not at all.
Summing the ranks gives $3,10,25$ savings. This is why the two
apparently unrelated searches stopped at 35 and 217.

### Placements attaining the bounds

For motion, use a symmetric chain decomposition restricted to sizes
2 through $n-1$. The programs move between successive stops along
shortest paths. For five elements take the points
$a_k(5\mathbf 1_S-k\mathbf 1)$ at times $t_k$, where $k=|S|$,
$a=(10000,3812,4742,30000)$ and $t=(0,36000,56000,177000)$.
These five coordinates sum to zero, so the points lie in four
dimensions. Every cover leaves enough time for the move, giving 85.
For six, use the six-dimensional cube with edge length 100 and
time $110|S|$. The four-element examples are above.

For stationary positions one matching attaining every rank pairs
each eligible $S$ omitting $n$ with $S\cup\{n\}$. Assign each pair
its own thread and leave the rest separate.

* For the network use the cube on $n-1$ coordinates. Put $S$ at
  $S$ without $n$, so each pair shares its place. For $n=6$ take
  edge length 100 and time $101|S\setminus\{6\}|+10[6\in S]$.
  Each cover has at least one unit of slack. A singleton outside
  a top set cannot reach it, including singleton 6, whose signal
  would take 500 units with only 495 available.
* For $n=5$ take the four vectors $v_i=(\pm1,\pm1,\pm1)$ with
  positive sign product. Put $S$ at $(a\sum_{i\in S,\,i\ne5}v_i,h)$
  at time $t$. Here $k$ counts the elements other than 5.

| Contains 5 | $k$ | $a$ | $h$ | $t$ |
|---|---:|---:|---:|---:|
| No | 1 | 30905 | 88305 | -98586 |
| No | 2 | 402 | -19881 | 21916 |
| No | 3 | 666 | -22537 | 24740 |
| No | 4 | 0 | -97786 | 100000 |
| Yes | 0 | 0 | 87974 | -85759 |
| Yes | 1 | 460 | -16679 | 18899 |
| Yes | 2 | 402 | -19881 | 22186 |
| Yes | 3 | 666 | -22537 | 25009 |

Place each cell at its writer. Issue the operations for a subset at
intervals of $1/100$ ending at its displayed time. Integer squared
distances verify that each cover has more than $1/10$ unit of slack
and that each required miss is strict. The placement needs four
spatial coordinates. It gives 90 operations at rest.

## Checks

```
.venv/bin/python -B observation/physical-memory/compact_check.py            # a few seconds
.venv/bin/python -B observation/physical-memory/compact_check.py --full     # sizes 9 and 10, about ten minutes
```

- The loops are recomputed from the values alone, and both identities are expanded over the
  rationals.
- The 35-operation curvature program is replayed on circles, on spheres and near the flat
  hexagon. In 400 random flat placements it never runs.
- The 40-operation program is replayed at the corners of a box of side lengths that contains
  the hyperbolic ones.
- The checker computes the incidence ranks. It replays the inclusion
  programs both at rest and in motion in 3-space, on the sphere, in
  4-space and on cube networks. Both 4-space placements have integer
  certificates for all required hits and misses.
- The 40 and the 96 are replayed at rest. The checker does not test that the sphere fails. A separate
  numerical search on the sphere placed the 35 in five of eight starts. With the 40 its best slack stayed
  just below zero in all eight.
- The enumeration is a mode of `short_search.cpp`.

**A caution about searches.** The programs were shortened by a computer that deleted operations
as long as it found no flat placement. That search was fooled repeatedly. It accepted hyperbolic
tests of 29, 33 and 36 operations. All three run in flat space, the 29 even on a line. So the table lists only sizes with a proof. For positive curvature the search
also stopped at 31 operations, without a proof, and that number should not be used.

## Status

The lemma follows at once from Reshetnyak's theorem. We did not find it stated, and it may be
known. Theorem 2 is known for $d=2$. The pictures of flat spacetime
inside a static sphere and of hyperbolic space inside flat spacetime are standard.
The programs, the two identities and Theorem 3 are new as far as we know, and no person has checked them.

Open:

1. The shortest unrestricted program for any row of the table. The gap between 14 and 35 for a third dimension is wide.
2. Can a different set of comparisons beat 55 for negative curvature,
   or match it with larger timing gaps?
3. Can the first-arrival condition shorten the higher-dimensional tests as it does for
   [a line](GEOMETRY.md#eleven-operations-with-read-values-alone)?
