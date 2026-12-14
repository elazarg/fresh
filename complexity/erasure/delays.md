# Which changes require a counter?

[Individual versus simultaneous error](random-classes.md) · [Progress sketch](progress.md) · [Classifier](../GENERAL.md#run-the-classifier)

A machine reports a bit after each letter. Its update is reversible
given the letter, tick and free random program. For each fixed word
of length at most $n$, all reports together must be right with
probability at least $1-\epsilon$, where $0<\epsilon<1/2$ is fixed.
How many times must the machine reserve another $\log_2 n$ bits?

Take the reachable minimal complete DFA. Work on the live states $D$,
those reachable from a cycle. Call the answer at $q$ its color $f(q)$.
After a constant literal prefix the state lies in $D$.
A **delay** from $q$ to $p$ is a word $w$ such that
$$
 qw=pw=p,\qquad f(qz)\ne f(pz)\text{ for some prefix }z\text{ of }w.
$$
Allow $z$ to be empty. A machine starting in $q$ can be distinguished
from one starting in $p$ during the block. At the end both machines
are at $p$, ready to repeat the block.

Give ordinary edges weight zero and add a weight-one edge for each
delay. Let $j$ be the largest path weight on $D$. In the absence
of internal collisions all positive edges go strictly between
components. Throughout the bounds on width, constants can depend
on the task and tolerance.

**Main consequences.** For either of the following classes the
optimal simultaneous width is $\Theta((n+1)^j)$.

* Individual answers cost bounded memory and the answer changes at
  most a constant number of times along any run. This includes all
  Boolean combinations of fixed subsequence tests. See ER112.
* Every idempotent of the live transition monoid is central. This
  includes all commutative regular tasks, even those whose answers
  change without bound. See [ER114](group-layers.md#er114--central-idempotents).

For example with blanks, the question “have exactly one $a$ and at
least one earlier $b$ occurred?” can flip twice. It has one delay
along a longest path. Before the first $a$, waiting through two
$a$'s already ends in permanent rejection. The transient acceptance
inside that block can be detected, but counting another delay would
require leaving the block in a state that can still change its answer.
The algorithm now obtains degree one for the entire
[marked alternating family](progress.md#er110--one-counter-can-serve-many-marked-observations)
directly from transition tables.

## ER111 · A lower bound by delayed blocks

Assume no internal collision, since otherwise [ER103](random-classes.md)
already gives linear bits. The parameter $j$ is computable in polynomial
time from a DFA. For each $p$, search backwards in the synchronous
square from $(p,p)$, remembering whether a color difference was
seen. A pair $(q,p)$ with a difference gives the extra edge. Compute
the longest weighted path on the component DAG.

Every implementation needs $\Omega((n+1)^j)$ states. Take a path
with $j$ delays. Each target $p$ has a nonempty loop. For each delay
start its phase at the preceding delay target, or for the first phase
at some cyclic state reaching the first source. Use a fixed prefix
to reach that first cyclic state. In a phase let $C$ loop at the
phase start, $v$ lead from there to $q$, and $w$ witness the delay.
Repeat $C,w$ to equal positive lengths, preserving the witness prefix.
Choose one of the $k$ words
$$
                        C^i v w^{k-i},\qquad 0\le i<k.
$$
Each ends at $p$ at the same tick. The source $q$ itself need not
have a loop. Moving the wait **before** $v$ is essential in that case.

Take two of the $k^j$ inputs and their last differing phase. Immediately
after the later $v$, the earlier run is already at $p$, since an
integral positive number of $w$ blocks has elapsed for it. The later
run is at $q$. Their remaining inputs agree, and at the end of $z$
their outputs differ. For each fixed program all inputs with entirely
correct answers therefore have distinct final states. Otherwise invert
the common suffix back to the different outputs. Averaging over programs
gives width at least $(1-\epsilon)k^j$. Take $k$ proportional to $n$
for fixed $j>0$. The case $j=0$ is immediate.

Assign each state $q$ the **rank** $r(q)$ equal to the maximum weight
on any path ending there. It cannot decrease and is constant in each
component. In particular if $qe=p$ for an idempotent word action $e$
and the ranks agree, then $f(q)=f(p)$. Otherwise the word itself
would be a delay.

## ER112 · Bounded answer changes

Assume the backward test also passes. Equivalently by
[ER102](random-classes.md#er102--two-tests-determine-the-individual-error-class)
a single requested answer costs bounded memory, and the action on
$D$ is a block group. Suppose every component has constant color.
Then simultaneous width is $O((n+1)^j)$.

**What the sketch guarantees.** Strengthen [ER108](progress.md#er108--a-sketch-that-never-gets-ahead)
in two ways. Demand exact guesses at both ends of each transition
between components, as well as at startup. There are only a bounded
number of these input-determined ticks. Also every non-abstaining
guess $u$ can reach the truth $q$ by an **idempotent** action. Indeed
in the notation of ER108 the observed support $T$ satisfies
$T Z H X=S X$. The multiplier is idempotent because
$$
                       (Z H X)^2=Z H (X Z) H X=Z H X
$$
using $XZ=H$ and $H^2=H$. Passing through the quotient preserves
idempotence. All these statements hold together on a single event
of probability at least $1-\epsilon$.

**Know the rank.** Use one counter modulo $n+1$ per threshold
$1,\ldots,j$. At each tick after startup increment it if the new
guess is present and its rank reaches that threshold. The current
level is the maximum of the startup rank and the thresholds with
positive counters. No threshold starts early. At each rank increase
the guess is exact, so no threshold starts late. Thus on the good
event the level is always correct.

**Know the color.** Keep one answer bit initialized at startup.
Take the guesses just before and just after each update. If both
are present and **each guessed rank matches the level at its own
tick**, XOR the answer bit with the difference of their colors.
Otherwise do nothing.

Every XOR that is performed is correct. A matching rank forces
agreement in color by the idempotent observation in ER111. Whenever
the true color changes, the transition necessarily crosses components,
so both guesses are exact and the XOR is performed. This handles
arbitrarily many intervening abstentions.

**Reversibility.** From the new sketch and counters undo the counter
increments and compute the old sketch by inversion. Thus both guesses,
levels and the XOR mask are available without reading the answer bit.
Undo the XOR. These updates are invertible even on bad coin choices.
The literal prefix and the fixed-size sketch and answer registers
contribute only a constant factor.

This yields the exact leading coefficient $j$ in bits. A Boolean
combination of fixed subsequence tests satisfies the hypotheses
directly. Each test flips at most once, and the individual-error
field sketches of [ER106](random-classes.md#er106--counting-visible-changes-instead-of-transitions)
run in parallel with divided tolerances.

### What makes an intermediate difference count?

Use states Start, Pending, Pulse and Dead with a blank everywhere.
Start loops on $c$ and advances on $a,b$. Pending loops on $b$, goes
to Pulse on $c$ and to Dead on $a$. Every nonblank leaves Pulse for
Dead, which is absorbing. Only Pulse accepts. The word $cc$ sends
Pending and Dead to Dead, displaying different colors after its first
letter. There is no repeatable block from Pending ending at Pulse.
The maximum is one delay, including the edge from Pulse to Dead.
The two-test [classifier](regular_classes.py) checks the individual
condition. Earlier methods gave a range from one to two. In this
case even [group separation within fixed levels](group-layers.md)
alone gives two. The XOR rule gives one.

[Finite checks](check_layers.py) · [Beyond bounded variation](group-layers.md)
