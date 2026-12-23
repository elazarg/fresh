# What makes something a part of a computation?

[Project map](../README.md) · [Proof register](../RESULTS.md#fc) · [Background](../LITERATURE.md#experiments-and-computational-parts) · [Original thought experiment](../what-is-returned.md)

**A theory to try to break.** Start with an apparatus. Tell us how
to prepare it, which interventions can be made, what can be read,
and what other systems must continue to work. Can we derive its
computational states, its independent parts and the operations we
can safely substitute?

A useful answer would predict the result of **an experiment we did
not use to construct the description**. For example, can a machine
that preserves the answer today be lent to someone who will press
a switch tomorrow? What would force us to revise the description?

These are finite classical models. The theorems are conditional.
The proposal to use them as a starting point for understanding
physical computation is open to criticism. No claim of priority.

## What can an observation change?

[One lamp and hidden resets](folding.md) settle FC37.
A difference between two devices can require $k$ distinct
buttons on one uninterrupted run. With survival probability
$p$ per press, order $p^{-k}$ work is enough. To attain
that time a prescribed button order per trial needs order
$k^2$ device states. Let the lamp direct later presses
and [order $k$ states suffice](order-memory.md).

[A noisy reference](noisy-return.md) is kept apart from a
reversible computation. It can be compared with a returned
strip of borrowed bits and a short record. At fixed positive
noise and correlation, a record of $\lceil\log_2 n\rceil$
bits can force linear depth on the ring. If the writer
can see only the shifted data while making the record,
[order $\sqrt n$ depth suffices](private-addresses.md).
The final reviewer sees the returned strip in both cases.

## What changes when the reader has to move?

[Four hidden switches](moving-tests.md) give a binary decision.
The reader must distinguish two disjoint edges from a path
using matching sizes. With one switch change per move,
a fixed experiment needs order $n\log n$ moves. To reduce
that to order $n$, the amount of feedback depends on how
often the reader can look.

| Reading budget | Feedback bits needed up to an additive constant |
|---|---:|
| After every move | $\log_2\log_2 n$ |
| Order $\log n$ readings | $2\log_2\log_2 n$ |

In either case one message after two sweeps suffices. The
reader uses it to select tests that separate the possible
active names.

## What makes one bit worth more than another?

[One bit can choose a walk](message-shape.md). On six buttons
either a parity or a majority leaves 32 candidates. The majority
permits a 31-step walk. Every parity costs at least 34. Two
families whose entire cost profiles agree under full feedback,
even with arbitrary independent partners, have a limiting cost
ratio of $20/17$ when the reader must withhold two bits.
For a **single** system at that shortfall, the
[sharp linear-to-arbitrary travel ratio](linear-penalty.md)
is $7/6$ in the limit. The additive penalty also has an exact
formula for every shortfall.

[One short message can also choose a batch of tests](fixed-scores.md).
In graph reconstruction the reader can fix a linear first list,
then use logarithmically many bits to select the rest. If each
score is determined by the induced graph, one fixed list suffices.
The query bounds allow expensive planning and decoding.

## Can the same apparatus serve different users?

[Two persistent answers](shared-outputs.md) can each erase
exponentially many inputs on one apparatus exactly when their
four-name supports intersect in at most one name. Here each answer
has two disjoint possible pairs. The tests with single partners
recover precisely the support, leaving the pairing hidden.
Allow more representations for one answer and the number of
partners needed to expose an obstruction can grow without bound.
With **two pairs for every answer** the
[original bound](bounded-obstructions.md) is finite.
[Seven answers per test](seven-answers.md) suffice.

[When can measurements be added?](hidden-degrees.md) Even when
a joint measurement loses contributions, splitting both sides
of a test can locate the conflicts. The [decoder](score_decoder.py)
learns bounded-degree graphs in polynomial time and linear
adaptive queries from scores that include matching sizes and
principal matrix ranks. Only a degree bound is needed.

## What must a finished computation keep doing?

In [the local erasure experiment](erasure-rate.md) every input
must reach one common pair by the deadline. If the pair must
then stay fixed, an apparatus with three contacts per row
can erase only quadratically many inputs in the time available.
If the machine can alternate between two disjoint pairs, it
can erase exponentially many, given enough objects. The exact
condition on a [persistent display](erasure-rate.md#fc56--exactly-which-readers-force-slow-erasure)
is whether it can hide such an alternation. The distinction
disappears with a fourth contact.

In [the observer experiment](efficient-counts.md), the question
was whether arranging the tests needed exponential planning.
A [deterministic decoder](count_decoder.py) now recovers the
dynamics up to reversal in linear queries and polynomial time.
It uses aggregate scores to certify which measurements can be
made together without interfering.

## How much does it matter who chooses the next test?

Three experiments from the companion collection `alien` led to
these questions. The notes here include the starting rules.

* [Who disappears next?](cascades.md) A count of distinct replies
  hides the names of the duplicates. Even the full table misses
  a global reversal that can decide extinction.
  Learning everything the counts can tell us takes order $n$
  adaptive tests or order $n^4$ fixed ones. A single additional
  row intervention resolves the reversal.
* [Where should the next press go?](feedback-search.md) A message
  independent of the answer cuts the search exponent in half.
  To predict costs with partners we recover a sorted list of
  movement costs. It distinguishes two equal-length searches even
  when they have the same number of targets.
* [How fast can a machine forget?](local-erasure.md) With one
  pair of objects identified at a time, every feasible budget
  of lost observations has a prefix code and conversely. At
  equality four simultaneous histories constrain the deadline.

## Connections to the rest of the workspace

A change can preserve every observation of an isolated device and
still be exposed by the operations of a neighbor. Four earlier
experiments let us turn that statement into different predictions.
In each case it matters whether the proposed replacement works
**in the presence of a fixed reference**.

| Earlier experiment | What travels across the boundary | Result to check |
|---|---|---|
| [Invisible flips](../../observation/invisible-flips/invisible_flips.md) and [cyclic time reversal](../../time/cyclic-time-reversal/arrow.md) | The same list of pair counts controls both a spatial ambiguity and the signal of a time-direction experiment. | [Pair dials](pair-dials.md) show that one calibrated step reveals a hidden bias for any marking not fixed by a two-step shift. One fixed test address makes reversible return cost linear depth. |
| [Gauge groups](../../geometry-physics/gauge-orders/NOTES.md) and [word-equation counts](../../algebra/word-equation-counts/NOTES.md) | Changing register coordinates is possible exactly when moves of one factor can add a central period to another, respecting the reference state. | [Nonabelian registers](shears.md) settles exact ambiguity. The older examples can agree on the numbers of decompositions for every number of copies and disagree on word equations or surface motions. |
| [Conjugacy-class walks](../../observation/conjugacy-class-walks/NOTES.md) on those same gauge groups | A return to horizontal zero lets an observer compare the relative phases of two random devices. | [Two calls](class-readers.md) can expose a replacement that passes every test with either component alone, even when no relabelling identifies their laws. |
| [Clocks sharing observations](../../time/blind-sampling/sharing.md) and [loss of contrast](../../time/blind-sampling/contrast.md) | Participants can learn something together that no smaller group can learn, and a reset can erase their common evidence. | [Shared controls](coalitions.md) classify how many distinct buttons may be necessary and find the exponential cost of an unobserved reset. |

The links have limits. An intervention that stabilizes a point
of a permutation action, a marked physical site, and a second
stochastic device supply different kinds of reference. The proofs
use different mechanisms. The common design question is which
additional operation would invalidate a proposed equivalence.

## Can we test a replacement one neighbor at a time?

With four hidden states, **five buttons can be necessary**. One
button changes, but every experiment missing any one button gives
exactly the same law in the two versions. Even an unlimited number
of calls and readings cannot help. Under detailed balance, three
buttons suffice on the same number of states. [FC24–25](coalitions.md)
derive the sharp bounds from the space of predictions and explain
why the ability to reverse a statistical test matters.

There is a second cost. If $k$ buttons are required and every
press independently resets the machine with probability $1-p$,
an uninterrupted sequence of at least $k$ presses must occur.
[FC27](coalitions.md#fc27--how-much-of-a-long-test-survives-random-erasure)
gives the resulting lower bound. [FC30](hidden-resets.md) attains
order $p^{-k}$ total cost even without visible reset flags.
An internal bit travels around a ring. Checkpoints on the same
lamp allow the tester to rule out most interrupted runs early.
This compares the best possible devices in each model.

## An experiment with four switches

[Download the offline explorer](https://raw.githubusercontent.com/elazarg/fresh/main/complexity/explorer.zip),
open `complexity.html` and select **Four switches**. Or open the
[standalone experiment](switches.html) from a checkout. All four
steps also work on paper.

Four independent switches flip four bits $a,b,c,d$. A lamp labelled
$ab$ reports $a\oplus b$. Add lamps in the order below, retaining
the old ones. First find the smallest deterministic machine that can
predict every lamp under every future sequence of presses. Try to
split its memory into registers updated independently by different
groups of switches. A lamp can read several registers.

| Lamps | Predictive states | Finest groups in a smallest simulator | Hardest replacement, in readings |
|---|---:|---|---:|
| $ab,cd$ | 4 | $ab$ and $cd$ | 4 |
| Add $ac$ | 8 | $abcd$ together | 6 |
| Add $a$ | 16 | $a,b,c,d$ separately | 8 |
| Add all remaining parities | 16 | $a,b,c,d$ separately | 2 |

Try the row with eight states. Flipping all switches is
invisible. **No proper nonempty subset** of those flips is invisible.
In a product of independent registers, a word returning to the
initial state would do so separately in each register. That gives
an immediate contradiction to any split. Yet one extra bit of
memory lets us split the very same computation.

The last column is a second experiment with a **uniform hidden**
starting setting. Compare components that flip fresh random subsets
at each use. Count the fewest individual lamp readings needed to get
different transcript probabilities, in the worst case over
distinguishable pairs. Arbitrarily many presses, calls and adaptive
decisions are free. The last two rows have identical predictive
states, actions and finest groups. What changed is how directly
a distinction can be measured. See [the split test](parts.md)
and [the reading theorem](replacement.md#new-readings-without-new-states).

## What can a computation learn before it learns the answer?

[Directing a read](directing-reads.md) turns any finite decision
problem into a choice of which bit to read first. A useful hint can
be independent of the final answer. When three records supply the
hint, the alignment of their clocks can determine its value. The
note includes a standalone check and a comparison with the lamps.

## What if nobody names the switches?

[The deadline experiment](deadlines.md) gives a second way to infer
a part. List the transformations feasible within one tick, two ticks
and so on, with no labels telling us which are primitive. Seek registers
whose individual actions can be combined **at the same deadline**.

On four bits with the same 16 distinguishable states and the same
eventual flips, the answers can be very different.

| Operations available in one tick, with later ticks composed freely | Finest independent split under this test |
|---|---|
| At most one bit flip | One register. Any two useful registers would compete for the tick. |
| One flip allowed in each of two disjoint pairs | Two uniquely determined registers, one per pair. |
| Any subset of flips | 840 inequivalent decompositions into four binary registers. |

The [uniqueness theorem](deadlines.md#a-symmetry-that-obstructs-identification)
identifies the symmetry that makes the last case ambiguous. For
translations on at least two bits, assuming one-tick moves generate
the group, ambiguity occurs exactly when some nonidentity move
can be added to **every** feasible move at every positive deadline
without changing feasibility. More parallel freedom can erase
evidence of which parts were originally wired together.

[What if the tables are incomplete?](noisy-registers.md) Removing
a single row can destroy every exact split. Nevertheless on the
paired switches a fixed percentage of arbitrary errors is correctable.
With random allowed moves in unknown linear coordinates, even the
number of clean examples needed to recover $r$ pairs is only
[about $9.638r$](pair-threshold.md). The polynomial-time method
so far uses quadratically many. [Corruption of just one known bit](pair-noise.md)
connects efficient recovery to learning parity with noise.

## The proposed description

Keep three things separate.

1. **What a state predicts.** Identify two preparations if every
   permitted common future control word gives the same readings.
   For deterministic readings this equivalence is preserved by
   every control. The classes are the smallest exact predictive
   states. In a reset experiment they can also be represented by
   histories starting from the reset.
2. **What can be done to it.** Keep the actions on these states,
   the specified primitive interventions and the actual readers.
   For a physical implementation also keep which actions can be
   realized locally and together, and which preparations are
   available. These are inputs to the theory. A quotient alone
   cannot recover them.
3. **What has to survive a use.** Name the external records, allowed
   future questions and the time of handoff. A single current answer,
   a predictive state and the original microstate can each be the
   right object to return in different experiments.

This description carries composition rules. If $q:X\to Y$ sends a
physical configuration to its predictive state, a deterministic
operation $f$ has a well-defined action $\bar f$ there precisely when

$$
                 q(x)=q(x')\implies q(fx)=q(fx').
$$

Then $qf=\bar f q$ and consecutive operations induce the composition
of their actions. A failed implication supplies two preparations
and, by definition of $q$, a distinguishing suffix after $f$.
For example, if only the parity of two toggled bits is visible,
$00$ and $11$ agree. Resetting the first bit exposes their difference.
Adding reset to the controls forces a new state description.

For memoryless stochastic actions the corresponding condition is
equality of the output **laws on classes** within each input class.
When it holds, the induced kernels multiply, and reading a lamp
selects the compatible classes. If an external record is retained,
keep its **joint** law with the classes. Applying the kernel to
the device coordinate gives the next joint law whenever the
internal random choices are fresh and independent of the record.
This rule fails for a hidden seed shared between calls. Two uses
of one random bit flip always cancel, while independent fair flips
cancel half the time. The one-call matrices agree.

This gives a concrete test of a proposed computation. Specify the
encoding, the actions the observer supplies, and the readings in
advance. Check these implications under changes of preparation
and composition. A trace labelled after it happened supplies
almost none of this evidence. A lookup table or a clock can pass
for suitable tasks. Whether the operations needed to encode and
decode have already done the work is a separate physical question.

## A prediction across the models

[ER171](../erasure/one-record.md) places a random borrowed strip
alongside data on a ring. Move all data one site clockwise by
reversible local gates. Divide the strip into three equal arcs.
A lamp reports the parity of the majorities of corresponding
triples. Compare the original and returned strip under the same
later interventions, unavailable to the circuit.

| What is required at handoff? | Depth on the aligned ring |
|---|---|
| Same lamp reading now | Two layers suffice |
| Same lamp reading now and after **any one** possible press | Linear in the circumference |
| Same readings after arbitrary further presses | Exactly the same requirement as the preceding row |
| Same entire strip | Linear in the circumference |

The switch model predicts which changes are invisible under
**all** future presses. The degree of the lamp polynomial tells us
that one press already checks the full requirement. The geometry
of those invisible changes then determines the order of the running
time. [One more use](future.md) gives the proof and a graded test.
With $k$ independent random sites, each toggled by a fair coin, the
best probability of failure at depth $d$ is of order
$\min(1,k/d)$ for $8\le d\le n/36$ on this ring. One comparison
is made at the end. Testing **all** possible single presses is
much stronger than testing one randomly selected press.

The same apparatus has at least three intelligible decompositions.
The gate geometry has neighboring sites. The mixed differences
of the lamp detect triples. The smallest predictive simulation
places **all** toggle controls in one block. A theory identifying
these three kinds of parts would give wrong predictions even here.

## Four attempts to challenge the theory

| Claim under review | Independent check or possible rejection |
|---|---|
| [Parts inferred from controls](parts.md) | With a known state bound and reset, recover the transition table by short trials. Check proposed splits by commutation and deletion. Three changes in the same pair's split status as two-bit sensors are added would contradict the independent toggle model. |
| [Detecting replacement](replacement.md) | With a full-support invariant preparation, reversible controls and fresh mixtures of those controls, the least number of readings distinguishing any pair is even. An odd minimum rules out the joint assumptions. The finite check independently searches transcript spans over arbitrary repeated uses. |
| [Identifiable motion](transport.md) | For any permutation of the middle arc, use pair interventions to recover triples. A geometric matching test predicts the order of optimal exact depth. One depth-$d$ circuit with arc length $L\ge60d$ and no matching of winding $-1$ within $5d$ would refute the lower bound. |
| [The role of preparation](audit.md) | Require the original strip back bit for bit. For arbitrary correlated preparations, bounded depth at a fixed success target is equivalent to a common set of sufficient mass missing at least half the patterns on each fixed-length interval. Equal local entropies can still hide logarithmic versus linear depth. The hard preparations require nonuniform tables. |

These are predictions about controlled experiments. A finite sample
can reject a well separated statistical prediction. Certifying exact
equality of transcript laws or a **minimum** over all experiments
requires additional assumptions or mathematical analysis. A theorem
can fail because of a proof error. A device violating a theorem's
prediction can instead expose a wrong assumption about the device.
The two forms of evidence should be recorded separately.

## Questions that would change the theory

* **How much of the intervention list can be inferred?** Naming the
  simultaneous pressing of two independent buttons as one indivisible
  operation can destroy a split. The [deadline theorem](deadlines.md)
  bypasses that choice for transitive reversible controls with no
  common central period. [FC14](shears.md) resolves the exact
  ambiguity test for arbitrary transitive actions. Can we count
  all the splits when one register's correction affects another
  correction?
* **What if the actions themselves are uncertain?** [FC21](noisy-registers.md)
  assumes the move group and its action are known. Given only noisy
  lamp histories and a state bound, under what separation and
  preparation assumptions can we recover an action whose predictions
  remain accurate after further uses? Can every accurate model then
  require a large joint register even for nearly independent controls?
* **How much feedback is actually used?** [The order count](order-memory.md)
  records how many different plans a trial might follow. How
  many decisions must be communicated across all the aborted
  trials too?
* **Does visible motion survive less regular geometry?** [The transport
  proof](transport.md#what-the-proof-leaves-open) uses two aligned arcs.
  Try independent permutations of both other arcs, or tolerate a fixed
  probability of a wrong return.

## Review and replay

From the repository root run

```sh
.venv/bin/python -B research/track.py --check FC
```

This runs the twenty-nine check scripts plus registered prerequisites.
The proofs, finite checks and negative examples have different
scopes. The scripts do not prove the asymptotic results. The
[research log](../../research/LOG.md) records the independent lines
of investigation, the critical reading of ER171–174 and the
additional reviews of the transport and deadline arguments. The physical
interpretation remains a proposal. This work does not establish a
criterion separating every computation from every other physical
process.
