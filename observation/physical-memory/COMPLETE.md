# What can register programs see of parts at rest?

**Exactly the finite sets of points of the space, up to scale and limits.** Put threads and
bits at rest anywhere in a space where signals take shortest paths. Which outcomes of which
programs are possible depends only on the finite configurations of points that the space
contains, after rescaling and passing to limits. Conversely every configuration outside the closed set
can be separated from it by finitely many strict comparisons. So the rotation and curvature tests of the earlier notes are
instances of one construction, and nothing else about the space can be seen.

Three things come out on the way.

- **Exact comparison.** For threads $A,B,C$ and coprime $p,q$ one fixed program of $4p+6q$
  operations compares two round trips in any space. For symmetric
  delays it returns all ones exactly when $q\,d(A,C)>p\,d(A,B)$.
- **Small exact tests.** One program of 15 operations on three threads runs exactly when the
  delays are not symmetric after any setting of the clocks. One of 24 operations, later
  [11](SPACES.md#nine-operations-for-a-triangle), runs exactly when three points exist with none between the other two. One of 180 operations
  runs in Euclidean space and not in the plane.
- **Hardness.** Deciding whether a given outcome is possible in the Euclidean plane is
  complete for the existential theory of the reals.

## Setting

A **space of delays** is a set $X$ with a delay $d(x\to y)\ge0$ for every ordered pair, zero
from a point to itself, with $d(x\to z)\le d(x\to y)+d(y\to z)$. It is **symmetric** if
$d(x\to y)=d(y\to x)$, which makes it a pseudometric. Identify points at
zero mutual delay to get a metric without changing any outcomes.

Threads and bits are **parts**. Each sits at a point of $X$ and stays there; several may
share a point. The rules are those of [the ladder](LADDER.md). A write issued at time $t$ by
a thread at $p$ to a bit at $\ell$ lands at $t+d(p\to\ell)$. A read at time $t$ sees the
landings up to $t-d(\ell\to p)$. It returns the thread's own latest write if that has not
yet come back into view, otherwise the last landing in view, otherwise 0. Landings at one
bit have distinct times.

An **outcome** of a program is the list of values its reads return. It is **possible in
$X$** if some placement of the parts and some issue times produce it. No time is recorded.

For $N$ points the **table** lists the delays between them. A **loop** $c$ gives an integer
$c(a\to b)$ to every ordered pair, with equal totals into and out of every point; its value
on a table is $\langle c,d\rangle=\sum c(a\to b)\,d(a\to b)$. Setting the clocks differently
replaces $d(a\to b)$ by $d(a\to b)+o_b-o_a$. This changes no loop value, and the loop values
determine the table up to such offsets. In a symmetric table they determine every distance,
since $2d(a,b)$ is the value of the loop $a\to b\to a$.

Let $C_N(X)$ be the closure of the set of positive multiples of tables of $N$ points of
$X$, tables being compared by their loop values. For a metric space this is the closure of
all positive multiples of the vectors of $N(N-1)/2$ distances. Gromov calls the set of
these vectors, before scaling and closure, the $N$-th curvature set of $X$.

## Statements

**Theorem 1 (normal form).** For a program with $N$ parts and an outcome, the tables on
which the outcome is possible form a finite union of sets

$$
\{\,d:\ \langle c_1,d\rangle<0,\ \dots,\ \langle c_r,d\rangle<0\,\}
$$

with loops $c_j$. So the set is open, and unchanged by scaling and by clock offsets.

**Theorem 2 (comparison).** Let $r(a,b)=d(a\to b)+d(b\to a)$ be the round trip. For two
pairs of threads with at most one thread in common and coprime positive integers $p,q$
there is one program whose reads all return 1 exactly when

$$
q\,r(c,e)>p\,r(a,b).
$$

It has $4p+6q$ operations if the pairs share a thread and five more if not. "Exactly when"
means: if the outcome occurs, the inequality holds wherever the bits are; if the inequality
holds, the outcome occurs with every bit at a thread.

**Theorem 3 (loops).** For every loop $c$ on $N$ threads there are finitely many programs
with the same operations and different local orders such that, with the threads at given
points, one of them can return all ones if and only if $\langle c,d\rangle<0$. The bits are
again free in one direction and at threads in the other. There are two operations for each
positive unit of $c$ and three for each negative unit, and five more wherever two separate
walks have to be joined.

**Theorem 4 (completeness).** For spaces of delays $X$ and $Y$ these are equivalent.

1. Every outcome possible in $X$ is possible in $Y$.
2. $C_N(X)\subseteq C_N(Y)$ for every $N$.

For metric spaces both are equivalent to each of the following.

3. Every program made of comparisons as in Theorem 2 that can return all ones in $X$ can do
   so in $Y$.
4. Every finite subset of $X$ is a limit of rescaled finite subsets of $Y$: for finite
   $F\subseteq X$ and $\varepsilon>0$ there are $\lambda>0$ and $f:F\to Y$ with
   $|\lambda\,d_Y(f(x),f(y))-d_X(x,y)|\le\varepsilon$ on $F$.

**Theorem 5 (hardness).** For fixed $k\ge2$, deciding whether a given outcome of a given
program is possible in $\mathbb R^k$ with Euclidean distances is complete for the
existential theory of the reals. On a line, and for "possible in some metric space", the
problem is in NP.

## Proof of the normal form

Fix the source of every read, the landing order at every bit, and for every read of an own
write whether it is forwarded. There are finitely many choices. Each choice imposes bounds
on differences of issue times:

| Condition | Bound |
|---|---|
| program order | $t'-t>0$ |
| landing order at a bit | $t'-t>d(p\to\ell)-d(p'\to\ell)$ |
| a read sees a landing | $t_r-t_w\ge d(p_w\to\ell)+d(\ell\to p_r)$ |
| a read misses a landing, or is forwarded | $t_w-t_r>-d(p_w\to\ell)-d(\ell\to p_r)$ |

Such a system has a solution if and only if around every cycle of bounds the right sides
add up to a negative number, or to zero with no strict bound in the cycle. The only weak
bounds lead from a write to a read, and every bound that leaves a read is strict, so every
cycle contains a strict bound. Hence the condition is that every cycle sum is negative. A
cycle sum is the value of a loop: each right side is a combination of delays that leads
from the thread of the first event through the bit to the thread of the second, and
consecutive bounds meet at a common thread. $\square$

Every cycle sum being negative leaves room: a small margin can be added to all bounds at
once.

## The construction

Two facts about one bit and two threads hold wherever the bit is.

| Step from $a$ to $b$ | Operations | Forces |
|---|---|---|
| **message** | $a$ writes 1 to a fresh bit at time $t_a$; $b$ reads 1 from it at $t_b$ | $t_b-t_a\ge d(a\to b)$ |
| **link** | $a$ writes 0 to a fresh bit at $t_a$; $b$ writes 1 to it at $t_b$; $a$ reads 1 from it at the end of the program | $t_b-t_a>-d(b\to a)$ |

For the message, the write lands after $d(a\to\ell)$ and is seen after a further
$d(\ell\to b)$, and the triangle inequality gives the bound. For the link, the read of 1
shows that the 0 landed before the 1, so $t_a+d(a\to\ell)<t_b+d(b\to\ell)$, and
$d(b\to\ell)\le d(b\to a)+d(a\to\ell)$. A message says that $b$'s event is in the future of
$a$'s. A link says that $a$'s event is not in the future of $b$'s.

Now take a closed walk through the threads and label every step as a message or a link. At
each thread the walk arrives by one operation and leaves by a later one of the same
thread. Adding the bounds around the walk, with the strict program order at every thread,

$$
\sum_{\text{links } a\to b}d(b\to a)\;>\;\sum_{\text{messages } a\to b}d(a\to b).
$$

Call the difference of the two sides the **slack**. If the slack is positive the outcome
occurs: store each bit at the thread that writes it first, let every message arrive a
little late and every link reach a little less far back, and let each thread wait a little
between arriving and leaving. These gaps are free as long as they are positive and add up
to the slack.

**Proof of Theorem 3.** A message from $a$ to $b$ contributes $+1$ on $a\to b$ and a link
from $a$ to $b$ contributes $-1$ on $b\to a$. A loop $c$ therefore prescribes its steps: a
positive coefficient gives messages along the pair and a negative one gives links against
it. As many steps enter each thread as leave it, so they form closed walks. Separate walks
are joined by a message out and a link back along the same pair, which cancel. The outcome
forces $\langle c,d\rangle<0$. When $\langle c,d\rangle<0$ the schedule above exists. The
order in which a thread meets its several visits can depend on the table, and each order is
one program of the finite family. $\square$

For a symmetric table and integers $k_{ab}$, the condition $\sum k_{ab}d(a,b)>0$ is the
loop with $-k_{ab}$ in both directions. If the pairs with odd $k$ form closed trails, half
of it suffices. The strict triangle inequality $d(a,c)+d(c,b)>d(a,b)$ is one message and two
links around the triangle: eight operations and one program, since each thread is visited
once.

**Proof of Theorem 2.** Let the pairs share the thread $s$, with $m$ and $e$ the other two.
The walk is $p$ round trips of messages $s\to m\to s$ and $q$ round trips of links
$s\to e\to s$. It forces $q\,r(s,e)>p\,r(s,m)$. Let $\Lambda=q\,r(s,e)-p\,r(s,m)>0$ and give
every round trip the same share $\Lambda/(p+q)$ of it. A round trip that follows $M$ message
trips and $L$ link trips then starts at time

$$
M\,r(s,m)-L\,r(s,e)+\frac{(M+L)\Lambda}{p+q}=\frac{(qM-pL)\,\bigl(r(s,m)+r(s,e)\bigr)}{p+q}.
$$

The integers $qM-pL$ are distinct for distinct trips because $p$ and $q$ are coprime. So
the order in which $s$ meets its trips is the order of these integers, whatever the table.
Threads $m$ and $e$ meet each trip at a fixed delay after $s$ starts it, so their orders
are fixed too. Inside a trip put a share $q$ of the gap after each step and a share 1
before the next; the short gap is then less than the spacing
$(r(s,m)+r(s,e))/(p+q)$ of the trips. If the pairs share no thread, do the message trips,
one message across, the link trips, and one link back; the two phases use different
threads and the order is plain. $\square$

With $p=q=1$ this is ten operations on four bits. All reads return 1 exactly when
$r(0,2)>r(0,1)$, or $d(0,2)>d(0,1)$ in the symmetric case.

```
thread 0:  a := 1;  b := 1;  read c;  d := 0;  read d
thread 1:  read b;  c := 1
thread 2:  d := 1;  a := 0;  read a
```

The blocks of [ACCELERATION.md](ACCELERATION.md) and [POSITIVE.md](POSITIVE.md) are such
comparisons with a different schedule, which was shown to work near a tight case. With the
schedule above the four comparisons of POSITIVE.md give one program of 164 operations that
returns all ones on **every** four points with $5AB<3AC$, $5BC<4AC$, $5CD<3BD$, $5DA<4BD$.

## Proof of completeness

*2 implies 1.* An outcome possible in $X$ is possible on the table of some $N$ points of
$X$. By Theorem 1 the tables on which it is possible form an open set $U$, unchanged by
scaling. $U$ meets $C_N(X)\subseteq C_N(Y)$, and an open set that meets a closure meets the
set. So $U$ contains a multiple of a table of $N$ points of $Y$, hence that table.

*1 implies 2.* Suppose $v$ is in $C_N(X)$ and not in $C_N(Y)$. The second set is closed and
closed under scaling, so finitely many loops $c_j$ give an open set
$U=\{\langle c_j,\cdot\rangle<0\}$ that contains $v$ and misses $C_N(Y)$. $U$ contains the
table of some $N$ points of $X$. Put the threads there and run one after another, with
fresh bits, the programs that Theorem 3 gives for the $c_j$ on this table. All reads return
1. By assumption the same happens in $Y$, and then the threads in $Y$ have a table in $U$,
a contradiction.

*Metric spaces.* Among vectors with nonnegative entries, the sets given by finitely many
comparisons $q\,d(c,e)>p\,d(a,b)$ form a base of the open sets closed under scaling: fix a
pair with positive entry and confine the ratio of every other entry to it to a rational
interval. So the previous paragraph works with Theorem 2 in place of Theorem 3, and each
set $U$ is then one fixed program. Statement 4 is statement 2 written out. $\square$

In other words, an outcome is a statement "there are points whose delays satisfy one of
these systems of strict inequalities with integer coefficients between loop values", and
every statement of that form is the possibility of one of finitely many outcomes.

## What follows

**What cannot be seen.** $X$, any rescaling of $X$, any dense subset and the completion
have the same outcomes. So do an interval, a ray and the line, and so does every open set
of $\mathbb R^n$ with straight-line delays. Size, extent and completeness are invisible to
finite programs. [One countable experiment](DIAMOND.md) does see extent.

**Least and greatest.** One point gives sequential consistency, and its outcomes are
possible everywhere. A metric space in which every finite metric space has rescaled
approximate copies, such as bounded sequences with the sup norm, has every outcome that any
metric space has.

**Small and large scale.** If rescaled pieces of $X$ converge to a space $T$, every outcome
of $T$ is possible in $X$. Near a point of a Riemannian manifold of dimension $n$ this gives
all outcomes of $\mathbb R^n$. Far out in the hyperbolic plane it gives outcomes of trees:
three points at distance $R$ from a centre, at equal angles, are $2R-\ln\tfrac43$ apart up
to a vanishing error.

**A line.** Three strict triangle inequalities make one program of 24 operations on nine
bits. It runs exactly when $X$ has three points none of which is between the other two.
[SPACES](SPACES.md#nine-operations-for-a-triangle) does this with nine operations and final values, or
eleven with reads alone, and both are minimal. By
a theorem of Menger the metric spaces without such points are the subsets of a line and one
kind of four-point space.

**Clocks and rotation.** The walk $0\to1\to2\to0$ by messages and then again by links gives

```
thread 0:  a := 1;  b := 1;  read c;  d := 0;  read d
thread 1:  read b;  e := 1;  d := 1;  f := 0;  read f
thread 2:  f := 1;  a := 0;  read e;  c := 1;  read a
```

All reads return 1 exactly when the loop $0\to1\to2\to0$ is faster than its reverse. It is
one program: with equal gaps the visits of each thread are ordered by sums of triangle
slacks, which are positive whenever the loop is faster. If no three points have unequal
loops, the antisymmetric part of the delays is a difference of offsets. So this program is
impossible in $X$ exactly when $X$ is a metric space seen through offset clocks. The
[eight-operation test](MOTION.md) uses two threads and two bits and needs two comparisons
of legs to hold at once. It can miss an asymmetric space. On three
points give each clockwise edge delay 1 and each reverse edge delay 2.
The directed triangle inequalities hold and the loop times differ.
The eight-operation test needs four distinct sites. If either register
is at either thread, its route is direct in both directions and cannot
be strictly worse in one direction. Coincident threads or coincident
registers also preclude opposite strict preferences. This settles the
question for general directed tables.

**Dimension.** Take threads $A,B,C,D$ and six more that rank them by distance as

$$
ABCD,\quad CDBA,\quad ACBD,\quad BDAC,\quad ADCB,\quad BCDA .
$$

Each ranking is three comparisons of ten operations: one program of 180 operations on ten
threads. At the corners of a regular tetrahedron every ranking occurs, so it runs in
$\mathbb R^3$. It cannot run in the plane. Each of the four is last in some ranking, and a
point in the triangle of the other three is never the farthest, so the four are the
corners of a convex quadrilateral. Each of the six pairs is the nearest two in some
ranking. Take discs around those two threads for the two diagonals; each contains its
diagonal's ends and not the other's. The difference of the two functions
$|z-\text{centre}|^2-\text{radius}^2$ is affine, negative at the ends of one diagonal and
positive at the ends of the other. The diagonals cross, a contradiction. A
[program of 35 operations](COMPACT.md#dimension-with-35-operations) does the same.

**Sign of curvature in general spaces.** A geodesic space has nonpositive curvature in the
large exactly when all its quadruples satisfy the quadrilateral inequality (Berg and
Nikolaev). A complete length space has nonnegative curvature exactly when all quadruples
satisfy $|px|^2+|py|^2+|pz|^2\ge\tfrac13(|xy|^2+|yz|^2+|zx|^2)$ (Lebedeva and Petrunin). Both
conditions are closed and free of scale. So for each there is a fixed countable list of
programs on four threads such that the space has the property exactly when none of them can
return all ones. For complete manifolds, simply connected in the first case, one program
each suffices by [POSITIVE.md](POSITIVE.md) and [ACCELERATION.md](ACCELERATION.md). The
size of the curvature is not visible.

**Proof of Theorem 5.** Let voters rank alternatives. The rankings are Euclidean in
dimension $k$ if voters and alternatives can be placed in $\mathbb R^k$ so that every voter
is strictly nearer to the alternatives it prefers. Deciding this is complete for the
existential theory of the reals for every fixed $k\ge2$ (Peters). Make every voter and
every alternative a thread and add the ten-operation comparison for each voter and each
pair of neighbours in its ranking. By Theorem 2 this one program returns all ones in
$\mathbb R^k$ exactly when the rankings are Euclidean there. Conversely possibility in
$\mathbb R^k$ says that real positions and times exist with given polynomial relations,
after guessing sources and orders. On a line guess the order of the parts as well; the
relations are then linear. For "some metric space" the distances are themselves unknowns
of a linear program. $\square$

Peters also shows that some Euclidean rankings need exponentially many digits in every
placement. So some outcomes that are possible in the plane need placements that precise.

## Relation to the other notes

- [INVERSE.md](INVERSE.md) fixes one apparatus, observes landing orders, and decides the
  sign of every closed walk between threads and locations. Its walk lemma is the model for
  the construction here. New here: threads are placed freely in a space, bits may be
  anywhere, each thread-to-thread step uses a fresh bit, and there is a converse.
- The curvature programs are systems of comparisons, one of them with a bit in the place
  of a thread. The statements "flat is least" and "an open piece has all outcomes of the
  whole" of [MOTION.md](MOTION.md) follow for parts at rest.
- Nothing here covers the named memory models. [NETWORKS.md](NETWORKS.md) relates the
  normal form to potentials on graphs, gives the timing margin of an execution, and takes
  up moving parts.

## Checks

```
.venv/bin/python -B observation/physical-memory/complete_check.py --show   # about 30 seconds
```

- **Normal form.** On 960 executions of small programs with random tables, 420 have a
  schedule, and each of those also has one with a common margin in every comparison.
- **Loops.** For 36 random loops on three or four threads, symmetric and directed, the
  schedules for 571 tables replay with every read returning 1. Each of the programs tested
  is refuted on tables where the loop value is zero or positive, 137 times, by exact linear
  arithmetic with every bit placed freely.
- **Comparisons.** For eight ratios, with and without a shared thread, on symmetric and on
  directed tables, the program is the same on all 1002 tables where the comparison holds,
  near and far from equality, and impossible on the tables tried where it fails.
- **Named programs.** The 164, 24, 15 and 180 operation programs are built and replayed. The
  24-operation program is refuted on six degenerate triangles, the 15-operation one on
  symmetric tables with offset clocks and on the opposite sense, the 164-operation one on
  the flat rectangle.
- **Rankings.** For random voters and alternatives in the plane the program of a profile
  runs on all 13 placements with that profile and on none of 39 with another. In 150 random
  placements of four points in the plane one of the six rankings above is missing.
- **Families.** For $2d_{01}>d_{02}+d_{03}$ the general construction uses three programs on
  a grid of 36 tables, and the widest of them runs on 26.

Refutations are samples. The impossibility statements rest on the proofs.

## Status

Classical and used: difference constraints, Gromov's curvature sets, the theorems of
Menger, Berg and Nikolaev, Lebedeva and Petrunin, and Peters. The walk lemma is from
INVERSE.md. The five theorems as statements about register programs, and the named
programs, are new as far as a search shows. That comparisons of distances fix the shape up
to scale is known for geodesic spaces and dense sets ([PRIOR](PRIOR.md)). The proofs are short and no person has read
them.

Not settled:

1. Whether every single loop condition is one program. Theorem 3 gives finitely many, and
   the example in the checks needs three with this construction.
2. The least sizes. Nothing here is claimed minimal.
3. Which pairs of familiar spaces have the same outcomes. Scale is lost, so all spheres of
   one dimension agree; whether two different closed manifolds can agree is not known here.
4. Whether possibility on a line is hard for NP.
5. The same question for moving parts, where the outcomes are those of
   [the ladder](LADDER.md). [PATTERNS.md](PATTERNS.md) answers it when
   every signal arrives. Moving parts do allow more: eight operations in
   [FORWARD.md](FORWARD.md) have an outcome that no parts at rest allow, and the 20
   operations of [NETWORKS.md](NETWORKS.md) show it for more motions.
