# The shortest tests for the shape of space

[COMPACT](COMPACT.md) brought the tests for curvature and for closed loops down to 35
operations. **Seventeen are enough for positive curvature, and so for the round sphere, and
nineteen for a closed loop.** The proof for seventeen takes four lines. From below,
**fourteen are necessary**: every outcome with thirteen operations or fewer that some metric space
allows is also possible in the plane.

[RING](RING.md) settles a different threshold. To distinguish a circle from one
with an arbitrarily short branch takes **eleven operations with final values,
twelve with read values alone**. In geodesic spaces the twelve-operation test
rules out exactly real trees and circles. Together with the 19 below and the
29 in ORDERS these twelve operations
[distinguish six spaces with three binary questions](SPACES.md).

Two other tests of twelve operations use read values alone. [One](SPACES.md#twelve-operations-for-the-four-point-condition)
works on a circle and fails on every tree. [The other](RING.md#twelve-operations-with-one-writer)
works on every branching tree and fails on a circle. Both are minimal. Through eleven, **every geodesic space other than an interval**
reproduces every possible read outcome.

| What the program tells apart, with all parts at rest | Before | Now |
|---|---:|---:|
| Some positive curvature, or none (complete, simply connected) | 35 | **17** |
| The round sphere from the plane | 35 | **17** |
| Some network from Euclidean space of every dimension | 217 | **17** |
| A closed loop, or a space of nonpositive curvature without one | 35 | **19** |
| The same if the last value on each register is observed too | | **16** |
| Smallest size not excluded, for every test that the plane fails | 11 | **14** |

The last row also applies to tests that are not in the table: 35 operations for 3-space from
the plane and [29 for the hyperbolic plane](ORDERS.md#hyperbolic-space-with-29-or-23-operations)
from Euclidean space. [ORDERS](ORDERS.md) says which tests get shorter if the last values are seen,
and [TABLE](TABLE.md) lists all sizes and open ranges.

The rules are those of [the ladder](LADDER.md) with everything at rest. A write reaches its
register after the distance between them, and a read sees the register as it was that long ago.
Only the returned values are observed unless specified otherwise. A thread sees its own pending writes.

## Seventeen operations for positive curvature

Three threads $A,B,C$ and three registers $x,y,z$. `Wx3` writes 3 to $x$ and `Rx3` reads 3.

```
A  Wy1 Wx1 Rx2 Wx3 Ry2 Rz0
B  Wz2 Rx1 Wx2 Rx3 Rz3 Ry0
C  Wz1 Wy2 Rx1 Rz2 Wz3
```

**Theorem 1.** These values cannot be returned in any CAT(0) space. They can be returned in every
Riemannian manifold that has positive sectional curvature somewhere, with all parts in an
arbitrarily small region. So a complete, simply connected manifold allows them if and only if some
tangent plane has positive curvature.

**The loops.** The values force the landing orders. Follow an effect through the threads and
registers until it comes back. The sum of the delays on the way must be negative, where a delay
counts negatively if the loop gains it ([COMPLETE](COMPLETE.md#statements)). Four loops are enough.
Write $Ax$ for the distance from $A$ to $x$, and `A1` for the first operation of $A$.

| Loop | It requires |
|---|---|
| `A1 A2 C3 C5 B5 B6` | $Ax+xC+Cz+zB<Ay+By$ |
| `A1 A2 B2 B3 A3 A4 B4 B6` | $3(Ax+xB)<Ay+By$ |
| `A5 A6 C1 C2` | $Ay+Cy<Az+Cz$ |
| `A5 A6 C4 C5 B5 B6` | $Ay+Bz+2Cz<Az+By$ |

**Lemma 1 (known).** Any four points $a,b,c,e$ of a CAT(0) space satisfy
$ac^2+be^2\le ae^2+bc^2+2\,ab\cdot ce$. In Euclidean space this is
$ac^2+be^2-ae^2-bc^2=2\,\vec{ab}\cdot\vec{ec}$.

*Proof that a CAT(0) space forbids it.* Put $a=Ay$, $b=Bz$, $p=By-Bz$ and $q=Az-Ay$.

1. In the first loop $Ax+xC+Cz\ge Az$. So $a+q<a+p$, that is $q<p$.
2. In the second loop $Ax+xB\ge AB\ge Az-Bz=a+q-b$. So $3(a+q-b)<a+b+p$, that is
   $4b+p>2a+3q$.
3. The last two loops say $Cy-Cz<q$ and $2Cz<p+q$. So $yz\le Cy+Cz<p+2q$.
4. Lemma 1 for $A,B,z,y$ and the bounds on $AB$ and $yz$ give
   $$q(2a+q)+p(2b+p)\le2\,AB\cdot yz<\tfrac23(a+b+p)(p+2q).$$

Three times the difference of the outer sides is $(p-q)(4b+p-2a-3q)$. By step 4 it is negative.
By steps 1 and 2 both factors are positive. $\square$

**The figure that just fails.** Put $y$ and $z$ at the ends of a segment of length 3 and $C$ on it
at distance 2 from $y$. Put $A,x,B$ at one small height above the points at 1, 3/2 and 2. If the
height were zero, all four loop sums would be zero. In the plane, equal heights cost nothing to
second order in the sum of the last three loops. Positive curvature shortens the row $A,x,B$
compared with the segment below it, and this decides the matter.

*Proof that positive curvature allows it.* Take a short geodesic $\gamma$ with a parallel unit
normal $E$ such that the plane of $\gamma'$ and $E$ has curvature about $K>0$. Let $\varepsilon$ be
the unit of length and $\kappa=K\varepsilon^2$. For two points over $\gamma$, at horizontal
distance $s$ and small heights $h,k$, the second variation of length gives

$$
s+\frac12\left(\frac{(h-k)^2}{s}-\frac{\kappa s}{3}(h^2+hk+k^2)\right)
$$

up to third order in the heights and an error $O(\varepsilon^3)$ in the bracket's coefficients. Let
the height be $\sqrt\eta$ and shift three parts along $\gamma$:

$$
A=1+\tfrac18\eta,\qquad B=2+\left(\tfrac58+\tfrac5{12}\kappa\right)\eta,\qquad
C=2-\left(\tfrac14+\tfrac16\kappa\right)\eta .
$$

The first loop sum becomes $-\frac34\eta$ to leading order, and the other three become
$-\frac16\kappa\eta$ each. Fix a small $\varepsilon$ and then take $\eta$ small enough. The
program has more loops than these. The check compares all of them in the order of magnitude
$1\gg\eta\gg\kappa\eta$ and finds a schedule, and it finds none with $\kappa=0$. The last claim of
the theorem follows because a complete, simply connected manifold without positive curvature is
CAT(0). $\square$

The same figure on a larger scale gives the round sphere and, through its table of distances, a
finite network that no Euclidean space of any dimension can imitate.

**No operation is wasted.** Remove any one of the 17, and the values no longer force all four
loops. This remains so if the landing orders are observed. A different program could still be shorter.

## Nineteen operations for a closed loop

```
A  Wx1 Wz4 Wy1 Ry2 Wx2 Rx3 Ry2
B  Rz1 Wz2 Ry2 Rx0 Rz3 Rz4
C  Wy2 Wy3 Wz1 Rx1 Wx3 Wz3
```

**Theorem 2.** These values cannot be returned in any CAT(0) space. They can be returned in every
space with a closed loop that contains a shortest path between any two of its points. So a finite
network whose parts may sit along its edges allows them if and only if it contains a cycle.

*Proof.* Cut the loop into eight equal parts. Put $A,B,C$ at the corners 0, 3, 5 and $x,y,z$ at the
corners 7, 1, 4. The stored schedule returns the values. A network with a cycle has such a loop,
namely a shortest cycle, and a network without one is a tree, which is CAT(0).

For the other half take nine loops. A loop requires that a slack is positive: the right side minus
the left. Every triangle inequality has a nonnegative slack, and so does Lemma 1. Then

$$
\text{(18 products of two such slacks)}+\text{(4 instances of Lemma 1)}=0
$$

identically in the 15 distances, **with every coefficient equal to 1**. Some products have two
loop slacks as their factors and are positive, a contradiction. [minimal_check.py](minimal_check.py)
lists the terms and multiplies them out. $\square$

The 17 cannot run on a bare circle. Even a very thin flat cylinder suffices, as does
every flat torus of dimension at least two. In fact [RING](RING.md) shows that **every
closed Riemannian manifold of dimension at least two** passes the 17. This is why
simple connectivity matters in Theorem 1. Among complete manifolds of dimension two or more the 17
fail exactly on the simply connected ones without positive curvature
([SPACES](SPACES.md#every-complete-space)), and the 19 run on every one that is not simply connected. For the 19, numerical searches have found
no small-patch placement on a sphere.

**If the landing orders are observed,** sixteen operations are enough. The values number the
landings on each register. In fact the last values $x=5,y=3,z=4$ [are enough](ORDERS.md#the-last-values-are-enough).

```
A  Wy3 Wz1 Rz2 Wz4 Wx4
B  Wx2 Wx5 Wy1 Rz1 Wz3
C  Wz2 Wx1 Rx2 Wx3 Ry1 Wy2
```

**Theorem 3.** This execution is impossible in every CAT(0) space and possible on every closed loop
as in Theorem 2. The proof is an identity of the same kind with 29 products, 4 instances of Lemma 1
and coefficients 1, 2 and 3.

## Fifteen operations with landing orders

The following candidate has a particularly small geometric description. The values
number the landings on each register. Here too the last values $x=4,y=3,z=4$ force everything that is used below.

```
A  Wx4 Wy1 Rz1 Wz2
B  Wy3 Wx1 Wz1
C  Rx1 Wx3 Ry1 Wz3
D  Wz4 Wx2 Ry1 Wy2
```

**Proposition.** At any given metric placement the execution is possible exactly when
all three inequalities hold.

| Loop | Inequality |
|---|---|
| A1 A2 C3 C4 D1 D2 | $Ay+Cy+Cz+Dx<Ax+Dz$ |
| A1 A2 D3 D4 B1 B2 C1 C2 | $Ay+Bx+2Cx+2Dy<Ax+By$ |
| A1 A2 D3 D4 B1 B3 A3 A4 D1 D2 | $Ay+2Az+Bz+Dx+2Dy<Ax+By+Dz$ |

Necessity follows from the displayed loops. For sufficiency the checker lists all
45 distinct simple loop sums. Exact linear arithmetic rules out any nonnegative
sum under these three conditions and the triangle inequalities.

**A circle suffices.** Around a circle of circumference ten place $A,B,C,D,x,y,z$
at $1,5,4,9,6,0,4$. All three slacks are two. For seven distinct positions use
$1,6,5,10,7,0,4$ on a circle of circumference twelve. These also give placements
on a great circle of the sphere after scaling.

Ten is the fewest equally spaced vertices that suffice, even allowing coincidences.
The checker excludes sizes three through nine by integer arithmetic. One or two
points fit on all these grids as a metric up to scaling. Moreover the smaller
of the three slacks, divided by circumference, has maximum $1/5$ over **all**
circle placements. To check the upper bound use the [cut argument](RING.md#the-17-need-only-one-point-off-the-circle).
Subtract $1/5$ from each slack on the unit circle. In each order one of
$u,v,w,u+v,3u+v+w,2u+v+2w$ is nonpositive, where $u,v,w$ are the adjusted slacks.

**Already impossible on a tree.** Project onto the segment $yx$, writing $t_P$
for the coordinate of the projection measured from $y$, and $u=xy$. The second
inequality and the triangle inequality give $Cx+Dy<u$, hence $t_D<t_C$.
On a tree

$$
Dz-Dx\le yz-u+2(t_D-t_z)_+,\qquad
Cy+Cz\ge yz+2(t_C-t_z)_+.
$$

The first bound uses the path from D via the two projections to $z$. For the
second, if $t_C>t_z$, the path from C to $z$ goes through both projections.
Since $Ax-Ay\le u$, the first loop is impossible.

**Every pair fits in the plane.** In the following table a pair of digits
gives Cartesian coordinates. Each row makes the indicated inequality false
and both others true. Thus all three matter to the planar question.

| Omit | A | B | C | D | x | y | z |
|---|---|---|---|---|---|---|---|
| First | 11 | 01 | 00 | 10 | 00 | 10 | 01 |
| Second | 00 | 00 | 00 | 20 | 20 | 10 | 00 |
| Third | 02 | 20 | 11 | 01 | 20 | 02 | 21 |

**The plane is equivalent to every higher Euclidean dimension for this
candidate.** Fix a plane containing $x,y,z$. Project C orthogonally onto
it, decreasing or preserving all its distances. For A, hold $Ay,Az$
fixed and maximize $Ax$. Rotate A around the line $yz$ into the plane
on the side away from $x$. This can only help. Do the same for B around
$xz$ to increase $By$, and for D around $xy$ to increase $Dz$. In each
case the increased distance occurs only on the right. Coincident registers
are impossible by the inequalities. Collinearity poses no problem.

More generally, with three registers, if each thread has even **one**
distance that occurs on only one side of the reduced system, the system
cannot separate three-dimensional Euclidean space from the plane. Keep
the other two distances and take the favourable planar extreme. If the
two fixed registers coincide, rotate about their common point instead.

**A four-parameter formulation.** Normalize $yz=1$. Choose $xy,xz,Az,Dy$,
with the first two lengths completing the register triangle. Compute

$$
a=\max_{A\text{ at the chosen distance from }z}(Ax-Ay),\qquad
g=\max_{D\text{ at the chosen distance from }y}(Dz-Dx).
$$

Both maxima help every inequality, and each is a search on one circle.
Require $a+g>1$ and let $r$ be the distance from $x$ to the filled ellipse
$Cy+Cz\le a+g$. Its interior is dense in it, so one can use the infimum
$r$ in the remaining strict bounds. Put $U=2(r+Dy)-a$ and
$V=2(Az+Dy)-a-g$. Feasibility is now exactly

$$
\big\|t(x-y)+(1-t)(z-y)\big\| > tU+(1-t)V
\qquad (0\le t\le 1).
$$

Indeed the two remaining requirements are $By-Bx>U$ and $By-Bz>V$.
For any B both differences are bounded above by the projections of
$x-y,z-y$ on the unit direction from $y$ to B. Conversely both approach
those projections together as B recedes along that ray. A vector in the
closed unit disk giving both strict bounds suffices too. One can choose
a unit vector by moving in a direction with both projections nonnegative.
Separating the image of the disk from the open quadrant above $(U,V)$
gives precisely the displayed test, since a separating normal must have
nonnegative components and can be scaled to $(t,1-t)$. For fixed parameters
one only needs a quadratic check where the right side is nonnegative.

The remaining question is whether the plane can satisfy these three inequalities.
The ring placement alone does not improve the bound of 16 in Theorem 3.

## The least apparatus

**Theorem 4.** Let a finite set of threads and registers at rest return values that no placement in
the plane allows, though some distances with the triangle inequality do. Then at least three
threads have two or more operations, at least three registers are used, and at least eight
different thread-register pairs occur. Three threads and three registers are enough.

*Proof.* Draw a graph with an edge for each pair that occurs, leaving out threads with one
operation. Suppose it has no $K_4$ minor. Then it can be built up from single edges by gluing along
edges and points, after adding some edges between its points (it is a partial 2-tree). Give each
added edge the length of the shortest path. Triangles with these lengths exist in the plane and
can be glued one after another, so all distances of the graph are realized. A thread with one
operation can sit next to its register, where it can act at any time.

With two threads or two registers there is no $K_4$ minor. A graph with one contains a subdivided
$K_4$. Every edge joins a thread and a register, so at most four of the six edges of $K_4$ can stay
undivided. The other two become at least two edges each, which makes $4+2\cdot2=8$. The programs with
17, 19 and 16 operations use three threads and three registers. $\square$

[Belk and Connelly](https://link.springer.com/article/10.1007/s00454-006-1284-5) proved that the
graphs whose Euclidean realizations always fit in the plane are exactly those without a $K_4$
minor. We use the easy direction, for arbitrary metrics.

## The lower bound

**Theorem 5.** Let everything be at rest with symmetric delays. Every execution with at most thirteen
operations that some metric space allows is possible in the Euclidean plane, landing orders included.

So none of the tests in the table can have fewer than 14 operations. Leaving a line is easier and
takes nine. The proof is a computer search. It is only feasible after some reductions.

### What a smallest counterexample looks like

Let an execution be possible in some metric space and not in the plane, with as few operations as
possible. Its loops decide everything. If some part can be left out or placed for free, then a
smaller execution would already be a counterexample.

* **Every operation matters.** An operation on no loop can be deleted
  ([SHORT](SHORT.md#what-needs-enumeration)). So the first operation of a thread comes after
  something at its register, and the last comes before something.
* **Two in a row.** Let a thread use one register twice in a row. If both operations are writes
  that land one right after the other, or both read the same version, or the second reads what the
  first wrote, then one of them adds no loop condition.
* **Used by one.** A register used by a single thread can sit at that thread. A thread that uses a
  single register can sit at that register.
* **Far away.** A thread with just two operations, a write and then a read, can be put very far
  away. It enters each of its loops by the write and leaves by the read, and gains both delays. The
  same holds for a register that is just read by one thread and then written by another.
* **Helpers.** A thread with one operation only writes, because a lone read can sit at its register.
  Such a write matters in two ways only. Some thread writes right before it, and later reads it,
  which takes a round trip. Or a read of the version before it comes before another thread's read
  of it.
* **Shape.** The graph of Theorem 4 has a $K_4$ minor.

### The search

[minimal_search.cpp](minimal_search.cpp) lists all executions of a given size with these properties,
up to renaming. For each it finds a placement in the plane or proves that no metric space allows the
execution. A placement is accepted only if every loop sum is negative by a margin far above the
rounding error. An impossibility is a nonnegative combination of loop sums and
triangle inequalities. It is found in floating point, rounded to integers and checked exactly.

| Operations | Layouts of thread-register pairs | Executions looked at | Counterexamples |
|---:|---:|---:|---:|
| 8 | 21 | 1,257 | 0 |
| 9 | 398 | 47,077 | 0 |
| 10 | 5,091 | 1,283,116 | 0 |
| 11 | 56,222 | 33,255,725 | 0 |
| 12 | 589,866 | 871,116,175 | 0 |
| 13 | 6,074,852 | 23,255,495,479 | 0 |

The count leaves out executions in which two registers already contradict each other.

**A test of the reductions.** With the line in place of the plane the same program finds nothing up
to eight operations and 17 obstructions at nine, the known threshold
([GEOMETRY](GEOMETRY.md#why-the-line-first-fails-at-nine-operations)). A smallest obstruction
survives every reduction. So without them the program must find the same 17 among 910 million
executions, and it does.

## What is new and what is not

Lemma 1 is the quadrilateral inequality of Reshetnyak and of Berg and Nikolaev, who showed that it
characterizes CAT(0) spaces among geodesic spaces. For distances alone much more is known.
[Toyoda](https://arxiv.org/abs/1907.09074) proved that five points fit into some CAT(0) space
exactly when every four of them satisfy the inequalities of this kind.
[Six points can break further inequalities](https://arxiv.org/abs/2411.13877), and all of them are
quadratic by a theorem of Andoni, Naor and Neiman. Our programs have six parts, but they see
only certain sums of distances and never a single one. We know of no earlier work on the least
number of reads and writes that reveals curvature. The programs came from a random search, and the
short identities from linear programming.

## Checks

[minimal_check.py](minimal_check.py) derives the landing orders from the values, checks that the
loops are forced, verifies the three proofs in exact arithmetic and replays the programs on the
sphere and on rings. It also checks the three inequalities for fifteen and the results in
[RING](RING.md) and [SPACES](SPACES.md#why-eleven-operations-cannot-separate-a-circle-from-all-trees).
It runs the searches up to ten operations. With `--full` it adds eleven
operations, including the line search with read values alone, and the test without the reductions. The check does not repeat sizes twelve and thirteen.
They take under an hour and about ten hours of processor time with `minimal_search 12` and
`minimal_search 13`. No person has read the proofs.

## Not settled

* **The minimum.** With values alone it is between 14 and 17 for positive curvature and for the
  sphere, and between 14 and 19 for a loop. With last values or landing orders it is between 14 and 16
  for a loop or a sphere. The search grows about 27-fold with each operation, so size 14 would take
  some 270 hours of processor time. It would raise the lower bound of [every open pair](TABLE.md) at once.
* **Fifteen operations** with landing orders may be enough. The [three inequalities](#fifteen-operations-with-landing-orders)
  have resisted numerical searches for a planar placement. No impossibility proof is known here.
* **Sixteen with values alone.** Random searches with three or four threads and three registers find
  17 within minutes. None has found 16, in about 4,600 runs with three threads and 2,700 with four.
  Deleting operations from 143 of the programs found gave none below 17, and none below 19 for a
  loop. These are numerical tests and not proofs.
* **A third dimension and negative curvature.** The programs above fail in every CAT(0) space, which
  includes 3-space and the hyperbolic plane. So they do not help there.
