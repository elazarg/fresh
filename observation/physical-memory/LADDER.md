# Which memory model does each physical assumption give?

**Follow-up.** [The shared-location converse](INVERSE.md) gives a
reconstruction theorem and a zero-delay counterexample. [Forward results](FORWARD.md)
prove the arbitrary-delay and moving claims and establish the seven-operation
boundary by finite reduction. The single-writer RA row requires motion
in general. The fixed broadcast comparison fails at twelve operations.
[Limits of the observations](LIMITS.md) qualifies the quantum and hardware
claims below. The tables here report the original finite comparisons.

A shared location is treated as a place. A write issued at time $t$ lands at the place at
$t+\omega$. A read at time $t$ sees the place as it was at $t-\rho$. A thread reads its own
writes that have not yet come back into view. An execution (program order, which write each
read returns, and the landing order of writes) is **realizable** if some real event times
produce it. This is the forward question; [NOTES.md](NOTES.md) asks the converse, what the
outcomes determine about the delays.

Each physical assumption below turns out to be one named memory model, and each assumption
dropped loses a named axiom. Statements marked *exhaustive* were compared on every execution
of every program whose threads have lengths (2,2), (3,2), (3,3), (2,1,1), (2,2,1), (2,2,2) or
(2,2,1,1) on two locations, plus (2,2,2) on three: 244,703 executions. They are finite
checks, not general proofs.

| Assumption on the world | Memory model | Evidence |
|---|---|---|
| All threads and locations at one point | sequential consistency | definition |
| One place for all locations; threads at any distance, moving slower than signals | x86-TSO, exactly | proof below |
| Places anywhere, delays arbitrary | only "a read precedes the later writes of its thread" survives of program order | exhaustive, proof sketch |
| Places anywhere, signals at the maximal speed (delays are distances in a metric space) | the two rules below on top of the previous line | exhaustive, three ways |
| Each location sits at its only writer; threads in a metric space | release-acquire consistency (RA) when threads may move; fixed positions give less from twelve operations on | [proof](FORWARD.md); fixed positions agree with RA on 44,437 single-writer executions up to six operations |
| No world at all | load buffering and its relatives | proof |

## One place is TSO

Let a thread be at distance $d(t)$ from the place, with $|d'|<1$ in units where signals have
speed 1. Use $s=t-d(t)$ as the thread's clock; it is increasing. A read at $s$ sees the place
at time $s$. A write at $s$ lands at $s+2d$, and landing times are increasing. That is a
store buffer with arbitrary first-in-first-out delays. Conversely a store-buffer run with
operation times $s_k$ and landing times $L_k\ge s_k$ is realized by $d_k=(L_k-s_k)/2$ at
$t_k=(s_k+L_k)/2$, and consecutive writes satisfy the speed limit because both $s$ and $L$
increase.

The same change of clock moves the whole delay to the read side. Store buffers and load
buffers are one model in two clock conventions, and only the round trip $\rho+\omega$ is
observable. `ladder_check.py` confirms on 300 executions that rescaling all delays and adding
one clock offset per thread and one per location changes no verdict.

With a **fixed** distance per thread the model is stricter than TSO. Each constraint is a
difference of event times, so an execution is realizable exactly when every cycle of
`po ∪ rf ∪ mo ∪ fr` has negative weight, where a write-then-read step of thread $i$ weighs
$-2d_i$ and a read-then-write step $+2d_i$. The four-thread test `relay-SB` in the table is
allowed by TSO and needs $d_0>d_2$.

## Arbitrary delays: everything except load buffering

**Claim.** An execution is realizable by some non-negative delays (first-in-first-out per
thread and location) exactly when each location alone is sequentially consistent and there
is no cycle in

`rfe ∪ mo ∪ fr ∪ (read, later write of the same thread) ∪ (same thread, same location, same kind)`.

*Exhaustive: no exception.* Sketch: give every write a landing time and every read a view
time. Issue times enter the constraints only as view ≤ read, read < later operation, and
write ≤ landing, so every cycle of constraints leaves a thread through a write and enters
it through a read.

This is the model of the Shasha–Snir family that keeps only read→write pairs. So geometry
can produce every relaxation in that family except one. Tests built only from read→write
steps (`LB`, `3.LB`, `WWC`) need a negative delay.

## Signals at the maximal speed

If a write lands at the **first** moment its place can know of it, and a read sees the
**last** state of the place that can have reached it, two more rules hold. Call a point of a
location its state at the landing of a write or at the view of a read.

1. If a thread writes $w$ and later writes $w'$, and $w'$ reaches a point $p$ of the location
   of $w$, then $w$ has landed by $p$.
2. If a thread reads $r'$ and later reads $r$, and a point $p$ of the location of $r$ reaches
   $r'$, then $r$ sees at least $p$.

"Reaches" is the closure of the relation in the previous section together with these rules.
*Exhaustive, three ways that agree without exception:* the rules as stated; the definition
(first arrival, last departure, any causal order); and a linear program asking for a fixed
table of distances obeying the triangle inequality.

Fixed tables stop being enough at eight operations. Message passing twice between the same
two threads with the roles of $x$ and $y$ exchanged needs the route through $y$ to be both
shorter and longer than the route through $x$. It satisfies the rules and no fixed table
realizes it, so the threads have to move.

## The classic tests, by the delay table they need

`python ladder_check.py` prints the full table. "planar" is the fraction of random
arrangements of threads and locations in a square that realize the weak outcome.

| Test | Needs | planar |
|---|---|---|
| SB, 3.SB | nothing: every arrangement of distinct points | 1.00 |
| R, RWC | every arrangement except degenerate collinear ones | 1.00 |
| MP, 2+2W, IRIW, 3.2W, relay-SB | an inequality between path lengths | about 0.5 |
| W+RWC | an inequality between path lengths | about 0.95 |
| ISA2 | an inequality between path lengths | about 0.05 |
| S, WRC | a delay table that breaks the triangle inequality | 0 |
| LB, 3.LB, WWC, LB-by-order | a negative delay | 0 |

The triangle inequality acts in both directions. It makes `R` and `RWC` available almost
everywhere and makes `S` and `WRC` impossible. For message passing the condition is
$d(0,Y)+d(1,Y)<d(0,X)+d(1,X)$: the location written second lies inside the ellipse through
the first, with the two threads as foci. `S` and `2+2W` both relax a write→write pair, yet
one is metric and the other is not, so a metric world is not a model of the Shasha–Snir
family.

## Release-acquire against these worlds

* With each location at its only writer and threads at fixed points of a metric space, the
  realizable executions are exactly the RA-consistent ones on 44,437 single-writer
  executions up to six operations. A signal then cannot be overtaken by a relay.
  [FORWARD.md](FORWARD.md) proves the equality at every size when threads may move, and
  gives a twelve-operation RA execution that no fixed positions produce.
* With locations at third places, the world loses the RA axiom *a write that
  happens-before a read is seen by it*. All 1,093 executions that the metric rules allow and
  RA forbids break it, so the metric rules together with that axiom lie inside RA. Message
  passing is the smallest such execution.
* RA allows 139 executions that no metric world realizes. 138 need a non-metric table. The
  smallest has five operations:

  | Thread 0 | Thread 1 | Thread 2 |
  |---|---|---|
  | `a := x` (reads 2) | `y := 2` | `x := 2` |
  | `y := 1` | `x := 1` | |

  with final `x = 2`, `y = 2`. The last one, `LB-by-order`, needs a negative delay:

  | Thread 0 | Thread 1 | Thread 2 | Thread 3 |
  |---|---|---|---|
  | `a := y` (reads 2) | `b := x` (reads 2) | `x := 2` | `y := 2` |
  | `x := 1` | `y := 1` | | |

  with final `x = 2`, `y = 2`. It is load buffering routed through the write order.
* Strong release-acquire (RA plus an acyclic union of happens-before and write order) allows
  no execution that needs a negative delay, and two that need a non-metric table.

That RA admits behaviours no implementation shows is known for `2+2W`; that test is metric
here. The executions above are a different set.

## The converse

[NOTES.md](NOTES.md) proves that the outcomes of all tests determine a table of delays
between labs up to one scale and one clock offset per lab. That theorem has one channel per
ordered pair of labs.

* *By reduction.* Give each thread $i$ one location $L_i$ that only it writes. Thread $j$
  sees a write of $i$ exactly when it was issued at least
  $D(i,j)=\omega(i,L_i)+\rho(j,L_i)$ earlier, and a register written with increasing values
  carries the same information as a stream of fresh bits. So the theorem applies and the
  outcomes determine $D$ up to scale and thread offsets.
* *Expected, not checked.* With every location and every choice of writer, the signed-walk
  argument should give all sums $D_L(i,j)=\omega(i,L)+\rho(j,L)$, $i\ne j$. With three or
  more threads these give the round trips,
  $\rho(i,L)+\omega(i,L)=D_L(i,j)+D_L(k,i)-D_L(k,j)$, and then the whole table up to scale,
  one offset per thread and one per location. With two threads the round trips need tests
  in which both write the same location.
* *Checked.* Those changes of the table preserve every verdict (300 executions).

## Entanglement

`quantum_check.py`.

* **No effect on registers.** Suppose each operation, when it runs alone, has exactly one
  legal answer, and operations may be absent. If the operations finish before any signal
  passes between them, no-signalling forces each to give its solo answer, because its
  marginal cannot depend on whether the others ran. So entanglement, or any no-signalling
  resource, implements nothing that "answer as if alone" does not. Reads and writes are of
  this kind. The latency bound for sequential consistency (read time plus write time at
  least the signal delay) is a consequence of no-signalling alone. Checked by linear
  programming over all no-signalling behaviours for 300 random two-party specifications.
* **An effect on relational objects.** Take the Mermin–Peres square as an object with two
  operations, `row(r)` and `col(c)`: three signs each with prescribed product, agreeing on
  the shared cell. Either order of the two operations is a legal sequential history. Two
  shared Bell pairs answer all nine input pairs correctly with no communication; the best
  classical strategy answers eight. So this object is linearizable with instantaneous
  operations only with entanglement.
* **Load buffering as a causal inequality.** Give each thread of `LB` a private bit to
  write. The weak outcome is each thread reading the other's bit: winning "guess your
  neighbour's input" with certainty. Any process with a definite causal order wins with
  probability at most 1/2. Relative to program order, the one relaxation that geometry
  cannot produce is the one that violates a causal inequality.

## On real cores

`relay_sb.c`, on a six-core x86-64 virtual machine under other load; one session,
indicative only. The prediction before the runs was that the relayed outcome is orders of
magnitude rarer than SB or absent, although TSO allows both. Threads are pinned, start each round together with a random offset of up to 200 spin
steps (one step is 2.2 ns), and every round uses untouched cache lines.

| Test | Rounds | Weak outcome |
|---|---|---|
| SB, write and read adjacent | 2,000,000 | 147,140 |
| SB, 110 ns between write and read | 2,000,000 | 2,107 |
| SB, 220 ns or more between write and read | 2,000,000 each | 0 |
| relay-SB, one hop | 30,000,000 | 275 |
| relay-SB, two hops | 30,000,000 | 7 |

The time a write stays in flight has a soft deadline between 110 and 220 ns. The relayed
outcome needs the write to outlast two cache-line transfers. Per round it is several
thousand times rarer than SB, and a second hop makes it about forty times rarer again. A
repeat of the first row gave 58,721, so rates vary by a factor of a few with machine load.
The program needs six processors.

## Refutable statements left open

Status: 1 to 3 are settled in [FORWARD.md](FORWARD.md) and [INVERSE.md](INVERSE.md) (1 holds
with motion, 2 holds and eight is sharp, 3 holds for positive delays). 4 and 5 are refined in
[LIMITS.md](LIMITS.md). What tests say about the shape of space is in
[DIMENSION.md](DIMENSION.md).

1. The three exhaustive identities hold at every size. Soundness of each has an argument
   above; completeness is only observed.
2. Fixed metric tables realize every execution of the maximal-speed world with at most
   seven operations (true up to six, false at eight).
3. For shared locations the outcomes determine the delay table up to scale and one clock
   offset per thread and per location.
4. On hardware, the rate of the relayed outcome equals the tail of the SB window at the
   duration of the relay.
5. For read/write registers, entanglement gives no latency advantage in any arrangement of
   operations in spacetime, not only when all are mutually out of reach.

## Running

```
.venv/bin/python -B observation/physical-memory/ladder_check.py     # about 3 minutes; --quick about 1
.venv/bin/python -B observation/physical-memory/quantum_check.py
gcc -O2 -pthread observation/physical-memory/relay_sb.c -o /tmp/relay_sb && /tmp/relay_sb 1 30000000 200 0 0
```
