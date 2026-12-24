# The shortest tests for the shape of space

[COMPACT](COMPACT.md) brought the tests for curvature and for closed loops down to 35
operations. **Nineteen are enough for positive curvature, seventeen to tell a round sphere from the
plane, and twenty for a closed loop.** The proof for nineteen takes four lines. From below,
**thirteen are necessary**: every outcome with twelve operations or fewer that some metric space
allows is also possible in the plane.

| What the program tells apart, with all parts at rest | Before | Now |
|---|---:|---:|
| Some positive curvature, or none (complete, simply connected) | 35 | **19** |
| The round sphere from the plane | 35 | **17** |
| Some network from Euclidean space of every dimension | 217 | **17** |
| A closed loop, or a space of nonpositive curvature without one | 35 | **20** |
| The same if the landing orders are observed too | | **16** |
| Smallest size not excluded, for every test that the plane fails | 11 | **13** |

The last row also applies to the tests that did not get shorter: 35 operations for 3-space from
the plane and 40 for the hyperbolic plane from Euclidean space.

The rules are those of [the ladder](LADDER.md) with everything at rest. A write reaches its
register after the distance between them, and a read sees the register as it was that long ago.
Only the returned values are observed. A thread sees its own pending writes.

## Nineteen operations for positive curvature

Three threads $A,B,C$ and three registers $x,y,z$. `Wx3` writes 3 to $x$ and `Rx3` reads 3.

```
A  Wy1 Wx1 Rx2 Wx3 Ry2 Wy3 Rz0
B  Wz2 Rx1 Wx2 Rx3 Rz3 Ry0
C  Wz1 Rx0 Wy2 Rx1 Rz2 Wz3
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
| `A1 A2 C4 C6 B5 B6` | $Ax+xC+Cz+zB<Ay+By$ |
| `A1 A2 B2 B3 A3 A4 B4 B6` | $3(Ax+xB)<Ay+By$ |
| `A5 A7 C1 C3` | $Ay+Cy<Az+Cz$ |
| `A5 A7 C5 C6 B5 B6` | $Ay+Bz+2Cz<Az+By$ |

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

## Seventeen operations for the round sphere

```
A  Rz1 Wz2 Ry2 Rz3 Rx1
B  Rz2 Wz3 Rx3 Ry0
C  Wy1 Wx1 Wx2 Wz1
D  Rz1 Rx1 Wx3 Wy2
```

**Theorem 2.** These values cannot be returned in any CAT(0) space. They can be returned on the
round sphere and in some finite network.

*Proof.* For the sphere, [minimal_check.py](minimal_check.py) stores the coordinates of the seven parts and
replays the schedule. The twelve thread-register distances of that figure are also the lengths of a
network, so the network allows the values too.

For the other half take ten loops, forced in all four landing orders that agree with the values. A
loop requires that a slack is positive: the right side minus the left. A triangle inequality has a
nonnegative slack. Two more facts are needed. One is Lemma 1. The other is Ptolemy's inequality
$ac\cdot be\le ab\cdot ce+bc\cdot ea$. It holds in every CAT(0) space, because a closed quadrilateral
there has a plane one with the same sides and diagonals at least as long. Then

$$
\text{(52 products of two such slacks)}+\text{(2 instances of Lemma 1)}+2\,\text{(2 of Ptolemy)}=0
$$

identically in the distances, with integer coefficients from 1 to 4 on the products. Some products
have two loop slacks and are positive, a contradiction. $\square$

No single operation can be removed from this program, as far as a numerical test of all 23 smaller
programs can tell. It does not replace the nineteen, because the parts have to spread over much of
the sphere. A numerical search found no placement in a cap of radius 0.8 and none on a ring.

## Twenty operations for a closed loop

```
A  Wx1 Wz5 Wy1 Ry2 Wx2 Rx3 Ry2
B  Rz1 Wz3 Ry2 Rx0 Rz4 Rz5
C  Wy2 Wy3 Wz1 Rx1 Wz2 Wx3 Wz4
```

**Theorem 3.** These values cannot be returned in any CAT(0) space. They can be returned in every
space with a closed loop that contains a shortest path between any two of its points. So a finite
network whose parts may sit along its edges allows them if and only if it contains a cycle.

*Proof.* Cut the loop into eight equal parts. Put $A,B,C$ at the corners 0, 3, 5 and $x,y,z$ at the
corners 7, 1, 4. The stored schedule returns the values. A network with a cycle has such a loop,
namely a shortest cycle, and a network without one is a tree, which is CAT(0).

For the other half take eight loops and Lemma 1. As in Theorem 2,

$$
\text{(13 products of two such slacks)}+\text{(4 instances of Lemma 1)}=0
$$

identically in the 15 distances, **with every coefficient equal to 1**. Some products have two
loop slacks as their factors and are positive, a contradiction. [minimal_check.py](minimal_check.py)
lists the terms and multiplies them out. $\square$

The nineteen operations above are not known to work on a loop. They sense curvature, the
twenty sense going around. Positive curvature is not detected by the twenty if the parts stay
close together, as far as numerical search can tell.

**If the landing orders are observed,** sixteen operations are enough. The values number the
landings on each register.

```
A  Wy3 Wz1 Rz2 Wz4 Wx4
B  Wx2 Wx5 Wy1 Rz1 Wz3
C  Wz2 Wx1 Rx2 Wx3 Ry1 Wy2
```

**Theorem 4.** This execution is impossible in every CAT(0) space and possible on every closed loop
as in Theorem 3. The proof is an identity of the same kind with 29 products, 4 instances of Lemma 1
and coefficients 1, 2 and 3.

## The least apparatus

**Theorem 5.** Let a finite set of threads and registers at rest return values that no placement in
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
19, 20 and 16 operations use three threads and three registers. $\square$

[Belk and Connelly](https://link.springer.com/article/10.1007/s00454-006-1284-5) proved that the
graphs whose Euclidean realizations always fit in the plane are exactly those without a $K_4$
minor. We use the easy direction, for arbitrary metrics.

## The lower bound

**Theorem 6.** Let everything be at rest with symmetric delays. Every execution with at most twelve
operations that some metric space allows is possible in the Euclidean plane, landing orders included.

So none of the tests in the table can have fewer than 13 operations. Leaving a line is easier and
takes nine. The proof is a computer
search. It is only feasible after some reductions.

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
* **Shape.** The graph of Theorem 5 has a $K_4$ minor.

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
loops are forced, verifies the four proofs in exact arithmetic and replays the programs on the
sphere and on rings. It runs the search up to ten operations. With `--full` it adds eleven
operations and the test without the reductions. Size twelve takes under an hour of processor time
with `minimal_search 12`, and the check does not repeat it. No person has read the proofs.

## Not settled

* **The minimum.** With values alone it is between 13 and 19 for positive curvature, 17 for the
  sphere and 20 for a loop. With landing orders it is between 13 and 16.
* **Fifteen operations** with landing orders may be enough. The following execution runs on the
  sphere, and no placement in the plane was found in many thousands of attempts, but there is no
  proof that none exists.
  ```
  A  Wx4 Wy1 Rz1 Wz2
  B  Wy3 Wx1 Wz1
  C  Rx1 Wx3 Ry1 Wz3
  D  Wz4 Wx2 Ry1 Wy2
  ```
* **Does positive curvature need more than the sphere?** Seventeen operations detect the sphere, and
  only the nineteen are known to work in small patches.
* **A third dimension and negative curvature.** The programs above fail in every CAT(0) space, which
  includes 3-space and the hyperbolic plane. So they do not help there.
