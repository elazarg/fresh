# Detailed reading guide

[Project map](README.md) · [Result index](RESULTS.md) · [External comparisons](LITERATURE.md)

This longer guide preserves the sequence of research questions from 13 December 2026. For changes in status use the linked register.

A useful question to start with is **what must still be possible after
this step?** If a later question could force different answers after
two histories, the machine needs a way to distinguish them. If it can
read the input again, it might recover the distinction later. If it
has one pass, it has to preserve enough now. If it can ask another
question first, it may discover which distinction matters.

The same question applies to a whole computation used as a component.
A loop might repeat only when the component returns one particular
answer. How quickly can it return **that** answer, and what does
speeding it up cost on the others?
[What survives composition?](structural-complexity/composition.md)
asks how much a caller needs to know.

The [research review](REVIEW.md) assesses the original fifteen projects,
identifies gaps in the evidence, and proposes five experiments.

## Recent results

**When do yes-or-no tests suffice?** With polynomial-length
addresses on the replacement, preserving polynomial costs for
standalone Boolean functions preserves every unique joint output
if the independent helper has [a short description](structural-complexity/helper-size.md)
or supplies [independent coordinates](structural-complexity/helper-cube.md), even
arbitrarily many. [DT68](structural-complexity/conflict-core.md)
combines them. A short projection need only preserve the constraints
that prevent conflicting outputs. Separately, [menu sizes](structural-complexity/menu-size.md)
have a sharp linear threshold for a constant replacement factor.

**What does a probe address buy?** Two binary devices can
[agree on every standalone function](structural-complexity/functions-only.md)
while equality with an independent input costs $t$ versus
$2^{\Theta(t)}$. [Polynomial address length](structural-complexity/short-equality.md)
rules out that jump for equality. A [quadratic gap](structural-complexity/compact-lists.md)
survives even with short addresses, polynomial private storage
and exact agreement on every standalone search task.

**How much does uniqueness buy?** With binary probes, devices
that agree on every standalone search cost can differ
[quadratically for a unique bit](structural-complexity/rectangle-transfer.md) and
[exponentially for a choice between two bits](structural-complexity/private-paths.md).
[DT51](structural-complexity/forgetting.md#dt51--growing-the-alphabet-and-the-cost-together)
bounds how much timing information a caller needs as the number
of answers grows.

* [What budgets survive loss of branch timings?](structural-complexity/forgetting.md)
  The worst possible loss turns $T$ into $T(T+1)/2$. For a
  fixed number of answers, estimating every full-path caller's
  cost within a constant factor takes only order $\log\log D$
  bits about a component of standalone cost at most $D$.

* [When does standalone equivalence survive composition?](structural-complexity/exclusion.md)
  With polynomially many possible answers, exclusion tests
  characterize polynomial replacement under interleaving. With
  more answers, [one lookup between two probes](structural-complexity/commitment.md)
  separates devices that tie on every standalone search task.
  A version with finite private memories charges callers for
  writing and running their request programs.

* [A noisy guess helps compute one predetermined bit](structural-complexity/defect-search.md).
  For an OR of disjoint ANDs the comparison reverses at **nine**
  positions per noisy word. The cost of finding one false literal
  follows from a two-location decision problem. At eight positions
  there are [further obstructions](structural-complexity/boolean-barriers.md)
  for symmetric functions and for every Boolean function through
  ten signs.

* [Knowing the prior changes the best simulation](structural-complexity/prior-gap.md).
  On six hidden rows two plausible formulas for optimal use of
  a device have different exact values. A task beating the smaller
  bound would need correlated answer signs under every hard distribution.

* [Can noisy information help when it certifies nothing?](structural-complexity/noisy-address.md)
  **Yes, even without external data.** For one task, reading
  approximate signs is enough to choose a place to look for
  exact evidence. The ratio of the two optimal expected costs
  approaches $9/8$ on total search problems. For a wider class
  of binary devices, [one adaptive experiment](structural-complexity/experiment-ratio.md)
  determines the sharp ratio over every number of copies.

* [What belongs to the problem itself?](structural-complexity/intrinsic.md)
  The full advantage of one family is impossible on any task
  on the answers alone. With external data [a joint task](structural-complexity/shared-budget.md)
  can exploit independent replacements at a fraction of the cost
  of separate tasks, even for a fixed pair of devices.

* [Five ordinary states never settle](erasure/five.md).
  A forward check reproduces the [review's finite maxima](erasure/ER9-review.md)
  for reversible width. At five states an apparent plateau lasting
  52 steps ends. The lower bound must improve infinitely often.

* [How expensive is a constant advantage?](structural-complexity/accessibility.md)
  A device can deliver its answer in three probes, yet fully
  exploiting its one-eighth query advantage can require
  exponentially many external reads in worst expectation.
  [The forced distribution](structural-complexity/forced-law.md)
  of first questions fixes the minimum budget within five probes.

* [Can a finite computation pay the full replacement price?](structural-complexity/attainment.md)
  This is decidable with private coins and zero error.
  [Two possible terminal bills](structural-complexity/attainment.md#decision-rule)
  suffice, even if the original computation has many different
  running times. [Complexity bounds](structural-complexity/attainment-size.md)
  and an [exact implementation](structural-complexity/attainment.py).

* [When the caller has private coins](structural-complexity/private-coins.md)
  a simulator must explain all its replies by one distribution
  of source inputs. [Two devices can reverse order](structural-complexity/erasures.md)
  across all callers. [One eighth of a query](structural-complexity/unattained.md)
  is a sharp price no finite client pays. [How fast can it be approached?](structural-complexity/rate.md)
  The [exact solver](structural-complexity/expected_cost.py)
  computes the price from the two tables.

* [When can one device replace another?](structural-complexity/online.md)
  The maximum extra query cost over all callers equals the
  initial credit needed to answer requests online. [One bit on unrestricted data](structural-complexity/short-test.md)
  can expose the whole difference. [Independent substitutions](structural-complexity/replacement-cost.md)
  add exactly. [Any finite search problem](structural-complexity/unrestricted.md)
  can be made Boolean at a fixed additive cost.
* [What must physics supply for computation?](physical-computation.md)
  Locality, effective prediction, reliable operations and the
  missing resource bound in MIP* = RE.

* [Which times survive composition?](structural-complexity/calls.md)
  Equal optimal mean costs for every prior and identical worst cases
  can hide [linear versus quadratic loop costs](structural-complexity/masked.md).
  [One preview bit](structural-complexity/returning.md) pays off
  only when the caller can return to the data.

* [An equilibrium set as storage](equilibrium-storage/README.md)
  makes each noisy one-use experiment a group test. Reconstructing
  $d$ arbitrary bits costs order $d\ln d$ answers. When the game
  itself is a symbol, [a single extra state](equilibrium-storage/addresses.md)
  can replace permission to make false positives.

* [Two states and fresh coins](complexity-field-test/promise/comparisons.md)
  need order $2^N/N$ agreeing comparisons for two-thirds success
  when the alphabet size is $N$. [Every fixed width](complexity-field-test/promise/repetition.md)
  still needs superpolynomial time. [Polynomial time](complexity-field-test/promise/amplifiers.md)
  needs order $\log\log N$ bits. [Three states](complexity-field-test/promise/ordered.md)
  need at least $\exp(\Omega(N^{2/7}))$ pairs.
* [Feedback and recall](independent-set-search/feedback.md) separate
  using a bit to select a test from using it to decode answers.
  [One feedback bit](independent-set-search/one-bit.md) gives an
  exact formula for every archive size.
* [A threshold for reversible computation](erasure/sharp.md)
  depends on the variance of one input's score and how fast
  another can correct its fluctuations. [Equality at the
  threshold](erasure/endpoint.md) costs [order $(\ln\ln n)^{3/2}$
  extra bits](erasure/integral.md). [Alternating two alphabets](erasure/portfolio.md)
  can keep overhead bounded when either alone fails.

## Three places to start

1. [Before counting](structural-complexity/before-counting.tex)
   asks what a description of a task must preserve when the task
   becomes a component. One key in 27 ordered gaps takes five binary
   comparisons. Three independent keys in three gaps each also have
   27 outcomes, but take six when each comparison can address only
   one list. The allowed questions matter.
2. [What crosses the cut](what-crosses-the-cut/architecture.tex)
   turns a history into the function it leaves to be computed. On
   independent, unrestricted inputs with exact answers and free
   transitions, the number of different such functions gives the
   exact state count. Reading another symbol simply restricts that
   function. This gives an actual optimal algorithm in this model,
   though its lookup tables may be enormous.
3. [When does a computation need memory?](complexity-field-test/promise/timing.md)
   shows where that explanation fails. Under a promise, two histories
   may be safe to merge because no common legal future separates them.
   Merging can destroy the ability to compute tomorrow's best summary.
   Every individual cut can take one bit while one pass takes linear
   memory. Even the full list of individual minima and the peak memory
   together can miss which allocations work.

## Projects by the question they ask

| Question | Project | What to take from it |
|---|---|---|
| Where do registers come from? | [Computational parts](foundations/README.md) | One control experiment has distinct decompositions by physical adjacency, interaction in the readout and independent updates in a smallest simulation. |
| What produced the count? | [Complexity generators](complexity-generators/NOTES.md) | Naming a possibility, visiting every possibility and combining independent choices lead to different cost rules. This is a synthesis of known ideas. |
| When may one component replace another? | [Structural complexity](structural-complexity/before-counting.tex) | Specify the permitted surrounding computations. Require a distinguishing experiment for every difference a proposed description keeps. [A decision tree interface](structural-complexity/calls.md) gives such a description for adaptive calls. |
| What can one equilibrium experiment read? | [Equilibrium storage](equilibrium-storage/README.md) | A public choice turns KFOL's grid into a set of independently addressable bits. The [cost of remembering the game](equilibrium-storage/addresses.md) depends on which errors are allowed. |
| What does the mean hide? | [Comparison profiles](comparison-profiles/comparison-profiles.tex) | A family of weighted depth costs retains arithmetic information about independent gap searches that disappears in a single number. |
| What must survive a boundary? | [What crosses the cut](what-crosses-the-cut/what-crosses-the-cut.tex) | One source repeated $n$ times can need $3^n$ states for a tuple of independent answers or just four for parity with a shared future. [Five workloads](what-crosses-the-cut/aggregation.tex) |
| How expensive is forgetting? | [Erasure](erasure/README.md) | A reversible register needs the entire past to report the latest bit. [Tolerating errors](erasure/last-bit.md) changes the rate and adds a logarithmic correction. With free randomness, [the order of independent jobs](erasure/order.md) can change that correction. |
| How expensive is it to keep memory minimal? | [Update cost](update-cost/README.md) | A redundant cache bit can reduce peak work exponentially. Keeping one bit of irrelevant history can save still more. The bounds allow every encoding at every step. |
| When may the past be discarded? | [Return budgets](complexity-return-budgets/return-budgets.tex) | For exact balance, distinguish what the remaining input can still cancel. All irreparable pasts can share a rejecting state. |
| Can we predict storage before seeing measurements? | [Field test](complexity-field-test/README.txt) | The sealed forecasts test selected families. [Promise examples](complexity-field-test/promise/tradeoff.tex) test the separate obligation that summaries must update. |
| Does this describe familiar programs? | [Princeton algorithm sample](princeton-algorithm-sample/eight.tex) | In cycle detection the surviving part of a forest is the partition into connected components. Compare that with the state the implementation actually stores. |
| What is feedback worth? | [Independent-set search](independent-set-search/NOTES.md) | When the fully adaptive depth is $d$, one batch can need $d(d+1)/2$ tests. Two batches always suffice with at most $2d$ tests. |
| Which elementary operations are powerful? | [Algorithm first](algorithm-first/README.md) | Simple exchanges can forbid reusable copies of a bit. A shared decomposition tree detects that obstruction. Even the last allowed instruction can [alter merge costs](algorithm-first/laws/xor-readout.md). |
| Can information be routed, copied or reread? | [Galactic hints](galactic-hints/SURVEY.md) | Inspect the model before importing any bound. [Rereading inputs](galactic-hints/followups/memory-over-time/README.md) can invalidate a cut argument. Parts of this branch depend on external claims the notes mark as unchecked. |
| What determines time to equilibrium? | [Auction relaxation gaps](auction-relaxation-gaps/NOTES.md) | Two markets with the same complete histogram of assignment costs can have different relaxation exponents. The connections among alternatives matter. |
| What changes when resources are occupied over time? | [Queueing and scheduling](queueing-scheduling/NOTES.md) | Interruptions, persistent memory and uncertainty about completion are explicit costs. A capacity calculation needs a causal policy to realize it. |

## Three experiments worth pursuing

**Charge the work of maintaining a minimal memory.** On short streams
[a spare bit for one tick](update-cost/probes.md) can replace an
exponential search with one read of a table. The [ordinary gate
question](update-cost/short.md) leads to a different problem.
If deciding existence were cheap, would that also make it cheap
to number a set of known size with no gaps?
The difficulty of *finding* the minimum width from the task description
is a separate quantity. The [cubic counting theorem](what-crosses-the-cut/degree.tex)
concerns that one.

**Price a second use of randomness.** With many blocks carrying the
same answer, [public coins](complexity-field-test/promise/fractional.md)
can reduce memory from linear to constant. [Private coins](complexity-field-test/promise/private.md)
can fail to do so for every number of blocks. Charge a bounded public
seed and private working memory separately. This makes the familiar
phrase “a random bit” operational. The machine's future access to
that bit matters.

**Charge the search for a certificate.** Take a fixed collection of
possible answers and change only the language of admissible questions.
Compare the smallest evidence certifying each answer, the cost of
finding it, and the number of feedback rounds. The
[independent-set example](independent-set-search/NOTES.md) supplies
an exact starting point. A [two-batch result](independent-set-search/feedback.md) prices
the memory of answers. A further question is how much delay in
the arrival of feedback a computation can tolerate.

The common test for an explanation is a prediction under a change to
the machine. What changes if we reorder inputs, delay feedback, charge
for a copy, require an update after every symbol, or forbid a reread?
A proposed invariant earns its place by answering such questions.

[Research register](../research/README.md) · [Recent results](../RESEARCH.md) · [Selected results in this directory](TOP5.md)
