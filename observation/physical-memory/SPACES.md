# Five programs, six spaces

With all parts at rest, five short programs tell a line, a tree, a circle, flat space, a sphere
and the hyperbolic plane apart. An entry says whether some placement and timing gives the
specified outcome.

| Program | Line | Tree with a branch | Circle | Flat, dimension 2 or more | Sphere | Hyperbolic |
|---|---|---|---|---|---|---|
| [Nine writes](DIMENSION.md) | no | no | yes | yes | yes | yes |
| [11 operations](RING.md#eleven-operations) | no | yes | no | yes | yes | yes |
| [20 operations](MINIMAL.md#twenty-operations-for-a-closed-loop) | no | no | yes | no | yes | no |
| [19 operations](MINIMAL.md#nineteen-operations-for-positive-curvature) | no | no | no | no | yes | no |
| [55 operations](BEND.md) | no | yes | no | no | no | yes |

No two columns agree. The nine writes and the 11 operations observe final values too. The
sphere and the hyperbolic space may have any dimension from two up.

**On finite networks the five ask only two questions.** Let the parts sit anywhere along the
edges of a connected network.

| Question | Programs that run exactly then |
|---|---|
| Is there a cycle? | nine writes, 20 |
| Is there a point with three directions? | 11, 55 |
| Both? | 19, and the 17 of [MINIMAL](MINIMAL.md#seventeen-operations-for-the-round-sphere) |

[RING](RING.md) has this for the 11, 17, 19 and 20. The nine writes and the 55 are added here.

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
* The 20 and 19 fail in every CAT(0) space, which covers lines, trees, flat and hyperbolic space.
  The 19 fail on a circle by an [exact check](RING.md#the-17-and-the-19-need-only-one-point-off-the-circle).
  A great circle of the sphere carries the 20.
* The 55 fail in every complete space of nonnegative curvature, which covers the sphere.

"At rest" matters. The curvature tests fix the parts relative to one another, and
[OPTICAL](OPTICAL.md) says which observers count as that.

## Check

    .venv/bin/python -B observation/physical-memory/spaces_check.py

It derives the five loops for all landing orders, goes through the 27 ways to hang three registers
on a tripod, and replays the nine writes on a circle and the 55 operations on twigs down to
length $10^{-6}$ in exact arithmetic. No person has read the proofs.
