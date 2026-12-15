# Which resources compose?

[Project map](README.md) · [Open questions](FRONTIERS.md) · [Result register](RESULTS.md) · [Origins of the class question](structural-complexity/composition.md)

[General theorems](GENERAL.md) gives definitions, quantified statements
and scope limits across the experiments in this guide.

[The four-switch experiment](foundations/README.md#an-experiment-with-four-switches)
separates the number of predictive states, their decomposition and
the cost of observing change. Each matters for a different use.

## Which choices have to fit together?

| What is fixed | What a separate optimum forgets |
|---|---|
| [An entropy budget](erasure/spending-loss.md) | Two individually optimal encodings can spend the same allowed loss on different parts of the stream. The second width can rise from two states to arbitrarily many. |
| [Twice that budget](erasure/advance-answers.md) | With $s$ bits between memory limits, the next state can need the information for all $2^s$ possible words even after the actual word is known. |
| [Every standalone search cost exactly](structural-complexity/exact-depths.md) | A caller can use many cheap misses and just one expensive success. The sharp exponent for simultaneous replacement is three. |
| [Up to $q$ distinct deadlines per deterministic test](structural-complexity/hidden-rows.md) | The sharp exponent $2+1/q$ persists even with private coins for the caller. [Random retries](structural-complexity/random-omissions.md) work on a different family. |
| [A fixed address schedule](erasure/visit-counts.md) | Adaptive reads save half a pass on a pair of tasks even when each bit plays both a mandatory and a conditional role. |
| [Two Shannon optima at every prior](structural-complexity/balanced-cells.md) | With $m$-bit addresses and error $C/m^2$, the right choice of depths ensures bounded randomized cost for every probe when inputs are their own labels. |
| [The parity of repeated operations](structural-complexity/long-computations.md) | On independent slots with no private rows, this one family already measures the worst limiting rate for arbitrary adaptive callers. The price per operation under a hard cap is its zero-error expected cost. |
| [Zero excess](erasure/compatible-cuts.md) | Histories that can share one state may require distinct encodings on later branches. Two extra letters available only to the auditor already allow a square gap. |
| [The size of a record](foundations/private-addresses.md) | A writer who can combine two outputs can identify a changed position where a writer seeing one output cannot. The reviewer eventually sees the same returned strip in either case. |
| [A fixed number of hidden states](foundations/folding.md) | Selecting the order of later calls lets many possible starting states reach the same place. A fixed order preserving equilibrium cannot concentrate them this way. |

## Can one resource summary serve all partners?

In the [three-contact erasure model](foundations/shared-outputs.md),
give one answer two disjoint possible internal pairs. On its
own it supports order $3^{T/3}$ inputs at deadline $T$. Try
another such answer on the same fixed apparatus.

| Shared names | What the two fibers can do together |
|---|---|
| Zero or one | Both can have full speed. |
| Two, three or four | At least one is limited to order $T^2$ inputs or fewer. |

Thus knowing **which four names** suffices for every comparison
with one partner. Compatibility tests can also recover those names.
The support law alone cannot certify larger groups. Three requested
cycles can impose contradictory equations around a triangle.
When one answer can use many pairs, obstructions can require
arbitrarily many requests to be visible.
[With two disjoint pairs per answer](foundations/seven-answers.md)
seven answers per test suffice. A compatible connected
component has at most six answers.

In [graph reconstruction](foundations/hidden-degrees.md) a different
kind of sharing is at issue. A single test may combine many readings,
and interference can reduce the score. The instrument can certify
when every smaller test on the same two groups will add correctly.
The proof uses this permission to apply ordinary subset-sum
decoding to a measurement that can be subadditive elsewhere.
If planning time is free, [one short message](foundations/fixed-scores.md)
suffices to choose all the remaining queries. For every fixed
$\eta>0$ they can number just $O(n^\eta)$ after a linear
first batch. Ordinary matching size and adjacency rank
already suffice with a fixed linear list.

## Three prices for the same decision

In [the four-name experiment](foundations/moving-tests.md)
there are two possible answers. We can count how often the
reader looks, how many switches the controller flips and how
many bits the reader sends to direct the next flips. The three entries of each row below are simultaneously
attainable. The feedback lower bounds hold for every exact
deterministic protocol at those budgets.

| Movement | Readings | Required feedback up to $O(1)$ bits |
|---|---|---:|
| $O(n\log n)$ | $O(\log n)$ | 0 |
| $O(n)$ | $O(n)$ | $\log_2\log_2 n$ |
| $O(n)$ | $O(\log n)$ | $2\log_2\log_2 n$ |

The first row uses a fixed family of colorings and reads
all color unions. The second reads every step of two sweeps.
The third reads at block boundaries and spends extra feedback
on identifying where a second pass must distinguish names.

## What must the next operation know?

In [a search by button presses](foundations/feedback-search.md)
a message says which positions are still possible. It is independent
of the bit we want. Its value comes from the cost of following
a route through those positions. If the possible positions are
a binary affine space, list the weights of a lightest independent
basis in increasing order. For two registers with a single joint
target, **merge the lists**.

[With partial feedback](foundations/message-shape.md) even
the entire list can miss a constant factor. A message must
group candidates in a way the walk can traverse cheaply.
A parity and a majority can leave exactly the same number
of candidates while only the majority admits a path visiting
one new candidate at each step.
[The largest additive travel penalty](foundations/linear-penalty.md)
for restricting a message to parities is $(2^t-1-t)(m-1)$
with $t$ bits withheld and $m$ targets per syndrome, allowing
the number of buttons to vary.

| Weights of independent directions | Candidates | Total travel | With a weight-two partner |
|---|---:|---:|---:|
| 1, 4 | 4 | 6 | 12 |
| 2, 2 | 4 | 6 | 14 |

Testing every one-direction partner recovers the list. These
times start at a freely chosen candidate. Actual detection from
a hidden start has an extra cost bounded linearly in the number
of buttons.

In [the observer experiment](foundations/cascades.md) each
intervention returns just a count. All the counts together leave
at most two possible dynamics. **Which counts to ask for** costs
order $n$ tests with feedback and order $n^4$ without it. Resolving
the last ambiguity requires permission to omit an observer while
keeping its name among the objects observed. The [efficient
decoder](foundations/efficient-counts.md) uses the same counts
to work out which simultaneous measurements can be added safely.

A [local model of erasure](foundations/local-erasure.md) makes
another distinction. The amount lost on every input determines
a prefix code budget. The schedule must also respect that several
possible histories use the same rows of the apparatus. With $q^h$
inputs, the optimal cost is $h$ lost observations and the optimal
time at that cost is $2h-2$ ticks for $h\ge2$.

With at most three contacts per row and enough objects, the
[erasure capacity](foundations/erasure-rate.md) depends on
what the caller can check **after the deadline**. Here $T$
is time and all inputs must reach one common pair at time $T$.

| Future obligation | Maximum number of inputs |
|---|---:|
| Stop at the deadline | $\Theta(3^{T/3})$ |
| Preserve the exact pair forever | $\Theta((T+1)^2)$ |
| Preserve a reading that equates some two disjoint pairs | $\Theta(3^{T/3})$ |
| Preserve any other reading forever | $\Theta((T+1)^2)$ |

The fast implementation can terminate in a two-cycle. The
reader criterion is also necessary, even allowing arbitrarily
long periods. With a fourth contact a fixed pair already suffices
for full speed.

## How much common history do the controls need?

Give the tester every subset of up to $k-1$ buttons, with arbitrary
time, memory and readings on each subset. There are [machines on
which that buys no evidence at all](foundations/coalitions.md#fc26--which-sets-can-detect-a-change).
On one state shared by all $k$, a single pass can suffice.

The set of useful collections contains more information than its
minimum size. To combine two laboratories with shared access, take
the **union of their available controls** and test membership in
that family. Any upward-closed family excluding the empty set is
possible. Two laboratories of equal size and equal individual
power may therefore have different value to the same partner.
With independent new preparations at the boundary their records
can instead be simulated by separate experiments. This is why
the [duration of the shared history](foundations/coalitions.md#fc27--how-much-of-a-long-test-survives-random-erasure)
is itself a resource.

What is it worth to be told when that history was lost?
[FC30](foundations/hidden-resets.md) minimizes the cost to reach
constant advantage over devices requiring $k$ buttons. At fixed
survival $p$, it costs order $p^{-k}$ even with a reset flag.
A single lamp can achieve that order without the flag and while
paying for fresh starts. [FC33](foundations/hidden-resets.md#fc33--how-much-hidden-memory-does-the-test-need)
uses quadratically many states. With only linearly many
states [FC80](foundations/order-memory.md) gives order
$(k/L)p^{-k}$ work for $1\le L\le k$ available orders.
It counts the words a controller could follow on one
attempt, including prefixes that end in an early restart.

## What can an observer keep from several examples?

Take the [hidden switches](foundations/noisy-registers.md). The
same clean source has three costs, depending on what the observer
can do with it.

| Resource | Result for $r$ hidden pairs |
|---|---|
| Independent moves available jointly, unlimited decoding time | [FC34](foundations/pair-threshold.md) needs $4r/\log_2(4/3)+O(1)$ at fixed success. |
| Independent moves, polynomial decoding time | [FC23](foundations/noisy-registers.md#fc23--polynomial-time-with-clean-samples) uses $O(r^2)$ by solving for equations satisfied by every sample. The optimum is open. |
| Approximate expectation of any bounded function on at most $r/2$ moves | [FC36](foundations/pair-noise.md#fc36--averages-can-hide-the-entire-split) needs exponentially many queries even at inverse polynomial tolerance and with unlimited computation. |

Exact sample rows allow the observer to intersect equations
across the whole file. Aggregate replies to separate queries need
only be accurate to the stipulated tolerance. That contract can
conceal every trace of the particular wiring. A different change,
[flipping one known bit](foundations/pair-noise.md#fc35--a-single-unreliable-bit)
independently on each row, already embeds a noisy parity problem.

## What does returning a resource mean?

[The notebook experiment](what-is-returned.md) asks what a
computation must leave intact in the world around it. To combine
two return conditions on the same borrowed strip, intersect the
allowed pairs of initial and final configurations. To use the strip
twice, compose the allowed transformations at their common boundary.
A condition on the final state need only hold when the strip is due.

[ER171–174](erasure/one-record.md) compare these operations for
reversible gates on a ring. Any fixed number of parity records
allows a fast shift. Two independent, individually easy nonlinear
records on disjoint bits can together block it. Even a list of all
short local changes that preserve a record misses a way to move the
whole strip.

## Which resources have we actually separated?

Consider a single bit available at the end of a first batch of
experiments. A decoder can use it to distinguish two cases. A
controller can use it to choose between two different experiments.
A simulator might need to retain it simply to answer consistently
if the caller comes back. How we price the bit depends on who can
use it, at what time, and what they can do with it.

The [feedback and recall experiment](independent-set-search/feedback.md)
puts the first two uses on the **same task**. Identify a hidden
vertex by asking whether it belongs to an independent set. If
fully adaptive search takes $d$ tests, put $T=d(d+1)/2$.
In the worst case over these graphs, two batches with unlimited
recall but no feedback still cost $T$. One bit choosing the next
batch, with no separate record for the decoder, brings that down
to $T/2+O(d)$. Remembering more at the end cannot buy back the
opportunity to choose a question earlier.

Three different kinds of claims occur below.

* **Budgets** count what a computation uses, such as peak bits,
  gates per update, probes on each bank or time until an answer.
* **Permissions** specify which operations are available. A useful
  way to price a permission is to remove it and prove how much of
  a named budget is then necessary to do the same job.
* **Measurements** describe what a caller can actually obtain.
  A vector of deadlines or a curve of advantages at different
  caller budgets can contain information lost by a single optimum.

These are distinctions supported by local proof drafts. The
categories overlap. A separation in one model does not establish
an independent primitive of computation or historical priority.
See the [literature comparisons](LITERATURE.md) for related work.

## What must two computations agree on?

[Three joint costs](GENERAL.md#when-can-two-computations-share-one-resource)
compare the order in which bits can be accessed and the partitions
used for averaging. A joint budget can equal one standalone cost,
equal the sum, or exceed the sum by a growing factor. In the last
example both algorithms compete for one allowance of input reads.
Giving each its own pass removes that conflict.

## What a single number leaves out

| What changes | What we hold fixed | What the comparison shows |
|---|---|---|
| **Information about the sampled algorithm** | Parity of $n$ bits, at most $n-1$ adaptive queries | [DT151–154](structural-complexity/expectation.md) force certain failure with one bit of mutual information. A fixed-length message requires $\lceil\log_2(n+1)\rceil$ bits for the same guarantee on one run. |
| **Work to compute a message** | Algorithms missing one query on parity, with access only to their answers | [DT155–157](structural-complexity/rate-probes.md) separate exponential probes at the optimal rate from bounded probes with any constant excess. [DT158–160](structural-complexity/rare-changes.md) identify the exponential threshold. |
| **Subtraction** | All parity-conditioned means of an $N$-entry real table | [RU17–18](galactic-hints/expectations.md) need $\Theta(N\log N)$ nonnegative gates. The unrestricted reduction gives a conditional speedup via the recent Fourier preprint. |
| **Permission to store a negative value** | Same conditional averages, exact arithmetic, unrestricted scaling and asymptotically faster circuits | [RU20–22](galactic-hints/negative-gates.md) need about $N$ subtractions with nonnegative intermediates. One negative value permits a single subtraction. The speedup assumes the Fourier preprint. |
| **Reading the past again** | Total Boolean input available from the start, one answer, exact reversible updates | [ER158–162](erasure/offline-returns.md) turn clean fixed schedules into a vertex cover problem. One bit of terminal garbage can save $n-1$ input reads. |
| **Which local operations an interaction requires** | Three parties, fixed group and public randomness | [TM58–60](complexity-field-test/split-factor.md) force simultaneous complexity in all three local predicates of a cheap transcript. |
| **Compatibility of summaries** | Total functions, every table from a fixed number of cuts identical up to local permutations | [TM44](complexity-field-test/total-cuts.md) separates three bits from linear memory. [TM46](complexity-field-test/total-cuts.md#tm46--what-survives-when-overwriting-is-allowed) prices erasure in a prescribed schedule. |
| **Returning to an earlier input** | Three blocks, cheap isolated cuts and worst-case bounded error | [TM49](complexity-field-test/three-blocks.md) divides a rank cost across visits. [TM53](complexity-field-test/extra-visit.md) drops from linear to logarithmic bits in the number of addresses in one extra visit. |
| **When memory is available** | The best message at every isolated cut is one bit | On promised streams a single evolving state can need linear memory. [TM1](complexity-field-test/promise/timing.md) realizes arbitrary nontrivial monotone requirements on the times of extra memory. |
| **Work to maintain a representation** | The information that determines the remaining answer | On long streams, one extra bit computed from the minimal state can reduce peak update size from $\Theta(2^s/s)$ to $O(s)$ gates. A different bit can [defer work](update-cost/README.md) and reduce $\Theta(2^s)$ to three gates. Neither comparison measures total runtime. |
| **Forgetting and restoration** | The same latest-bit question | Ordinary exact storage takes two states. [Reversible updates](erasure/README.md#counting-copies) require $2^n$ states after $n$ inputs. With error allowed, [returning an actual label](erasure/one-clean-bit.md) costs more than preserving its distribution. |
| **Guessing the previous state** | Exact regular monitoring with a free clock | [ER100](erasure/regular-classes.md#er100--a-second-meaning-for-the-degree) equates the minimum worst-case number of mistakes at constant width with the polynomial degree of reversible width. |
| **Which answers must be right together** | One pass, reversible updates, free random program | [ER106](erasure/random-classes.md#er106--counting-visible-changes-instead-of-transitions) gives every simultaneous coefficient from one to the exact degree on tasks with constant memory for an individual answer. [ER120](erasure/fork-products.md) gives unbounded additive differences between coefficients at two fixed error tolerances. [ER125](erasure/all-jumps.md) gives every reduced denominator at fixed error. [ER131–133](erasure/no-horizon.md) remove the deadline and bound the public seed length. |
| **Branching versus repeated observation** | Same number of reports and one sampled program | [ER137](erasure/reuse-paths.md) prices visible advances by total observations and silent advances by the number of restarts, up to saturation. [ER141](erasure/shared-seed.md) separates shared and independent choices. |
| **Which paths one prediction rule covers together** | Two 34-state languages with the same exact degree, delay and group heights, and worst mistake count | [ER153](erasure/prediction-trees.md) finds different amplification costs by a fractional cover. [ER147](erasure/mistake-refresh.md) computes the exact loss of replay against independent programs on fork products. |
| **How the register adds** | Comparable register cardinality and inverse-cardinality error on every nonempty subset | [ER139](erasure/seed-algebra.md) needs more random index bits with XOR than with a prime modulus when the register grows polynomially with the stream length. |
| **Access to a past random choice** | The same $2^m$ agreeing inner-product blocks, error at most $1/3$ | A freely replayable random program permits constant memory. [Fresh private coins](complexity-field-test/promise/private.md#the-cost-of-replaying-randomness) require at least $\lceil m/2\rceil$ retained bits. |
| **Size of a replayable seed** | $N=2^m$ agreeing address lookups, constant width and error at most $1/3$ | [TM18](complexity-field-test/promise/seed-repetition.md) needs $m+\log_2 m+O(1)$ public bits even with free workspace between address checkpoints. With no false positives, [TM13](complexity-field-test/promise/seed-lists.md) buys back the extra term with order $m$ states or exponentially many blocks in $N$. |
| **Which measurements a run can select** | Unlimited memory, arbitrary repetition, one sign per table | In [TM23–24](complexity-field-test/promise/linear-bank.md) any $3N/2$ exact means identify the answer, yet a run needs access to order $N$ probes for constant advantage. The bound is specific to this measurement interface. |
| **What a measurement can pass on** | Any finite menu of fresh stochastic measurements and a $k$-valued outgoing message | [TM42–43](complexity-field-test/promise/measurement-kernels.md) characterize substitution by the set of possible next-state laws. Equality at every small width can miss a large gap at wider boundaries. |
| **Memory for combining measurements** | Read-only menu of $q$ angles, a public clock, one sign per table, advantage of order $q/N$ | At $q^\alpha$ blocks [TM38](complexity-field-test/promise/counter-deadline.md) needs $(3-\alpha)\log_2 q+O_\alpha(1)$ bits for $2\le\alpha<3$. At exactly cubic time $O(\sqrt{\log q})$ bits suffice. |
| **Feedback and recall** | The earlier experiment and the number of bits sent | A message for choosing the next tests and a message only for the decoder have different values. [One archived bit](independent-set-search/pairing.md) can save exactly one test near the optimum width. Even two [instruction schedules with equal total capacity](independent-set-search/stages.md) can differ by a linear number of tests. |
| **When each answer arrives** | Every standalone search optimum | With fresh calls and the path reported, [DT79](structural-complexity/branch-search.md) lets the loop cost grow from $T$ to $T(T+1)/2$. The caller needs deadlines achievable together. |
| **When a choice becomes binding** | Every standalone search optimum on the device label | A caller can learn a row, consult an independent table and then choose a column on that same row. Losing that ability costs [three probes versus $N$](structural-complexity/commitment.md#one-small-conversation) in the weighted model. |
| **Length of a request** | Linear substitution loss in the label count, binary replies | [DT118–120](structural-complexity/compact-rows.md) compress private storage and the helper while proving that a library of independent plans still needs exponentially long addresses. [DT128](structural-complexity/library-loss.md) shows that even constant-factor agreement demands long addresses here. A [fixed clock](structural-complexity/compact-rows.md#dt121--which-standalone-programs-require-that-library) changes the comparison. |
| **Consistency across interruptions** | The visible answer and the allowed client tasks | For deterministic substitution, replies must remain consistent with one possible underlying input along a run. [DT10](structural-complexity/online.md) prices the maximum temporary excess in probes. [DT19](structural-complexity/private-coins.md) needs one law explaining all experiments under private randomness and worst expected cost. |
| **Load placement and revision** | Optimal costs for every caller at every fixed linear price | [DT80–82](structural-complexity/prices.md) permit a factor $d$ gap in peak load on $d$ banks. Letting the controller revisit placement at each read changes the bound under the per-probe assumptions below. |
| **Opportunities to revise** | Same number of price postings, same knowledge of the past | [DT139](structural-complexity/repricing.md#dt139--fixed-timetables-and-feedback-from-past-loads) separates predetermined revision times from those chosen in response to load. |
| **Preview of a request** | One price decision per tick, arbitrary encodings | [DT143](structural-complexity/preview.md) gives the same leading peak for $B$ bits per tick and $d+B$ total bits with prefix-free signaling. [DT147](structural-complexity/joint-preview.md) separates them by up to a factor two when revisions are scarce. [DT148](structural-complexity/scarce-preview.md) gives a square-root cost for missing bits at $d/k\sim\log_2 d$. |
| **Memory of remaining permissions** | The remaining answer no longer depends on $r$ earlier bits | [DT90–91](structural-complexity/bank-memory.md) can still require all $r$ bits to avoid a second use of a bank. Allowing repeats gives a covering-code tradeoff. |
| **Which correlations may change** | One bit of initial entropy deficit and the same global prediction task | [ER63](erasure/one-clean-bit.md) through [ER85](erasure/two-times.md) distinguish an identity check, a marginal check, a snapshot and a comparison across time. A single extra look can force an update to ignore the input. |
| **When an observer can look** | Fixed read counts and one-known-bit reversible prediction | [ER91–94](erasure/hidden-histories.md) force logarithmic extra space for arbitrary predictors when reads may be spaced out. With [fixed observational error](erasure/approximate-observations.md) the leading penalty disappears. |
| **How much the trajectory changes** | Independent fair letters, arbitrary finite updates | [ER94](erasure/hidden-histories.md#er94--a-resource-inequality-for-arbitrary-state-updates) bounds total prediction bias using trajectory entropy and predecessor information lost, even for irreversible updates. |
| **Budget to use an advantage** | Both devices answer in at most three probes and the exact replacement price stays $1/8$ | [DT26–27](structural-complexity/accessibility.md) need an exponentially expensive surrounding task to expose the full price. A fixed fraction arbitrarily close to it costs a bounded amount as the devices grow. |
| **Sharing the cost of a check** | Independent devices and zero error | [DT29](structural-complexity/shared-budget.md) lets one certificate waive work across many devices. [DT110](structural-complexity/pooled-access.md) gets within one probe of the full price with a single audit after all lookups. [DT117](structural-complexity/hamming-tests.md) gives the sharp limiting price per copy $\min(\rho,1)/8$ at budget $\rho k$ with any superlinear external menu. |
| **Number of external probes versus reads** | A noisy prediction on $k$ uniform signs, zero-error verification with sublinear extra work | With $m$ available external binary probes and $1\ll\log_2(m/k)\ll k$, [DT124–125](structural-complexity/sparse-certificates.md) need and attain $(1+o(1))k/\log_2(m/k)$ external reads in expectation. |
| **Cost of finding a certificate** | First noisy signs available, arbitrary prior, linear number of external probes | [DT132–134](structural-complexity/posterior-lists.md) reuse observations on failure. [DT135–137](structural-complexity/shared-verification.md) force at least logarithmically many extra replies at full price even when checks share probes and use feedback. |

Two more operations often disappear into the machine model.
[Reusable copying](algorithm-first/swap/mixed.md) can become
possible by combining two comparison rules, each individually
unable to copy. [Finding the minimum state count](what-crosses-the-cut/degree.tex)
can itself be difficult. At a specified cut of a succinct cubic
polynomial, this is a projected counting problem even though
evaluating the given function is easy.

## What should compose?

Take the [row experiment](structural-complexity/commitment.md).
One device has a fixed hidden row. Another fixes a possibly
different row for each plan submitted to it. Each board has at most one marked
square. A plan can specify tests for every row. On a standalone task the caller can prepare
the plan in advance. Add an independent table telling the caller
which column matters on each row. The caller must name any row
whose indicated square is unmarked. The first device
lets the caller learn a row, look up the column, and return.
If it hits the mark, every other row works. With the
second, changing the plan can change the row. All the rows were
fixed before the computation began.

[DT111–113](structural-complexity/choice-budget.md) change the
board so that the same label can appear on many rows. This reaches
the largest possible order of loss, linear in the number of labels.
For an example of the exchange rate, put 128 candidates on each
row and use a unit lookup. One fixed list costs 128 probes.
Eight independently selectable lists cost 18. The fully flexible
device costs three. Every standalone search optimum agrees. Even
the same number of lists at every price can give different costs
if the reachable tests overlap differently.

This gives a practical test for a proposed resource measurement.
**If two components tie by that measurement, can any allowed
continuation still tell them apart through its cost?** The
answer depends on which callers are allowed, how they share
state and whether we ask for equality, an additive bound or
preservation of polynomial cost.

There is a second distinction here. A computation uses only a few
of the requests the machine offers. The [independent plans](structural-complexity/compact-rows.md#dt120--why-pruning-the-plans-cannot-finish-the-job)
have an enormous library because **different standalone tasks force
different first plans**. Even allowing a solver to combine the
surviving plans adaptively cannot repair a missing first plan.
This expense is invisible if we count just the stored input or
the number of positions read on a run. The [approximation bound](structural-complexity/library-loss.md)
also exposes the order of the choices. Given any fixed polynomial
clock one can prepare a library that handles the programs it admits.
Given any one library with polynomial-length addresses, a task
with a larger polynomial description can force a loss of order
at least $q/\log q$ in this architecture.

The research question I would prioritize is how much one
permission can substitute for another **on the same task**.
For example, give the controller one bit it can keep and vary
the last moment when it can still change a future probe. Which
loss can be recovered by extra storage, and which requires an
earlier decision? The feedback example settles one extreme.
The examples below explain why counting possible outputs alone
will miss much of the tradeoff.

## When histories can share one policy

[DT95–96](structural-complexity/continuations.md) make the test
literal. Two histories can agree on every fixed path yet have
no common policy for a branching continuation. With one repeat,
even every proper subfamily may share a policy while the whole
family cannot. [DT98](structural-complexity/bank-updates.md)
charges for constructing and updating the memory below.

[DT99](structural-complexity/path-budgets.md) finds a policy
by assigning a separate budget to each future path. A choice
before a branch can spend several budgets at once.
[DT100–102](structural-complexity/path-witnesses.md) separate the
cost of deciding a merge from the number of pasts needed to
prove that it fails. Even on one path, pasts with two bank uses
can jointly impose any collection of forbidden pairs.

[DT103–106](structural-complexity/threshold-witnesses.md)
show that with $p$ future paths and a single past read per
history, a minimal conflict can contain $2^p$ histories. The
future can select which whole level of a guessed binary tree
to challenge. This forces the controller to commit to at least
one leaf of the guessed tree before learning the challenge.

## What does it mean to give memory back?

[ER63–67](erasure/one-clean-bit.md) let the program start with
one known bit and a uniform random register. Test the register
alone after each prefix and it still looks uniform. Test it
against a saved copy and the changes are visible. Requiring
that second test to pass even just at the end reduces the
best guaranteed prediction bias from order $1/\sqrt n$ with
enough labels to $1/n$. One proof uses only the all-zero
continuation. Its reversible action already separates the
possible pasts by original label.

[ER69–73](erasure/return-error.md) quantify the gap when a
few changes are allowed. Suppose the chance of failing the
identity check is at most $1/\sqrt{n\ln n}$. With $n$ random
labels this doubles the leading bias. Add a uniformity check
and the leading gain disappears at every width. [Explore the
two tests](erasure/return-width.html).

[ER74–76](erasure/local-marginals.md) change which coordinates
the next user sees. For $w$ physical bits, keeping a specified
$w-1$ bits uniform allows bias of order $n^{-1/2}$ with enough
memory. Keeping **every** such set uniform forces $1/n$.
Keeping every set of $w-2$ bits uniform gives an intermediate
order $\min(w,n^{1/3})/n$. These are tests on one snapshot.

[ER77–80](erasure/integer-vectors.md) extend the $n^{-2/3}$
ceiling to every fixed number of missing bits from two upward.
A family of correlated distributions can be split into simpler
pieces. Crucially, the split continues to represent the same
mixture for every future word. [ER81–83](erasure/exchangeable.md)
bound the number of freely rearrangeable directions.

[ER84–85](erasure/two-times.md) add a comparison across one
update. If the observer can see $s$ previous bits and one new
bit, hiding the input from that comparison forces the machine
to ignore it whenever $2w<3(s+1)$. [Try the smallest nontrivial
example with one bit at each time](erasure/two-times.html).

## When the answer forgets more than the machine can

Give a machine one read on each memory bank. In
[DT90](structural-complexity/bank-memory.md), after seeing $r$
bits the machine can forget every one of them if we ask only
which output is still needed. Yet it must remember **all** of
them to avoid using the same banks twice. Allow up to
$\lfloor\rho r\rfloor$ banks to be read twice for $\rho\le1/2$.
Peak memory drops to $r(1-h_2(\rho))+o(r)$ bits, where $h_2$
is binary entropy. [DT91](structural-complexity/last-level.md)
proves this even if the solver can spend every available extra
read on speculation. For five pairs and one repeat at minimum
depth, six states pass the volume test
at a fixed last reply but seven are necessary and sufficient.

This separates three questions.

* **Which inputs can still be distinguished?** [DT83–84 and DT87](structural-complexity/entropy-menus.md)
  show how much can be recovered from optimal guessing and
  Shannon information at different levels of precision.
  [DT167](structural-complexity/tilted-entropy.md) turns
  one-probe score agreement over all priors into one
  randomized simulator with a worst-input guarantee.
* **Which actions can still be taken?** [DT85–88](structural-complexity/bank-games.md)
  give a polynomial rule for compulsory requests with two replicas
  and one read per bank. [DT92–94](structural-complexity/one-repeat.md)
  find PSPACE-complete feasibility with a single repeat allowed.
  With three, even one feedback bit can make placement NP-complete.
  Repeated feedback can make it PSPACE-complete.
* **Which past actions have to be remembered?** One controller
  state must admit a common continuation for every history it
  represents. In DT90 this requires those histories to fit in
  one Hamming ball. Min-entropy bounds the number inside. The
  exact state cost asks how many balls cover the space.

## Four composition rules

1. **Finish a call and report the reached path.** To compose
   exactly, minimize over feasible deadline vectors the maximum
   of deadline plus the continuation cost for that answer.
   Forgetting branch times costs at most
   [$T(T+1)/2$ in total](structural-complexity/forgetting.md).
   Even preserving every standalone search optimum permits
   [that same jump](structural-complexity/branch-search.md) in
   a four-label loop accepting several answers.
2. **Interrupt freely and ask for an exact additive guarantee.**
   For all search clients, charge the largest extra number of
   probes the replacement ever has to get ahead of the original
   during an online simulation. Worst replacement prices
   [add on independent products](structural-complexity/replacement-cost.md#dt15--additivity-and-cancellation).
   The [private-coin analogue](structural-complexity/rate.md)
   adds too. It changes the simulation condition.
3. **Interrupt freely but ask only for polynomial feasibility.**
   For binary probes and one required result, preserving search
   feasibility separately on each device suffices for
   [any number of independent replacements](structural-complexity/many-devices.md).
   Even at constant-factor standalone cost, a source of depth
   $t$ can require [order $t^3/\log^2 t$ probes](structural-complexity/omitted-column.md).
   The upper bound is cubic, or quadratic with timed search. If either output bit can
   be legal, [one replacement can already cost exponentially
   more](structural-complexity/private-paths.md).
4. **Meet several budgets at once.** Under fixed linear prices
   a different plan may win at each price. If one can choose
   a fresh equivalent probe at each step, increasing the prices
   of heavily loaded banks gives a sharp leading loss of
   [$\ln d/\ln\ln d$](structural-complexity/prices.md) for
   unit capacities and unit maximum charges. Committing $C$
   units at a time changes the order to $C\ln d/\ln(C\ln d)$.

## What this says about complexity classes

For a concrete hierarchy consider $\mathcal C_d$, the regular tasks
with exact reversible width $O(n^d)$ at every prefix. [ER101](erasure/regular-classes.md#er101--a-strict-hierarchy-and-composition-rules)
shows how to test membership. Complement preserves the level.
Intersection can require adding levels. Replacing each letter by a
fixed nonempty word respects every level, while admitting empty
expansions can cost one more. The union recovers $\mathbf{ER}$.

There are two separate closure operations. With a *fixed*
polynomial-time algorithm answering a polynomial-time machine's
queries, writing the queries and running the answers still
costs polynomial time. This is the familiar
[$\mathsf P^{\mathsf P}=\mathsf P$](structural-complexity/composition.md#what-polynomial-time-lets-us-forget).

The replacement question quantifies over implementations. What
evidence about a black box suffices to transfer a budget for
every allowed surrounding computation? Under [DT42](structural-complexity/forgetting.md),
downward closure, linear budgets and repeated stability under
loss of branch times force inclusion of every polynomial.
[DT78](structural-complexity/many-devices.md) gives another
closure mechanism. The polynomial survives simultaneous
substitution even if the number of devices is enormous. A
proof that simply replaces devices one after another would
keep multiplying the exponent.

The latter result counts probes with free local work. In
particular the replacement might have to search for a strategy
in a huge finite table. Constructing a small, efficiently
executable strategy is a separate resource question.

## Which question would separate the explanations?

* [DT81](structural-complexity/hidden-bank.md) shows **timing**
  changes the exponent even for one Boolean answer. [DT163](structural-complexity/exact-depths.md)
  retains the gap under exact standalone agreement. The
  [intermediate exponents](structural-complexity/exact-levels.md)
  survive exact preservation of more deadlines. Can [randomized
  callers](structural-complexity/random-omissions.md) always save a factor? [DT60](structural-complexity/helper-cube.md#remaining-question)
  asks if **search** can be dropped from the standalone tests
  under short addresses. The new argument uses search to buy
  progress, even when the final answer is just one bit.
* [RU10](update-cost/short.md) asks when a small recognition
  circuit supplies a cheap numbering and inverse. The parallel
  for replacement is to charge for finding the next useful
  probe after a history. Both ask what it costs to turn a description
  into an operation the next step can use.
* [IS3](independent-set-search/pairing.md) asks how much
  recall helps below the first optimal instruction width. [DT138–143](structural-complexity/repricing.md)
  separate the time information arrives from the time a choice
  can be revised. [DT144](structural-complexity/joint-preview.md)
  shows when the costs add to leading order.
