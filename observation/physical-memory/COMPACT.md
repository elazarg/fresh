# How small can the geometric tests be?

[SHORT.md](SHORT.md) finds the shortest programs for motion and a horizon. The programs that
test the *shape* of space were much longer, and nobody had tried to shorten them. Most of them
shrink a lot. None is known to be the shortest.

| What the program tells apart | Before | Now | Status |
|---|---:|---:|---|
| Some positive curvature, or none (complete, simply connected) | 164 | **35** | proved both ways |
| A closed loop, or a space of nonpositive curvature without one | 96 | **35** | the same program |
| 3-space from the plane | 55 | **35**, or 34 with moving threads | proved, the plane fails even with motion |
| The round sphere from the plane | 98 | **35**, or 34 with moving threads | the same program |
| 3-space from the plane, everything at rest | 180 | **35** | the same program |
| 4-space from 3-space | | 100 | proved, 3-space fails even with motion |
| The hyperbolic plane from Euclidean space of any dimension | 45 | **40** | proved |
| A network from Euclidean space of any dimension | 242 | **206** with moving threads, 217 at rest | rests on Meyer's theorem |
| Some negative curvature, or none | 171 | 171 | no progress |

From below: with everything at rest and symmetric delays, **no program of ten operations or
fewer can do any of this**. Every outcome of that size that some metric space allows is also
allowed in the plane.

The rules are those of [the ladder](LADDER.md). Only the returned values are observed. In the
35- and 40-operation curvature programs the writes to a register carry different values, up to
six and twelve of them. The older curvature programs used bits. The other programs in the table
write each register once, so bits suffice.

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

[MINIMAL](MINIMAL.md) has a later test with 19 operations and a shorter proof, and 17 for the round sphere.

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
on the sphere run it. For all four at rest the search found no placement.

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
program of 100 operations that runs at rest in 4-space.

**All Euclidean spaces at once.** Six elements fail in every dimension
([Meyer 2026](https://arxiv.org/abs/2610.02329)), which was the basis of the 242-operation
program in [GEOMETRY.md](GEOMETRY.md#a-network-execution-impossible-in-every-euclidean-dimension).
There too, one thread can serve a whole chain of subsets and skip one read per step. The sizes
from two to five are covered by 20 chains, which saves 36 reads. Each thread moves along its chain on
the cube network. At rest a computer search found chains that save 25 reads.

## The hyperbolic plane with 40 operations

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
least three registers. With everything at rest, the shortest test for positive curvature or for a third dimension thus has
between 11 and 35 operations. For the hyperbolic plane it is between 11 and 40.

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
- The inclusion programs are replayed at rest in 3-space, on the sphere and in 4-space, and with
  moving threads in 3-space, on the sphere and on the cube network.
- The enumeration is a mode of `short_search.cpp`.

**A caution about searches.** The programs were shortened by a computer that deleted operations
as long as it found no flat placement. That search was fooled repeatedly. It accepted hyperbolic
tests of 29, 33 and 36 operations. All three run in flat space, the 29 even on a line. So the table lists only sizes with a proof. For positive curvature the search
also stopped at 31 operations, without a proof, and that number should not be used.

## Status

The lemma follows at once from Reshetnyak's theorem. We did not find it stated, and it may be
known. Theorem 2 is known for $d=2$. The programs, the two identities and Theorem 3 are new as
far as we know, and no person has checked them.

Open:

1. The shortest program for any row of the table. The gap between 11 and 35 is wide.
2. A shorter program for negative curvature. It needs a figure in the plane with small whole
   ratios for which negative curvature, and not positive, makes the critical loops negative. The
   star of three threads around a centre needs three conditions, and the best whole numbers we
   found for it are those of the 171-operation program.
3. Whether the 34-operation program can run at rest in 3-space or on the sphere.
