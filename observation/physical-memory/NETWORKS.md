# Schedules are potentials on a graph of delays

The main step of [COMPLETE.md](COMPLETE.md) is a special case of the subject of the
[Multitubes](https://github.com/elazarg/multitubes) library: graphs whose edges carry maps,
and what the closed walks of such a graph determine. The operations of an execution are
the vertices, each bound between two operations is an edge carrying a translation of time,
and a schedule is a potential. This note states the correspondence and then uses three
parts of that theory which COMPLETE.md does not use.

- **Timing.** The accuracy with which an experiment must be timed is the least ratio of
  slack to steps over the cycles of its execution.
- **Reads that do not say which write they saw.** For programs that only ever write 1,
  deciding whether an outcome is possible on a given apparatus is equivalent to solving a
  mean-payoff game. It is that hard already when all threads sit at one point of a line.
- **Moving parts.** The delays become increasing maps between clocks, and they no longer
  commute. Two parts that never meet cannot see their relative motion. Three can: a
  program of 20 operations is impossible for parts at rest with any directed
  distances and possible for three bodies in free motion on a line.
  For detecting motion after two distinct passes [SHORT](SHORT.md)
  gives sharp bounds of 8 or 11 operations.

## The correspondence

| In these notes | In Multitubes |
|---|---|
| the operations of an execution | the vertices of a graph |
| a bound "$b$ is no earlier than $a$ plus $c$" | an edge $a\to b$ carrying the translation by $c$ |
| a schedule | a potential: a lax section of the translations (`IsPotential`) |
| a message; a link | a lax edge; an oplax edge on the reverse step (`Additive/Mixed.lean`) |
| an execution has a schedule exactly when every cycle of bounds is negative (Theorem 1) | `exists_isPotential_iff_forall_closedWalk_nonpos` |
| clock offsets | switching by a function on the vertices (`Switching.lean`) |
| the value of a loop | the label of a closed walk, its holonomy |
| delays that offsets make symmetric | a balanced gain graph, one that switches to trivial labels |
| the largest timing margin | a cycle mean, the max-plus eigenvalue (`Additive/CycleMean.lean`) |
| a read that several writes could explain | a vertex that takes a minimum, in a network with two players |
| moving parts | edges that carry increasing maps which are not translations |

**Strict bounds.** Theorem 1 mixes bounds $t_b\ge t_a+c$ and $t_b>t_a+c$. Give them the
weights $(c,0)$ and $(c,1)$ in $\mathbb R\times\mathbb Z$ with the lexicographic order. A
closed walk has sum at most $(0,0)$ exactly when its real sum is negative, or zero with no
strict bound on it. That is the condition of Theorem 1. The Lean theorem is stated for
every linearly ordered additive monoid whose translations preserve and reflect the order,
so it applies as it stands. The following is accepted by Lean against Multitubes at commit
`c754d1a`:

```lean
import Mathlib.Algebra.Order.Monoid.Prod
import Mathlib.Algebra.Order.Group.Int
import Mathlib.Basic.Real.Basic
import Maths.Multitubes.Additive.Potentials

open Maths Maths.EdgeGraph

example {V E : Type*} [Finite E] (G : EdgeGraph V E) (weight : E → Lex (ℝ × ℤ)) :
    (∃ φ : V → Lex (ℝ × ℤ), AdditiveTransport.IsPotential G weight φ) ↔
      ∀ (v : V) (c : G.Walk v v), walkSum weight c ≤ 0 :=
  AdditiveTransport.exists_isPotential_iff_forall_closedWalk_nonpos weight
```

A potential $(x,k)$ becomes a schedule $t=x+\varepsilon k$ for small $\varepsilon>0$: a bound
that holds with room in $x$ keeps it, and one that is tight in $x$ holds by
$\varepsilon(k_b-k_a)$. This last step is not formalized. So the cycle step of the normal
form is checked by the Lean kernel, and the step from an outcome to its bounds is not.

**Offsets.** Write $a(x\to y)=d(x\to y)-d(y\to x)$. This is a gain graph over the reals.
Offsets $o$ change $d(x\to y)$ by $o(y)-o(x)$, which is switching. Balance means that $a$
sums to zero round every closed walk, and by Zaslavsky's theorem
(`hasTrivialCycleLabels_iff_exists_switch_one`) this is the same as switching to zero. The
15-operation program of COMPLETE.md tests whether one given triangle is unbalanced.
For finding any unbalanced triangle, [nine operations](LOOP.md) suffice. Their margin
with free placement is a quarter of the supremum of the triangle loop differences.

## Timing

Fix an execution on an apparatus at rest: which write every read saw and in which order
the writes landed. Call its **margin** the supremum of $h$ for which some schedule keeps at
least $h$ between consecutive operations of every thread.

**Proposition 1.** For a feasible execution the margin is the least value of

$$
\frac{-(\text{sum of the bounds round the cycle})}{\text{number of program-order steps on the cycle}}
$$

over the cycles of bounds that contain such a step, taken for the best choice of
[forwarding](LADDER.md). Cycles without a step must be negative.

*Proof.* Ask for gaps strictly greater than $h$ on the edges
between **consecutive** operations. Add $h$ to those bounds. By
Theorem 1 the system is feasible exactly while every cycle stays
negative. Taking the supremum gives the same value for weak minimum
gaps. With no cycle containing a program-order edge the margin is
unbounded. A zero-weight cycle at the limiting $h$ may prevent
attainment. $\square$

This is the minimum cycle ratio problem of Dantzig, Blattner and Rao, and Lawler. With
every bound counted as a step it is Karp's cycle mean. The cycles that attain the least
value are the comparisons of delays that the experiment tests most sharply.

| Program | Margin |
|---|---|
| ten operations, $d_{02}>d_{01}$ | $(d_{02}-d_{01})/2$ on every table tried |
| fifteen operations, one sense of a loop faster by $s$ | $s/6$ on every table tried |
| the [loop test](MOTION.md) of eight operations | $\min(\delta-\beta,\gamma-\alpha)/3$ on the table tried |
| $5d_{02}>d_{01}$ at $d_{01}=1$, $d_{02}=5$ | $5/2$; the main cycle alone would allow 4 |

The third line is the condition $3h<\min(\delta-\beta,\gamma-\alpha)$ of MOTION.md, found
there by hand. In the last line a cycle other than the one the program was built from
decides the margin. The first two formulas are observed and not proved.

## Reads that do not say which write they saw

In COMPLETE.md every step uses a fresh bit, so each read has one possible source. The
difficulty of deciding an outcome there comes from placing the parts. Here the parts are
given, and the difficulty comes from the reads.

Call a program **set-once** if every write writes 1. A bit is then 0 until the first
landing and 1 afterwards. Fix the delays from every thread to every bit and back.

**Lemma 2.** An outcome of a set-once program is possible on the apparatus exactly when
there are times for the operations, increasing along every thread, such that

- a read of 1 by a thread that has not written the bit before comes no earlier than
  $t_w+d(w\to x)+d(x\to r)$ for *at least one* write $w$ of that bit by another thread;
- a read of 0 comes strictly earlier than that for *every* such write, and its thread has
  not written the bit before.

*Proof.* A read returns 1 exactly when its thread wrote the bit earlier or some landing
is visible to it. The bounds have a solution in which no two landings coincide, because
every cycle of chosen bounds contains a strict one. $\square$

These are precedence constraints with time lags of two kinds, AND and OR, as in scheduling
(Möhring, Skutella and Stork).

**Theorem 3.** Deciding whether an outcome of a set-once program is possible on a given
apparatus with rational delays is equivalent, by reductions in polynomial time, to deciding
the winner of a mean-payoff game. This holds already when all threads are at one point of
a line, every bit is at its own distance from it, and every bit has at most two writers.

*Proof.* The max-atom problem asks for integers satisfying given constraints
$z\ge\min(x,y)+c$ with integer $c$ (stated with max and the opposite sign by Bezem,
Nieuwenhuis and Rodríguez-Carbonell). It is equivalent to mean-payoff games.

*From programs.* Clear denominators. A bound with several alternatives is a chain of
binary minima with new variables. A system with $N$ variables and integer constants has a
solution exactly when it has one with every strict bound tightened by $1/(N+1)$: fix the
alternative that each minimum attains, and then a simple cycle with a strict bound has an
integer sum below zero, which stays below zero. Multiply by $N+1$. With integer constants
real and integer solutions exist together.

*To programs.* Let $n$ variables and the constraints be given, and put $S=4(n+1)$. Each
variable is a thread. For a constraint $z\ge\min(x,y)+c$ with $c\ge1$ take a bit at
distance $(cS-1)/2$, written by $x$ and $y$ and read as 1 by $z$. For $c\le0$ take a
helper thread and two bits: one at distance 0, written by $x$ and $y$ and read as 1 by the
helper, and one at distance $(1-cS)/2$, read as 0 by the helper and written by $z$. Every
thread first does its operations as $z$ and then its writes as $x$ or $y$. A helper reads
its 1 and then its 0.

If the constraints have a solution $s$, give all operations of thread $v$ times within
$1/4$ of $Ss_v$, and of a helper within $1/4$ of $S\min(s_x,s_y)+1/2$. All bounds of
Lemma 2 hold. Conversely let $T_v$ be a time between the two halves of thread $v$ in a
schedule. Then $T_z\ge\min(T_x,T_y)+cS-1$ for every constraint. So $T/S$ solves the
constraints weakened by $1/S$ each. A simple cycle of chosen alternatives has at most $n$
edges and an integer sum, which is therefore not positive. So the constraints have a
solution. $\square$

- The problem is in NP and in co-NP. For integer delays it is solved in time polynomial in
  the size of the program and the largest delay (Zwick and Paterson). No polynomial
  algorithm for mean-payoff games is known.
- With one writer for every bit no minimum is left, and a shortest-path computation
  decides. Two writers are enough for the games.
- With the whole execution given, a shortest-path computation decides. For unrestricted
  values, deciding an outcome at one point is the testing of sequential consistency, which
  is NP-complete (Gibbons and Korach).
- The delays matter. With all parts at one point the lags are zero and a greedy pass
  decides: repeatedly schedule an operation whose earlier operations are scheduled and, if
  it is a read of 1, some writer of its bit is too.
- The earliest schedule is the least solution of a system in which reads of 1 take a
  minimum and everything else a maximum. Multitubes meets the same games in networks of
  affine maps with two players ([its Result 4](https://github.com/elazarg/multitubes/blob/main/RESULTS.md#result-4)).

## Moving parts

Every part, thread or bit, is a world line with a clock, which is any increasing labelling
of its events. For parts $p,q$ the **arrival map** $\alpha_{pq}$ sends the time of an event
of $p$ to the time on $q$ at which a signal from it first arrives. Assume that every
$\alpha_{pq}$ is an increasing bijection between the two clocks, that $\alpha_{pp}$ is the
identity, and that a relay is no faster than a direct signal:
$\alpha_{qr}\circ\alpha_{pq}\ge\alpha_{pr}$. A write by $i$ at $s$ lands on $x$ at
$\alpha_{ix}(s)$. A read by $i$ at $s$ sees the bit as it was at $\alpha_{xi}^{-1}(s)$. For
parts at rest $\alpha_{pq}(s)=s+d(p\to q)$.

**Clocks.** Relabelling every clock by an increasing bijection $\varphi_p$ replaces
$\alpha_{pq}$ by $\varphi_q\,\alpha_{pq}\,\varphi_p^{-1}$ and changes no outcome. This is
switching again, with labels in the group of increasing bijections of the line in place of
the real numbers. A choice of clocks turning all arrival maps into translations is
sufficient for stationary outcomes. [CLOSURE](CLOSURE.md) gives the
weaker necessary and sufficient conditions for the outcomes alone. [OPTICAL.md](OPTICAL.md) lists families of observers for
which this happens. One of them, in the present terms: bodies in free motion that all left
one event of flat spacetime. With the logarithm of proper time as clock, the arrival map
between two of them is the translation by the hyperbolic distance between their
velocities. So they give the outcomes of parts at rest in hyperbolic space, and the
171-operation program of [ACCELERATION.md](ACCELERATION.md) runs on them in flat spacetime.

**Proposition 4 (two parts).** Let two parts carry all the bits, and let them never meet:
$\alpha_{BA}\alpha_{AB}(s)>s$ for all $s$. Then with suitable clocks both arrival maps are
the translation by $1/2$. So two parts in any motion have exactly the outcomes of two
parts at rest at a positive distance.

[PATTERNS.md](PATTERNS.md) removes the condition that they never meet: it is enough that
they are not together for all time.

*Proof.* The round trip $h=\alpha_{BA}\alpha_{AB}$ is an increasing bijection of $A$'s
clock without fixed points. Take any increasing bijection $\varphi$ from an interval
$[s_0,h(s_0)]$ onto $[0,1]$ and extend it by $\varphi(h(s))=\varphi(s)+1$. Use $\varphi$ on
$A$ and $\varphi\,\alpha_{AB}^{-1}+1/2$ on $B$. $\square$

**Bounds.** The two primitives of COMPLETE.md keep their form, wherever the bits move. A
message from $a$ to $b$ forces $t_b\ge\alpha_{ab}(t_a)$. A link forces
$\alpha_{ba}(t_b)>t_a$. For the link: the 1 of $b$ lands after the 0 of $a$, so
$\alpha_{bx}(t_b)>\alpha_{ax}(t_a)$; if $\alpha_{ba}(t_b)\le t_a$ then
$\alpha_{bx}(t_b)\le\alpha_{ax}\alpha_{ba}(t_b)\le\alpha_{ax}(t_a)$.

**Theorem 5 (three parts).** Let $h_1=\alpha_{BA}\alpha_{AB}$ and
$h_2=\alpha_{CA}\alpha_{AC}$ be the round trips from $A$. Take the closed walk that starts
at $A$, goes round $B$ and then round $C$ by messages, and then round $B$ and round $C$ by
links, the last step being placed before the first in the program of $A$. It gives 20
operations on 8 bits, and one program for each order of the visits within the threads.

1. If one of these programs is possible, then $h_2^{-1}h_1^{-1}h_2h_1(s)<s$ for some $s$.
2. If $h_2^{-1}h_1^{-1}h_2h_1(s)<s$ for some $s$, one of these programs is possible.
3. None of them is possible for parts at rest, for any delays satisfying the
   directed triangle inequality. Symmetry is unnecessary.

*Proof.* (1) Along the walk the visits to $A$ satisfy $a_1\ge h_1(d_0)$,
$a_2\ge h_2(d_1)$, $a_3>h_1^{-1}(d_2)$, $a_4>h_2^{-1}(d_3)$ with each departure $d_k$ after
the arrival $a_k$, and $a_4<d_0$. All maps are increasing, so the composite carries $d_0$
below itself. (2) Put every bit on its first writer and leave a gap $g$ at every step. The
last arrival is continuous in $g$ and equals $h_2^{-1}h_1^{-1}h_2h_1(s)$ at $g=0$. Read the
orders off the schedule. (3) Translations commute. $\square$

**Three bodies in free motion on a line.** After two such bodies have passed each other,
the round trip from one of them is $h(s)=p+K(s-p)$. Here $p$ is the time of the pass and
$K=(1+v)/(1-v)$ for relative speed $v$. For $s$ after both passes

$$
h_2^{-1}h_1^{-1}h_2h_1(s)=s-(p_1-p_2)\Bigl(1-\frac1{K_1}\Bigr)\Bigl(1-\frac1{K_2}\Bigr).
$$

So in an experiment that begins after the passes, the walk that goes round $B$ first can
close exactly when $C$ passed $A$ before $B$ did, the walk that goes round $C$ first in
the other case, and neither if all three passed at one event. That last case is the one
that is as good as at rest. For speeds $3/5$ to either side, $p_2=-1$ and $p_1=0$:

```
thread 0:  a := 1;  b := 1;  read c;  d := 1;  e := 1;  f := 0;  read g;  h := 0;  read h;  read f
thread 1:  read b;  c := 1;  h := 1;  e := 0;  read e
thread 2:  f := 1;  a := 0;  read d;  g := 1;  read a
```

Every read returns 1 in a schedule that starts at time 1, and by Theorem 5 in no schedule
of parts at rest. Between the passes the sign is the opposite one in this example, so the
statement is about experiments that begin after them.

On a line with the three bodies in fixed spatial order, [11 operations
on two cells](SHORT.md#one-program-for-a-route-comparison) suffice to
compare the two orders. One cell has to be on the middle line.
The saving comes from passing directly between the two outer bodies,
which takes exactly as long as relaying through the middle one. For
arbitrary geometries that direct route can be strictly faster.

**On a line in general.** Use the null coordinates $u=t-x$, $v=t+x$. A world line is the
graph $v=f(u)$ of an increasing function. Take $u$ as the clock of every part. A signal to
the right keeps $u$, so its arrival map is the identity. A signal to the left keeps $v$,
so from $B$ to $A$ it is $f_A^{-1}f_B$. This is also the round trip from $A$ while $A$ is
on the left.

- The fixed points of $f_A^{-1}f_B$ are the meetings of $A$ and $B$.
- Free motion is an affine $f$. Constant acceleration is a fractional linear $f$.
- The remaining freedom is $f\mapsto\psi f\varphi^{-1}$ for all parts at once, the
  conformal maps of the plane. Choosing it so that one part has $f(u)=u$ gives the radar
  coordinates of that part (Minguzzi).

So parts with constant accelerations on a line have round trips in the group of
fractional linear maps. Networks of such maps, their fixed points and their least
solutions are what Multitubes computes under the name of Möbius networks (its Results 5,
6, 11 and 12).

**What decides an outcome.** The bounds are now $t_b\ge F(t_a)$ with increasing maps $F$,
and the sum round a cycle has no meaning.

**Proposition 6.** Let every bound be weak and let the graph of bounds be strongly
connected. There is a schedule with time $s$ at a chosen operation exactly when no closed
walk of bounds through that operation carries $s$ forward.

*Proof.* Give every operation the supremum of what the walks from the chosen one carry to
it. It is finite, since a walk back carries it to at most $s$. The maps are continuous, so
every bound holds. $\square$

For translations this is the cycle condition, at any $s$. In general the set of good $s$
depends on the semigroup that the round trips generate. Theorem 5 is the smallest case in
which that semigroup shows something that no table of delays has.

## What is new and what is not

- The correspondence is a restatement. It puts the cycle step of the normal form under a
  theorem that Lean has checked.
- Proposition 1 is the classical cycle ratio. Only its use here is new.
- Theorem 3 rests on known equivalences. A search found consistency testing studied for
  given sources of the reads and for NP-hardness, and found no link to mean-payoff games.
- Theorem 5 and the program are new as far as a search shows. The first half of
  Proposition 4 is Milne's: any two observers can set their clocks so that signals take
  the same time both ways. Echoes that commute whatever the clocks are in Walker (1959).
  See [PRIOR](PRIOR.md). The
  description of a line by increasing functions is the radar picture and is classical.
  The statement about bodies leaving one event is the empty open universe of
  [OPTICAL.md](OPTICAL.md).
- No person has read the proofs.

## Checks

```
.venv/bin/python -B observation/physical-memory/network_check.py --show   # about 5 seconds
```

- Lemma 2: on 400 random set-once programs and tables the bounds agree with the model, in
  which every landing order and every source of every read is tried.
- Theorem 3: 60 satisfiable and 60 unsatisfiable random systems give programs that are
  possible exactly in the first case. All 60 schedules built from solutions replay with the
  outcome, and 30 of the programs are also decided by the model.
- Proposition 1: the four margins of the table, each bracketed within one part in a
  thousand by exact linear arithmetic, and the first two on 12 random tables each.
- Bodies leaving one event: for 500 random pairs in three space dimensions the logarithm
  of the ratio of arrival to emission time is the hyperbolic distance of the velocities.
  The schedule of the 171-operation program is placed on three such bodies and a bit, and
  its 111 signals are checked to travel on light rays of flat spacetime.
- Theorem 5: the round trips and their composite are computed from light rays in exact
  arithmetic. The program above replays with every read returning 1. It is refuted on 60
  random tables of delays, symmetric and not. After the passes the walk with the two
  bodies exchanged does not close from any of 800 starting times.
- Constant acceleration gives a fractional linear $f$ at 1000 points.

The Lean example was checked separately against a build of Multitubes and is not part of
the script.

## Not settled

1. A statement like Theorem 4 of COMPLETE.md for moving parts: which families of arrival
   maps have the same outcomes. Settled in [PATTERNS.md](PATTERNS.md): those on which the
   same finite patterns of events occur.
2. Whether a fixed program, with no choice of orders, detects that two round trips do not
   commute. The comparison programs of COMPLETE.md are fixed because the trips there
   commute.
3. Bodies in free motion in space that never meet. Their arrival maps are not affine and
   the composite of Theorem 5 was not computed.
4. Horizons, where arrival maps are not onto. Proposition 4 fails there. Settled in
   [HORIZONS.md](HORIZONS.md): two lines that never meet show the number of legs a signal
   can make between them, and nothing else.
5. The margins of the curvature programs.
