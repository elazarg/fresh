# Mathematical search notes

## 15 December 2026 · Repeated parity prices arbitrary callers

[The composition result](complexity/structural-complexity/long-computations.md)
answers which single-operation price controls long computations
in the deterministic probe model without private rows. With a
bounded-error randomized replacement and a hard cap, the answer
is the worst **zero-error mean** of one operation. Repeated
parity alone forces this rate. Even exponentially close optimal
Shannon scores can coexist with an unbounded rate on full cubes.

[Product limits](complexity/structural-complexity/many-answers.md)
and [count boundaries](complexity/structural-complexity/count-boundaries.md)
give proposed answers to amortization questions for classical
queries. See the [equation-by-equation comparison](complexity/LITERATURE.md#which-amortized-limits-are-known).
At error one third, detecting one yes among $n$ bits needs
$\lceil n/2\rceil$ queries in the worst case. Requiring a
growing sublinear number of yeses needs $n-o(n)$.

Two other branches progressed. [A hidden order](complexity/structural-complexity/shared-vector.md)
gives $\Omega(t^3/\log t)$ simultaneous replacement without a
helper when private rows are allowed. [Designated visits](complexity/erasure/marked-visits.md)
give a sharp bound of three halves of a pass on typical pairs
of orders when an observer with small memory can identify one
designated read per address.

## 15 December 2026 · How far does an information test need to look?

[Two Shannon comparisons](complexity/structural-complexity/balanced-cells.md)
can certify a bounded-cost randomized implementation of every
probe, even between menus with no inclusion. Fix error $C/m^2$
bits on $m$-bit addresses, for each prior. Test depth one
and one further depth of order $\log(2+C)$. The trick is
to leave one name just enough room in its leaf to carry
a [sample of the hard inputs](complexity/structural-complexity/protected-samples.md).
The conclusion is for one probe when inputs are their own labels.

[Hidden rows](complexity/structural-complexity/hidden-rows.md)
show that even private coins can leave the full replacement
exponent $2+1/q$ intact when the devices agree on deterministic
search tests. [Exact agreement](complexity/structural-complexity/exact-threshold.md)
also needs order $\log t$ deadlines per test to guarantee a
quadratic cost at source depth $t$.

[Adaptive reads](complexity/erasure/sparse-cuts.md) take
at least four thirds of a pass for typical pairs of orders
with sublinear memory. The upper bound is three halves.
Any program achieving it must vary the total counts of visits
to each list substantially, even allowing each bit to help
predict its own count.

## 15 December 2026 · What changes when a caller chooses the next read?

[Exact deadline tests](complexity/structural-complexity/exact-levels.md)
still allow the full exponent $2+1/q$ for each fixed $q$, even
with short addresses. To force a quadratic guarantee under
bounded stretch takes [order $\log t$ deadlines](complexity/structural-complexity/deadline-threshold.md).
[Randomly choosing which column to omit](complexity/structural-complexity/random-omissions.md)
saves a factor equal to the number of devices on the exact
examples, even with zero error and expected probe cost.

[Adaptive visits](complexity/erasure/visit-counts.md) save
half a pass on every pair of the conflicting quadratic orders.
With sublinear space, typical pairs require nearly two passes
on any fixed schedule. The counts of visits must vary widely
even if one forgets when they occurred.

[Testing information at two depths](complexity/structural-complexity/anchor-entropy.md)
puts a logarithmic upper bound on the randomized cost of an
extra predicate. The proof uses a distribution chosen to
leave exactly one leaf for a diffuse set of inputs.

## 15 December 2026 · How many different times must a test observe?

[Timing of partial answers](complexity/structural-complexity/deadline-levels.md)
gives a hierarchy. Require every standalone search test with
up to $q$ distinct deadlines to transfer within a fixed factor.
For one unique answer after many independent substitutions,
the sharp exponent in deterministic probe depth is $2+1/q$.
The lower bound survives vanishing relative overhead. With one
deadline we have [exact agreement](complexity/structural-complexity/exact-depths.md)
and still the exponent three.

[Shannon scores](complexity/structural-complexity/universal-entropy.md)
through any fixed number of calls can hide a predicate that
needs order $\log N$ calls even with randomization. The error
bound depends on the number of budgets checked.

[Reversible computation in two orders](complexity/erasure/explicit-orders.md)
can save half a pass by leaving one bit behind. For typical
orders with sublinear working memory, any such saving requires
linear entropy in the sets of addresses accessed in a constant
number of time blocks.

## 14 December 2026 · Computing the right answer at the wrong time

[Replacing independent devices](complexity/structural-complexity/omitted-column.md)
can take almost the cube of the original depth for one
Boolean answer. This holds even with logarithmic addresses
when every standalone search task costs within a factor
tending to one. Preserving the deadlines for partial answers
instead gives a sharp quadratic ceiling.

[Memory at two times](complexity/erasure/advance-answers.md)
has a related obstruction. Let $s$ bits arrive between two
checkpoints. At the second, the machine can need the space
for all $2^s$ possible requests, even after seeing the actual
one. This gives the sharp exponent at a sufficiently long
audit, with twice the individual loss allowance.

[Shannon measurement](complexity/structural-complexity/tilted-entropy.md)
gives an inverse-square precision threshold in the address
length for replacing a requested binary call. [Signed path
weights](complexity/galactic-hints/path-concentration.md)
give a constraint on every sufficiently fast exact Walsh
circuit. Almost every output has to concentrate two units
of canceling weight on a vanishing fraction of the inputs.

## 14 December 2026 · Which choices have to work together?

[One machine at two successive times](complexity/erasure/compatible-cuts.md)
need not fit the two separately optimal memories. At zero excess
predecessor loss the boundary is between one and two future
letters of evidence for an auditor. With a [small positive
allowance](complexity/erasure/spending-loss.md) there can be
a gap from two states to arbitrarily many even when every
string has positive probability. [Linear sources](complexity/erasure/correlated-streams.md)
give an exact interval packing problem.

[One lamp](complexity/foundations/order-memory.md) can direct
a test through a machine that forgets its state at random.
At optimal time, letting the reading choose among $L$ button
orders reduces the state requirement from order $k^2$ to
order $k^2/L$ for $1\le L\le k$.

[Two custodians](complexity/foundations/private-addresses.md)
keep a record of a reversible computation. A logarithmic
message can require linear depth if both output strips are
available at writing time. With separate outputs and fixed
positive noise and correlation, square-root depth suffices.

## 14 December 2026 · When making a test and moving to it cost different things

[Four hidden names](complexity/foundations/moving-tests.md)
give a binary decision separating movement, readings and
feedback. With matching sizes visible after every move,
linear movement requires $\log_2\log_2 n+O(1)$ bits to
direct the experiment. If we can afford only logarithmically
many readings, the leading feedback term doubles.

[The linear message penalty](complexity/foundations/linear-penalty.md)
has a sharp additive formula for every shortfall. With two
bits withheld, the largest limiting travel ratio is $7/6$.
[Compatibility](complexity/foundations/seven-answers.md)
now takes at most seven answers per test, down from a bound
above two billion.

## 14 December 2026 · Which distinctions survive a limit on feedback?

[Two searches agree under every independent extension](complexity/foundations/message-shape.md)
when the reader can send the full measurement. Withhold two
bits and their costs approach a ratio of $20/17$. With one
bit available, a majority can save exponentially many presses
over any parity by changing the geometry of the search.

[Bounded tests for sharing](complexity/foundations/bounded-obstructions.md)
follow from an obstruction on a line of thirteen answers. Every
answer must have two disjoint possible representations. With
a growing number of representations this conclusion fails.

[Learning graphs in two batches](complexity/foundations/fixed-scores.md)
works even for arbitrary rational scores on connected sets.
One short message selects the second batch. For ordinary
matching size and principal adjacency rank, a fixed linear
list suffices. A typical list of independent sparse tests
can fail against the general model.

## 14 December 2026 · How much can partner tests tell us?

[Shared outputs](complexity/foundations/shared-outputs.md) give
a complete test for two persistent answers, each with two disjoint
representations. Both run at full speed precisely when they
share at most one name. Testing one partner at a time recovers
the support exactly. Three such answers can fail together.
With more representations for one answer, obstructions can
be arbitrarily large.

[Finding the measurements that add](complexity/foundations/hidden-degrees.md)
uses a split on both sides of a query to recover hidden pair
scores. Principal adjacency ranks and matching sizes now admit
linear adaptive reconstruction in polynomial time given only
a degree bound.

## 14 December 2026 · What must remain true after computation ends?

[Keeping the answer readable](complexity/foundations/erasure-rate.md)
can limit the speed of erasure. With three contacts per row,
a reader that can hide two disjoint pairs permits exponential
capacity in time. Every other reader forces quadratic capacity
when objects are plentiful. The same work gives the full loss
curve and the joint dependence on time and object count.

[Learning a rule from counts](complexity/foundations/efficient-counts.md)
now has a deterministic polynomial-time decoder at optimal linear
query cost. A general result recovers edge multiplicities between
groups from the sizes of matchings. Each stage certifies at least
half the unresolved names for simultaneous tests.

## 14 December 2026 · What can an experiment tell us to do next?

[Counts can hide a global reversal](complexity/foundations/cascades.md).
After any deletion we see how many different opinions remain.
These numbers determine the entire update rule up to one exchange
of roles. Choosing tests adaptively takes order $n$ queries.
With tests fixed in advance the optimum is order $n^4$. One more
kind of intervention selects the right rule.

[Feedback independent of the answer](complexity/foundations/feedback-search.md)
can halve the exponent in a search. The cost that composes is the
list of weights of independent directions. Two searches of length
six need twelve and fourteen moves with the same partner.

[A local law of forgetting](complexity/foundations/local-erasure.md)
realizes exactly the losses allowed by prefix coding. Tracking
four histories together gives a sharp deadline at minimum loss.

## 14 December 2026 · Can a machine tell that history survived?

[One lamp can match the order of cost of a reset flag](complexity/foundations/hidden-resets.md).
A bit moves around a ring while a repeating sequence of checks
lets the tester abandon most broken runs. The construction uses
quadratically many states and pays for fresh preparations.

[Recovering hidden switch pairs](complexity/foundations/pair-threshold.md)
has a sharp clean threshold around 9.638 observations per pair.
[One known unreliable bit](complexity/foundations/pair-noise.md)
embeds learning parity with noise. Even with clean equipment,
receiving approximate averages of small groups can require
exponentially many queries where raw examples allow an efficient
algorithm.

## 14 December 2026 · How much history must the controls share?

[Five buttons on four states](complexity/foundations/coalitions.md)
can expose a replacement invisible to every four-button experiment.
The sharp bound drops when each control commutes with its own
time reverse. [An experiment with hidden resets](complexity/foundations/coalitions.md#fc28--recognizing-a-history-that-survived)
gives the best achievable exponential rate for reliable detection.

[Learning the registers](complexity/foundations/noisy-registers.md)
separates exact factorization of a damaged table from recovery of
the original split. With unknown linear coordinates a quadratic
system finds switch pairs from random allowed moves.

## 14 December 2026 · What can a reference expose?

[The cross-subject map](complexity/foundations/README.md#connections-to-the-rest-of-the-workspace)
joins the latest computational results to earlier experiments.

* The same pair counts govern [invisible flips, a test of time
  direction and the cost of returning a strip](complexity/foundations/pair-dials.md).
* [Exact ambiguity of independent registers](complexity/foundations/shears.md)
  depends on which central moves can be supplied by another factor.
  The word-equation and gauge groups give examples with explicit counts.
* [Two random devices](complexity/foundations/class-readers.md) can
  agree on every history in isolation, yet one call to each on the
  same state distinguishes them from two calls to the first.

## 13 December 2026 · Testing a device one bit at a time

**When do yes-or-no tests suffice?** With polynomial-length
addresses on the replacement, preserving polynomial costs for
standalone Boolean functions preserves every unique joint output
if the independent helper has [a short description](complexity/structural-complexity/helper-size.md)
or supplies [independent coordinates](complexity/structural-complexity/helper-cube.md), even
arbitrarily many. [DT68](complexity/structural-complexity/conflict-core.md)
combines them. A short projection need only preserve the constraints
that prevent conflicting outputs. Separately, [menu sizes](complexity/structural-complexity/menu-size.md)
have a sharp linear threshold for a constant replacement factor.

An input formed by taking the majority reply to each probe can
violate the helper's promise. It can still define an unambiguous
standalone function if every pair of short runs has a common real
witness. Sampling a few real helpers then gives a test that settles
many of the remaining inputs at once. For a full cube of independent
bits a different argument counts the unread coordinates on surviving
leaves. The unresolved case combines a large private input with
restrictions on its possible bit strings.

## 13 December 2026 · The cost hidden in an address

**What does a probe address buy?** Two binary devices can
[agree on every standalone function](complexity/structural-complexity/functions-only.md)
while equality with an independent input costs $t$ versus
$2^{\Theta(t)}$. [Polynomial address length](complexity/structural-complexity/short-equality.md)
rules out that jump for equality. A [quadratic gap](complexity/structural-complexity/compact-lists.md)
survives even with short addresses, polynomial private storage
and exact agreement on every standalone search task.

The address counts because it bounds how many different histories
of a given length the replacement device can exhibit across **all**
algorithms. A small enough collection lets us find one function
that makes progress on every large set of surviving candidates.
The proof counts reads, allowing unlimited local work to find
this function.

## 13 December 2026 · Asking for one bit

**How much does uniqueness buy?** With binary probes, devices
that agree on every standalone search cost can differ
[quadratically for a unique bit](complexity/structural-complexity/rectangle-transfer.md) and
[exponentially for a choice between two bits](complexity/structural-complexity/private-paths.md).
[DT51](complexity/structural-complexity/forgetting.md#dt51--growing-the-alphabet-and-the-cost-together)
bounds how much timing information a caller needs as the number
of answers grows.

The unique bit forces two runs that meet at the same pair of inputs
to agree. This lets the caller discard a constant fraction of the
remaining candidate rectangles per round. With a choice of valid
bits that inference can fail. [The equality example](complexity/structural-complexity/gates.md)
also shows why a count of probes without a bound on their reply
sizes can miss the cost of this inference.

## 13 December 2026 · How much can a caller forget?

[DT42–44](complexity/structural-complexity/forgetting.md)
show how a cost class can emerge from a requirement on what
information can be hidden. For full returned paths through
independent calls, losing all branch timings except each
worst case turns an optimum $T$ into at most $T(T+1)/2$.
The smallest downward-closed class of budgets containing linear
work and stable under that loss consists of polynomial bounds.
For a fixed factor and $q$ answers, a summary needs just
$(q-1)\log_2\log_2 D+O(1)$ bits at standalone cap $D$.
The error factor survives arbitrary depth.

[DT45–49](complexity/structural-complexity/exclusion.md)
ask what changes when the caller can consult other inputs
before committing. For polynomially many possible answers,
the cost of excluding one candidate from any specified subset
characterizes preservation of polynomial query cost. At larger
alphabet sizes [two devices agree on every standalone relation](complexity/structural-complexity/commitment.md)
but can cost three versus $N$ when paired with a lookup table.
The operation separating them is the ability to retain the
same row across an intervening lookup.

These are results about resource accounting and access to
finite devices. The serial version has polynomial versus
exponential work in the address width of a supplied memory.
The input representation and who may inspect it are essential.

## 13 December 2026 · Finding a false literal and choosing a prior

[DT39–40](complexity/structural-complexity/defect-search.md) give
a total monotone Boolean function where a device slower at reading
the individual signs is faster overall. Ask whether any of five groups
of 48 signs consists entirely of ones. Every input is allowed and
the output is a single bit. A word with one minority among nine
positions beats a word with one blank and one answer. At eight
positions the blank device wins on **every** OR of disjoint ANDs.
[DT38](complexity/structural-complexity/boolean-barriers.md) rules
out other simple eight-position witnesses.

The critical cost is how much work falls on each good literal while
searching for one defect. Exact optimization on two possible defect
locations gives $1/2+2/m+1/m^2$ for a word of length $m$. The same
priority order is optimal for every pair simultaneously.

[DT37](complexity/structural-complexity/prior-gap.md) separates the
two optimizations in the asymmetric device comparison. The smaller
bound suffices whenever some hard distribution has independent
answer signs. Whether correlations can force a larger ratio remains
open even for the six-row example.

## 13 December 2026 · A guess can locate a proof

[DT31](complexity/structural-complexity/noisy-address.md) answers
the intrinsic comparison. Each source word has one minority position
among eight. One read never certifies its majority, and the replacement
wins on the sign itself. Yet on search tasks involving only the majority
signs the replacement can cost almost $9/8$ as much. Every input is
legal. Every output must be correct.

The first probes point to a record that either accepts or claims the
guessed address is far from the true one. A false claim can be refuted
by finding one bad split in a tree of counts. On hard inputs the records
are honest, so the replacement has to find a genuinely close address.
The construction spends exponentially many devices on the records.
Whether a single uniquely determined bit can witness the reversal
remains open.

[DT32–33](complexity/structural-complexity/experiment-ratio.md)
compute the sharp ratio against erasures for binary sources whose
hidden arrangements within each answer are related by symmetry.
The decisive experiment maximizes the total variation between its
two transcript laws divided by its **cheaper** expected cost.
For a single minority position the reversal begins at length seven.
At length three the best experiment sometimes stops after a guess.

## 13 December 2026 · What belongs to the problem itself?

[The standing question](complexity/structural-complexity/intrinsic.md)
asks how much work goes into creating the circumstances in which
a useful distinction can be exploited. Try removing the client's
external data entirely. For the Fibonacci devices, **no relation
on any number of answer signs** attains the full replacement price.
With external data, every hard input at full price admits an output
valid for all signs. Finding one can still be expensive.

[DT29](complexity/structural-complexity/shared-budget.md) answers
the [review's](complexity/REVIEW.md) budget question. With $k$
copies of the same 16-row source and four-row replacement, getting
within a hundredth of a query of the total price costs order $k$
jointly versus order $k^2$ separately. The price adds. The cost
of using it can be shared.

In a separate [reversible memory calculation](complexity/erasure/five.md)
the five-state lower bound stands still from depth 45 through 97,
then improves three times in succession. At every finite depth
it must eventually improve again. The proof also bounds the limit
to 17 decimal places.

## 13 December 2026 · The cost of using an advantage

[DT26](complexity/structural-complexity/accessibility.md)
exhibits a constant advantage that is attained but costs
exponentially many queries to use fully. A source with $O(n)$
rows and questions has a fixed price of $1/8$ against a
four-row replacement. Its own answer takes at most three
queries. For any finite client, getting within $\varepsilon$
of the price requires source budget of order
$1/(\varepsilon+1/F_n)$, where $F_n$ is Fibonacci, and a
four-address task meets this order.

[DT27](complexity/structural-complexity/forced-law.md) explains
the scale. On a hard input distribution every exact maximizer
must ask its first question with the same column probabilities.
Only exponentially rare columns can certify the answer. A
replacement can otherwise supply a plausible sign and restart
if necessary. At $n=32$, 99% of the advantage is available
under 4,805 probes. The last percent raises the minimum to
over 136 million. Every algorithm here must always be correct.
The source table has quadratic bit length in $n$, so the
lower bound in dense encoding is stretched exponential.

## 13 December 2026 · When a finite computation reaches the bound

[DT24](complexity/structural-complexity/attainment.md) decides
whether a finite zero-error randomized computation realizes
the full cost of replacing one device by another. The
[implementation](complexity/structural-complexity/attainment.py)
recovers both the price and the failure of attainment in
the eight-sign example below.

The key observation is that we can replace any finite range
of bills with a lottery between two amounts preserving each
bill in expectation. The replacement can use the sign of
the bill to choose how to verify a reply. Accounting for that
last use of information gives a linear comparison with an
explicit tie rule. [DT25](complexity/structural-complexity/attainment-size.md)
bounds the decision time and the size of the external menu.
How long the smallest maximizing computation must actually
run is still open.

## 13 December 2026 · The cost of a private question

A machine holds eight signs, exactly one of them different.
Its answer is the majority. Another holds that answer alongside
a blank, in random-access positions of unknown order. The second
can replace the first for **every** deterministic computation
without increasing the worst-case query count. It also gives
the answer more cheaply with private coins. Yet replacing the
first can [cost up to one eighth of a query](complexity/structural-complexity/unattained.md)
in worst expected cost, even with zero error. No finite
computation attains that price. Within $\varepsilon$ takes
order $1/\varepsilon$ queries, the [sharp general rate](complexity/structural-complexity/rate.md).

[The simulation criterion](complexity/structural-complexity/private-coins.md)
explains why. A deterministic simulator can wait to see the
question before deciding which input would explain the reply.
A randomized caller can enforce agreement with one distribution
of inputs across all its possible experiments. An [exact linear
program](complexity/structural-complexity/expected_cost.py)
independently recovers the price. [Erasure devices](complexity/structural-complexity/erasures.md)
can reverse order across every caller.

The deterministic size question is also resolved.
[A row and a checksum](complexity/structural-complexity/short-test.md)
suffice to compress conversations before turning them into a
single total Boolean test of polynomial length.

## 13 December 2026 · The exact price of replacing a device

A computation can ask a question, work on unrelated data, then
come back with a different question. [DT10](complexity/structural-complexity/online.md)
characterizes replacement in *all* such computations. To spend
at most $k$ extra probes, it is necessary and sufficient to be
able to simulate each successive request while staying within
$k$ of the original bill at every prefix. A simulator may invent
replies so long as the whole conversation remains possible for
the true answer.

Even [one Boolean task](complexity/structural-complexity/boolean-test.md)
with a promised auxiliary input can force the full price.
[A reduction from search](complexity/structural-complexity/unrestricted.md)
removes the promise. [Compressing the transcript](complexity/structural-complexity/short-test.md)
keeps the number of bits polynomial. [Two ordinary parities](complexity/structural-complexity/replacement-cost.md#dt17--two-unrestricted-parities)
suffice for the trit example.
[Independent substitutions](complexity/structural-complexity/replacement-cost.md)
add exactly. A separate [physics note](complexity/physical-computation.md)
asks when a finite experiment admits an effective prediction.

## 13 December 2026 · When a caller can return

Two exact query problems solve the same three-answer task on
the same inputs. They differ by one available yes/no question.
The optimal mean cost agrees for every prior, even with
exponential penalties through any prescribed fixed base.
The ordinary worst case agrees too. Yet the same [stopping
loop](complexity/structural-complexity/masked.md) takes linear
time on one and quadratic time on the other.

For [calls that return a whole path](complexity/structural-complexity/calls.md),
the complete description is a set of jointly feasible deadlines
for the possible answers. With two answers it collapses to
the ordinary worst case. When [partial knowledge](complexity/structural-complexity/partial-return.md)
can suffice, even knowing the cost of every function of an answer
can miss a one-query way to exclude a possibility.

[A single preview bit](complexity/structural-complexity/returning.md)
leaves every two-phase cost unchanged. Let the caller return
to the first device after asking something of the second and
the optimum falls from $4h$ to $3h+1$. The preview tells the
caller which question will be expensive. [DT10](complexity/structural-complexity/online.md) now gives
a finite test for unrestricted interleaving.

## 13 December 2026 · How much of a game can you read?

**Noisy reconstruction.** One public choice filters KFOL's
grid packing to the selected points plus a fixed fallback.
[Every one-use experiment](complexity/equilibrium-storage/README.md)
then tests a pool of the stored bits or gives a constant. With
independent flips, even adaptive reconstruction needs order
$d\ln d$ answers for $d$ grid bits. This proves the logarithmic
factor necessary for worst-case precision over all games.

**Addressing a bit.** Read the game first and the point address
second. Repeat with changing games and addresses agreeing on
the answer. With fresh private coins and $d+1$ states, [allowing
both errors](complexity/equilibrium-storage/addresses.md) gives
linear time for two-thirds success. Forbidding false positives
limits worst-case detection to $1/d$ forever. One more state
restores linear time. For [ordered comparisons](complexity/complexity-field-test/promise/ordered.md)
mixing earlier symbols raises the three-state lower exponent to
$2/7$. The sharp exponent remains open.

**Reversible storage.** A whole game can also be read as one
fixed-size vector in a [reversible register](complexity/erasure/portfolio.md)
with a free random program. The recurrence test uses cumulative
variance. At a common frequency, alternating three-letter and
five-letter equality requests keeps the excess bounded while
either alphabet on its own leaves unbounded excess. Under regular
supply the [smaller cumulative drift](complexity/erasure/switching.md)
decides the cost even when the weaker side changes infinitely often.

## 13 December 2026 · Repetition and the price of regulating fluctuations

**How much can repetition replace?** A machine reads pairs
of symbols from an alphabet of size $N$. The pairs can change
each time, provided all comparisons have the same answer.
With fresh private coins, [any fixed number of states](complexity/complexity-field-test/promise/repetition.md)
needs superpolynomially many pairs for two-thirds success.
The proof reduces the general problem of repeating a Boolean
function to Steinberger’s theorem on distinguishing product
distributions. [Four states](complexity/complexity-field-test/promise/amplifiers.md)
suffice for $\exp(O(\sqrt N))$ pairs. Polynomial time requires
and suffices to have order $\log\log N$ bits.

**How often must a register correct itself?** For the reversible
two-job machine below with free random programs, [the cost at
the threshold](complexity/erasure/integral.md) is of order
$(\ln\ln n)^{3/2}$ extra bits. On regular schedules near it,
the classical Erdős–Feller–Kolmogorov–Petrowsky integral decides
whether a separate random walk crosses a boundary infinitely
often. The register proofs give a quantitative interpretation
of the same integral. Up to constant factors its growth measures
the accumulated cost of [steering the register](complexity/erasure/critical-register.md).

## 13 December 2026 · Three prices of using information

**Regulating fluctuations.** In the reversible two-job model with
free access to a random program, suppose the number of trits through
bit $t$ equals $A\sqrt{t\ln\ln(e^e+t)}+O(1)$. Bounded excess memory
is possible [strictly above](complexity/erasure/sharp.md) the ratio
of $\sqrt{2v}$ to the weaker inward trit drift. Here $v$ is the
variance of the tilted bit score. [Equality still costs unbounded
excess](complexity/erasure/endpoint.md). At quarter error on both
jobs the critical ratio is approximately 21.640936365.

**Acting on an answer or remembering it.** In deterministic
independent-set search, a bit choosing the next batch and a bit
saved for decoding have [different test savings](complexity/independent-set-search/feedback.md).
[One feedback bit](complexity/independent-set-search/one-bit.md)
admits an exact formula for every archive size. A 16-vertex
example takes ten tests without feedback, seven with the feedback
bit and six with an additional bit saved only for decoding.

**Time for confidence.** A one-bit machine with fresh private
coins sees pairs of symbols from an alphabet of size $N$. Every
comparison gives the same answer, but the pairs can all differ.
[Reaching two-thirds success](complexity/complexity-field-test/promise/comparisons.md)
requires and suffices to have order $2^N/N$ pairs, even with
public time and arbitrary precision in the transition laws.

## 13 December 2026 · When a sparse second computation suffices

A reversible register reports the latest bit or answers an equality
question about a three-letter input. It may consult a random program
for free. Each fixed request must meet its error bound. To keep
memory within a constant of the linear information cost, the
[threshold for the number of three-letter inputs](complexity/erasure/envelope.md)
through bit $t$ is of order $\sqrt{t\ln\ln t}$ for regular
schedules. In particular the three-quarter power suffices.
The bounds for arbitrary schedules sum the effects at geometric
scales with different constants inside the exponentials.

[One register across many scales](complexity/erasure/bridge.md)
can steer unusually heavy and light slots by changing the chance
of binary error. Balancing the changes cancels their first-order
cost. At quarter error [the slower direction of correction](complexity/erasure/coefficient.md)
forces a necessary coefficient above 21.6409. The later [endpoint argument](complexity/erasure/endpoint.md)
shows that equality is insufficient.

## 13 December 2026 · The timing of independent inputs sets the memory cost

Hold both jobs fixed. One reports the latest bit. The other
tests the latest three-letter input against a name. Allow a
quarter error on every fixed request, injective updates given
the letter, and free consultation of a random program. Take
$n=4^J$ bits and $\sqrt n$ three-letter inputs. Measure memory
in bits above the sum of the linear information costs.

* [All three-letter inputs first](complexity/erasure/order.md)
  need bounded excess. The reverse order costs
  $\tfrac12\log_2 n+O(1)$ extra bits.
* [One before every square-numbered bit](complexity/erasure/squares.md)
  costs logarithmic excess even though every prefix separately
  has enough of them for a cheap rearrangement.
* [Choosing when batches arrive](complexity/erasure/scales.md#programming-the-excess-by-timing-alone)
  realizes intermediate costs with the same lengths. Each batch
  brings the cumulative number of three-letter inputs up to the
  square root of the next milestone's bit count. The excess grows
  in proportion to the number of batches, up to additive constants.

[ER33](complexity/erasure/scales.md) characterizes all schedules
with sublogarithmic excess. The [standalone binary result](complexity/erasure/quota.md)
also closes the gap up to constant factors in state count for
free programs. ER7 keeps the private-seed question separate.

## 13 December 2026 · The price of a question about the machine itself

In three-letter equality at quarter error, count the ticks when
the chosen register would answer yes to two of the three questions.
With a free random program, operation within a constant of the
leading rate [hides half a logarithm](complexity/erasure/hidden.md)
of this count from an observer who has the final state and the entire
program. This is an entropy statement on uniform inputs. Requiring
an [exact retrospective answer](complexity/erasure/audit.md) on
every input costs precisely that much up to a constant. ER28 asks
about a less precise report.

[Reweighting private seeds](complexity/erasure/reweight.md) also
extends the arithmetic obstruction to nonuniform choices. Yet
[one balanced family](complexity/erasure/balance.md) meets the
answer requirements with bounded seed entropy and passes all the
reweighting tests while requiring storage of the entire input.
The amount of history needed for optimal performance with a
private seed and arbitrary pasts remains open.

## 13 December 2026 · A precision cost when randomness runs out

For three letters at quarter error, [a random beginning](complexity/erasure/prefix.md)
of order $\log n$ letters is necessary and sufficient to stay
within logarithmic overhead on every fixed continuation. With
$N$ equally likely beginnings, each error rate is a multiple
of $1/N$. Rounding down can force extra information to be stored
on every tick. At tolerance $\sqrt5-2$, **every uniform initial
state distribution** costs logarithmic overhead while a free
random program needs only constant overhead. The proof does not
cover unrestricted initial probabilities.

## 13 December 2026 · Can yesterday's input replace today's random tape?

A reversible register gets three letters and a question about
the most recent one. With a deterministic start and quarter
error it needs [exactly 17 states](complexity/erasure/first.md)
when the earlier letters are independent and uniform. It needs
27 if every past must work. In both experiments the current
letter, question and query time are arbitrary.

For long streams and opposing drifts, [one initial draw of bounded
entropy](complexity/erasure/source.md) gives constant excess over
the information rate under the uniform-past guarantee. A
[fully deterministic machine](complexity/erasure/bootstrap.md)
can use its state after a short prefix to start the remaining
block. The overhead is at most an iterated logarithm. At the
isolated four-letter tolerance a logarithmic term is necessary
even under this source assumption. ER21 asks whether the cost
of joining blocks can be eliminated. ER14 keeps arbitrary pasts.

## 13 December 2026 · Can the machine cancel its own fluctuations?

[For equality queries with a free random tape](complexity/erasure/equality.md)
the answer depends on whether equally good strategies push the
information cost in opposite directions. If so, a [single register
using permutations](complexity/erasure/transport.md) achieves the
leading cost within a constant number of bits. If every optimal
size has zero drift, a [backwards bound](complexity/erasure/centered.md)
forces a logarithmic correction.

At four letters there is a single exceptional tolerance, about
37.2481% error, where the correction is logarithmic. The leading
rate varies continuously. At three letters and 25% error the
correction is bounded with free randomness. The cost of storing
all randomness in the machine remains open in ER14.

## 13 December 2026 · Answers with no cheap alternatives

For any fixed finite menu of questions about the latest letter,
a reversible register with pointwise error tolerance needs between
$nC$ and $nC+O(\log n)$ bits. Here $C$ is the least capacity of a
channel that answers the questions reliably enough. The
[upper bound](complexity/erasure/flat.md) now covers letters
for which every answer in the chosen channel costs the same.
Occasionally using an answer outside that set creates room for
the last part of the computation.

A [backwards count](complexity/erasure/volume.md) shows why the
logarithmic term can be unavoidable even when the machine only has
to answer one of several questions. For equality on six letters at
25% error the leading rate is 0.523684 bits per tick. The lower
bound adds at least half a logarithm up to a constant. ER12 asks
how general that extra cost is. With [three letters](complexity/erasure/three.md)
an adaptive tree defeats the counting argument. ER14 asks whether
a whole machine can exploit that freedom.

## 13 December 2026 · What if replacing a bit costs something?

A register that reports the latest bit needs one bit of memory.
Make each update reversible given the incoming bit and the same
register needs the entire input history. With a fixed error
allowance $0<p<1/2$ at any one request, the
[minimum over $n$ ticks](complexity/erasure/last-bit.md) becomes
$n(1-h_2(p))+\Theta(\log n)$ bits. [More general questions](complexity/erasure/noisy.md)
lead to an optimization over channels. The proofs charge for the
private seed and allow large transition tables.

[Exact one-pass computations](complexity/erasure/README.md) have a
tradeoff between memory and erasure on every interval. Even if
the only answer is a single bit at a fixed deadline, increasing
the ordinary state budget [from three to four](complexity/erasure/binary.md)
lets the worst reversible cost jump from about 0.879 bits per tick
to a full bit. [A deadline-dependent construction](complexity/erasure/feedback.md)
also gives logarithmic overhead for a class of noisy registers with
multiple questions. See ER1–ER10 in the [register](research/README.md).

## 13 December 2026 · Who gets the unused reads?

The same four reads on a table of two rows and three columns recover
both hidden bits on 25 of 36 tables when split equally, and 30 of 36
when pooled. [Separate searches](complexity/update-cost/local.md)
and [shared budgets](complexity/update-cost/pooled.md) have different
asymptotic success rates. For the original single-tick task, each
extra probe per tick can replace [order $n$ bits of preprocessing](complexity/update-cost/advice.md)
on a table with $n$-bit row addresses, until the saving saturates.

The [numbering problem](complexity/update-cost/oracle-numbering.md)
has a sharp tradeoff between unused names and quantifier depth when
the set is accessible only through membership queries. Whether
inspecting a small membership circuit changes this remains open.

## 13 December 2026 · One bit for one tick can replace a search

A table has one marked cell per row. The stream will supply a column.
One spare bit lets the machine wait and inspect just that cell.
At minimum memory it must already know whether two histories would
agree at every column. [An exponential gap in peak probes](complexity/update-cost/probes.md)
survives advice containing half as many bits as there are rows.
[The optimal probability of recovering all marks' bits](complexity/update-cost/search.md)
also controls the cost of preprocessing for the whole-vector problem.

In the ordinary gate model, efficient one-bit removal for all short
streams is [equivalent to two static problems](complexity/update-cost/short.md).
One asks whether a witness exists. The other asks for an efficient
way to give every member of a set a distinct number with no unused
numbers. With an [inverse-polynomial fraction of names free](complexity/update-cost/slack.md),
the first assumption alone suffices.

## 13 December 2026 · A spare bit can save exponentially many gates

On total binary streams, [one extra bit](complexity/update-cost/README.md) can reduce the largest update from order $2^s$ gates to three. Even a cache determined by the minimal state can save order $2^s/s$ gates. The [removal theorem](complexity/update-cost/removal.md) gives the sharp worst-case cost of eliminating extra wires and extra names for identical futures. The examples use long input streams and position-dependent programs.

For just $2s+1$ input bits, [a different construction](complexity/update-cost/witness.md) makes the minimum-memory machine predict a certified bit before seeing the certificate. An exponential separation here would follow from an exponential circuit lower bound for inverting an efficiently computed permutation.

## 13 December 2026 · When does a computation need memory?

Every isolated cut of a binary stream can require exactly one bit, while a machine reading it once needs linear memory. More generally we can [prescribe which blocks need extra memory](complexity/complexity-field-test/promise/timing.md). With [public randomness](complexity/complexity-field-test/promise/fractional.md), a machine can split the cost across blocks. With [fresh private coins](complexity/complexity-field-test/promise/private.md), any amount of repetition of the answer on new inputs can save only so much. The controlling quantity is the width of a single computation with any positive advantage over guessing.

The [complexity guide](complexity/README.md) connects twelve projects to the question of what information a machine can obtain, maintain and reuse.

## 12 December 2026 · The hardest step spells Thue–Morse

Turn one linear Boolean function into another one entry at a time. Test four inputs whose XOR is zero. On a truth table of size $N$, the first worst step on the optimal path is [half the Thue–Morse constant times $N$, rounded](sources/missing-fields/second/thue_morse.md). The limiting rejection probability is about 0.396629935652666.

Use four inputs with probability $1,1/3,1/7,1/15,\ldots$ and three otherwise. The limiting worst fractions and rejection probabilities are [all algebraically independent together](sources/missing-fields/second/independence.md). Yet every interval of probabilities contains a rational choice where both numbers are rational, and another where [two worst fractions tie](sources/missing-fields/second/switches.md).

## 12 December 2026 · Two reliable clocks can fail when mixed

For independent random waits with timestamps discarded, equality of the clock's Laplace transform at two points controls [universal preservation of the arrow of time](time/blind-sampling/random-waits.md). Every fixed two-stage exponential clock is safe. [A fair coin choosing between two such clocks](time/blind-sampling/mixture.md) can erase all direction information. All mixtures over a rate range are safe exactly up to ratio $7+4\sqrt3$.

For [gamma waits](time/blind-sampling/gamma.md) the transition occurs at shape two. At shapes three, four and five the minimum state counts for erasing an otherwise visible binary arrow are seven, five and four. For timestamped periodic measurements, [a new eight-state generator](time/blind-sampling/contrast.md) increases the original signal by more than 125 orders of magnitude and gives the sharp decay exponent under a rate floor.

## 12 December 2026 · Three clocks share one arrow of time

Three people observe the same bit at periods 15, 10 and 6. Pool any two complete records and the sign of time remains invisible. The [eight-state example](time/blind-sampling/sharing.md#eight-states) distinguishes the two directions at times 0, 15, 20 and 24. The exact contrast is tiny. A [classification and state bound](time/blind-sampling/classification.md) and a [normal generator construction](time/blind-sampling/construction.md) give a general rule for when regular sampling can erase time direction.

One random angle can also carry a different parameter for every nonsingleton coalition. For powers 175, 126 and 240, every pair gets its own parameter and all three get a fourth, while the entire joint moment table through degree 18 stays unchanged. [Angle laws and the finite optimum](time/blind-sampling/rotation.md)

The [decision log](research/LOG.md) records the alternatives tried, including a limit on extending binary participation schedules.

## 12 December 2026 · Two regions separate pairs while identification takes linearly many

For a planar graph on $5t+2$ vertices, two connected blocks separate every prescribed matching, yet identifying all Boolean devices takes exactly $t+2$. The [two-hub family](sources/missing-fields/second/ratio.md) has diameter at most six. [Two-vertex layers](sources/missing-fields/second/layers.md) give a linear threshold with at most four neighbors per vertex. With only three neighbors the pair threshold must diverge and grows at least linearly for planar graphs.

The branching degree law now holds at [every fixed history length](sources/missing-fields/second/fixed_length.md) of at least two. Length two also has a [sharp extra cost](sources/missing-fields/second/surcharge.md) over the least integer with enough divisors. The common proof step uses the classification of coprime polynomial decompositions to control how much of an irreducible stage can change position.

## 12 December 2026 · How much does ambiguity cost?

For exactly $r$ irreducible histories of length two, the least possible final population maximum $D_r$ satisfies $\log D_r\sim(\log r)(\log\log r)/\log 2$. The [construction](sources/missing-fields/second/cost.md) makes a prescribed interval of divisors into all possible cuts and gives explicit bounds for one million histories. A [compulsory generation](sources/missing-fields/second/extension.md) can be added at either end without changing the number of histories.

Pair separation first fails to predict experimental identifiability on seven vertices. [Planar families](sources/missing-fields/second/graph_growth.md) amplify that failure to a linear gap. One family on $7t+2$ vertices has diameter at most six, pair threshold $t+2$ and readout threshold $2t+2$. Another has maximum degree three.

## 12 December 2026 · Prescribing every history of a branching process

A single final population law can have any prescribed finite nonempty multiset of irreducible generation counts at least two. Every law in every history can have full support from one through its degree. [The construction](sources/missing-fields/second/generations.md) turns signed polynomial compositions into maximal chains of a finite partial order.

The [second MSC survey](sources/missing-fields/second/README.md) also gives a minimal seven-vertex counterexample in experimental design, a simultaneously optimal path for mixtures of XOR tests and two indistinguishable nine-player games. [Register and next tests](research/README.md)

## 12 December 2026 · Dimension and memory at the first successful power

The construction using disjoint groups needs all eight states. On four states any first bit arriving after two copies reveals some information to a proper subset of inputs. With rational eigenvectors, it also needs a collision between different spectral products. [Three obstructions](observation/emergent-observability/four.md)

When the readout has degree equal to the copy count, the sharp supremum of memory is the row-distance cap raised to that count. Reordering-invariant readouts have nearly full degree on every finite alphabet, via a reduction to two letters. [Bounds and exact tuning](observation/emergent-observability/gap.md)

## 12 December 2026 · Arbitrarily late memory on eight states

For every positive integer $m$, a strictly positive symmetric invertible rational matrix of order eight first admits an autonomous binary observation at $m$ independent copies. Every such first observation is balanced and independent of every proper subset of the inputs at stationarity. Its time series retains memory. A variant keeps the eigenvalues uniformly separated as the threshold diverges. [Matrices, readouts and lower bounds](observation/emergent-observability/eight.md)

For three strictly positive symmetric states with arbitrary real probabilities, the first binary observation with nonzero memory appears at one or two copies or never. A rational reflection modulo two forces a symmetry, and two incompatible symmetries force rotations. [Classification and proof](observation/emergent-observability/memory.md)

## 12 December 2026 · The first binary observation can arrive arbitrarily late

Five reversible states suffice for **every finite threshold**, even keeping the spectrum fixed and the transition probabilities above 1/32. In the two families constructed here, a rational parameter gives a finite threshold exactly when its reduced denominator is even. A dyadic denominator gives the exact threshold by its exponent. [Construction and full probability criterion](observation/emergent-observability/fixed-size.md)

The three-state exception from the first census has threshold **seven**. Rotate blocks of four and three letters separately and look them up in a 24-line table. The next-output probability is 875/2187 from every starting word. The [certificate and unrestricted lower bound](observation/emergent-observability/NOTES.md#seven-copies-suffice) finish the denominator-21 grid. All these constructions produce fresh randomness. The [next question](research/README.md) asks about outputs that retain memory.

## 12 December 2026 · The seven-transfer research program

The [live register](research/README.md) connects the open problems to proofs and computations. On three states the constant input words can rule out every power of an individual rational Markov chain. A singular example survives the classification, but a divisibility argument rules out its first six powers. With a positive memory floor the decision problem has a finite reduction on any finite alphabet for strictly positive chains. [Proofs and rational grids](observation/emergent-observability/NOTES.md)

The Ramsey question from the survey has a general answer. Changing the intermediate noisy cube to any positive integer speed leaves the degree unchanged, even when different output bits share inputs. The key is an exact multiplication rule for the matrices of influences. [Argument and finite examples](observation/emergent-observability/ramsey.md)

## 12 December 2026 · Which mathematical fields might be missing?

Reveal a group table in random order. With high probability, the unique law becomes forced as soon as all but one label have appeared as input or output. A different question asks how many independent copies of a Markov chain first admit an exact two-state observation. For a biased walk on a prime cycle the answer is the prime minus one, while almost every positive transition matrix of size at least three fails at every finite power. [Seven transfers from MSC2020 and their evidence](sources/missing-fields/README.md)

## 12 December 2026 · Can topology rank theories in any order?

Three finite gauge theories can have the same number of states on every closed surface, agree on the trace of every motion through genus three, then rank A above B above C at genus four, B above C above A at genus seven and C above A above B at genus ten. Each motion fixes integral homology. The construction realizes any finite table of rankings. Within the family, winning or tying in every column is equivalent to having at least as large a partition function on every closed oriented three-manifold. A pair of groups of order $3^{14}$ first separates in genus four with a gap of $4368\cdot 3^{66}$ fixed states. [Proof, precise scope and checks](geometry-physics/gauge-orders/NOTES.md)

An independent AI review checked all 387,420,489 terms of the genus-four example by symmetry. A follow-up gives a single motion whose consecutive powers realize any prescribed finite sequence of rankings. Another shows that the fusion rules recover the group within the family. [Cyclic covers](geometry-physics/gauge-orders/covers.md) · [Particle fusion](geometry-physics/gauge-orders/fusion.md)

## 10 December 2026 · Thirteenth random classification draw

The exact distribution of a randomly subsampled group sum determines every nonzero record multiplicity at every rational retention rate outside $1/3,1/2,2/3$. There are exactly seven ambiguous real rates modulo five, while ambiguous rates are dense modulo three. Two groups of order $3^{34}$ agree on every single equation count, but two equations on eight shared variables separate them. Two spin models gave arbitrarily many mixing plateaus invisible in every pair of bits, and a sharp sample-budget law for detecting frustration before a frozen pattern of bond signs is redrawn. [Four proofs, examples and reproducible draw](sources/msc-draws/msc_draw_thirteen.md)

## 10 December 2026 · Twelfth random classification draw

A helical arc of any nonzero pitch identifies an arbitrary finite cloud of stationary point masses from its scalar gravitational potential. An elliptical arc of any nonzero eccentricity recovers the cloud up to folding across the orbital plane, although two fixed six-mass systems of equal total mass can first split at order $e^{20}$. Three other draws produced a nine-date survey that identifies all cubic trajectories in triples, a random walk whose visible history first betrays a bias at the exact step its endpoint becomes uniform, and sharp arithmetic resolution limits for two distance observers on a heated circle. [Four proofs, exact checks and draw seed](sources/msc-draws/msc_draw_twelve.md)

## 10 December 2026 · Eleventh random classification draw

A Brownian particle starts at the center of a star. Uncountably many stars with disjoint arm lengths agree on every exit-time moment. For any two of them, the ratio of their probabilities of exiting before a short deadline oscillates between arbitrarily small and arbitrarily large values as the deadline shrinks. In optics, five intensity profiles recover every periodic wave with at least three occupied frequencies in $0,\ldots,100$, up to overall phase. At width 101 an explicit pair defeats every rational propagation time $t/\pi$ with denominator at most ten. Two other draws gave the exact transport diameter of moment-matched empirical samples and modular walk scores whose limiting fractions have arbitrarily many levels of accumulation. [All four proofs, examples and reproducible draw](sources/msc-draws/msc_draw_eleven.md)

## 9 December 2026 · Tenth random classification draw and fair settings

A six-dimensional cube rolls a fair five-sided die at exactly three settings, $1$ and the two roots of $x^2-3x+1$. More generally, rationally weighted cubes with cyclic labels realize exactly the finite sets of positive real cyclotomic numbers closed under positive conjugacy, as well as the entire positive axis. The random draw produced a pair of inventory schedules with identical throughput at every capacity but a nearly tenfold holding-cost difference, a minimum-cut formula for disguising a single subgroup fixed-point count, and equal-volume symplectic ellipsoids whose proper site projections hide an arbitrarily large width ratio. [Classification and exact examples](observation/cube-tree-dice/fair-loci.md) · [Draw and research notes](sources/msc-draws/msc_draw_ten.md)

## 9 December 2026 · Ninth random classification draw

Two high powers of the same random matrix can retain an entire statistical distinction while hiding it from every polynomial test through degree 97. Redirecting one edge in a bounded-degree graph can erase arbitrarily many powers of a logarithm from its small-determinant probability. Other draws yielded a sharp energy-gap bound for a nearly empty quantum chain, an adjacency test for buried layers from reflected power, and recovery of diffusion exposures from a single spline snapshot. [Draw record, proofs and reproducible seed](sources/msc-draws/msc_draw_nine.md)

## 9 December 2026 · Four experiments in exact observation

* **A five-sided die that is fair at the golden ratio.** Sample a spanning tree of a five-cube with two direction conductances set to $x$ and three set to one. A fixed sum of edge labels modulo five is uniform exactly when $x=(1+\sqrt5)/2$. With positive rational scaling of the individual conductances, the possible isolated fair settings for finite abelian direction sums are exactly the positive real numbers belonging to cyclotomic fields. In particular $\sqrt[3]{2}$ is excluded. With every conductance set to one, a four-cube can already roll two independent four-sided dice by a single additive readout. [Golden-ratio proof and minimality certificate](observation/cube-tree-dice/golden-ratio.md) · [Exact dimension bounds for uniform trees](observation/cube-tree-dice/NOTES.md)
* **A random walk that recognizes algebraic numbers.** A path with $d$ edges of equal variable conductance can make the probability of a red exit equal one half at the positive roots of any prescribed degree-$d$ rational polynomial. For an algebraic setting of degree $d$, no rational exit network can use fewer adjustable edges. An $n$-site path can cross the halfway mark $n-1$ times, but the largest possible number of trips between one quarter and three quarters grows only logarithmically. [Construction and sharp order of growth](observation/fair-exit-path/NOTES.md)
* **Magnets that hide a frustrated triangle.** Two 18-spin signed cacti have the same multiplicity at every energy. One has a frustrated triangle, the other only hexagons. At cycle rank $r$ and with $q\ge2$ frustrated cycles, the largest possible ratio of shortest frustrated lengths in a pair with equal spectra is exactly $2^{r-q}$. The mean partition function after a random bond flip still agrees, while its variance across bond choices, measured as a function of temperature, recovers the counts at every length and sign. [Proof and exact spin enumeration](geometry-physics/ising-frustration/NOTES.md)
* **Time reversal provides coordinates.** Suppose there is exactly one directed walk of a fixed even length between each ordered pair of clock states. Every state then has a unique address consisting of two reversal-fixed states. Reversal swaps the coordinates. At odd length the analogous coordinates belong to arrows. For a five-tick clock with three exits per state, every odd number from 9 to 27 occurs as the number of reversal-fixed states among its 243 states. [Midpoint proof and constructions](time/reflected-walks/NOTES.md)

**8 December 2026.** The abc and Vojta announcement has conditional consequences for blind sensor schedules, looped numerals and echo spectra. A November preprint gives the exact seven-cycle tensor exponent. A four-vertex graph switch supplies an exact test of what a sensor library can distinguish. [Dated survey, public evidence and project deductions](sources/public-results-2026-12-08.md)

## What the instant of agreement remembers

Call names at independent known rates and move each called name to the front of two hidden rankings. The exact distribution of their first agreement time determines every disputed pair precisely when all pair sums of rates are distinct. In a ten-name example even 36 million independent timestamps give less than two-thirds success at distinguishing two specified patterns of disagreement. Retuning the rates to distinguish those two patterns lets 75 runs suffice. For every sufficiently large even $n$ and any fixed choice of $n$ rates in $[1,2]$, some patterns differing in the partners of at least half the names require $\exp(\Omega(\sqrt{n\log n}))$ runs. [Proofs and exact ten-name certificate](observation/agreement-time/NOTES.md)

## An equation solver measures graph genus

Fit vertex potentials by repeatedly correcting one measured edge difference. At equilibrium, reversing the sweep changes some of the edge corrections. The number of independent ways they can change is twice the genus of the surface specified by the update order. After subdividing every edge once, the smallest attainable rank is twice the ordinary orientable genus of the graph. Two coin debiasers in series have an exact region of possible output rates for all finite hidden jump processes obeying ordinary detailed balance. An explicit time-reversal-invariant binary record crosses its boundary even though all its two-time statistics match a telegraph process. [Equation solver and genus](complexity/algorithm-first/off-contract/kaczmarz.md) · [The two-counter equilibrium test](complexity/algorithm-first/off-contract/debiaser-hidden.md)

## Binary search on an unsorted array

Uniform random-pivot upper-bound search gives an unbiased rank estimate on every array. When two thresholds use the same random pivot tree, their covariance counts the inversions crossing both thresholds. For a permutation the difference between the rank-estimate variances at consecutive thresholds gives the original displacement of each key. The single-threshold distribution has a direct antecedent in Kerov’s interval-shrinkage process. This came from comparing fifteen classic procedures after removing one assumption from each. [Search law and proof](complexity/algorithm-first/off-contract/binary-search.md) · [Algorithm census](complexity/algorithm-first/off-contract/census.md) · [Independent brainstorm](complexity/algorithm-first/off-contract/ideas.md)

With fresh pivot draws at each interval, tests on bit words with one descent force the entire unbiased search policy. With arbitrarily correlated pivots, a tree law can bias any one nonmonotone word and leave every other mean correct. In other branches, reordering a generalized Boyer–Moore vote measures a total dominating set or a shortest totally dominating walk according to the reset rule, and a sharp formula gives the number of blocking pairs produced by deferred acceptance with cyclic receivers. [Pivot calibration](complexity/algorithm-first/off-contract/pivot-laws.md) · [Majority vote and its reset rule](complexity/algorithm-first/off-contract/majority-reset.md) · [Deferred acceptance](complexity/algorithm-first/off-contract/matching.md)

## What circuits of conditional swaps can compute

For any finite alphabet, the directed graph of the ordered pairs that trigger an exchange determines whether one encoded Boolean input can be copied. Exactly the rules outside the directed cographs support reusable fanout and universal Boolean computation. Among partial orders, an induced four-letter N is necessary and sufficient. A related calculation gives the maximum number of wires affected by one input at every parallel depth. [Explicit circuits and classification](complexity/algorithm-first/swap/NOTES.md) · [Amplification theorem](complexity/algorithm-first/swap/amplification.md)

Claude extended the classification to mixed libraries and proved a clean generation theorem for reversible exchanges. For individually selectable alphabet pairs on at least three letters, connectedness suffices with unrestricted wiring. On a line with fixed ports, full generation requires the complete graph. A single extra branch restores full generation for a star of alphabet pairs. [Mixed libraries](complexity/algorithm-first/swap/mixed.md) · [Reversible generation](complexity/algorithm-first/swap/reversible.md) · [Nearest-neighbor circuits](complexity/algorithm-first/swap/nearest-wires.md)

Third-smallest row and minimum column normalization embeds every synchronous two-input Boolean network on $d\ge2$ bits in matrices of side at most $9d$. Each encoded matrix uses only 1, 2, 4, 8 and 16, and one pass produces the exact successor matrix. Ranks (4, 2) also simulate Boolean networks. A concrete 20-by-20 example has period 511. Deciding whether two marked entries in a row ever appear in a given strict order is PSPACE-complete. Separately, the exact cross-product cost of an associative stream merge changes when several output bits may be XORed. [Order-statistic construction](complexity/algorithm-first/normalization/interior-periods.md) · [Readout theorem](complexity/algorithm-first/laws/xor-readout.md) · [Results and prior-art assessment for the ten seeds](complexity/algorithm-first/README.md)

## Prescribing genus drops in a scalar family

For curves given by a single polynomial times a varying scalar in characteristic $p$, the successive drops in reduced pole order can occur along any prescribed flag of finite additive subspaces. A generic pole order $d$ and first exceptional set of size $N$ force polynomial degree at least $dN$. That degree realizes every further drop in the flag. [Project survey, proof, example and prior art](algebra/scalar-artin-schreier/NOTES.md) · [Finite-field checks](algebra/scalar-artin-schreier/check.py)

Further results connect the same scalar families to [trace codes and an unbounded monomial gap](algebra/scalar-artin-schreier/sparse-support.md), [threefold sums of polynomial values and a 2016 precursor](algebra/scalar-artin-schreier/related-work.md), and [sharp degrees with several parameters](algebra/scalar-artin-schreier/several-parameters.md). On a [positive-genus base](algebra/scalar-artin-schreier/base-curves.md), four specified unramified scalars can force arbitrarily high pole order. On one fixed genus-two curve a target of invariant degree $n$ with nonzero invariant permits exactly twelve marked poles at each of $n$ successive powers of two starting at four. [Proof and connection to Cartier points](algebra/scalar-artin-schreier/moving-pole.md)

## Queueing and scheduling

Every fixed preemption-gap rule, even after tuning to the full input law, has an unbounded approximation ratio on two-size Poisson workloads at fixed load. In the finite-cache inference model, hidden outputs can make sustainable throughput discontinuous even along distributions with the same mean. An exact safe-state capacity program separates what a scheduler can learn from what it must know about the longest possible output. [Interruption proof](complexity/queueing-scheduling/scheduling/gap-ratio.pdf) · [Finite-cache proof](complexity/queueing-scheduling/packing/cache/finite-cache.pdf) · [Six-problem study and reproduction commands](complexity/queueing-scheduling/NOTES.md)

## Algorithms from the Multitubes applications

At a fixed level in a strongly connected max-affine network, suppose every branch gain is positive and every cycle's gain product exceeds one. The finite operating points are exactly the nonempty upward-closed subsets of a computable partial order, with each subset determining all real readings. Counting them is #P-complete even at gain 2 on graphs of diameter at most two. Queries with upper and lower bounds on measured readings can recover the greatest compatible operating point without enumerating the others. [Proof, algorithms and comparisons with Boolean and max-plus networks](../multitubes/Applications/AffineOperatingPoints/algorithms/counting-operating-points.md)

With both contracting and expansive cycles in a strongly connected graph, two linear programs give the least and greatest relaxed readings at a feasible level. Keep the coordinates on which they differ. A continuum exists precisely when these coordinates contain a directed cycle tight at both extremes. Every intermediate reading of a channel on that cycle is realized. Otherwise the operating points form a finite distributive lattice. [Finite-or-continuous diagnostic](../multitubes/Applications/AffineOperatingPoints/algorithms/mixed-cycle-fibres.md)

Two strongly connected components already realize every prescribed finite union of rational closed intervals and rays, using only gains 2 and 3. Above each bounded nondegenerate interval in the construction, the full set of level–reading pairs forms a polygonal circle. A separate family on $d+2$ vertices has $2^d$ operating points at every interior level of $[0,1]$, all meeting at its endpoints. For an expansive network missing a specified level, a feedback query computes every intercept of an additional branch that restores it. [Two-component construction](../multitubes/Applications/AffineOperatingPoints/algorithms/two-components.md) · [Connection repair](../multitubes/Applications/AffineOperatingPoints/algorithms/connection-retuning.md)

For unit-scale pairwise calibrations, one index gives the tolerance curve for every single replacement. In the 2022 World Cup Group E example, a common additive rating per team fits the six observed margins to within three goals. Holding five games fixed, the least attainable worst error is $4/3$ goals, and the sixth margin attains it precisely on $[-2,2]$. [Calibration index and data](../multitubes/Applications/CellularSheaves/algorithms/calibration-replacement.md)

The library's finite-union theorem for max-affine spectra has a constructive converse. Every finite union of rational closed intervals and rays occurs with just the gains 2 and 3, even though the relaxed inequalities admit every real level. Strong connectivity forces the spectrum to be a singleton, a closed upper ray, or the whole line. One linear program and a graph traversal identify it for arbitrary nonnegative rational gains. On a general network two linear programs decide whether a prescribed level has a finite eigenvector. [Forward and inverse spectral algorithms](../multitubes/Applications/AffineOperatingPoints/README.md)

The split-retract theorem gives a one-store test for round-trip stability. The connected zero-charge circulation theorem leads to an index of every safe restart phase for a compressed period under an unknown calibration. [Round-trip audit](../multitubes/Applications/DataMigration/algorithms/round-trip-audit.md) · [Restart phases](../multitubes/Applications/DiscreteEventSystems/algorithms/periodic-buffers.md)

The application dossiers now include exact queries on single storage interventions, common routes through uncertain states, and the minimum cost of making a measurement report pivotal. A subsequent round gave a constant-time price for a contiguous outage in inverse binary dilation, a scalar Riccati index for peaks after a restart, and two algorithms for common-cause schedule delays, one for bounded overlap and one for nested calendars. The dossiers contain the proofs, Python implementations and independent checks. [Application index](../multitubes/Applications/README.md#executable-application-algorithms)

On a rooted network of linear maps, compute the dimension of the compatible assignments after every possible single link failure in near-linear arithmetic time for bounded local dimension. A second algorithm computes grid imports and spill over the entire range of solar-array sizes at fixed battery capacity, including steady-state dispatch with standing loss. A third computes exact offset limits for batches of switching transitions entering the same mode. The notes identify which steps come from established section-space methods, total-variation denoising, parametric flow and shortest paths. [Results, source theorems and runnable implementations](programs/multitubes-algorithms/README.md)

## Auditing which currents a stationary experiment can miss

Given a bidirectional transition graph and a proposed set of calibrated rate changes, the audit computes the dimension of the circulating currents that can pass every stationary-state check. It produces a reversible and a circulating rate model that agree to the precision specified by the design (an exact setting, a full sweep, or Taylor coefficients through a chosen order) when ambiguity exists, and names a minimum set of transitions whose net currents would resolve it. In the four-site asymmetric exclusion process, controlling the occupancy difference between opposite sites hides the actual clockwise drive at every amplitude. Controlling one site's occupancy exposes it. [Runnable tool, public model inputs and examples](observation/tilt-current-audit/README.md) · [Original static-field calculation](observation/static-current-probes/NOTES.md)

## Three ways for two people to agree

Two participants compare their public responses, modeled as analytic functions on a disk, after relative rotations of zero, $\sqrt[3]{2}$ turns and $\sqrt[3]{4}$ turns. Any two comparisons already force the responses to be the same constant under exact agreement. Penalize disagreement by $\lambda$ and evaluate at radius $r$, at resolution $N=(1-r^2)^{-1}$. With all three comparisons the largest squared response under unit norm approaches the constant-space value $1/2$ precisely when $\lambda/(N^2\log N)\to\infty$. At $\lambda=N^{5/2}$, removing any one comparison makes that response unbounded along a subsequence. The construction grew out of Margaret Gilbert's distinction between a joint commitment and each participant's private view. [Two-person theorem](sources/tool-proposals/pilots-12/two-rotation-kernel.md) · [One-angle theorem](sources/tool-proposals/pilots-12/knots-drag-kernels.md)

Round 12 paired ten entries from the Stanford Encyclopedia of Philosophy with ten MSC2020 entries. An independent philosophy-only reading of Edith Stein led to two networks with identical individual closed-walk data and different capacities to sustain a shared response, an instance of the classical Klein-four Brauer relation. Philoponus's distinction between an impressed impetus and the action of the medium led to dissipative motion with identical terminal data and different intermediate folds. [Ten proposals and sampling record](sources/tool-proposals/12-proposals.md) · [Stein example](sources/tool-proposals/pilots-12/stein-philosophy-only.md) · [Drag construction](sources/tool-proposals/pilots-12/knots-drag-kernels.md)

## An arbitrary fluid response from two unlinked loops

Use two disjoint oriented loops as smoothed force currents in a steady linear stratified Stokes fluid. Drive the first, integrate its vorticity against the second, then repeat with the roles exchanged and average. At zero stratification the normalized result is their Gauss linking number. At infinite stratification it tends to half that number. At any fixed positive stratification it takes every real value on the two-component unlink as the geometry and smoothing width vary. Small positive and large negative full twists contribute unequal hydrodynamic responses even though they cancel as braids. [Model, construction and topology](sources/tool-proposals/pilots-11/second-author.md) · [Round 11](sources/tool-proposals/11-proposals.md)

For a smooth embedded submanifold, let $D_j$ compare the $j$th ambient and intrinsic heat derivatives after extending initial data by closest-point projection. The fourth-order symbol of $D_3-3\Delta_M D_2$ gives eight times the squared normal curvature in each unit tangent direction. Together with the induced metric it recovers the pointwise Gram form of the second fundamental form in any Euclidean codimension. On a connected patch, agreement through the third derivative for every initial pattern characterizes affine planes. [Heat identity and proof](sources/tool-proposals/pilots-11/closest-point-heat-jets.md)

For the five-mode character product from round 10, the first loss of rank modulo two occurs at nine inputs. The signs restore full complex rank there. At ten inputs, six unsigned columns satisfy an integer identity independent of the number of colors. All-arity complex independence remains open. [Nine-input rank certificate](sources/tool-proposals/pilots-11/arity-nine.md) · [Six-term identity](sources/tool-proposals/pilots-11/diagonal-signs.md)

## Rotating an extremal junction across scales

Arrange two elastic materials in four alternating sectors with prescribed material fractions. The arrangement giving the smallest angular exponent has two equal, opposite stiff sectors. Rotate it by $\kappa\log r$ at radius $r$. Every circle still realizes the classical optimum, yet the sharp exponent for energy inside radius $r$ increases by $C\kappa^2+O(\kappa^4)$ for small twists, with $C>0$. A co-rotating transfer equation gives the coefficient, and a compact semigroup of rescalings gives the estimate for general finite-energy solutions. [Proof](sources/tool-proposals/pilots-10/spiral-junction.md) · [Straight-sector optimum and stability](sources/tool-proposals/pilots-10/ramsey-junctions-heat.md)

Round 10 paired twenty equal-weight MSC2020 entries in draw order. A signed multiplication indexed by the three-element field has its first linear bracket relations at eight inputs and its first equal bracketings at ten. Another pair classified the trace fractions that can become observable in successive rounds under several unitary controls. [Ten proposals and sampling record](sources/tool-proposals/10-proposals.md) · [Signed products](sources/tool-proposals/pilots-10/character-varieties-products-groups-games.md) · [Observation profiles](sources/tool-proposals/pilots-10/observation-profiles.md)

## Dividing a face inclusion into two identical steps

Give each inclusion between faces of a convex polytope weight one. Nonnegative weights for a half step, whose square recovers those inclusion weights, exist exactly on joins of points and quadrilaterals. For every real exponent strictly between zero and one half only simplices qualify. The joins remain the entire class up to, but excluding, $1/\sqrt 3$, where a triangular prism and its dual also qualify. Throughout that range, three-dimensional face figures and lower-dimensional intervals suffice to decide the test. The interval weights are classical zeta polynomials. The family of joins appears independently in Werner and Wotzlaw's work on routing vertex-disjoint paths. [Classification and proof](sources/tool-proposals/pilots-09/fractional-multichains.md) · [Independent four-dimensional census check](sources/tool-proposals/pilots-09/four_polytope_check.py) · [Werner and Wotzlaw](https://arxiv.org/abs/0710.3726)

The three-instruction machine from round 8 has a sharp unrestricted answer. Three fixed idempotent instructions need exactly one spare state per named state to implement all permutations on $n\ge3$ named states. For an arbitrary two-generated noncyclic permutation group the minimum is its support size. [Proof](sources/tool-proposals/pilots-09/three-idempotents.md)

Other proposals include a pair of Euler tours neither of which can change one junction, full permutation of moving Potts roots around parameter loops on a cycle, and a traveling Boolean actuator that can recur across a bridge exactly when both sides contain an odd cycle. [All ten proposals](sources/tool-proposals/09-proposals.md)

## The higher-order point packing coefficient

Widdowson and Kurlin's Conjecture 5.5 holds for every order in the full-rank setting of their Theorem 5.1. Let \(\rho\) be the density and \(v_{n,h}\) the \(nh\)-dimensional volume of ordered configurations of \(h\) points about the origin whose average pairwise distance, including the origin, is at most one. The \(k\)th rooted average equals \((\rho^h v_{n,h})^{-1/(nh)}(h!k)^{1/(nh)}+O(1)\), uniformly in the root. Counting configurations in a dilated product-lattice cell gives the limit. In dimensions \(n\ge2\) the configuration body has no facets, and a lattice-point estimate of Betke and Böröczky improves the additive error to \(o(1)\). For planar triangles the coefficient is exactly \((14/27)^{1/4}\) times the ordinary point packing coefficient. For a lower-rank set the growth exponent uses the rank of the period lattice. [Proof and explicit constants (PDF)](sources/tool-proposals/pilots-08/pdd-higher-order-limit.pdf) · [LaTeX source](sources/tool-proposals/pilots-08/pdd-higher-order-limit.tex) · [Published conjecture](https://link.springer.com/article/10.1007/s40314-026-03905-z)

## Counterexamples to higher-order pointwise distance reconstruction in every dimension

For every \(h\ge1\) there are two fixed, nonisometric, full-rank periodic subsets of \(\mathbb R^h\) with identical \(\mathrm{PDD}^{(h)}\) for every neighbor cutoff \(k\). This disproves Widdowson and Kurlin's Conjecture 3.5 in each dimension. For \(h\ge2\) even the complete multiset of rooted configurations with up to \(h\) other points agrees, retaining all their pairwise distances and multiplicities. [All-dimensional proof](sources/tool-proposals/pilots-08/all-dimensional-pdd.md) · [Independent exact checker](sources/tool-proposals/pilots-08/all_dimensional_pdd_check.py) · [Dimension one](sources/tool-proposals/pilots-08/welded-circles-single-sheet-collision.md) · [Published conjecture](https://link.springer.com/article/10.1007/s40314-026-03905-z)

In the plane, start with the two blocks \(\{0,1\}^2\) and \(\{2,3\}^2\) on a grid modulo four. For the second pattern move \((0,0),(2,2)\) to \((2,0),(0,2)\). Stretch the vertical coordinate by five and repeat both patterns periodically. They give the same collection of triangles at corresponding roots, at every distance. In the general construction a cell has \(h+2\) types of sites, each selected by a parity rule. Fixing a root leaves enough coordinate reflections and translations to match any \(h\) other types. An isometry matching all types would have to change an odd number of the rules, while every candidate isometry preserves their total parity. A separate construction in even dimensions uses \(h+2\) sites in a common cell. [Even-dimensional construction](sources/tool-proposals/pilots-08/parity-pdd.md)

## Two different periodic point sets with identical rooted distance lists

The welded cylinders led to a counterexample to the one-dimensional case of Widdowson and Kurlin's Conjecture 3.5. Each point of a periodic subset of the real line reports its distances to all other points in sorted order. Two different sets have exactly the same collection of reports at every finite neighbor cutoff. In each set every one of the 54 sites per period has its own distinct full report. [Counterexample and proof](sources/tool-proposals/pilots-08/welded-circles-single-sheet-collision.md) · [Exact checker](sources/tool-proposals/pilots-08/welded_single_sheet_collision_check.py) · [Published conjecture](https://doi.org/10.1007/s40314-026-03905-z)

The construction is on the integers with period 154. At even positions use residues \(0,1,3\) modulo 7. At odd positions use residues \(0,1,3\) modulo 11. Make the second set by negating only the allowed residues modulo 7. From any root \(x\), the candidates at distance \(d\) are \(x-d\) and \(x+d\). Their parity agrees, so just one of the two residue tests contributes at that distance. The rooted counts match after negating the root's 7-coordinate and preserving its 11-coordinate and parity. A line isometry has one sign for both residue tests, and each of the two residue triples has a cyclic order that distinguishes it from its mirror. There are also positive reconstruction results for circle configurations with off-center centroid and for prime-power angle grids. [Reconstruction and the connection to periodic sets](sources/tool-proposals/pilots-08/welded-circles-rooted-menus.md)

## Hearing the welds and reading the order of branch contact

Two four-cylinder spaces with different weld angles sound identical at equal heights. Choose one sheet in each and stretch both to the same height. Of the sixteen ways to choose the sheets, fourteen distinguish the spaces at **every** increased height. The other two remain isospectral for every such height. For any menu of \(k\ge3\) twists, a baseline spectrum and at most \(2k-1\) further ordinary spectra recover every twist up to a common rotation or reflection. Each experiment needs control of at most two named sheets. [Listening to selected cylinders](sources/tool-proposals/pilots-08/welded-circles-lengthening.md)

On \(y^2=x^s\) truncated at degree \(m\), with \(m,s\ge3\) in characteristic zero, the least differential order sending a vanishing element to a unit is \(2\) through \(m=s\), then \(3\) through \(m=2s-1\), then \(4\). Reading that order on the successive quotients of a single algebra detects the first jump at \(s+1\). Over an algebraically closed field of characteristic zero, the resulting list classifies the filtered local algebras with Hilbert function \((1,2,\ldots,2)\) at fixed length. [Proof and exact checks](sources/tool-proposals/pilots-08/branch-derivative-truncations.md)

For the two-control instrument, fix the state coordinates, meter and deterministic per-reading error. The truncated exponential calibration comes within one step of the minimum depth allowed by dimension, yet a unit change in one coordinate can give signals as small as \(\exp(-\tfrac12 N\log N+O(N))\) across the entire experiment. A monomial calibration admits an explicit inverse with error amplification at most \(\exp(O(\sqrt N))\) at depth \(2\sqrt{2N}+O(1)\). [Precision bounds and finite examples](sources/tool-proposals/pilots-08/ruler-noise.md)

For pigment transported by an unknown \(n\times n\) doubly stochastic matrix, each measurement gives only the total surviving red after proportional erasure. At one fixed blue concentration, finitely many preset red mixtures determine the matrix up to permuting its output sites. With per-reading error \(\delta\), the sharp worst-case exponent for recovery is \(1/n\). The lower bound holds even if all mixtures can be measured. Its mechanism is cancellation of the first \(n-1\) power sums near uniform transport. [Ink mixtures, proof and cubic example](sources/tool-proposals/pilots-08/ink-mixtures.md)

The integer double-polar question has a short exact answer. In dimension \(d\ge2\), \(d+1\) pairs of opposite lattice vectors suffice to generate the lattice and force the whole ternary cube, and \(d\) pairs cannot. A signed binary expansion gives the construction. For the machine using three idempotent instructions, implementing every permutation of \(n\ge3\) named states requires exactly \(n\) spares if all three instructions have rank \(n\). The later unrestricted-rank proof gives the same sharp value. [Unrestricted proof](sources/tool-proposals/pilots-09/three-idempotents.md) · [Integer rulers](sources/tool-proposals/pilots-08/ternary-polar.md) · [Spare states for three idempotents](sources/tool-proposals/pilots-08/projection-workspace.md)

## Three constructions from the eighth proposal round

Attach a unit-height cylinder between two circles for each allowed rotational identification. With at least three cylinders the intrinsic metric recovers the menu up to a common shift and reflection. The ordinary Kirchhoff spectrum recovers exactly the multiset of pairwise angular differences. In particular, two familiar four-note sets from musical homometry give nonisometric spaces with identical vibration frequencies. [Welded circles](sources/tool-proposals/pilots-08/welded-circles.md)

On two truncated branches crossing at a point, the least differential order that can send a vanishing element to a unit is the truncation length \(m\). When the branches coincide this order falls to two, with the same dimensions in every degree. A truncated cusp attains three even though its associated graded algebra is the doubled-line example. In a separate experiment, higher-order changes to two reversible controls on a fixed \(2N\)-dimensional algebra reduce the depth of complete observation from \(N\) to within one step of the dimension lower bound, of order \(2\sqrt N\), in characteristic zero. [Branch calculation](sources/tool-proposals/pilots-08/branch-derivatives.md) · [Control-depth calculation](sources/tool-proposals/pilots-08/ruler-depth.md) · [All ten proposals](sources/tool-proposals/08-proposals.md)

## What can happen together in a repaired calendar or a changing geometry?

In the guarded calendar, a history transports a date along a path. An arrow can be erased if it is guarded and its destination currently has zero or multiple possible dates. Every event that can disappear in some serial repair can disappear in the same repair. The proof gives a linear-time construction. Keeping events can require mutually incompatible dates. Deciding whether any terminal repair keeps every event reachable is NP-complete when some arrows are permanent, although checking a fully specified terminal date array takes linear time for two dates. [Criteria, reductions and exhaustive check](sources/tool-proposals/pilots-07/calendar-repair.md)

In the triangle-edit geometry, a pair copies the length reported by its sole equidistant third point. The edit makes an equilateral triangle that permanently pins its three sides. With three lengths one can build a system whose legal edits grow exactly the rooted induced trees of any given graph. A set of named pairs can consequently have any prescribed nonempty family of terminal edit patterns, and deciding joint editability is NP-complete even when each requested pair can edit individually. A separate construction makes a single initial choice determine whether an arbitrarily long relay reaches a pair disjoint from the first. [Induced trees and prescribed outcomes](sources/tool-proposals/pilots-07/triangle-trees.md) · [Conditional relay and the two-length boundary](sources/tool-proposals/pilots-07/triangle-interactions.md)

## Ten ideas inspired by the self-measuring geometry

Let a pair copy the length reported by the unique third point equidistant from its endpoints, whenever this changes the pair. Each edit creates exactly one equilateral triangle, so every trajectory ends. For every \(m\ge8\), one metric on \(5m\) points using only distances 1 and 2 has exactly \(2^m\) inequivalent terminal geometries, even allowing exchange of the two distance names. The proof combines five-point choices that the terminal geometry can identify individually. Other pitches include calendars whose repair changes the date of a past event, exchange reserves that additive prices cannot tell apart, and spacetime excisions invisible to simultaneity on a specified region. [Ten proposals](sources/tool-proposals/07-proposals.md) · [Triangle-edit proof and checker](sources/tool-proposals/pilots-07/unique-witness-edits.md)

## Two tests of the geometry and the knot construction

For a graph with uniform observers, read the global histogram of pair distances at each witness update, starting with shortest-path distances. This trace and ordinary vertex colour refinement (1-WL) are incomparable. Two 21-vertex regular graphs agree through tick three and diverge on tick four. In the reverse direction an eight-vertex graph and its complement have different degree multisets, the same initial global histogram, and identical labelled witness matrices after one tick. Joint pair refinement (2-WL) bounds all these histograms. A separate infinite family shows that even the entire sequence of positive-tick matrices can discard a distinction that 2-WL sees immediately. [Graph comparison and exact examples](time/counting-distances/graph-refinement.md) · [Complement family](time/counting-distances/graph-refinement-limits.md)

When the reader can deliberately merge or reassign distance colours across separate measurements, witness counts recover the symmetric intersection information used in coherent Jordan refinement. This is an instrumented experiment. One high-precision Gaussian reading can encode all the mixed counts for uniform observers, and a packing argument bounds the worst-case separation of such readings even with the colour histograms held fixed. For autonomous clocks on symmetric association schemes, a fixed number of relation classes bounds the period independently of population. In an amorphic scheme, meaning that every merging of classes is again an association scheme, each tick can only merge classes and every orbit eventually fixes. [Controlled measurements and precision](time/counting-distances/refinement-probes.md) · [Clock periods and fusion](time/counting-distances/clock-rank.md)

The knot construction yields a reconstruction problem with a guaranteed valid starting answer. Given the coordinate equalities and one legal placement in which a designated 28-edge cycle is unknotted, deciding whether another legal ordering makes that cycle a trefoil is NP-complete. This holds for connected, abstractly planar patterns promised to allow only the unknot and trefoil up to mirror on that cycle. The reduction constructs the supplied unknotted integer placement in polynomial time. [Problem, reduction, and certificate](sources/tool-proposals/pilots-01/unknown-orders.md)

For a knot \(K\), let \(R(K)\) count the fewest marks needed to realize it once and \(T(K)\) the fewest to force it up to mirror in every legal placement. A realization can be locked at a cost linear in its own size, so the two costs agree up to universal factors. Both lie between a constant times the square root of the grid number and a constant times the grid number. The growth is linear on the consecutive torus knots \(T(p,p+1)\). Connected sums of chosen oriented realizations cost at most 148 extra marks per join. Consequently \(R(K^{\# n})/n\) has a limit, positive for every nontrivial knot. The general lower comparison with grid number and the possibility of separating knots of equal grid number remain open here. [Realization and forcing costs](sources/tool-proposals/pilots-01/shadow-number.md) · [Connected sums and the stable cost](sources/tool-proposals/pilots-01/shadow-sums.md)

## Exact link spectra, Gaussian witnesses, and the sixth grant call

Choose any finite nonempty list of ordered tame links with the same number of components. One connected, abstractly planar, signed point pattern realizes exactly those links and their simultaneous mirrors on the same named cycles as the coordinate levels vary. This characterizes the possible spectra: every finite pattern has only finitely many coordinate orders, and ambient reflection always supplies the mirror. A checked 48-point host realizes the Hopf link and the two-component unlink. A separate 516-point trefoil construction fixes just the coordinate comparisons needed for its three crossings, giving a connected bound of 4,772 points. [Link theorem and comparison with universal diagrams](sources/tool-proposals/pilots-01/link-spectra.md) · [48-point checker](sources/tool-proposals/pilots-01/link-host-check.py) · [Finite relations on coordinate orders](sources/tool-proposals/pilots-01/order-relations.md) · [Smaller trefoil construction](sources/tool-proposals/pilots-01/small-lock.md)

For the Gaussian Hellinger witness update with vote \(1-e^{-(u/s)^2}\), all diameters tend to zero at \(s\ge1\). As \(s\) increases to one from below, every periodic orbit lies close to a two-point space on average over phases and observer mass, after scaling each phase by its diameter. At \(s=1/2784\) the 232-point example has an attracting orbit of exact period 1,782,700,920 up to isometry. For joined-triangle update orders, rectangular additions to a Ferrers diagram give new nonfaithful integer products, including \((4,84)\), outside the earlier counting test. [Noise cutoff and periodic orbit](time/counting-distances/soft-dynamics.md) · [Update-order collisions](programs/update-orders/weights/affine-frontier.md)

The sixth call reused the preceding five words, asking half the authors to change their first obvious starting object. Both blind readers ranked the resulting matrix-trace and tournament-erasure pitches first and second. Proofs from the call give the quadratic auxiliary cost of universal tournament erasure, near-maximal first-move costs for noncongruent homometric peg layouts, and a sharp four-rotation delay between two locally optimized matching reconnections. [Ten proposals](sources/tool-proposals/06-proposals.md) · [Ratings and five pilots](sources/tool-proposals/06-review.md)

## Forced knots, optimal folds, and the fifth grant call

Every tame knot can be forced on a designated cycle of a connected, abstractly planar graph by specifying which coordinate levels of its vertices are equal. In a legal placement the coordinate levels may be freely reordered, each occupied axis line carries two oppositely signed marks, and segments meet only at common endpoints. The designated cycle has the prescribed knot type up to mirror image. A six-point face in a three-by-three grid constrains which row and column can simultaneously be the middle ones. Networks of these constraints preserve the coordinate orders of a planar host built from the knot's grid diagram. The full pattern uses linearly many marks in the grid size. For the trefoil the disconnected witness has 7,548 points and an executable certificate, and the connected construction uses at most 77,436. [Every-knot construction](sources/tool-proposals/pilots-01/all-knots.md) · [Order constraints and certificate](sources/tool-proposals/pilots-01/order-gadget-prisms.md) · [Connected routing](sources/tool-proposals/pilots-01/connected-ports.md) · [Size bound](sources/tool-proposals/pilots-01/routed-size.md)

For every \(r\ge1\), there are \(6^r\) integer marks on a line such that every optimal collapse takes \(4r\) folds and preserves the number of distinct marks precisely on folds \(1,5,\ldots,4r-3\). A separate construction gives full signed sums of \(6r\) generators requiring at least \(9r\) folds, including integer examples. The additive penalty for requiring a merger on every fold remains open. [Forced nonmerging folds](geometry-physics/folding-cost/silent-sequences.md) · [Three-halves lower bound](geometry-physics/folding-cost/charge_product.md)

In the self-measuring geometry, the gap between the two largest distinct distances can encode every length-\(L\) binary word with spacing of order \(L^{-2}\) on odd ticks. This is optimal over finite ultrametric starts with probability-normalized observer masses, even allowing sparse sampling of those ticks. The sum of the \(p\)-th powers of positive gap increases over any odd subsequence is uniformly bounded precisely for \(p>1/2\). At the endpoint, delayed equal-mass mergers realize oscillations across several scales. [Upper bound and critical exponent](time/counting-distances/distance-gap-budget.md) · [Matching word construction](time/counting-distances/scripted-distance-gap.md)

The fifth call compared an open brief to asking authors to make their first idea harder. Two authors independently submitted the same title, token system, storage question, and example. The follow-up proved the required spare storage for reversible binary and ternary carries is unbounded. A returning Euler-tour project from the fourth call also gave a product formula for the joint first-entry and last-exit tree count over the graph's blocks. [Ten original proposals](sources/tool-proposals/05-proposals.md) · [Blind panel and four mathematical follow-ups](sources/tool-proposals/05-review.md) · [Euler-tour block formula](sources/tool-proposals/pilots-04/joint-tour-structure.md)

## Preparatory folds, distance gaps, and the fourth grant call

Six marked coordinates can require a first fold that merges no marks. The set \(0,1,2,4,8,17\) collapses in four folds; insisting on a merger at each step costs five. There is an exact finite search over arbitrary real creases. For a full signed sumset on \(k\) rationally independent positive generators, exactly \(k\) folds suffice precisely when each generator in increasing order exceeds the sum of the smaller ones. [Six marks and two certificates](geometry-physics/folding-cost/first-fold-examples.md) · [Finite crease search](geometry-physics/folding-cost/centers.md) · [Rank criterion](geometry-physics/folding-cost/trajectory.md)

The gap from the largest to the second-largest distinct metric distance can spell any prescribed finite binary word on the odd witness updates. The alphabet is common to all words of a fixed length; its spacing shrinks quadratically with length in this construction. Finite periodic orbits with arbitrary positive observer weights can be transferred to finite uniform spaces while preserving the least labeled period as an isometry period. The existence of unbounded periods is still unsettled. [Word construction and readout limits](time/counting-distances/scripted-distance-gap.md) · [Uniform realization of clocks](time/counting-distances/clock-frontier.md) · [Two joined modules](time/counting-distances/cross-readout.md)

For two joined directed triangles, faithfulness with integer cycle products \(P,Q>1\) is equivalent to distinct weights for all finite Ferrers diagrams, giving cell \((i,j)\) weight \(P^iQ^j\). It is also equivalent to freeness of two explicit affine maps. A separate knot search ruled out forcing in a family of merged cube patterns. [Diagram and affine reductions](programs/update-orders/weights/lattice-faithfulness.md) · [Matrix-freeness prior art](programs/update-orders/weights/affine-freeness-prior.md) · [Knot search with certificates](sources/tool-proposals/pilots-01/forced-merged-cubes.md)

The fourth open call compared two prompts on five matched words. Pilots produced an exact circle-stitch cover formula, obstructions to joint first-entry and last-exit trees, a prime-degree theorem for integral reflections, and quadratic bounds for graph elimination. [Ten proposals](sources/tool-proposals/04-proposals.md) · [Votes and verified outcomes](sources/tool-proposals/04-review.md)

## What survived a deeper investigation

Under repeated distance updates by distinguishing observers, every finite ultrametric eventually settles or alternates between two metrics. From an equilateral weighted start one can prescribe the times and relative sizes of every increase in a finite staircase seen in the odd-tick diameter. With uniform weights the sharp worst waiting time on \(N\ge7\) points is \(2\lfloor\log_2(N-3)\rfloor\). [Mechanism and weighted constructions](time/counting-distances/equal-mass-cascade.md) · [Sharp uniform bound and small cases](time/counting-distances/uniform-transients.md)

The same signed incidence pattern with a designated cycle can realize every knot with an \(n\)-grid diagram, including the unknot, for its fixed grid size \(n\). The prescribed five-grid trefoil now fits into 60 signed points with no extra intersections. An exact solver rules out the basic 40-point lower limit for this lift. On the two joined directed update cycles, integer faithfulness reduces to an arithmetic test on two products; explicit infinite families fail that test. [Knot placement and forcing](sources/tool-proposals/pilots-01/knot_order_placements.md) · [Trefoil completion](sources/tool-proposals/pilots-01/knot_minimum.md) · [Integer-product criterion](programs/update-orders/weights/INTEGER-PRODUCT-TEST.md)

The third ten-proposal call tested an instruction to develop a second example. Its pilots produced an inverse theorem for unlabeled voltage hyperplanes of resistor trees, a second-order boundary obstruction for a nonlinear electrical junction, and a scale-separation proof that a set of distinct signed sums on \(3r\) generators can require exactly \(4r\) folds of a line. [Ten original pitches](sources/tool-proposals/03-proposals.md) · [Rankings, proofs and prompt comparison](sources/tool-proposals/03-review.md)

## Self-measuring geometry, update orders, and grant proposals

Magnification tracks two successive hard witness updates only when outside observers give every point of the zoomed piece the same reading. Fixed Gaussian noise breaks scale synchronization on nested pieces of decreasing mass. In the update-order project, joined cycles admit faithful dyadic weights under the stated graph hypotheses. A previously tested large-integer assignment on joined triangles has a collision of length 36. [Zoom identities and noise](time/counting-distances/zoom-rigidity.md) · [Update-order weights and the obstruction](programs/update-orders/weights/NOTES.md)

The first grant call kept ten author slots, preserved the first drafts, and reopened the brief to include unfamiliar objects valued for elegance alone. Its leading pilot concerns signed point clouds with a knotted cycle and zero projections on all three coordinate planes. [Open call](sources/tool-proposals/01-proposals.md) · [Panel, checks, and context experiment](sources/tool-proposals/01-review.md)

The second call paired ten fresh authors on five seed words and varied one sentence about taking a dubious premise literally. The two readers' first choices led to an exact minimum number of states for an order-sensitive reversible system and a word erasure with arbitrarily separated terminal lengths. [Ten pitches](sources/tool-proposals/02-proposals.md) · [Paired results and mathematical follow-ups](sources/tool-proposals/02-review.md)

## Eighth draw from MSC2020

Two four-by-four assignment markets can have identical multisets of all matching costs and exponentially different Sinkhorn relaxation times. Smooth isotropic stellar equilibria can agree on all polynomial spatial moments, their core gravity, and total energies while retaining different pressure throughout the core. Exact uniformly local square roots of the scalar lattice Laplacian are translation invariant, while arbitrarily accurate one-hop approximants can stay a fixed distance from every exact uniformly local root. [Auction relaxation gaps](complexity/auction-relaxation-gaps/NOTES.md) · [Matched stellar moments](geometry-physics/matched-moment-equilibria/NOTES.md) · [Lattice square roots](algebra/lattice-root-rigidity/NOTES.md) · [All 24 PDF codes and reproduction](sources/msc-draws/msc_draw_eight.md)

## Seventh draw from MSC2020

An integral basis update needs no spare slot over one tested field and at most one over two, while three fixed residue fields can force linearly many even for sparse, bounded changes of basis. Parallel lamination of \(n\ge4\) diagonal wells can need \(n\) rounds, and a target can force repetition of a well. Independent-set membership search at adaptive depth \(d\) can require \(d(d+1)/2\) queries in one round and \(2d-\lfloor(1+\sqrt{8d-7})/2\rfloor\) in two. [Arithmetic spare slots](algebra/arithmetic-spare-slots/NOTES.md) · [Planar laminate depth](geometry-physics/planar-laminate-depth/NOTES.md) · [Independent-set search](complexity/independent-set-search/NOTES.md) · [All 24 PDF codes and reproduction](sources/msc-draws/msc_draw_seven.md)

## Sixth draw from MSC2020

Five prescribed Heisenberg subgroup averages reach the uniform law in five steps. Deleting any one preserves generation and convergence under repeated sweeps, while preventing every finite exact schedule. For high-order graph heat, a cumulative spectral projection determines the last negative time, and cospectral graphs can have exponentially different such times. In Euler–Zeitlin dynamics, a false equilibrium can occur before modular wave numbers wrap. At odd square matrix sizes \(N\ge25\), its first possible Fourier radius is \(\sqrt{N+1}\). [Finite Heisenberg mixing](geometry-physics/finite-heisenberg-mixing/NOTES.md) · [High-order heat](geometry-physics/polyharmonic-sign-time/NOTES.md) · [False matrix equilibria](geometry-physics/sine-euler-threshold/NOTES.md) · [All 24 PDF codes and reproduction](sources/msc-draws/msc_draw_six.md)

## Fifth draw from MSC2020

Pairwise coincidence indices determine the common index and the Smith factors for rationally rotated cubic lattices. In four dimensions, three arrays can all have pairwise index 81 while the common index is 81 in one family and 729 in another. A dense set of orthogonal frames can fail to force the identity in a missing frame, and a generated field characterizes the slopes that follow. A two-orbital Hopf ground state can unwind with capped ancillary populations exactly when one positive-cap ancillary component touches both old orbitals and its caps sum to at least one. [Cubic coincidences](algebra/cubic-coincidence-tripods/NOTES.md) · [Forced frame slopes](geometry-physics/orthogonal-frame-fields/NOTES.md) · [Constrained Hopf stabilization](geometry-physics/hopf-hopping-constraints/NOTES.md) · [All 24 PDF codes and reproduction](sources/msc-draws/msc_draw_five.md)

## Fourth draw from MSC2020

Every Gaussian quadrature node can persist through refinement while the limit is purely atomic and every one of its atoms lies outside the set of sampling nodes. A repeated root of a quadratic pencil detects an order on a class of cube-zero real algebras. In conformally Minkowski spacetime with \(d\) spatial dimensions, compact perturbations can evade all lower-order station-centered volume cumulants, while \(d\)-way cumulants determine the density. [Nested Gaussian rules](geometry-physics/nested-gauss-cantor/NOTES.md) · [Ordered algebras](algebra/ordered-cube-zero/NOTES.md) · [Joint causal diamonds](observation/causal-diamond-observers/NOTES.md) · [All 24 PDF codes and reproduction](sources/msc-draws/msc_draw_four.md)

## Third draw from MSC2020

A three-particle rearrangement in an integer velocity strip can require arbitrarily many borrowed particles to carry out with binary collisions, even when the borrowed particles only need to be returned at the end. In a planar erasure model, the sharp fixed-confidence radius with \(b\ge2\) reads has \(\log R=\Theta(p^{-b/(b-1)})\). Two periodic oscillator drives can agree on all frequency records through any prescribed horizon and still give bounded motion and sustained exponential growth, respectively. [Catalyst obstruction](geometry-physics/collision-catalysts/NOTES.md) · [Dyadic erasures](geometry-physics/dyadic-erasure/NOTES.md) · [Periodic oscillator](geometry-physics/periodic-oscillator-blocks/NOTES.md) · [All 24 PDF codes and reproduction](sources/msc-draws/msc_draw_three.md)

## What combined experiments can recover

A two-step-reset Markov chain can look exactly like equilibrium to an adaptive observer until its sensor sequence contains one prescribed nonpalindromic word. Each sensor alone gives independent fair signs. Reading the word reveals a time direction, and skipping any read in that experiment erases the signal. [Mask-word construction and exact transcript law](observation/masked-nonequilibrium/NOTES.md)

A fixed sensor alphabet limits the first detectable parity bias in an iid two-block realization. The bound holds even when the hidden alphabet grows. [Fixed-alphabet contrast bound](observation/masked-nonequilibrium/two_block_bound.md)

A single positive two-step-reset chain has a nonregular set of reversal-blind schedules. Among the marked schedules \(s a^m b^n e\), the full forward and reversed laws agree exactly when \(m=n\), even though all proper marginals are fair. The marked-schedule construction realizes zero sets of signed weighted automata. For variable rational kernels with four sensors, deciding whether any nonempty marked schedule is blind is undecidable. [Schedule languages and weighted-automaton realization](observation/masked-nonequilibrium/schedule_language.md) · [Blind-schedule decision problem](observation/masked-nonequilibrium/blind_schedule_decision.md)

An unknown positive reward profile can hide a different periodic spring over any finite window, even when the free waiting time and the entire first-order response are measured exactly. Repeating the observations at the same phase cancels the gain drift. The worst-case stiffness error after \(N\) periods is of order \(1/N\), and the infinite response determines the spring. [Phase averaging and matching finite-window examples](observation/drifting-spring-probes/NOTES.md)

Counting closed classes under labeled feedback on two copies recovers every labeled transition that lies on a directed cycle. One copy can lose the cyclic order, and even arbitrarily many copies leave outward destinations constrained only by acyclicity between strongly connected components. [Two-copy successor test and classification](programs/cofixed-points/feedback_frontier.md)

## Recovering dynamics from responses

Two spring laws can give every start the same first time when a return excursion lowers the action. Measure how that threshold shifts under a uniform reward and the law becomes identifiable. The threshold and its response give the endpoint derivatives of the first Dirichlet eigenvalue along its zero set. At constant waiting time, every nonconstant response has at least two highs and two lows per interval, and the inverse can still lose fine detail under uniform measurement error. [Spring response and reconstruction](observation/action-response/NOTES.md)

On an \(n\)-dimensional binary cube, a uniform occupancy field can hide nonzero stationary currents at all strengths. One nonuniform additive field with distinct absolute weights detects all currents using the first \(n-1\) derivatives, and this order is sharp. At the preceding order the invisible currents form a one-dimensional space. [Static fields and hidden currents](observation/static-current-probes/NOTES.md)

For two systems with levels \(0,\ldots,a\) and \(0,\ldots,b\), tilted mean-energy readings recover unknown weights up to two scales and a shared exponential factor. A fixed design attains both the minimum \(a+b-1\) readings and the minimum \(\lceil(a+b-1)/a\rceil\) distinct informative totals, even when compared with deterministic adaptive designs. [Heat exchange and sharp query counts](observation/energy-exchange-tomography/NOTES.md)

## Fixed points and their duals

In a transport sweep, join-preserving edge maps let a cap propagate backward to one greatest safe seed. A single monotone edge can otherwise require exponentially many maximal safe seeds in an explicit list. Two finite update actions can have exactly the same quotient observations for every word while differing in their joint fixed states. [Workspace inventory and transport check](programs/cofixed-points/inventory.md) · [Dynamical examples](programs/cofixed-points/dynamics.md) · [Equalizers, coequalizers, and fixed objects](programs/cofixed-points/duals.md)

## A second draw from MSC2020

With 600 square faces on a sphere, a discrepancy of \(0.6^\circ\) around each face can force an \(89.85^\circ\) error on an edge under the best global clock settings. Erasing any one edge reading lowers that optimum to \(59.8^\circ\) in the uniform-flux example. The theorem gives both numbers on every cubical refinement and identifies the exact threshold where one full turn first fits. On the unsubdivided cube the complete error curve jumps from a limiting \(30^\circ\) to \(75^\circ\) at a face budget of \(60^\circ\). [Sphere theorem and one-edge erasure](geometry-physics/square-circulations/spheres.md) · [Exact cube curve](geometry-physics/square-circulations/NOTES.md) · [Figure](geometry-physics/square-circulations/phase_error.pdf)

The other four packets produced a classical gas whose slow mode can return with its sign reversed, an averaging schedule robust to a missed exposure, a logarithmic disagreement between the two ways to keep only the likeliest intermediate Hamming distance, and an arithmetic obstruction to reading a special function from a subgroup chain. [Mobile equilibria](geometry-physics/mobile-equilibria/NOTES.md) · [Collision averaging](geometry-physics/collision-averaging/NOTES.md) · [Hamming composition](algebra/hamming-composition/NOTES.md) · [Subgroup filters](algebra/subgroup-filters/NOTES.md) · [All twenty MSC codes, prompts, closed reductions and draw recipe](sources/msc-draws/msc_draw_two.md)

## First draw from MSC2020

A signal averages two echoes of itself with one sign inverted. For almost every ratio of their delays the slowest modal decay has logarithmic exponent one in the response time. For one explicitly computable delay ratio every exponent between zero and two occurs along subsequences. The same phenomenon holds on a dense countable intersection of open sets of irrational ratios. Earlier work establishes that the limiting spectral abscissa is zero for irrational ratios. The rate of approach and its subsequence exponents are the questions studied here. [Echo law and proof](time/echo-spectra/echo_exponents.md) · [Full draw, other experiments and known reductions](sources/msc-draws/msc_draw_one.md)

## Motion that preserves every pair reading

Put two-color lamps on a finite group. A single lamp may flip if every count of disagreeing pairs at every displacement remains fixed. On odd-order groups any sequence that avoids immediately undoing a move and takes two distinct steps is forced to travel one cyclic line forever. On a seven-site ring the pair dials stay still, a three-lamp dial has period two, and one lamp has period fourteen. On a group of 21 sites, two successive readings of a single three-lamp dial distinguish six phases. [Lamp rules, examples and proof](observation/invisible-flips/invisible_flips.md) · [Odd-order group argument](observation/invisible-flips/invisible_group_flips.md)

A separate experiment asks which observations can distinguish two possible sources after exactly \(k\) errors. In an eight-bit model the distinguishing depths are 0, 2, 6 and 8. The general pattern reduces to a minimum-weight dependency among paired column labels. [Exact-error observations](observation/binary-verification/exact_errors.md)

## Seeds from the uniform-equilibrium frontier

Two different stopping clocks give the same best payoff against every reward table. Two independent copies, one disabled by a private fair coin, reveal the whole ordered list of positive stopping probabilities. A bounded exposing reward tests each candidate atom. [Clock reconstruction and finite-accuracy limits](time/stopping-clocks/quitting_clock_recovery.md)

For terminal rewards in \([-M,M]\), the largest possible one-sided finite-menu punishment deficit with \(n\) dates is exactly \(2M/(n+2)\). This bounds the punishment term in the early-absorption completion theorem under its stated hypotheses. A separate bounded-payoff construction for adding \(k\) passive players preserves at least \(1/(k+1)\) of any supplied exploitability gap. A pair of old players with rewards at opposite ends of the box attains this factor at a profile for every \(k\ge1\). [Punishment rate and attaining example](time/quitting-game-bounds/quitting_punishment_rate.md) · [Padding and sharpness](time/quitting-game-bounds/quitting_padding.md)

When at least two players quit for sure and the outsiders play a Nash equilibrium, every positive global exploitability gap must show up as a leave incentive on an outsider coalition that occurs with positive probability. [Support argument and cycle corollary](time/quitting-game-bounds/persistent_base.md)

## Seeds from the GRH repository

A local exchange of neighboring ticks in a schedule changes the angle on a dial. Among all interleavings of \(n\) ticks from each of two clocks, the smallest maximum exchange angle that can erase the average reading is of order \(n^{-3/2}\). With only \(s=o(n^{3/2})\) active comparisons the sharp asymptotic angle is \(\pi/s\). A separate seed about \(p\)-adic derivatives reduces to a test for carries in base \(p\). [Grid proof and exact example](time/clock-interleavings/grid_cancellation.md) · [Clock-path figure](time/clock-interleavings/grid_cancellation_figure.pdf) · [Formal jet digit test](algebra/p-adic-jets/grh_jet_digits.md)

## A graph inside the rank-one Choi constant

Restrict the double-skew space from the neighboring rank-r project to the edges of two graphs. Its top singular value detects the smaller maximum clique, while the sum of the top two squared singular values has the same sharp bound for every pair of graphs with edges. For complete graphs the formula was a conjecture in the companion at `8f6c90d` and a theorem by `dbc84b2`. Zhu, Chen and Hayashi proved the equal-dimension case and stated the unequal-dimension formula. [Derivation, prior art, and checks](algebra/graph-masked-minors/rank_r_cliques.md)

When the allowed row and column pairs can depend on each other, a weighted partial permutation still attains the maximum on every \(3\times3\) mask. On a particular \(4\times4\) mask an integer example exceeds \(1/4\), the maximum over weighted partial permutations on that mask. [Exact certificate](algebra/graph-masked-minors/rank_r_paired_minors.md)

## From Ideas 2

Three entries in the brainstorm meet in one number. In a binary linear model the smallest verifier coalition exposing a contradiction has size \(d\). A safety invariant needs minimum clause width \(d\) and at least \(2^{d-1}\) clauses. The first distinguishing signal from a noisy proofreader has order \((1-2e)^{d-1}\). For arbitrary source laws this exponent still recovers the smallest differing marginal. [Connection, proof and examples](observation/noisy-proofreading/ideas_connections.md) · [Proofreading and hints](observation/noisy-proofreading/local_correction.md) · [Invariant complexity](observation/binary-verification/reversible_invariants.md) · [Verifier coalitions](observation/binary-verification/verifier_coalitions.md)

The suggestion to turn repeated plans into actions gives a separate exact comparison between the number of actions executed and the number of definitions in a reusable dictionary. [Observer granularity and action macros](observation/action-macros/action_macros.md)

## Pair observations and controlled sensor readings

With eight possible states, 31 binary questions can realize all four answers to each pair while the pair frequencies determine the entire joint law. At 32 questions, every such design admits ambiguity. The [sharp threshold](observation/projection-shadows/pair_shadows.md) extends to every support size \(m\ge7\) by covering-array stability. The note lists the smaller exceptions. The related [additive shadows](observation/projection-shadows/additive_shadows.md) give unique point clouds whose number of locally possible locations grows with the optimal exponent \(d/(d-1)\). The best leading constant remains open.

On the silent-sensor tree, a site can accept a solitary current precisely at two nonzero magnitudes determined by its level. Within one tree, two distinct sites can exchange a unit exactly when they have equal depth or one is the parent of the other. Across the two trees they can exchange a unit exactly when their depths differ by at most one. [Current tests and proof](observation/rounded-sensor-networks/rounded_ports.md) · [Single-display faults](observation/rounded-sensor-networks/rounded_faults.md)

The [finite-noise proofreading bounds](observation/noisy-proofreading/proofreader_extrema.md) give a regime where uniform parity is the unique hardest pair of disjoint sources, and prove \(D_n(e)\ge 0.4\Delta_n\) across the entire noise range covered by the model.

## Branches retained

| Starting question | Outcome of the test | Remaining uncertainty |
| --- | --- | --- |
| Can a bit of randomness be returned after every use, yet be indispensable even to an arbitrarily patient experimenter? | Eight cards in four pairs still require the bit after any finite number of rounds. The hidden partitions are fixed in advance. The criterion tests the number of seed atoms at each positive probability. For \(k\ge3\) cells of size \(q\ge2\), the full criterion holds through two rounds. Within that range it holds at every length if \(k>q\) or \(\gcd(k,q)=1\). The proof counts each output on products of small test families modulo a divisor of \(q\). [Model](observation/reusable-seeds/seed.md) · [Modular proof](observation/reusable-seeds/seed_traces.md) | A [residue-count bound](observation/reusable-seeds/seed_mass.md) settles three rounds with eighteen cards in three cells of six. For nine cards in three triples, [overlapping tests](observation/reusable-seeds/seed_four_rounds.md) settle four rounds. Five rounds remain open here. |
| Can time's arrow exist at every tick and first become observable only after a long silence? | On a labeled circle of \(n\) sites, whenever the two time directions are distinguishable, a contiguous block of length at most \(\lfloor2n/3\rfloor\) distinguishes them. Three marks attain the bound for all \(n\ge6\). A short-time continuous observation retains the discrete delay as an exponent. [All-period proof](time/cyclic-time-reversal/arrow.md) | The theorem settles reversal. Reconstruction against an arbitrary different circular word is a stronger question. |
| Can learning the same future repeatedly change which past was likelier? | In a symmetric \(n\)-state continuous-time chain, the posterior ranking between two starts, given arrival at a third state, can flip at precisely \(n-3\) arbitrarily prescribed positive times. Its maximum signal near equal rates equals a best uniform approximation error. [Construction and sharp bound](observation/markov-observers/postselection.md) | The construction freely chooses rates on a complete graph. Fixed sparse transition graphs add constraints to the inverse problem. |
| Can switching reversible mechanisms imitate a rotating memory? | Three positive symmetric phases on three states produce infinitely many ranking reversals. A schedule using only four options for the local rates can postpone the first contrary observation to order \(\eta^{-r}\) for any even \(r\). Its strongest contrary probability difference then decays as \(\exp[-C/\eta^r]\) on the logarithmic scale. [Construction and exact checks](observation/markov-observers/switching.md) | With freely chosen equal-strength axes the exact minimum is \(2r-1\). Its unique half-trace is the [majority-vote polynomial](observation/markov-observers/switching_filters.md). The optimal length with only four specified rate choices remains open here. |
| Can one failed experiment identify a cause while each successful experiment rules out just one? | Two holes in an even ring exhibit exactly this asymmetry at the first informative probe size. At prime half-length the complete family of questions realizable under a probe-size budget follows from Cauchy–Davenport. [Proof and experiment](observation/ring-probes/absence.md) | Subgroups can change the answer at composite half-lengths. Half-lengths 4, 6 and 9 obey the formula. The 16- and 20-site rings give counterexamples. |
| Can a network be blind to a whole staircase while detecting every simpler step? | Every nonconstant hidden integer field on a family of four-neighbor networks uses all \(m\) levels. Four is the sharp degree threshold. A second construction makes every cut produce an arbitrarily larger signal than the least visible integer field. [Four-neighbor construction](observation/rounded-sensor-networks/rounded_degree.md) · [Cut gap](observation/rounded-sensor-networks/rounded_laplacian.md) | Priority of these rigidity and gap statements is unverified. |
| Can agreement at every sensor force a huge difference across one specified wire? | In an eight-neighbor network, a nonconstant silent integer field must have a jump of \(2^h=(n+4)/16\), exponential in depth \(h\) and linear in the sensor count \(n\). Stretching the center forces a height span quadratic in network size. [Proof](observation/rounded-sensor-networks/rounded_tree.md) · [60-sensor diagram](observation/rounded-sensor-networks/rounded_tree_figure.pdf) | The graph implements ternary repetition using binary-tree difference tests. Priority for its realization as a passive integer network is unverified. |
| Can erasing observations give an equilibrium record a direction? | A coin chooses both the transition mechanism and whether to record its arrival. Even the edge-marked process is reversible. The record is reversible exactly when the two mechanisms commute. The [proof](observation/markov-observers/erased_arrivals.md) gives the largest possible directional transition gap. | The bound assumes two symmetric stochastic mechanisms and a state-independent coin. |

The randomness branch began with spending one history twice under different views. That experiment alone reduces to graph coloring and bipartiteness. Changing the question to the exact seed needed after *any number* of records produced the finite-block obstruction. [Original payout model](observation/reusable-seeds/order.md) · [Kneser multiple coloring](https://www.sciencedirect.com/science/article/pii/S0012365X97002112)

## Rare co-occupation in a bipartite graph

For a matched bipartite graph, the decay exponent of a two-site occupation probability is the size of a minimum directed vertex cut after contracting the matching. This branch closed at Menger’s theorem. [Proof and finite enumeration](observation/hard-core-separators/rarity.md)

## Reproduction

`./check.sh` runs all of the commands below together with every other check in the workspace;
`./build-pdfs.sh` rebuilds the linked PDFs, which are not stored. Run these commands from the directory containing this index. The workspace Python environment supplies NumPy, SymPy, Z3 and the other dependencies. The optional `--extended` on the time-reversal check includes periods 18 through 22.

```sh
.venv/bin/python -B complexity/auction-relaxation-gaps/check.py
.venv/bin/python -B geometry-physics/matched-moment-equilibria/check.py
python3 -B algebra/lattice-root-rigidity/check.py
python3 -B algebra/arithmetic-spare-slots/check.py
python3 -B geometry-physics/planar-laminate-depth/check.py
python3 -B complexity/independent-set-search/check.py
python3 -B geometry-physics/finite-heisenberg-mixing/check.py
.venv/bin/python -B geometry-physics/polyharmonic-sign-time/check.py
python3 -B geometry-physics/sine-euler-threshold/check.py
.venv/bin/python -B algebra/cubic-coincidence-tripods/check.py
python3 -B geometry-physics/orthogonal-frame-fields/check.py
python3 -B geometry-physics/hopf-hopping-constraints/check.py
.venv/bin/python -B geometry-physics/nested-gauss-cantor/check.py
python3 -B algebra/ordered-cube-zero/check.py
python3 -B observation/causal-diamond-observers/check.py
python3 -B geometry-physics/collision-catalysts/check.py
python3 -B geometry-physics/dyadic-erasure/check.py
python3 -B geometry-physics/periodic-oscillator-blocks/check.py
python3 -B observation/masked-nonequilibrium/check.py
python3 -B observation/masked-nonequilibrium/two_block_bound_check.py
python3 -B observation/masked-nonequilibrium/schedule_language_check.py
python3 -B observation/masked-nonequilibrium/blind_schedule_decision_check.py
.venv/bin/python -B observation/drifting-spring-probes/check.py
python3 -B programs/cofixed-points/feedback_frontier_check.py
.venv/bin/python -B observation/action-response/check.py
.venv/bin/python -B observation/static-current-probes/check.py
.venv/bin/python -B observation/energy-exchange-tomography/check.py
python3 -B programs/cofixed-points/inventory_check.py --list
python3 -B programs/cofixed-points/inventory_check.py --check
.venv/bin/python -B programs/cofixed-points/dynamics_check.py
.venv/bin/python -B programs/cofixed-points/duals_check.py
.venv/bin/python -B observation/action-macros/action_macros_check.py
.venv/bin/python -B observation/binary-verification/exact_errors_check.py
.venv/bin/python -B observation/binary-verification/reversible_invariants_check.py
.venv/bin/python -B observation/binary-verification/verifier_coalitions_check.py
.venv/bin/python -B time/clock-interleavings/grid_cancellation_check.py
.venv/bin/python -B time/cyclic-time-reversal/arrow_check.py --extended
.venv/bin/python -B algebra/graph-masked-minors/rank_r_cliques_check.py
.venv/bin/python -B algebra/graph-masked-minors/rank_r_paired_minors_check.py
.venv/bin/python -B observation/invisible-flips/invisible_flips_check.py
.venv/bin/python -B observation/markov-observers/erased_arrivals_check.py
.venv/bin/python -B observation/markov-observers/postselection_check.py
.venv/bin/python -B observation/markov-observers/switching_check.py
.venv/bin/python -B observation/markov-observers/switching_filter_check.py
.venv/bin/python -B observation/noisy-proofreading/local_correction_check.py
.venv/bin/python -B observation/noisy-proofreading/proofreader_extrema_check.py
.venv/bin/python -B observation/noisy-proofreading/proofreader_witness_check.py
.venv/bin/python -B observation/projection-shadows/additive_shadows_check.py
.venv/bin/python -B observation/projection-shadows/pair_shadows_check.py
.venv/bin/python -B time/quitting-game-bounds/quitting_punishment_rate_check.py
.venv/bin/python -B observation/reusable-seeds/seed_check.py
.venv/bin/python -B observation/reusable-seeds/seed_mass_check.py
.venv/bin/python -B observation/reusable-seeds/seed_trace_check.py
.venv/bin/python -B observation/ring-probes/absence_check.py
.venv/bin/python -B observation/rounded-sensor-networks/rounded_degree_check.py
.venv/bin/python -B observation/rounded-sensor-networks/rounded_faults_check.py
.venv/bin/python -B observation/rounded-sensor-networks/rounded_laplacian_check.py
.venv/bin/python -B observation/rounded-sensor-networks/rounded_ports_check.py
.venv/bin/python -B observation/rounded-sensor-networks/rounded_tree_check.py
.venv/bin/python -B time/stopping-clocks/quitting_clock_recovery_check.py
.venv/bin/python -B observation/hard-core-separators/rarity_independent_check.py cut
.venv/bin/python -B geometry-physics/square-circulations/check_phase.py
.venv/bin/python -B geometry-physics/square-circulations/check_real.py
.venv/bin/python -B geometry-physics/square-circulations/check_mesh.py
.venv/bin/python -B geometry-physics/collision-averaging/check.py
.venv/bin/python -B geometry-physics/mobile-equilibria/check.py
.venv/bin/python -B algebra/hamming-composition/check.py
.venv/bin/python -B algebra/subgroup-filters/check.py
```

The exact four-round seed count uses a C++20 compiler.

```sh
g++ -std=c++20 -O2 observation/reusable-seeds/seed_four_rounds_check.cpp -o /tmp/seed_four_rounds_check
/tmp/seed_four_rounds_check
```

To regenerate the [echo figure](time/echo-spectra/echo_exponents_figure.pdf), run `.venv/bin/python -B time/echo-spectra/echo_exponents_figure.py` with pdfLaTeX and TikZ installed. The other figure sources sit beside their PDFs.

The finite computations check examples or the stated finite ranges. The notes give separate arguments for the results at arbitrary size. Literature checks identify the mathematical tools used. Priority for the application-specific theorems remains unverified.
