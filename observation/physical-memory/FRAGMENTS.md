# What do the fragments of an explosion show?

**Their speeds, once there are enough of them.** Bodies that fly apart from one event
are as good as at rest. On the clocks $\log\tau$ a signal between two of them always
takes the same time, their rapidity. The rapidities are the distances of the space of
velocities, which is a hyperbolic space. So the possible outcomes fix the table of
rapidities up to one common factor and nothing else. In a curved space a common factor
is not free.

- **Three fragments show no speed.** Their rapidities times any factor are again the
  rapidities of three fragments. On a line of space no number of fragments shows one.
- **Unless something is known about them.** Let it be known that two fragments leave
  a third at right angles with equal speeds. Then one program of 24 operations is
  possible exactly when that speed is above 0.72486 of the signal speed, and one of
  26 operations exactly when it is below.
- **Enough fragments need no such knowledge.** With $d+2$ fragments in $d$ dimensions
  of space the factor is a zero of a finite sum of exponentials, so finitely many
  speeds fit. Four fragments in a plane allow at most two factors. Two do happen:
  there are explosions of four fragments in a plane where one has every rapidity
  twice that of the other. No program tells them apart.
- The geometry is old. What is new here is what it says about programs.

This answers, for bodies that leave one event, the question of
[PASSES](PASSES.md#not-settled) about free flight in space. On a line the triples
through one event were the exception that shows no speed. In space they stop being
one.

## Setting

Space has $d\ge1$ dimensions, spacetime is flat and the signal speed is 1. A
**fragment** is a body in free flight that begins at an event $O$, the same for all.
There are $n$ fragments with different velocities. Threads and bits ride on fragments,
and several may ride on one. Programs and outcomes are those of
[COMPLETE](COMPLETE.md#setting). No time is recorded. An outcome is possible if some
choice of fragments for the threads and bits, and some choice of moments, gives it.

The **rapidity** $\rho_{ij}$ of two fragments is the number with
$\tanh\rho_{ij}$ equal to their relative speed. In any frame
$\cosh\rho_{ij}=\gamma_i\gamma_j(1-v_i\cdot v_j)$. The velocities are the points of a
hyperbolic space of dimension $d$ and curvature $-1$, and the rapidity is its
distance.

A factor $\lambda>0$ is **allowed** for a family if the numbers $\lambda\rho_{ij}$ are
the rapidities of some family of fragments in the same $d$ dimensions.

## Statements

**Lemma 1 (as good as at rest).** Let fragment $i$ send a signal when its clock shows
the time $\tau$ since $O$. It reaches fragment $j$ when the clock of $j$ shows
$e^{\rho_{ij}}\tau$. So on the clocks $s=\log\tau$ the delay from $i$ to $j$ is
$\rho_{ij}$ at all times, and the fragments are parts at rest in the space of
velocities.

**Theorem 2 (what the outcomes fix).** Two families of fragments have the same
possible outcomes exactly when, for some matching of the fragments, the rapidities of
one are those of the other times a common factor.

So the families that no program tells from a given one are those of its allowed
factors.

**Theorem 3 (which factors are allowed).**

1. $\lambda$ is allowed exactly when the matrix of the numbers
   $\cosh(\lambda\rho_{ij})$ has one positive eigenvalue and at most $d$ negative
   ones.
2. *Few fragments.* Every factor is allowed for fragments on one line of space, and
   for any three fragments. For $n\le d+1$ fragments whose matrix of
   $\cosh\rho_{ij}$ is invertible, every factor near 1 is allowed.
3. *Many fragments.* Let $n\ge d+2$. Every allowed factor is a common zero of
   finitely many sums $\sum_k a_ke^{b_k\lambda}$, the minors of order $d+2$ of the
   matrix. If one of the sums is not zero for all $\lambda$, finitely many factors
   are allowed. For $d\ge2$ this is so for all families outside a set of measure
   zero.
4. *A plane.* Four fragments in a plane, not on a line of velocities, allow at most
   two factors (Wald 1936). There are families of four that allow the factors 1
   and 2.

**Proposition 4 (a threshold).** Two fragments leave a third at right angles, as the
third sees it, both with speed $v$. Let $\gamma=1/\sqrt{1-v^2}$. One program of 24
operations on three threads is possible exactly when $2(\gamma+1)(\gamma-1)^2>1$,
that is $v>0.72486$. One of 26 operations is possible exactly when
$2(\gamma+1)(\gamma-1)^2<1$.

**Proposition 5 (bodies that were there before).** Let the bodies exist before $O$ as
well, flying together and then apart. Theorem 2 holds for them unchanged.

## Examples

- **The two programs.** Thread 1 is the fragment in the middle. All reads return 1.

  ```
  thread 0: a := 1; b := 1; read c; d := 1; e := 1; f := 0; read g; h := 1; read i; j := 0; read j; read f
  thread 1: read b; c := 1; read d; g := 1; read h; i := 1
  thread 2: f := 1; a := 0; j := 1; e := 0; read e; read a
  ```

  This one is possible exactly above the threshold. The next is possible exactly
  below it.

  ```
  thread 0: a := 1; b := 1; c := 1; d := 0; read e; f := 1; g := 1; h := 0; read i; j := 0; read j; read h; read d
  thread 1: d := 1; a := 0; h := 1; c := 0; j := 1; g := 0; read g; read c; read a
  thread 2: read b; e := 1; read f; i := 1
  ```
- **What the first program tests.** Let $r$ be the rapidity from the middle fragment
  to each of the others and $D$ the rapidity between those two. The program is
  possible exactly when $2D>3r$. For slow fragments velocities add as vectors and
  $D$ is close to $\sqrt2\,r$. For fast ones $D$ comes close to $2r$. So the program
  tests the relativistic rule for composing velocities, with no clock.
- **What it does not test.** The program compares two rapidities and knows nothing
  of the angle. Slow fragments that leave the third at more than $97.2^\circ$ pass it
  too, since $2\sin(\theta/2)>3/2$ there. By Theorem 3 no program on three fragments
  can do better.
- **Three look the same at every speed.** Three fragments with equal rapidities
  between them have the same outcomes whether they crawl or move near the signal
  speed. So do three parts at rest at the corners of an equilateral triangle.
- **A line.** For fragments on a line of space the rapidities add:
  $\rho_{AC}=\rho_{AB}+\rho_{BC}$. Every factor keeps this, and the outcomes show the
  ratios of the rapidities only. This is the exception of
  [PASSES, Theorem 3](PASSES.md#statements).
- **The same geometry elsewhere.** Theorems 2 and 3 use only that the parts are at
  rest in a hyperbolic space of delays, on clocks that run for ever. The parts of a
  rigidly accelerated apparatus are too
  ([ACCELERATION](ACCELERATION.md#steady-acceleration-realizes-the-short-program)).
  So $d+2$ of them generally allow finitely many factors. For two parts side by
  side at a distance $L$, with acceleration $g$, the delay is
  $2\,\mathrm{arsinh}(gL/2)$ in units with signal speed 1. The table does not say
  which way is up.
- **Twins.** In the plane of velocities take $R$ and $R'$ at distance $1/2$ on either
  side of an axis, and $P$, $Q$ on the axis at distances $1$ and $0.0378$ from the
  foot, on the same side. The six relative speeds are 0.463, 0.463, 0.745, 0.762,
  0.818, 0.818. Doubling every rapidity gives four fragments in a plane again, with
  $P$ and $Q$ now on opposite sides and speeds 0.763, 0.763, 0.958, 0.964, 0.980,
  0.980. The factors between 1 and 2 give families that need three dimensions of
  space. The factors outside give none: the allowed factors can end only where the
  four fit in a plane, and by Wald's theorem that is at 1 and 2. So in three
  dimensions these four fragments allow exactly the factors from 1 to 2.

## Proofs

**Lemma 1.** The world lines of $i$ and $j$ lie in a plane of spacetime through $O$.
In the frame of $j$ the fragment $i$ recedes with speed $\beta=\tanh\rho_{ij}$. It
sends at the time $\gamma\tau$ from the distance $\beta\gamma\tau$, so the signal
arrives at the time $\gamma(1+\beta)\tau=e^{\rho_{ij}}\tau$. This is the factor of
Bondi. On the clocks $s=\log\tau$ the signal takes $\rho_{ij}$, and $s$ runs over all
real numbers. A write lands at a bit on fragment $\ell$ after $\rho_{i\ell}$, and a
read sees the landings up to $\rho_{\ell i}$ before it. These are the rules of
COMPLETE for the metric space of the $n$ velocities. $\square$

**Theorem 2.** By [COMPLETE, Theorem 1](COMPLETE.md#statements) the tables on which
an outcome is possible form a set that is unchanged by a common factor. So a family
with the table $\lambda\rho$ has the same outcomes. Conversely let two families $X$
and $Y$ have the same outcomes. By Theorem 4 of COMPLETE the table of $X$ is a limit
of positive multiples of tables of $n$ parts placed on fragments of $Y$. There are
finitely many placements, so it is a multiple of one of them. No rapidity of $X$ is
zero, so the placement puts the parts on different fragments. The same holds with
$X$ and $Y$ exchanged, so the placement is a matching. $\square$

**Theorem 3.** *Part 1.* The velocities are the points $x$ of one sheet of
$\langle x,x\rangle=1$ in a space with one positive and $d$ negative directions, and
$\cosh$ of the rapidity is $\langle x,y\rangle$. So the matrix of a family is a
matrix of such products. It has at most one positive and $d$ negative eigenvalues,
and one positive because its diagonal is positive. Conversely a symmetric matrix with
one positive and at most $d$ negative eigenvalues is the matrix of products of some
vectors $x_i$. The ones on the diagonal put them on $\langle x,x\rangle=1$. The other
entries are positive, which puts them on one sheet.

*Part 2.* On a line the rapidities add, and their multiples add too. Three numbers
that satisfy the strict triangle inequality are the sides of a triangle in the
hyperbolic plane, and so are their multiples. An invertible matrix of $n$ fragments
has one positive and $n-1\le d$ negative eigenvalues. This stays so for factors near
1.

*Part 3.* An allowed factor makes the rank at most $d+1$, so the minors of order
$d+2$ vanish. A minor is a sum of products of numbers $\cosh(\lambda\rho_{ij})$,
hence a sum $\sum_ka_ke^{b_k\lambda}$. Such a sum with $m$ different $b_k$ has at
most $m-1$ real zeros unless all $a_k$ are zero. For the last claim expand a minor of
order $d+2$ at $\lambda=0$. The first term is a nonzero multiple of
$\lambda^{2d+2}$ times the Cayley–Menger determinant of the numbers $\rho_{ij}$. Let
$d+1$ fragments leave a central one with a large rapidity $L$ in directions well
apart. Their rapidities are close to $L$ from the centre and $2L$ between them. For
the exact numbers $1$ and $2$ the determinant is not zero when $d\ge2$: the matrix of
products at the centre is $2I-J$ of order $d+1$, with eigenvalues $2$ and $1-d$. So
for some family the minor is not zero for all $\lambda$. The coefficients of its
expansion are analytic in the velocities, so the same holds outside a set of measure
zero.

*Part 4.* The numbers $\lambda\rho_{ij}$ are distances of four points in the plane of
curvature $-1$ exactly when the $\rho_{ij}$ are distances in the plane of curvature
$-\lambda^2$. Four points that are not on a line fit in planes of at most two
different constant curvatures. This is Wald's theorem, as reported in
[Surface triangulation: the metric approach](https://arxiv.org/abs/cs/0401023)
(Corollary 3.15) and by [Kirk](https://msp.org/pjm/1964/14-1/p17.xhtml). We did not
read Wald's proof.

For the family with two factors take an axis in the hyperbolic plane and a point $M$
on it. Put $R$ and $R'$ at distance $h$ from $M$ on the perpendicular, on either
side. A point of the axis at distance $x$ from $M$ has distance $a$ from $R$ with
$\cosh a=\cosh h\cosh x$. Put $P$ and $Q$ on the axis at distances $p>q>0$ on one
side, and call their distances from $R$ $a$ and $b$. Double all six distances. $R$
and $R'$ are then $2h$ from $M$, and $P$, $Q$ are on the axis at distances $p'$,
$q'$ with $\cosh p'=\cosh2a/\cosh2h$ and $\cosh q'=\cosh2b/\cosh2h$. The four points
fit in the plane with $P$ and $Q$ on opposite sides exactly when $p'+q'=2(p-q)$.

- At $q=0$ the left side is $p'$, and $p'<2p$ because
  $\cosh2h\cosh2p-\cosh2a=2\sinh^2h\,\sinh^2p>0$.
- At $q=p$ the left side is positive and the right side is zero.

So some $q$ between $0$ and $p$ gives equality. $\square$

**Proposition 4.** The angle that the middle fragment sees between the two others is
the angle at its point in the plane of velocities. So $\cosh D=\cosh^2r$ with
$\cosh r=\gamma$. With $c=\cosh(r/2)$,

$$
\cosh^2r-\cosh\tfrac{3r}2=(2c^2-1)^2-(4c^3-3c)=(c-1)(4c^3-4c-1).
$$

So $2D>3r$ exactly when $4c^3-4c-1>0$. This is $2c(\gamma-1)>1$, and with
$c^2=(\gamma+1)/2$ it is $2(\gamma+1)(\gamma-1)^2>1$. The left side increases with
$\gamma$. By [COMPLETE, Theorem 2](COMPLETE.md#statements) with $p=3$ and $q=2$ one
program of $4p+6q=24$ operations returns all ones exactly when twice the round trip
between the two fragments exceeds three times the round trip to the middle one. With
the pairs exchanged and $p=2$, $q=3$ it has 26 operations and tests the opposite.
$\square$

**Proposition 5.** Before $O$ use the clocks $s=-\log(-\tau)$. The delays are again
the rapidities. Every event before $O$ can signal every event after it, and no event
after $O$ can signal one before. Multiplying both clocks by $\lambda$ shows that a
common factor changes nothing. For the converse take the programs of Theorem 2 of
COMPLETE. Each follows a closed walk of steps between events. A step leads to an
event that the first one can signal, or to a later event of the same thread, or to an
event that cannot signal the first one. None of the three leads from an event after
$O$ to one before. So the walk stays on one side of $O$, where the bodies are parts
at rest, and the program is possible exactly when its inequality holds. Programs
made of several walks then compare the tables as in the proof of Theorem 2.
$\square$

## What is new and what is not

- Not new: that velocities form a hyperbolic space with rapidity as distance
  (Varićak, Robb, Borel; see [a recent account](https://arxiv.org/abs/2012.00681));
  the factor $e^{\rho}$ between the clocks of observers from one event (Bondi), and
  that such observers are equivalent and static in $\log\tau$ (Milne; the
  [Milne model](https://en.wikipedia.org/wiki/Milne_model) is the empty open
  universe); the test of part 1 by a matrix of $\cosh$, which is classical distance
  geometry (Blumenthal 1953); Wald's theorem on four points.
- From these notes: that outcomes fix a table of delays up to a factor
  ([COMPLETE](COMPLETE.md)), and the open universe as a hyperbolic space of delays
  ([OPTICAL](OPTICAL.md)), where threads may be put on any observer. Here the family
  is fixed and finite.
- New here, as far as a brief search shows: that programs without clocks show the
  speeds of $d+2$ fragments up to finitely many choices and those of $d+1$ not at
  all; the two programs for the speed 0.72486; the twins.
- The results are short consequences of COMPLETE and of the old geometry.

## Checks

[`fragment_check.py`](fragment_check.py) runs in under a minute.

- **Lemma 1.** 5,400 signals between fragments in one, two and three dimensions, at
  speeds up to 0.999: the clock of the receiver shows $e^{\rho}\tau$.
- **Proposition 4.** At 10 speeds from 0.01 to 0.999, two of them 0.7248 and 0.7249,
  the program of 24 operations is possible exactly above the threshold and the one
  of 26 exactly below. Possible means that a schedule is replayed. Impossible is
  decided exactly over all landing orders and all positions of the bits. The tables
  are rational numbers within $10^{-12}$ of the rapidities.
- **Theorem 3, part 2.** 40 triples at six scales each.
- **Twins.** The six rapidities of the second family are twice those of the first
  to 40 digits. Five factors between 1 and 2 need three dimensions, and four factors
  outside fit nowhere. On a grid of factors from 0.02 to 8 the determinant changes
  sign at 1 and 2 only.
- **How many factors.** A scan for zeros of one minor, with 80 digits. Of 40 random
  families of four fragments in a plane, 25 allow no other factor and 15 allow one.
  Of 30 families of five in space, 17 allow none and 13 one. With one more fragment,
  25 families of five in a plane and 15 of six in space allow no other factor.

The scan can miss zeros where the minor does not change sign. Theorem 2 and
Proposition 5 rest on COMPLETE and have no check of their own. No person has read
the proofs.

## Not settled

1. Whether $d+3$ fragments in general position always allow the factor 1 only. The
   scan found no other.
2. How many factors $d+2$ fragments can allow when $d\ge3$. The scan found at most
   two, as in the plane.
3. Shorter programs for the threshold. [SHORT](SHORT.md) brings a comparison of this
   kind from 24 operations to 14.
4. Bodies in free flight in space that do not leave one event. Their delays change
   with time on every choice of clocks.
5. Galaxies that move with a curved universe. Their space of delays is a hyperbolic
   space or a sphere ([OPTICAL](OPTICAL.md)), so the same counting should apply, but
   conformal time may end and then there are horizons.
