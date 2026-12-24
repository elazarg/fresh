# Five programs, six spaces

With all parts at rest, five short programs tell a line, a tree, a circle, flat space, a sphere
and the hyperbolic plane apart. An entry says whether some placement and timing gives the
specified outcome.

| Program | Line | Tree with a branch | Circle | Flat, dimension 2 or more | Sphere | Hyperbolic |
|---|---|---|---|---|---|---|
| [Nine writes](DIMENSION.md) | no | no | yes | yes | yes | yes |
| [11 operations](RING.md#eleven-operations) | no | yes | no | yes | yes | yes |
| [19 operations](MINIMAL.md#nineteen-operations-for-a-closed-loop) | no | no | yes | no | yes | no |
| [17 operations](MINIMAL.md#seventeen-operations-for-positive-curvature) | no | no | no | no | yes | no |
| [55 operations](BEND.md) | no | yes | no | no | no | yes |

No two columns agree. The nine writes and the 11 operations observe final values too. The
sphere and the hyperbolic space may have any dimension from two up.

**On finite networks the five ask only two questions.** Let the parts sit anywhere along the
edges of a connected network.

| Question | Programs that run exactly then |
|---|---|
| Is there a cycle? | nine writes, 19 |
| Is there a point with three directions? | 11, 55 |
| Both? | 17 |

[RING](RING.md) has this for the 11, 17 and 19. The nine writes and the 55 are added here.

## Every complete space

The table lists examples. For two of the programs the answer is known for every space without edges
or missing points. The spaces may be closed or infinite, and may have any curvature.

**Theorem.** Let $M$ be a connected, complete Riemannian manifold without boundary.

1. If some loop in $M$ cannot be shrunk to a point, the 19 are possible.
2. Let $M$ have dimension two or more. The 17 are **impossible exactly when** $M$ is simply connected
   and has no positive sectional curvature.

A closed manifold of dimension two or more is never of the kind in part 2. So it always allows
the 17, as [RING](RING.md#the-17-need-only-one-point-off-the-circle) shows directly.
[BEND](BEND.md) proves that the 55 are possible exactly when some sectional curvature is negative.
Together:

**Corollary.** The 17 and the 55 are both impossible in Euclidean space of every dimension and on a
circle, and in no other complete space.

| Space | 17 | 55 |
|---|---|---|
| Euclidean | no | no |
| Hyperbolic | no | yes |
| Sphere | yes | no |
| Flat torus | yes | no |
| Closed surface with two or more holes | yes | yes |

Earlier versions of this statement assumed that $M$ is simply connected. With three more programs one can
name a single space. Among complete spaces, **Euclidean 3-space is the only one** where the 17 and
the 55 are impossible, the 11 are possible (no line and no circle), the
[35 for a third dimension](COMPACT.md) are possible, and the 90 for a fourth are impossible.

*Proof.* Let $\ell(p)$ be the length of the shortest loop through $p$ that cannot be shrunk. It is
positive, and $|\ell(p)-\ell(q)|\le2\,d(p,q)$.

**A place where the loop is almost shortest.** For every $\varepsilon>0$ there is a $p$ with
$\ell(q)\ge(1-\varepsilon)\ell(p)$ for all $q$ within $3\ell(p)$. Otherwise we could step from any
point to a better one again and again. The loops shrink geometrically, so the steps have a finite
total length and converge. At the limit $\ell$ would be zero.

**It is almost a circle.** Take the shortest loop $c$ through such a $p$ and scale its length to 8. Let
two points on $c$ divide it into arcs $a\le b$. A path of length $s$ between them forms a loop
with each arc. Not both can be shrunk, since $c$ cannot. So $s+b\ge8-8\varepsilon$, that is
$s\ge a-8\varepsilon$. As $\varepsilon\to0$, all distances on $c$ tend to those on a circle. The 19
run on a circle with room to spare. This proves 1.

**Part 2.** If $M$ is simply connected without positive curvature, it is CAT(0) and the 17 fail. If it
has positive curvature somewhere, they run in a small patch
([MINIMAL](MINIMAL.md#seventeen-operations-for-positive-curvature)). In the remaining case there is no
positive curvature, but there is a loop that cannot be shrunk. Take the loops $c$ for
$\varepsilon\to0$. Use the places $A,B,C,x,y,z=0,2,5,0,6,4$ from RING, with $p$ at 1. On a circle all
loop sums hold weakly. In the tight ones $y$ occurs only on the right. So it is enough to move $y$ a
little farther from $A$, $B$ and $C$ at once.

A path from $y$ to $A$ or $C$ that is not a deformation of the short arc has length at least about 6.
From $y$ to $B$ both arcs have length 4, and any path that is a deformation of neither has length at
least $4-8\varepsilon$.

* *Such third paths to $B$ have lengths tending to 4, for some sequence $\varepsilon\to0$.* Then three
  paths join $y$ and $B$, and any two form a loop that cannot be shrunk, of length tending to 8.
  By the argument above the distances on all three tend to those in a graph with **three edges of length 4
  between two points**. The 17 run there with room to spare. Measure along each edge from the first
  point. Put $A$ and $x$ at $\frac32$ on one edge, $y$ at $\frac72$ on another, and $B,z,C$ at
  $\frac12,\frac52,\frac72$ on the third.
* *Otherwise* they are all longer than $4+3h$ for some $h>0$ that we may take as small as we like. Move
  $y$ by $h$ at a right angle to $c$. Lift to the universal cover. The straight path to a lifted $A$,
  $B$ or $C$ that deforms to an arc of $c$ starts at nearly a right angle to the move. For the arc
  through the corner at $p$ this is so because its length is within $8\varepsilon$ of the distance,
  which leaves a thin triangle. Without positive curvature, a distance $d$ then grows at least to
  about $\sqrt{d^2+h^2}$. Every other path stays longer than $4+2h$. So all three distances grow by a
  fixed amount and by at most $h$, and for small $\varepsilon$ all loop sums are strict. $\square$

A cusp shows why "almost shortest" is needed. In a hyperbolic cusp the loops get shorter
for ever, and there is no shortest one. The program runs there too.

The three equal paths are not an oddity of the proof. In the graph with three equal edges one cannot
start from a shortest cycle and move $y$ off it. The new edge leads to the opposite point just as fast.

## Nine writes on a tree

```
A  Wx1 Wy1 Wz1
B  Wy2 Wz2 Wx2
C  Wz3 Wx3 Wy3

Final x = 1, y = 2, z = 3
```

**Claim.** This outcome is impossible at rest in every tree, also with arbitrary edge lengths
or infinitely many branches. In a network with a cycle it is possible.

[DIMENSION](DIMENSION.md#every-pair-seen-first) has the matching fact for readers. On a tree at
most two of any number of writes can each be the last to arrive somewhere.

*Proof.* The final values force five loops, in every landing order that agrees with them.

| Loop | Inequality |
|---|---|
| B1 B3 A1 A2 | $Ay+Bx<Ax+By$ |
| C1 C3 B1 B2 | $Bz+Cy<By+Cz$ |
| A1 A3 C1 C2 | $Az+Cx<Ax+Cz$ |
| C1 C2 A1 A2 B1 B2 | $Ay+Bz+Cx<Ax+By+Cz$ |
| B1 B3 A1 A3 C1 C3 | $Az+Bx+Cy<Ax+By+Cz$ |

The threads span a tripod, perhaps a degenerate one, with centre $m$. A register hangs off some
point of it, at a depth $s\ge0$ along the leg of one thread, measured from $m$. Its distance to
that thread is shorter by $2s$ than if it hung off $m$, as far from the other two threads as now. Every loop here has the same registers and
the same threads on both sides. So it compares only these savings. Write $X_A$ for the saving
of $x$ if it is on A's leg, and 0 otherwise. The inequalities become

$$
X_B+Y_A>X_A+Y_B,\quad Y_C+Z_B>Y_B+Z_C,\quad Z_A+X_C>Z_C+X_A,
$$
$$
X_C+Y_A+Z_B>S,\qquad X_B+Y_C+Z_A>S,\qquad S=X_A+Y_B+Z_C .
$$

By the fourth, one of $X_C,Y_A,Z_B$ is positive. The program is symmetric under
$A\to B\to C$, $x\to y\to z$, so take $X_C>0$. Then $x$ is on C's leg and $X_A=X_B=0$. The first
inequality gives $Y_A>0$, so $Y_B=Y_C=0$. The second then gives $Z_B>0$, so $Z_A=0$. The fifth
now says $0>0$. $\square$

On a cycle use six equally spaced points of a shortest one, with $A,B,C$ at 0, 2, 4 and
$x,y,z$ at the opposite points 3, 5, 1.

## The 55 operations on a branch

BEND proves that its values force $AB>3a$, $2BC>3b$ and $2CA>3c$ for the distances $a,b,c$ of
the threads to one register O, and that a flat placement cannot satisfy them.

**On a line or a circle** they fail as well. Give each thread its signed distance from O along the
shorter way. The distance between two threads is at most the difference of these numbers, so
the flat bound applies.

**On a branch** they hold. Take a line through O with B at distance $4-e$ on one side and C at
$2-e/4$ on the other. At distance $1-e$ from O towards B attach a twig of length $e$, and put
A at its end. Then $a=1$ and

$$
AB-3a=e,\qquad BC-\tfrac32b=\tfrac e4,\qquad CA-\tfrac32c=\tfrac e8 .
$$

These are BEND's radii with $x=3e/2$, and its order of operations works without change. The
figure can be shrunk to fit any point with three directions. In a network such a point has a
neighbourhood that is a star with shortest paths inside it.

This fits the picture of a tree as an extreme case of negative curvature. A single branch point
passes.

## The other entries

* Small pieces of a sphere and of the hyperbolic plane come as close to flat ones as we like. So the
  nine writes and the 11 operations run there.
* The 19 and 17 fail in every CAT(0) space, which covers lines, trees, flat and hyperbolic space.
  The 17 fail on a circle by an [exact check](RING.md#the-17-need-only-one-point-off-the-circle).
  A great circle of the sphere carries the 19.
* The 55 fail in every complete space of nonnegative curvature, which covers the sphere.

"At rest" matters. The curvature tests fix the parts relative to one another, and
[OPTICAL](OPTICAL.md) says which observers count as that.

## Check

    .venv/bin/python -B observation/physical-memory/spaces_check.py

It replays the 17 on three equal edges in exact arithmetic, and in a hyperbolic cusp. It derives the five loops for all landing orders, goes through the 27 ways to hang three registers
on a tripod, and replays the nine writes on a circle and the 55 operations on twigs down to
length $10^{-6}$ in exact arithmetic. No person has read the proofs.
