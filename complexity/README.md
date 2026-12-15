# What makes a computation expensive?

[Resources and composition](RESOURCES.md) · [Research priorities](FRONTIERS.md) · [Results and dependencies](RESULTS.md) · [Literature and priority](LITERATURE.md) · [Detailed reading guide](READING.md) · [Earlier review](REVIEW.md) · [Research queue](../research/README.md)

[Download the offline explorer](https://raw.githubusercontent.com/elazarg/fresh/main/complexity/explorer.zip).
Unzip it and open `complexity.html` in a browser. All eight interactive
examples are included. The [resource comparison](RESOURCES.md#what-a-single-number-leaves-out)
and [result index](RESULTS.md) are readable directly on GitHub.

**[Which price survives a long computation?](structural-complexity/long-computations.md)**
Suppose one machine replaces another, with deterministic
binary operations and no hidden representations. Give the
replacement private coins and allow one third error on the
final bit. For long computations, the worst limiting cost
per source call under a hard cap is exactly the largest
expected cost of implementing one operation **without error**.
A single test family witnesses the entire rate. Ask for the
parity of the same operation applied to independent inputs.

**[Which answers have to survive?](structural-complexity/many-answers.md)**
On many copies of a fixed finite task, the same threshold
governs complete success. Below it by any fixed fraction
the success probability decays exponentially. But [counting
just enough positives](structural-complexity/count-boundaries.md)
can have a different price. At error one third, detecting
one yes among $n$ bits costs half a pass. Requiring a growing
sublinear number of yeses costs a full pass to leading order.
See the [comparison to open questions](LITERATURE.md#which-amortized-limits-are-known).


**[Can a score tell us what we can compute?](structural-complexity/balanced-cells.md)**
Give each probe an $m$-bit address. Compare the most Shannon
information two menus can reveal at each prior on the inputs.
If the scores agree within $C/m^2$ bits, every probe of either
menu costs only a bounded number of randomized calls to the
other, with error at most a third on each input. It suffices
to compare depth one and a second depth of order $\log(2+C)$.
[Fix the depths first](structural-complexity/universal-entropy.md)
and let $C$ depend on them, and the cost can grow without bound.
Here inputs are their own labels.
Even [exponentially smaller discrepancies](structural-complexity/long-computations.md#tiny-entropy-discrepancies-can-still-conceal-a-growing-rate)
at all depths can leave the rate for long computations unbounded.

**[How many deadlines does a caller need?](structural-complexity/exact-threshold.md)**
Test every standalone deterministic search problem using
up to $q$ distinct deadlines for its possible answers.
Even with exact agreement, replacing independent devices
can raise the depth for one Boolean answer from $t$ to nearly
$t^{2+1/q}$ for fixed $q$. [Private randomness](structural-complexity/hidden-rows.md)
leaves this exponent intact in the worst case, although
[retries](structural-complexity/random-omissions.md) can
help on particular families. A quadratic guarantee takes
order $\log t$ deadlines in the deterministic model.
The price measures binary probes with free local work.

**[Can choosing where to read save half a pass?](erasure/visit-counts.md)**
Two quadratic tasks on the same input each fit in one pass.
Together they typically [need nearly two](erasure/explicit-orders.md)
on any fixed schedule with sublinear workspace. Adapting the
addresses lets every pair finish in one and a half passes with
square-root space. A reversible version with small error uses
logarithmic space and $o(n)$ extra reads.
For typical orders the [adaptive lower bound](erasure/sparse-cuts.md)
is now four thirds of a pass, even for constant advantage
over guessing the XOR under the uniform distribution.
If a small-memory observer can [identify one designated visit](erasure/marked-visits.md)
to each address, even retrospectively, the lower bound rises
to one and a half passes.

**[Where do the subtractions go?](galactic-hints/path-concentration.md)**
In any exact $o(N\log N)$ linear circuit for normalized Walsh
averages, almost every output must send at least two units of
absolute path weight into cancellations on a vanishing fraction
of the inputs. The required output itself has unit weight.

**[Can the cheapest memories at two times coexist?](erasure/compatible-cuts.md)**
A machine displays one bit at a time. A later auditor tries to
reconstruct what each update discarded. At minimum loss, one
extra letter of evidence lets us minimize every width at once.
With two, minimizing one width can square the next. With a
[fixed small loss allowance](erasure/spending-loss.md),
two states at the next tick can become arbitrarily many.
This holds even when every string has positive probability.
[Allow twice the loss](erasure/advance-answers.md). The later
width is now bounded, but with $s$ intervening input bits,
a sufficiently long audit can still force a factor approaching
$2^s$ in the number of memory bits.

**[Who gets to write the record?](foundations/private-addresses.md)**
Borrowed memory on a ring still looks uniform when returned.
Someone has a noisy copy to check it against. A logarithmic
note can force linear depth if the writer sees both outputs.
At fixed positive noise and correlation, seeing only the
shifted data lets the same computation run in square-root depth.

**[Why remember what nobody needs to display?](erasure/correlated-streams.md)**
A future input can account for a forgotten bit. For every
linear source an interval packing gives the exact saving.
[One nonlinear dependency](erasure/one-dependency.md)
already distinguishes adjacent from distant interactions.

**[What does it cost to change the test?](foundations/moving-tests.md)**
One hidden edge can be detected with $O(n)$ switch flips
if the reader can send $\log_2\log_2 n+O(1)$ bits.
With only $O(\log n)$ readings available, the leading
feedback requirement doubles. Without feedback the exact
deterministic movement cost is of order $n\log n$.

**[What can a short message do?](foundations/message-shape.md)**
Two searches cost exactly the same with full feedback, even
with every independent partner. Withhold two bits and their
costs approach a ratio of $20/17$. A nonlinear bit can make
it possible to visit every candidate without wasting a step.
For a single search at that budget the [sharp limiting
penalty for linear feedback](foundations/linear-penalty.md)
is a factor of $7/6$ in travel.

**[Can we choose all the tests in advance?](foundations/fixed-scores.md)**
For ordinary matching size and principal adjacency rank, a
fixed linear list recovers the graph at bounded degree. For
arbitrary scores adding over components, logarithmically
many bits can select the remaining tests after a first batch.
These query bounds allow expensive decoding.

**[Can fast computations share objects?](foundations/shared-outputs.md)**
In a local erasure model, two persistent answers with two disjoint
representations each can both run at full speed exactly when they
share at most one name. With more representations for one answer,
every proper subset of a list of requests can work even when the
full list fails.
With two disjoint pairs for every answer,
[testing up to seven answers together](foundations/seven-answers.md)
suffices to detect any failure.

**[What if joint tests lose information?](foundations/hidden-degrees.md)**
A deterministic decoder learns graphs of bounded degree from
linear adaptive queries under a general subadditivity condition.
It works with ranks of principal adjacency submatrices or matching
sizes. The individual degrees can be unknown.

**[How much does feedback buy?](foundations/cascades.md)** A count
of the different replies after each intervention can recover a
whole update rule up to a global reversal. Choosing the next test
from past answers changes the optimal query count from quartic
to linear. [Both decoders](foundations/efficient-counts.md) run in
polynomial time. In a [different search](foundations/feedback-search.md)
even a message independent of the answer can halve the exponent.

**[How quickly can information disappear?](foundations/local-erasure.md)**
A local identity rule realizes exactly the loss budgets of prefix
codes. At minimum loss a four-cycle of simultaneous histories
can force nearly twice as many ticks as the code depth.
[What happens after the deadline?](foundations/erasure-rate.md#fc56--exactly-which-readers-force-slow-erasure)
With three contacts per row a persistent display permits exponential
capacity exactly when two disjoint pairs can share a reading.
Otherwise the capacity is at most quadratic in time.

**[How many controls have to meet on one state?](foundations/coalitions.md)**
Four hidden states can hide a replacement from every four-button
experiment. Five buttons expose it. Reversing a statistical test
can lower that threshold. [Hidden resets](foundations/hidden-resets.md)
make a reliable test exponentially expensive in the number required.
A single lamp can match the best order of cost of visible flags.
[Letting the lamp direct the order](foundations/order-memory.md)
reduces the necessary states from quadratic to linear.

**[Can an incomplete list of moves reveal the registers?](foundations/noisy-registers.md)**
One deletion can break every exact split, even when the original
registers are recoverable after a fixed fraction of errors.
[How many examples?](foundations/pair-threshold.md) For scrambled
switch pairs the threshold is about 9.638 clean moves per pair.
[What an average hides](foundations/pair-noise.md) depends on
how many moves can be inspected together.

**[What survives a change of reference?](foundations/README.md#connections-to-the-rest-of-the-workspace)**
The gauge groups, class-observed walks and invisible flips give
three tests of the theory. Two random devices can pass every
comparison in isolation and [fail after one call each](foundations/class-readers.md).

**[Can we find registers without naming the switches?](foundations/deadlines.md)**
The same 16 states and the same eventual moves can give a unique
split into two registers, no parallel split or 840 equally fine
decompositions. Which actions fit together in one tick decides.

**[What makes something a part of a computation?](foundations/README.md)**
Try **Four switches** in the explorer. Adding lamps can merge and
split the registers of the smallest exact simulator. Other lamps
change only the cost of detecting a replacement. On a ring, a
[single possible future press](foundations/future.md) can turn
a two-layer return into a linear-depth task.

**[What has to come back unchanged?](what-is-returned.md)**
A machine borrows a random strip and returns it with exactly the
same distribution. A one-bit note in another room can tell the
difference. [What the note records](erasure/one-record.md) determines
whether a local reversible computation takes constant or linear time.

**[When can two computations share one resource?](GENERAL.md#when-can-two-computations-share-one-resource)**
Two reversible computations that each leave one bit behind can
[need linear space together](erasure/two-orders.md), even for the
XOR of their answers. Two lists of averages with no common requested
half can [share almost every subtraction or require two full budgets](galactic-hints/two-tables.md).

**[What kind of quantifier is expectation?](structural-complexity/expectation.md)**
Let nature learn something about the sampled algorithm before
choosing the input. For parity with one query missing, one bit of
mutual information can force certain failure. A binary message
can force only about $75\%$ for large inputs. Across many runs
the rates agree. [Computing the message](structural-complexity/rate-probes.md)
at exactly one bit per algorithm needs exponentially many tests
per algorithm. Any fixed positive excess allows a bounded number.
[The transition to exponential work](structural-complexity/rare-changes.md)
occurs precisely at exponentially small excess.

**[Do averages become cheaper if we can subtract?](galactic-hints/expectations.md)**
Producing every parity-conditioned average of an $N$-entry table
takes $\Theta(N\log N)$ nonnegative gates. The November Fourier
preprint implies a faster signed circuit. A volume bound shows
where cancellation must occur.
[One shared negative value](galactic-hints/negative-gates.md)
can reduce the required subtractions from about $N$ to one.

**[How much comes from working online?](GENERAL.md#how-much-comes-from-working-online)**
Give a reversible machine the whole input from the outset. With
a fixed read schedule and one clean final bit, the optimal number of
reads is [the number of essential bits plus a minimum vertex cover](erasure/offline-returns.md).
One leftover bit or a state-dependent choice of address can change
the answer.

**[Three-party multiplication in a nonabelian group](complexity-field-test/group-powers.md)**
Three players each hold a list of $n$ elements. Does their product
equal the identity at every position? A proof draft gives an
$\Omega(\sqrt n)$ randomized communication lower bound for every
finite nonabelian group. A matching bound for the polynomial
relaxation identifies a limitation of the method.
[Splitting one factor](complexity-field-test/split-factor.md) gives
a linear bound under a restriction on a single player's replies.

**[Which costs survive a change of machine?](complexity-field-test/README.md)**
Two total Boolean tasks have [identical tables up to local relabeling](complexity-field-test/total-cuts.md)
at every cut. With public randomness, one needs three bits or fewer
and the other needs linear space. A [bilinear family](complexity-field-test/three-blocks.md)
has a single rank parameter governing interactive communication and
reversible memory. [One extra visit](complexity-field-test/extra-visit.md)
can instead save an exponential factor on another family.

**[When can confidence be increased cheaply?](erasure/prediction-trees.md)**
Two 34-state regular monitors have identical general classification
results. At 55% success one needs quadratic width and the other
cubic. A finite game decides stability for this family by asking
which paths one rule can predict together. Even the intersection of
two stable binary languages can be unstable.

**[How much does replay cost?](erasure/mistake-refresh.md)**
On four copies at cubic width the best limiting success is $11/16$
on one run, $121/256$ for two independent programs, $7/16$ for two
uses of one program, and [$69/256$ for three uses](erasure/three-runs.md).
The two-run formula holds for all copy counts, in arbitrary order.

**[What does it cost to test a different continuation?](erasure/reuse.md)**
Ask whether five event types have all occurred. With a single sampled
reversible program, $n$ reports along one stream cost $\Theta(n)$
states. One report on each of $n$ streams costs $\Theta(n^5)$ states
per run at the same joint reliability. A [path formula](erasure/reuse-paths.md)
prices both resources. [Replaying the same random choices](erasure/shared-seed.md)
can also cost more memory than independent restarts.
[Two runs test stability](erasure/continuation-cuts.md) under every
constant number of reuses when individual answers use bounded space.

**[Can the error tolerance change the leading memory cost?](erasure/fork-products.md)**
For one 26-state language, a reversible machine reporting after every
letter needs $3\log_2 n+O(1)$ bits to be right throughout with
probability $4/5$. At success $2/3$ it needs $2\log_2 n+O(1)$.
[Exactly three quarters](erasure/fractional.md) costs
$\tfrac52\log_2 n+O(1)$ bits. The [six-state example](erasure/forks.md)
explains why earlier reports can force this extra storage.
[Combining more copies](erasure/all-jumps.md) gives every denominator
at fixed error, even on [binary inputs](erasure/no-horizon.md).
Open ER125 in the explorer to change the number of copies and target.

**[How often must a controller change its plan?](structural-complexity/repricing.md)**
Two controllers can issue the same number of instructions, yet one
needs asymptotically more capacity because its revision times were
fixed in advance. [The price of a preview](structural-complexity/preview.md)
depends on how many bits arrive before each decision.
[Combining both restrictions](structural-complexity/joint-preview.md)
shows when pooling bits can halve the required capacity.
[Below one bit per tick on average](structural-complexity/scarce-preview.md),
a possible future load forces the controller to reserve capacity even
on runs where that future never arrives.

**[Which regular languages need a history?](erasure/regular-classes.md)**
Give a finite machine the ability to undo each step given the incoming
letter. Its memory can grow from constant to logarithmic or linear.
[Two tests on the task](erasure/random-classes.md) predict which cost
survives randomization. [Counting delays](erasure/delays.md) gives
the exact leading memory for several families when every answer
must be right together. [Classify a transition table](GENERAL.md#classes-from-one-restriction-on-memory).

**[General theorems and useful definitions](GENERAL.md)** collects results
that hold across implementations. Start with trajectory entropy and lost
predecessor information, then see how restrictions on observation bound
the number of input positions any machine can use. A separate comparison
test asks what probability laws a measurement can pass to its consumer.

**Start with a choice the machine will have to make later.** Two histories can be merged if no legal future distinguishes them. Two devices can be exchanged if no allowed caller detects the difference at the chosen cost. In both questions, changing what the future is allowed to do can change the answer.

For a short introduction read [one bit at every cut](complexity-field-test/promise/timing.md), then [one spare bit](update-cost/README.md), then [one lookup between calls](structural-complexity/commitment.md). They isolate three different costs. A summary has to be maintainable. Maintaining it can require work. A caller may need to retain a choice until another input is available.

**How much memory can time replace?** In the [cosine experiment](complexity-field-test/promise/menu-entropy.md)
a run can choose among $q$ measurements and gets one noisy sign
per block. At $q^2$ blocks the best advantage has already reached
order $q/N$, but obtaining it costs about $\log_2 q$ bits of
working memory. For [a deadline of $q^\alpha$ blocks](complexity-field-test/promise/counter-deadline.md)
with $2\le\alpha<3$, the leading cost falls to $(3-\alpha)\log_2 q$
bits. Above cubic time at any fixed larger exponent it falls to
about $\log_2\log_2 q$ bits. [With three states](complexity-field-test/promise/menu-memory.md)
it takes exponentially many blocks in $q$. The menu and clock
remain readable throughout.

**What changes if the observer can wait?** For [any reversible
predictor in the one-known-bit model](erasure/hidden-histories.md)
selectable times cost logarithmically many extra bits for sustained
prediction under exact hiding. [Allowing small errors](erasure/approximate-observations.md)
changes the leading cost.
[Move the fourth observation one tick](erasure/observation-times.html)
and watch a hidden parity appear. In a separate
[feedback experiment](independent-set-search/pairing.md) one bit
kept only for the decoder saves exactly one test on an infinite family.

**Can noisy evidence locate a certificate better than perfect samples?**
[The search experiment](structural-complexity/noisy-shortlists.md)
separates getting no help from getting a few perfect signs.
[A posterior calculation](structural-complexity/posterior-lists.md)
shows how to reuse the signs if the search fails. It rules out
a class of proposed examples even for correlated inputs.
Even [shared probes and adaptive feedback](structural-complexity/shared-verification.md)
require at least logarithmically many extra replies to realize
the full limiting price with a linear menu.

**Can more repetitions replace more kinds of measurements?**
In [a bank of random sign probes](complexity-field-test/promise/linear-bank.md)
any $3N/2$ of the $4N$ exact means determine the answer. With
only $o(N)$ probes available in one run, even unlimited memory
and arbitrarily many observations cannot guarantee a constant
advantage. Two independent calculations count [external reads
needed to check a noisy prediction](structural-complexity/sparse-certificates.md)
and [plans needed to approximate standalone search costs](structural-complexity/library-loss.md).

**What must the machine carry from one step to the next?** Imagine
unlimited workspace except at one instant per block, just after the
machine sees an address. [TM17–19](complexity-field-test/promise/seed-repetition.md)
show how that instant still limits the use of weak evidence across
many blocks. Two complementary experiments separate [the storage
for an input from the length of a request](structural-complexity/compact-rows.md)
and price [using one noisy observation per device](structural-complexity/hamming-tests.md)
with a zero-error output requirement.

**How much is a choice worth after a lookup?** Two devices can
tie on every task about a hidden label. Add one independent table
and replacing the first device can multiply the cost by the
[number of labels, up to constants](structural-complexity/choice-budget.md).
This holds even with one-bit replies. Two independent experiments
price [a reusable random seed](complexity-field-test/promise/seed-fourier.md)
and [the arrival time of an instruction](independent-set-search/wide.md).
In the latter, moving a bit earlier saves 64 tests at depth 10,000
while a complete archive saves none.

**What does a second look reveal?** [Try a three-bit register](erasure/two-times.html).
The input can be stored in a correlation between the past and
the present. [ER84–85](erasure/two-times.md) find exactly when
a response is possible if an observer sees several bits before
an update and just one after. For a single observation,
[ER77–80](erasure/integer-vectors.md) prove that hiding any
fixed number of bits from two upward gives the same optimal
prediction exponent, even with unlimited width.

**What can the next user detect?** [Almost returning a register](erasure/return-error.md)
gives a sharp tradeoff between changing its contents and changing
its distribution. [Explore the width threshold](erasure/return-width.html).
If [every set of bits missing two coordinates](erasure/local-marginals.md)
must stay uniform, even unlimited width gives bias at most of
order $n^{-2/3}$ for predicting the latest bit.

**Can a bit help even if it stays perfectly random?** [Three reversible
updates](erasure/one-clean-bit.md#a-three-tick-experiment) raise the
success probability from $2/3$ to $3/4$. It matters whether a
future reader can compare the register to its original contents.

**When is a continuation a test?** [A four-bank example](structural-complexity/continuations.md)
distinguishes knowing a future path from committing to a plan
for all paths. With one permitted repeat even checking every
pair of histories can miss the obstruction to sharing a state.
[DT100–102](structural-complexity/path-witnesses.md) find a
sharp change on a single fixed future path when each history
has used two banks instead of one.
With just one prior use per history, [DT103–106](structural-complexity/threshold-witnesses.md)
show that $p$ possible paths can require $2^p$ histories to
witness a conflict.

**What does one extra read change?** [DT91](structural-complexity/last-level.md)
removes the clock from the leading memory bound. [DT92–94](structural-complexity/one-repeat.md)
show that with only two replicas, a single repeat suffices for
PSPACE-complete feasibility on a compact request graph.
On explicit trees [DT99](structural-complexity/path-budgets.md)
gives an algorithm whose polynomial exponent is independent of
the number of leaves.

**What must a controller remember?** [DT90](structural-complexity/bank-memory.md)
finds a linear memory cost for obeying capacity limits even after
the earlier data have ceased to affect the output. Read alongside
[the assignment problem](structural-complexity/bank-games.md)
and [what entropy measurements identify](structural-complexity/entropy-menus.md).

**What composes?** [The resource guide](RESOURCES.md)
compares what a machine spends, which actions it can take and
what a caller can gain from them. [DT78](structural-complexity/many-devices.md)
transfers polynomial search bounds on individual devices to a
unique answer using any number of them. [DT79](structural-complexity/branch-search.md)
isolates the price of late replies. [DT162](structural-complexity/omitted-column.md)
shows why that price affects even a single required result.
[DT80 and DT82](structural-complexity/prices.md)
compare every fixed price list with simultaneous capacity limits.

**Other experiments.** [Two instruction bits](independent-set-search/stages.md)
give different search costs even with the same total number of available
tests across branches. [Explore all 101 schedules](independent-set-search/stages.html).
[Path-by-path agreement](structural-complexity/path-tests.md) bypasses
the hidden matching obstruction for several classes of outputs.

## How the results fit together

| Starting observation | Change one rule | Consequence in the notes |
|---|---|---|
| [Distinct remaining functions count the states](what-crosses-the-cut/architecture.tex) | Allow only some suffixes | [TM1](complexity-field-test/promise/timing.md) gives one bit at each isolated cut and linear memory in one pass. |
| The residual determines the next residual | Charge for the update, or require it to be reversible | [RU1–4](update-cost/README.md) price the gates saved by slack. [ER1](erasure/README.md#counting-copies) counts extra copies needed to recover predecessors. |
| [Counting states](what-crosses-the-cut/degree.tex) and evaluating an input are different tasks | Describe a Boolean polynomial succinctly | At a specified cut, degree two admits linear algebra. At degree three the draft reduces projected model counting to exact width. |
| [A caller reports a full path](structural-complexity/calls.md) | Forget all branch times except the worst | [DT42](structural-complexity/forgetting.md) takes optimum $T$ to at most $T(T+1)/2$. The polynomial closure statement needs its budget assumptions. |
| [A caller can interleave probes](structural-complexity/online.md) | Keep only costs of standalone tasks | [The replacement table](structural-complexity/README.md#which-standalone-tests-suffice) separates functions, relations, address length and helper promises. |
| A bit can be observed more than once | Change who retains a random choice or a previous reply | [TM2–3](complexity-field-test/promise/private.md), [ES5–9](equilibrium-storage/addresses.md) and [IS1–2](independent-set-search/feedback.md) separate shared randomness, private state, feedback and recall. |

One comparison links all three questions about information, timing and reversibility. [A single reversible bit](erasure/small-width.md) can predict the current input bit at any requested tick with optimal success $1/2+1/(2n)$ over $n$ ticks. A one-bit encoding made after seeing the whole word can achieve $1/2+\Theta(1/\sqrt n)$ for any requested position. Both models get free shared randomness.

[ER52](erasure/threshold.md) measures the additional reversible memory required as success approaches chance. [DT69](structural-complexity/patches.md) and [DT70](structural-complexity/graph-helper.md) study the opposite resource tradeoff. A caller can sometimes work with hidden information it could never recover in full. For example, a connected graph of parity probes leaves every individual vertex bit undetermined.

At the transition, [integer wagers](erasure/wagers.md) give an exact finite optimization for reversible memory. [The limit](erasure/scaling.md) exists with [explicit bounds](erasure/unit-starts.md). On the composition side, [DT71](structural-complexity/affine-helper.md) removes the sparsity assumption for all affine helper promises.

[Two rational surfaces](erasure/curve-certificate.md) narrow the scaled bias at $a=1$ to a band of width 0.001226. [The finite correction](erasure/long-horizon.md) holds even for arbitrarily long horizons. [A stopped walk](erasure/terminal.md) gives the limit of that correction and proves $F(a)=a-\kappa a^3+O(a^5)$. [DT72](structural-complexity/relational-helper.md) extends transfer to unknown orders and partitions with missing comparisons.

These are conceptual connections. The [index](RESULTS.md) gives the actual recorded prerequisites. In particular an exponential change in **peak gates per update** says little about total time on a long stream. A bound on **probes** allows free computation between probes unless the note explicitly charges it.

## Project directory

Seven projects have two-letter codes that link their results to the research register through the index. The other nine projects keep their results and checks in their own directories. Each row gives an entry point and a comparison to read alongside it.

| Project | Question and main result | Read alongside |
|---|---|---|
| [Computational parts](foundations/README.md) | FC · Which computations can be distinguished, split or replaced? | [Physical computation](physical-computation.md) |
| [Complexity generators](complexity-generators/NOTES.md) | What produces a cost? A synthesis distinguishing naming, visiting and combining possibilities. | [Comparison profiles](comparison-profiles/comparison-profiles.tex) |
| [Comparison profiles](comparison-profiles/comparison-profiles.tex) | Which factors of independent gap searches can be recovered from weighted depth costs? | [All-prior depth measurements](structural-complexity/calls.md#dt5--when-all-priors-really-do-suffice) |
| [Structural complexity](structural-complexity/README.md) | DT · What distinguishes devices inside a caller? Deadlines, online simulation and polynomial replacement. | [Composition literature](LITERATURE.md#composition) |
| [What crosses the cut](what-crosses-the-cut/README.md) | How many states are necessary, and how hard is it to find that number? | [Counting and representation](LITERATURE.md#counting-and-representation) |
| [Return budgets](complexity-return-budgets/return-budgets.tex) | Which histories can the remaining input still repair? Irreparable histories can merge. | [Finite horizons](LITERATURE.md#streams-and-promises) |
| [Field test](complexity-field-test/README.md) | TM · Total inputs across machine models, compatible memory schedules, promises and sealed forecasts. | [Repetition with private coins](complexity-field-test/promise/ordered.md) |
| [Princeton algorithm sample](princeton-algorithm-sample/eight.tex) | What state does familiar code keep beyond what its future outputs require? | [Residual states](what-crosses-the-cut/architecture.tex) |
| [Update cost](update-cost/README.md) | RU · How many gates or table reads can a spare persistent bit save? | [Short streams](update-cost/short.md) |
| [Erasure](erasure/README.md) | ER · What survives injectivity, bounded mergers or noisy readout? | [Reversibility and noise](LITERATURE.md#reversibility-and-noise) |
| [Independent-set search](independent-set-search/NOTES.md) | IS · What is the price of delayed questions when only independent sets are legal tests? | [One bit of feedback](independent-set-search/one-bit.md) |
| [Equilibrium storage](equilibrium-storage/README.md) | ES · Which queries can a game realize, and what does independent noise cost? | [Group testing](LITERATURE.md#group-testing-and-feedback) |
| [Algorithm first](algorithm-first/README.md) | Which exchanges can copy, which normalizations compute, and what does a projection sweep reveal? | [Algorithms and dynamics](LITERATURE.md#algorithms-and-dynamics) |
| [Auction relaxation gaps](auction-relaxation-gaps/NOTES.md) | Equal matching-cost histograms can have different relaxation exponents. Which connectivity information is missing? | [Alternating projections](algorithm-first/off-contract/kaczmarz.md) |
| [Queueing and scheduling](queueing-scheduling/NOTES.md) | When can a causal policy realize a capacity bound with pauses or persistent memory? | [Scheduling evidence](LITERATURE.md#scheduling) |
| [Galactic hints](galactic-hints/SURVEY.md) | Which information-routing bounds survive changes in the model? Includes conditional transfers and finite certificates. | [The superseded seven-cycle target](LITERATURE.md#tensor-prices) |

[Physical computation](physical-computation.md) treats effective simulation, universality and efficiency separately. [Five selected results](TOP5.md) is an earlier cross-section. [The review](REVIEW.md) records longer arguments for and against research priorities.

## Use and maintain the map

- [Results](RESULTS.md) links each registered claim to its note, its prerequisites, direct follow-ups and available checks. **Proof** means a written argument. **Exact** means a finite result. Neither label establishes novelty or independent verification.
- [Literature](LITERATURE.md) distinguishes consequences of prior work, comparable theorems in other models and outstanding checks. It is a dated comparison.
- The [register](../research/README.md#work-register) is the editable source for the seven tracks. After changing it or the project table, run `.venv/bin/python -B complexity/index_results.py --write` from the repository root. Use `--check` to detect drift. Use `--html /tmp/complexity.html` to build a searchable local explorer with prerequisite and follow-up views.
- To refresh the GitHub download, stage the source changes first, run `.venv/bin/python -B complexity/index_results.py --bundle` and stage `complexity/explorer.zip`. The bundle uses the Git index, including its version of the generator. The local `--html` command includes working files and is for private previews.
- To replay one result and its prerequisites use `.venv/bin/python -B research/track.py --check DT68`, substituting the desired ID. A check can be shared by a group of notes. For unregistered projects see the scripts in their folders and the [workspace checks](../check.sh).
