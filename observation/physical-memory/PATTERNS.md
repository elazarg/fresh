# What can register programs see of moving parts?

**Exactly which finite sets of events the world lines can hold.** Take finitely many
events on the world lines of the parts. Record their order along each line and, for some
pairs on different lines, whether a signal from the first arrives before the second or
after it. Call that a pattern. Two families of world lines allow the same outcomes of all
programs exactly when the same patterns occur on them.

- Every pattern has one fixed program, with two operations for each signal that must
  arrive and three for each that must not. The program can return all ones exactly when
  the pattern occurs.
- Two parts see almost nothing. If their lines ever separate, they have the outcomes of
  two parts at rest at a fixed distance, whether they pass each other, travel together
  for a while, or never meet.
- For parts free to move in flat spacetime, the patterns are the finite partial orders
  that embed in it. One program of 15 operations is possible for bodies moving in a plane
  and for no motion on a line.

This settles item 1 of the open list in [NETWORKS.md](NETWORKS.md), under the assumption
made there that every signal arrives. [HORIZONS.md](HORIZONS.md) removes the assumption.
[COMPLETE.md](COMPLETE.md) is the case of parts at rest.
[CLOSURE](CLOSURE.md) gives an equivalent test by approximating
arrival maps, and characterizes when motion is visible.
[LAWS](LAWS.md) says which sets of patterns come from a world at all.

## Setting

A **world** is a set of lines as in [NETWORKS.md](NETWORKS.md). Each line has a clock.
For lines $p,q$ the arrival map $\alpha_{pq}$ is an increasing bijection from the clock of
$p$ to the clock of $q$, with $\alpha_{pp}$ the identity and
$\alpha_{qr}\alpha_{pq}\ge\alpha_{pr}$. Threads and bits are put on lines of the world, and
several may share a line. A write at time $s$ on $p$ to a bit on $x$ lands at
$\alpha_{px}(s)$. A read at $s$ on $p$ sees the bit as it was at $\alpha_{xp}^{-1}(s)$,
after the thread's own writes that have not landed by then. An outcome is **possible in the
world** if some choice of lines and times produces it.

A **pattern** consists of finitely many chains, each a finite sequence of events, and
two sets of pairs of events from different chains. A pair of the first set says that $e$
**reaches** $f$. A pair of the second says that $e$ **misses** $f$. The pattern **occurs**
in a world if every chain can be given a line and its events increasing times on it, so
that for $e$ on $p$ at $s_e$ and $f$ on $q$ at $s_f$

$$
e \text{ reaches } f:\ \ \alpha_{pq}(s_e)<s_f ,\qquad\qquad e \text{ misses } f:\ \ \alpha_{pq}(s_e)>s_f .
$$

Both conditions are strict. A signal that arrives exactly at an event is never asked for.

## Statements

**Theorem 1 (the program of a pattern).** Give every chain a thread. At each event $e$,
in this order, the thread

1. reads the bit $m_{de}$ for every $d$ that reaches $e$, and writes 1 to the bit $n_{ef}$
   for every $f$ that $e$ misses;
2. writes 1 to $m_{ef}$ for every $f$ that $e$ reaches, and writes 0 to $n_{de}$ for every
   $d$ that misses $e$.

At its end the thread reads every bit $n_{de}$ with $e$ on its chain. All reads can return
1 in a world exactly when the pattern occurs in it. The program has two operations for
every pair that reaches and three for every pair that misses.

**Theorem 2 (completeness).** For worlds $M$ and $M'$, every outcome possible in $M$ is
possible in $M'$ exactly when every pattern that occurs in $M$ occurs in $M'$.

In other words: every finite set of events of $M$ can be copied to $M'$, line by line and
in order, so that every signal that had arrived before an event still has, and every
signal that had not still has not. The proof also shows that an outcome is possible in a
world exactly when one of finitely many patterns occurs, and the list of patterns depends
only on the program.

**Theorem 3 (two lines).** Let a world consist of two lines $A$ and $B$. If
$\alpha_{BA}\alpha_{AB}$ is not the identity, the world has exactly the outcomes of two
points at rest at a positive distance. If it is the identity, it has those of one point.

So two parts cannot tell by any program whether they ever met, how often, or how fast
they move. This extends Proposition 4 of NETWORKS.md, which needed lines that never meet.

**Theorem 4 (free parts).** Take flat spacetime with $d$ space dimensions and the world
of all bodies that move slower than signals and are at rest outside a bounded stretch of
time. A pattern occurs in it exactly when its events carry a partial order with these
properties.

- It contains the order of every chain and every pair that reaches. For a pair $e$ misses
  $f$, the event $f$ is not above $e$.
- It embeds: there are events of spacetime, no two on a common light ray, such that $f$
  is above $e$ exactly when $f$ lies inside the future light cone of $e$.

So what programs see of free motion is which finite partial orders embed in the
spacetime. With one space dimension these are the orders of dimension at most two. With
$d\ge2$ they are orders of balls in $d$-dimensional space under strict inclusion, the
sphere orders of Brightwell and Winkler.

**Constant speed cannot be shown.** Let the signal speed in $\mathbb R^d$ be a smooth function of
position between two positive constants. Every outcome that free parts allow at constant
speed, they allow there too. Take a pattern that occurs at constant speed. Its conditions
are strict, and so is the condition that every event of a chain is inside the cone of the
one before. Shrink the events towards one point, by the same factor in space and time. The
margins of the conditions shrink in proportion to the copy, and the errors from the changing
speed shrink with its square, so the conditions hold for a small enough copy. By Theorem 2 the outcomes carry over. The
converse fails. In two or more dimensions an outcome can show that the speed is
[not constant](TIDES.md#what-follows), apart from special profiles.

**Proposition 5 (one clock).** Let a world have $N$ lines. Choose the clocks so that
signals from line 0 arrive at equal readings. The other arrival maps are then $(N-1)^2$
increasing bijections of one line: the returns $h_i=\alpha_{i0}$ and the maps
$g_{ij}=\alpha_{ij}$ between the other lines. A pattern is a finite system of
inequalities $x<y$, $g(x)<y$ and $g(x)>y$ between unknown points.
A finite system of strict inequalities $x<w(y)$ for products $w$ of
the maps and their inverses can be expressed by finitely many choices
of pattern with the indicated lines assigned. Exact maps retain one
common clock freedom. [Finite observations](CLOSURE.md) also allow limits.

So the outcomes record which finite systems of strict inequalities the group generated by
the arrival maps can satisfy. For parts at rest the maps are translations, a system has a
solution exactly when every cycle of its bounds has a negative sum, and Theorem 2 is
another form of Theorem 4 of [COMPLETE.md](COMPLETE.md).

## Proofs

**Theorem 1.** By the paragraph "Bounds" of NETWORKS.md, wherever the bits are, a bit
written once by $a$ and read as 1 by $b$ forces $\alpha_{ab}(t_a)\le t_b$, and a bit on
which $a$ writes 0, $b$ writes 1 and $a$ then reads 1 forces $\alpha_{ba}(t_b)>t_a$.

Suppose all reads return 1. Give every event $e$ a time $s_e$ strictly between its
operations of step 1 and those of step 2. If $e$ reaches $f$, the write is after $s_e$
and the read before $s_f$, so
$\alpha(s_e)<\alpha(t_{\text{write}})\le t_{\text{read}}<s_f$. If $e$ misses $f$, the
write of 1 is before $s_e$ and the write of 0 after $s_f$, so
$\alpha(s_e)>\alpha(t_1)>t_0>s_f$. The pattern occurs.

Suppose the pattern occurs with times $s_e$. Put the operations of step 1 just before
$s_e$ and those of step 2 just after. The arrival maps are continuous and the
conditions are strict, so they hold for the operations. Put every bit on the line of its
first writer in the program text, which for $n_{de}$ is the line of $e$. A read of
$m_{de}$ sees the 1. On $n_{de}$ the 0 lands at once and the 1 lands later. The final
reads come after all landings. $\square$

**Lemma 6.** If a schedule produces an execution, another schedule on the same lines
produces it with every comparison strict.

*Proof.* The comparisons that may hold with equality all say that a write has landed by
the moment a read looks ([LADDER.md](LADDER.md)). Delay every read by the same small
amount. Those comparisons become strict. The others were strict, there are finitely many,
and the maps are continuous. A further small change makes all landings and views on a
line distinct. $\square$

**Lemma 7.** Every execution with a strict schedule in $M$ has a pattern that occurs in
$M$, such that the execution is produced in every world where that pattern occurs.

*Proof.* On the line of a bit mark every landing and every view; they are distinct. Put
a new event between each two consecutive marks. The pattern has one chain per thread,
holding its operations, and one chain per bit, holding the new events. A write whose
landing is below a new event $y$ reaches $y$, and one whose landing is above $y$ misses
it. For a read whose view is above $y$, $y$ reaches the read, and if the view is below,
$y$ misses it. In any world where this pattern occurs, the landings and views on each
bit's line are separated by the new events in the same order, and the operations of
each thread come in the same order. Which write a read returns, and the order of
landings, depend on nothing else. $\square$

**Theorem 2.** If the patterns of $M$ occur in $M'$, an outcome possible in $M$ comes from
an execution with a strict schedule, and Lemma 7 moves it to $M'$. Conversely the program
of a pattern that occurs in $M$ can return all ones in $M$, hence in $M'$, and by
Theorem 1 the pattern occurs in $M'$. $\square$

**Theorem 3.** Choose the clock of $B$ so that $\alpha_{AB}$ is the identity, and write
$h=\alpha_{BA}\ge\mathrm{id}$. An event is a point of the common clock with a label $A$
or $B$. From $A$ to $B$, $x$ reaches $y$ when $x<y$. From $B$ to $A$, $y$ reaches $x$ when
$h(y)<x$. At rest with round trip $c>0$ the map is $y\mapsto y+c$.

If $h\neq\mathrm{id}$, take a largest interval without fixed points of $h$. On it $h$ is
conjugate to $y\mapsto y+1$, so the patterns of the points at rest occur there.

Conversely let a pattern occur for $h$. Group its points into blocks: the points in one
such interval, or a single fixed point. Inside a block use $c$ times the conjugating
coordinate. Put the blocks in their order, each more than $c$ beyond the one before. The
order of all points is kept. For $y$ and $x$ in one block the relation is unchanged. For $y$ in an earlier block,
$h(y)<x$ holds, and so does $y+c<x$. For $y$ in a later block both fail. $\square$

**Theorem 4.** For such bodies a signal from $e$ arrives on the line of $f$ before $f$
exactly when $f$ is inside the future cone of $e$, and after $f$ exactly when $f$ is
outside the closed cone. A finite chain of events lies on one such world line exactly
when each event is inside the cone of the one before. Given an occurrence, move the
events slightly so that no two share a light ray, and take the order they carry. Given an
embedded order with the two properties, its events are an occurrence. In one space
dimension the cone order is the product of the orders of $t-x$ and $t+x$. In $d$
dimensions send the event $(t,x)$ to the ball of radius $t$ about $x$, after shifting
all times to be positive. $\square$

**Proposition 5.** With these clocks $e$ on line $i$ reaches $f$ on line $j$ when
$g_{ij}(x_e)<x_f$, where $g_{0j}$ is the identity. For the converse, $w(y)<x$ with
$w=g\,w'$ holds exactly when there is $z$ with $w'(y)<z$ and $g(z)<x$, by continuity, and
similarly for the other sign and for inverses. A point can be passed from one line to
another through line 0 in the same way. Put the variables on line 0,
insert separate intermediate events for the steps, and perturb ties
away inside the strict gaps. If the order of events on a line is
unspecified, take the finite union over their local orders. An assignment
of the roles to physical lines must either be specified or enforced
separately when interpreting these as tests on unnamed parts. $\square$

## Three programs

**Round trips.** The program of 20 operations in NETWORKS.md is, up to the order of its
last two reads, the program of a pattern with five events on the first line and two on each of the others, four pairs that reach
and four that miss. It occurs for the three bodies that pass at two events, and not at
rest or when all three pass at one event.

**A shorter program for some motions.** Eight operations in [FORWARD.md](FORWARD.md) already
have an outcome that no parts at rest allow, for any delays:

```
thread 0:  x := 1;  y := 1;  y := 2;  x := 2
thread 1:  y -> 1;  x -> 0;  x -> 2;  y -> 1
```

Put both threads on a line $A$, the bit $x$ on $B$ and $y$ on $C$, with round trips $h_B$ and
$h_C$ from $A$. The outcome is possible exactly when $h_C(s)<h_B(s)$ and $h_B(s')<h_C(s')$ for
some $s<s'$.

*Proof.* Let the four writes be at $s_1<s_2<s_3<s_4$ and the reads at $r_1<\dots<r_4$. The
first two reads give $h_C(s_2)\le r_1<r_2<h_B(s_1)<h_B(s_2)$, and the last two
$h_B(s_4)\le r_3<r_4<h_C(s_3)<h_C(s_4)$. Conversely write just before $s$ and just before $s'$,
the bit that is read first being written last, and read just after $h_C(s)$ and $h_B(s')$.
$\square$

For free motion on a line, after both passes, $h_B(s)=p_B+K_B(s-p_B)$ and likewise for $C$.
Their difference is linear in $s$.

- If $B$ and $C$ move at different speeds relative to $A$, it can change sign after the
  passes: when the body that passed later is faster and gets farther
  away than the other.
- If the speeds are equal, or all three passed at one event, it does not. In the first case
  the 20 operations above still detect the motion when the passes are at two events.

The 20-operation construction works for all speeds and tells which pass came first.
For detecting motion after distinct passes, [SHORT](SHORT.md) proves that eight
operations are optimal when the later passer is faster, and eleven otherwise,
against stationary delays satisfying the directed triangle inequality.

**No motion on a line.** Take events $A_k$ before $B_k$ on line $k=0,1,2$, with $A_k$
reaching $B_{k+1}$ and missing $B_{k-1}$, indices modulo 3. Its program:

```
thread 0:  a := 1;  b := 1;  read c;  d := 0;  read d
thread 1:  d := 1;  e := 1;  read b;  f := 0;  read f
thread 2:  f := 1;  c := 1;  read e;  a := 0;  read a
```

- *On a line no motion allows it.* The events would carry an order of dimension at most
  two. Relabel the upper events by $B'_k=B_{k-1}$, so $A_k$ is
  below $B'_j$ for $j\ne k$ and misses $B'_k$. Drop the primes. For each $k$ one of the
  two coordinates of $A_k$ exceeds that of $B_k$. Two values of $k$ use the same
  coordinate, say 0 and 1, and $A_0<B_1<A_1<B_0<A_0$ in it.
- *In a plane it is possible.* Put $A_0,A_1,A_2$ at time 0 at the corners of a triangle
  with centre $O$ and circumradius 1, and $B_k$ at time $3/2$ at the point opposite corner
  $k+1$ through $O$. Body $k$ moves from corner $k$ to that point. The three bodies
  circulate.
- *At rest* it is possible exactly when the loop $0\to1\to2\to0$ is faster than its
  reverse. It is the loop test of COMPLETE.md with the operations of two threads in
  another order. So for parts at rest it detects rotation, and for moving parts it
  detects that they are not confined to a line.

It is not the shortest test for a line. The nine operations of
[DIMENSION.md](DIMENSION.md) are impossible for every motion on a line and possible in the
plane. This program is an example of the general construction.

The same pattern comes out when the order with six elements and dimension three, the
standard example of order theory, is cut down to the relations a line cannot satisfy.

## Straight motion allows less

**Proposition 8.** Let $A$, $B$ and $C$ be bodies without forces in flat spacetime of any
dimension. Then $A$ cannot find $B$ nearer, then $C$ nearer, then $B$, then $C$, in four
questions one after the other. Free bodies can do this even on a line.

A question here is a flash of $A$ that both others answer at once. The nearer one is the one
whose answer comes back first.

*Proof.* Let $A$ rest at the origin. A flash that $B$ answers at time $\tau$ left at
$\tau-|B(\tau)|$. So if $B$ is nearer, then $|C(\tau)|>|B(\tau)|$ at the moment $\tau$ when
$B$ answers, and if $C$ is nearer, then $|C|<|B|$ when $C$ answers. The four moments come in
order. So $|C(\tau)|^2-|B(\tau)|^2$ changes sign three times. For straight motion it is a
quadratic polynomial in $\tau$. $\square$

This needs threads that act more than once. If every thread acts at one event only, bodies at
rest already allow everything that free motion allows.

## In the words of programming languages

- **Worlds are compared, and programs are the tests.** A world passes a test if the
  outcome is possible. This is may-testing in the sense of De Nicola and Hennessy
  (Testing equivalences for processes, 1984): what can happen is observed, and what
  must happen is not.
- **Theorem 2 is a testing characterization.** One world passes every test that
  another passes exactly when it has every pattern of the other. For processes the
  corresponding statement is that may-testing is inclusion of traces. Patterns play
  the part of traces.
- **Theorem 1 is the definability half.** Every pattern is tested by some program.
  This needs an argument, because a read returns only the newest value and nobody says
  where the bits are.
- **It has the form of full abstraction, with a caveat.** With worlds as terms,
  programs as contexts and the set of patterns as the meaning, the meaning is fully
  abstract. But no programming language is given a meaning. The programs are
  straight-line tests and the result compares machines. It is closer to comparing
  memory models by the litmus tests they allow.
- **A pattern is a candidate execution.** In an axiomatic memory model an outcome is
  allowed if one of its candidate executions is consistent. Here the candidates are
  the finitely many patterns of the program, and consistent means that the pattern
  can be placed on the lines of the world.

## What is new and what is not

- [GEOMETRY.md](GEOMETRY.md) already turns a finite order into a program that forces an
  embedding, with registers at fixed places, and [DIMENSION.md](DIMENSION.md) relates two
  clocks to order dimension two. New here: families of world lines as worlds, the
  converse of Theorem 1, Theorem 2, and Theorem 3.
- Orders of dimension two, sphere orders and the standard examples are classical, and so
  is the remark that the finite suborders of the causal order tell the dimension of flat
  spacetime. That some finite orders embed in flat spacetime of no dimension is due to
  Felsner, Fishburn and Trotter, and for the Boolean lattice to Meyer; GEOMETRY.md uses
  it.
- In the language of causal sets, Theorem 4 says that the outcomes of free parts record
  the finite causal sets that embed in the spacetime, and nothing else.
- A search found no earlier statement of Theorems 1 to 3. No person has read the proofs.

## Checks

```
.venv/bin/python -B observation/physical-memory/pattern_check.py --show   # about one minute
```

The worlds of the script are finite sets of piecewise straight world lines in one space
dimension, where every question is exact linear arithmetic. Threads and bits are placed
by the solver on any lines of the world.

- **Theorem 1.** For 97 patterns in 4 worlds the program is possible in the 302 cases
  where the pattern occurs and in none of the 86 others. The 302 schedules built from
  the occurrences replay with every read returning 1. The round trips are among the
  patterns and occur in two of the four worlds.
- **Lemmas 6 and 7.** 60 executions that a world produces are produced strictly. Their
  patterns occur in another world 178 times, each time with the execution, and fail to
  occur twice, both times where the execution is not produced.
- **Theorem 3.** 231 executions on two to three threads get the same answer for lines at
  a fixed distance, lines that pass, lines that travel together for a while, lines that
  part once, and lines that part and rejoin. 191 are produced, 98 of them not by lines
  that never part.
- **Theorem 4.** The pattern of the standard example does not occur for any motion on a
  line, and 6 of its 21 relations suffice for that. The programs of 60 and of 15
  operations replay on three bodies moving in a plane, with signals followed numerically.
  At rest the 15-operation program is impossible on 30 symmetric tables of delays and on
  12 directed ones, and possible on 12 directed ones, exactly those on which the loop is
  faster one way.
- **Constant speed.** The 21 relations of the standard example and its three chains hold in
  a plane where the speed grows linearly in one direction, for copies of size 1/10 and less,
  with exact travel times.
- **Eight operations.** `network_check.py` replays them after both passes when the later body
  is faster, and finds no start times for equal speeds or for one common event.

Most small patterns occur in all four worlds; only the round trips tell them apart.
The impossibility statements rest on the proofs.

## Not settled

1. Horizons. If a signal can fail to arrive, a refused signal cannot be tested by a write
   that must land later, and a read of 0 tests it only relative to the line of its bit.
   Settled in [HORIZONS.md](HORIZONS.md): with a third thread the test takes three
   operations, and Theorems 1 and 2 hold in every world.
2. Which triples of bodies in free motion on a line have the same outcomes. Proposition 5
   reduces this to two maps of the form $ax+b$ and the strict inequalities they satisfy.
   [TRIPLES.md](TRIPLES.md) treats an inertial part between two accelerating ones.
   [ECHOES.md](ECHOES.md) settles the bodies watched after their last pass: the outcomes
   determine both relative speeds. [PASSES.md](PASSES.md) settles them for all time:
   the outcomes are the same exactly when a shift, a boost, a change of scale and a
   reflection carry one triple to the other, except for triples through one event.
3. Whether three operations for a pair that misses can be two.
4. Whether one fixed program detects that two round trips do not commute. A pattern fixes
   the order of the events on every line, and the two signs give different orders.
5. Whether every outcome possible for free parts in the plane is possible for bodies on straight
   world lines. Settled: no, already on a line. See [below](#straight-motion-allows-less).
