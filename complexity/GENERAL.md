# General theorems about computational resources

[Project map](README.md) · [Full register](RESULTS.md) · [Comparisons with the literature](LITERATURE.md)

A resource measurement is most useful when we can say which
conclusions survive changing the algorithm. The results below
quantify over all implementations in their stated models. They
ask different questions. Can a machine respond? Can it predict?
Can another machine replace it inside a larger computation?

## What price survives repeated use?

Fix a finite relation on legal binary inputs. Each query reads
one bit of one slot. Any combination of inputs is legal. A
randomized algorithm may interleave reads as it likes. For
a fixed error $0<\varepsilon<1/2$, use the maximum cost over
inputs and coins as the cap, and the maximum expected cost
over inputs as the mean.

[DT193–194](structural-complexity/many-answers.md) use the
optimal discounted probability of success. At zero discount
the slope gives the exact one-copy mean $R_0$. Requiring all
answers makes this the threshold for success. Below the
threshold the formula gives the exponent of success up to
a polynomial factor. See the [comparison to the current
literature](LITERATURE.md#which-amortized-limits-are-known).

| Answer requested on $n$ slots | Limiting cap per slot | Limiting mean per slot |
|---|---:|---:|
| All answers | $R_0$ | $(1-\varepsilon)R_0$ |
| XOR of a Boolean task | $R_0$ | $(1-2\varepsilon)R_0$ |
| Majority of a Boolean task | $C(1/2)$ | $(1-2\varepsilon)C(1/2)$ |
| OR of a Boolean task | $c_b$ | $(1-\varepsilon)c_b$ |

In [DT196–198](structural-complexity/count-boundaries.md),
$C(p)$ minimizes the weighted sum of the worst mean costs
on each sign, in proportions $1-p,p$, over one common
always-correct implementation. $c_b$ minimizes the worst
mean on negatives, allowing no false positives and miss
probability at most $b=\varepsilon/(1-\varepsilon)$.
For general symmetric outer tasks whose transition counts
diverge from both endpoints, use the largest $C(p)$ among
the transition fractions, up to a vanishing error.

[DT195](structural-complexity/long-computations.md) applies
these limits to replacement of all deterministic computations
on independent slots with no private representations. The
limiting worst cap per source query is the supremum of the
$R_0$ costs of the individual operations. Repeated parity
achieves the same supremum. Exponentially close optimal
Shannon scores at every depth need not bound that rate.


## Which comparisons let us replace a computation?

[DT78](structural-complexity/many-devices.md) asks what an
outer task can cost when many independent devices are replaced
at once. Count deterministic binary probes, with free local
work, an unchanged helper and no restrictions between private
inputs. Give the possible outputs of a standalone search problem
up to $q$ distinct deadlines. Suppose every such test feasible
on A transfers to B with at most a constant factor of delay.

* For a unique answer the [sharp exponent](structural-complexity/deadline-levels.md)
  is $2+1/q$ for fixed $q$. [DT181](structural-complexity/exact-levels.md)
  attains it on a Boolean task with **exact** deadline agreement,
  logarithmic addresses and polynomial-size private inputs.
  The lower bound allows logarithmic losses.
* [DT177](structural-complexity/deadline-threshold.md) gives the
  sharp threshold for guaranteeing a uniform quadratic bound
  under bounded stretch. It takes order $\log t$ deadlines at
  original cost $t$. A failing probe can rule out an interval
  of candidates proportional to the price of that attempt.
  [DT184](structural-complexity/exact-threshold.md) gives
  the same threshold for exact agreement by varying the
  density of rows in the construction. Both results allow
  very large probe menus.
* [DT182](structural-complexity/random-omissions.md) prices
  randomization on the exact examples. With $n=k^q$ devices
  the deterministic cost $\Theta_q(n^2 k\log k)$ becomes
  $\Theta_q(nk\log k)$ both in worst-input expected cost
  without error and with bounded error at fixed depth.
  The inputs are fixed before the coins.
* [DT183 and DT189](structural-complexity/hidden-rows.md)
  show that this saving is specific to the examples. Shared
  lists of hidden rows force exponent $2+1/q$ even against
  private coins. This allows long addresses but polynomial
  private descriptions. The source depth and the standalone
  comparisons remain deterministic.
* [DT200–201](structural-complexity/shared-vector.md)
  sharpen the one-deadline deterministic lower bound to
  $\Omega(t^3/\log t)$ without a helper. Each device
  supplies one bit of a vector. A hidden order of first
  disagreement forces a hit somewhere on that vector.

[DT166–169](structural-complexity/tilted-entropy.md) remove
private representations. If B matches the best one-probe
Shannon score of A from below to within $\epsilon$ bits at
every prior, then each requested A test has a randomized
one-probe B implementation with error $O((\epsilon m^2)^{1/3})$
on every input, for $m$-bit addresses. The proof converts the
many different maximizing tests to a single mixture. Separate
examples force the inverse-square threshold for fixed error
and the exponent $1/3$ up to address factors, even testing
all priors and budgets.
[DT171–173](structural-complexity/universal-entropy.md) determine
the address length for matching every unrestricted depth-one
score to within $\epsilon$ on $N$ inputs. It is of order
$\log\log N+\min(N,\epsilon^{-1/2})$. At inverse-square precision
even comparison through any fixed number of calls can hide
a predicate requiring order $\log N$ randomized calls, with a
precision constant depending on the tested horizon.

[DT178–180](structural-complexity/anchor-entropy.md) fix the
inverse-square constant and let the tested depth grow. If
the comparison is with the unrestricted optimum at every
budget, each predicate has bounded randomized cost. For one
added probe, just depths one and $\lceil\log_2(100m)\rceil$
give a randomized implementation with $O(\log m)$ probes,
with constants depending on the precision constant. The
deeper test uses a prior whose optimal tree devotes all but
one leaf to individual names.

[DT185–187](structural-complexity/protected-samples.md)
resolve the cost of an added predicate. Keeping a sample
together through the tree gives a bounded-cost simulation.
The comparison only needs priors supported on $O_C(m)$
names, which cannot be replaced by $o(m)$ in general.
[DT188 and DT191](structural-complexity/balanced-cells.md)
let neither menu contain the other. At precision $C/m^2$,
require the one-call comparison in both directions and
compare at one further depth in the direction of replacement.
For $B=2+C$ the second depth can be at most $\log_2 B+O(1)$
and the randomized simulator costs $O(B\log^5 B)$ probes
per request with worst-input error at most $1/3$. All inputs
are their own labels. The horizon is optimal in order as $C$
grows. This result prices a single request. Simulating a long
computation by separate requests may require amplification.

[RU27–30](galactic-hints/path-concentration.md) concern exact
binary linear circuits with unrestricted real coefficients.
Weight a path by the absolute product of its edge coefficients.
For normalized Walsh transforms and parity-conditioned means,
speedup $g=N\log_2(N)/s$ tending to infinity forces at least
$3-o(1)$ total weight for almost every output. If this weight
stays bounded on average, the two ends of a path sampled
proportionally to weight have mutual information $\Omega(\log g)$.
The obstruction is unconditional. No rounding model is assumed.

## When can we compose two memory budgets?

[ER176–179](erasure/correlated-streams.md) charge a causal
display for the uncertainty remaining about each old state
given the new state and a bounded window of inputs. For
linear inputs the minimum is the stream length minus an
interval packing number. The converse allows arbitrary
nonlinear updates. All interval entropies together can
miss a linear gap outside that model. [ER183](erasure/one-dependency.md)
classifies one masked Boolean dependency with a spare bit.

[ER180–182](erasure/compatible-cuts.md) characterize the
states attaining the source entropy. At $h$ extra binary
letters of evidence, $h\ge1$, an individual minimum $q$
for the next display class can cost exactly $q^{2^{h-1}}$
after the previous minimum. This bound is universal at
zero excess. With full support the optima coexist.

[ER184](erasure/spending-loss.md) changes the target to a
fixed small positive excess. Even with full support and
no future evidence, there is a family where the minimum
next width is $\Theta(1+N/w^2)$ with $w+1$ previous states.
The cheapest previous width is order $N^{1/3}$. Compare
[TM1](complexity-field-test/promise/timing.md), which
prescribes arbitrary monotone memory schedules for a final
answer on promised strings. Here the display is correct on
every string and the restriction concerns accumulated loss.

[ER186–187](erasure/advance-answers.md) add a fixed positive
slack to the individual loss allowance. At checkpoints $s$
bits apart, with fixed audit length, keeping the previous
minimum costs at most order $q^{2^s}$ states at the later one
if its own optimum was $q$. The exponent is sharp for audits
of length at least $2s$ with sufficiently small fixed positive
allowance even after doubling it. The lower bound fixes a
matrix of inner products so compatible histories have a
unique common completion.

[FC78–79, FC81 and FC83](foundations/noisy-return.md)
minimize depth over deterministic reversible ring circuits
moving data exactly. A reviewer compares returned bits to a
noisy reference. For fixed noise in $(0,1/2)$, $b$ retained
bits and $r$ auxiliary inspections before writing, depth
$\Theta(\sqrt n+b+\min\{r,2^b\})$ is necessary and sufficient
at small fixed tolerance. The [same law](foundations/private-addresses.md)
holds for $r$ bits of interaction between the two custodians.

## What can we infer from costs and counts alone?

[FC39–41](foundations/feedback-search.md) characterize a search
resource under all independent extensions. For a hidden target
in a binary affine space, the dimensions spanned by moves of
each bounded weight determine every optimal prefix of a tour.
Joint searches add those dimensions. Costs with one-dimensional
partners suffice to recover them. The formula counts unit moves,
with a linear allowance for calibration in the device experiment.

[FC49 and FC64](foundations/message-shape.md) show why the
communication rule belongs in that statement. Insisting on
a parity costs up to order $2^{4n/7}$ extra presses with one
feedback bit. Two full-feedback profiles identical under all
independent extensions can differ by a constant factor with
two bits withheld. The proofs use arbitrary binary baselines.

[FC68 and FC70](foundations/linear-penalty.md) bound the price
of using a linear message for the same baseline. For $m$
candidates per syndrome and $t$ bits withheld, the largest
additive travel penalty is $(2^t-1-t)(m-1)$ over all ranks.
When $t=2$ the sharp limiting ratio is $7/6$. The proof
records moves by both their physical displacement and
their two endpoints in a graph of syndromes.

[FC72–74](foundations/moving-tests.md) count changes of a
test set. On the decision between two disjoint edges and
a four-vertex path, matching size measurements and $b$
feedback bits give deterministic movement cost
$\Theta(n+n\log(n)/2^b)$. Under a logarithmic budget
of readings, the bits required for linear movement rise
from $\log_2\log_2 n$ to $2\log_2\log_2 n$ up to constants.

[FC42–43](foundations/local-erasure.md) characterize the possible
vectors of lost observations in a model with one identified pair.
The lower bound covers any finite implementation. The converse
constructs a fixed apparatus for an arbitrary map and any feasible
budget. At minimum loss the optimal erasure time also follows.

[FC50 and FC52–56](foundations/erasure-rate.md) quantify the
remaining choices. A bound on the number of names reached in
a reverse step controls every implementation. This gives the
full speed versus loss curve for three contacts and a joint
bound on time and objects at all contact bounds. In the
three-contact model every persistent reader falls into one of
two growth classes according to whether it equates disjoint pairs.

[FC44–48](foundations/cascades.md) recover a rule for removing
duplicate observers from counts after simultaneous interventions.
Global reversal is the only ambiguity. The proof gives a general
linear query bound for a finite family of scores additive on
separated sets of a bounded-degree graph with known weighted
degrees. The quartic cost of fixing the tests in advance is for
recovering the dynamics up to reversal, beyond the undirected graph.

[FC51 and FC53](foundations/efficient-counts.md) achieve the
linear query bound in deterministic polynomial time. The argument
works on hidden graphs where each named group has known bounded
total degree and the neighbors of any vertex are in different
groups. A maximum matching count on the union of chosen groups
suffices to recover the multiplicities between groups.

[FC57 and FC60](foundations/hidden-degrees.md) extend efficient
recovery to bounded weighted degree with only a degree bound.
The score must detect independence, add across disconnected
pieces and be subadditive when splitting either independent side
of a bipartite test. This covers principal adjacency ranks and
pairwise maximum matching sizes on grouped vertices. Multiplicities
are determined when each vertex has distinct neighbor groups.

[FC65–67](foundations/fixed-scores.md) give a different tradeoff
when only query cost matters. At bounded degree a fixed linear
list suffices under a bounded witness condition, including for
ordinary matching sizes and principal ranks. With arbitrary
rational component scores, one further batch of $O(n^\eta)$
queries suffices for any fixed $\eta>0$. Only logarithmically
many bits select that batch. A typical linear list of independent
sparse queries can fail against a monotone instrument chosen last.

[FC58–59 and FC61](foundations/shared-outputs.md) compare the
resource requirements of multiple persistent results. With two
possible disjoint pairs per answer, intersection of supports
completely decides joint full speed for two answers. Larger
groups can fail even when all pairs succeed. With a growing number
of representations for one answer, no bounded number of requests
is enough to test simultaneous feasibility.
[FC62](foundations/bounded-obstructions.md) proves a finite
bound on the number of answers per test with two representations
per answer. A long induced path confines the possible inputs
to a bounded set around its middle.
[FC71](foundations/seven-answers.md) improves this to seven
answers per test by classifying the possible groups of
display edges. A compatible connected request can have
at most six answers.

## What can we infer before measuring cost?

[FC13](foundations/deadlines.md) infers independent parallel
registers from sets of available transformations by deadline.
A symmetry criterion gives uniqueness for transitive reversible
controls and an exact count of irreducible splits for bit translations.
[FC14–15](foundations/shears.md) give the exact ambiguity test in
the nonabelian case. It depends on how the group acts on the states.
[FC19–20](foundations/class-readers.md) ask how much control a
comparison of random devices requires when only the current
conjugacy class is visible.

[FC21–23](foundations/noisy-registers.md) quantify stability
of these splits when the action is known. Local tests on factors
and pairs of factors exclude every nearby rival except a grouping
of the true registers. On hidden pairs of switches the sharp
distributional error radius is $1/18$ in total variation.

For $r$ hidden pairs, [FC34](foundations/pair-threshold.md) gives
the sharp clean sample threshold $4r/\log_2(4/3)+O(1)$.
[FC35–36](foundations/pair-noise.md) show that noise in a single
known bit suffices to embed learning parity with noise, and that
estimating bounded statistics of small groups of clean samples
can require exponentially many queries.

[FC24–28](foundations/coalitions.md) bound the number of controls
needed to distinguish stationary menus with a single binary lamp.
For $n$ states the sharp bound $2n-3$ falls to $n-1$ when each
button commutes with its own stationary reverse. Even equal-sized
sets can have entirely different power together. With per-call
survival $p$, constant advantage when $k$ controls are necessary
costs at least order $p^{-k}$ calls. [FC30 and FC33](foundations/hidden-resets.md)
match the bound with a single binary lamp and $O_p(k^2)$ states,
even charging for fresh preparations and readings.
[FC37 and FC77](foundations/folding.md) prove that at this
time the available orders times the hidden state count
must be at least order $k^2$. [FC80](foundations/order-memory.md)
attains this throughout the range down to linear states,
and gives matching times for smaller products.

[Computational parts](foundations/README.md) gives tests for separate
updates in a smallest simulation, an exact reading threshold for
distinguishing mixtures of controls and a classification of exact
[transport under a majority record](foundations/transport.md).
[Preserving all future readings](foundations/future.md) changes
the classification even for the same physical apparatus.

## When can two computations share one resource?

Start with two tasks that individually have the same cost, then
ask what the two implementations must agree on. The comparison
requires a fixed second budget.

| Resource | Other budget | What happens together |
|---|---|---|
| Bits left after a reversible answer | $n$ input reads | [ER166](erasure/two-orders.md) takes two relabelings of one Boolean task. Each separately needs one bit. One pair shares it. Another needs $\Omega(n)$ bits even to report their XOR. |
| Same resource on disjoint inputs | One layer per input bit in total | [ER170](erasure/two-orders.md#er170--one-bit-per-block-even-under-adaptive-interleaving) gives an exact additive cost of one bit per three-bit block with fully adaptive joint computation. |
| A borrowed strip in a reversible circuit | One data shift, fixed readers, nearest neighbors | [ER174](erasure/one-record.md#er174--two-individually-easy-returns-can-conflict) gives two independent, separately cheap return conditions on disjoint positions. Together they cost constant or linear depth depending on the placement of triples. |
| Subtractions with all intermediate values in $[0,1]$ | $o(N\log N)$ gates on a single $N$-entry table | [RU24–25](galactic-hints/two-tables.md) give leading costs $N$ or $2N$ when both labelings request different parity halves. The fast upper bounds assume the recent Walsh speedup. |

**Reading together.** Two registers can track a running parity
and a sum of selected pair products in a suitable order. Even a
program choosing its own next address can fail to reconcile two
such orders. [ER168](erasure/two-orders.md#er168--a-cut-argument-when-the-addresses-themselves-are-adaptive)
controls how many sets of previously read inputs one state can hide.
The linear lower bound allows randomness, uniform inputs, and even
a small constant fraction of extra reads. Two full passes suffice.
[ER189–191](erasure/explicit-orders.md) give explicit hard
orders. With one garbage bit and linear workspace, every pair
in this family takes at most one and a half passes. Typical
pairs with sublinear workspace need nearly two even with
error on fixed schedules. Any constant saving with adaptive
addresses forces linear entropy in the sets of locations read
during a constant number of blocks.
[ER192–195](erasure/visit-counts.md) show how to achieve
the saving. Adaptive schedules with overwrites give an exact
solution in $3m+3$ reads for $n=2m+3$, using $O(\sqrt n)$
bits. A reversible schedule gives both answers with vanishing
error on every input using $o(n)$ more reads and $O(\log n)$
bits. For typical orders the total counts of visits already
have linear entropy in any successful sublinear-space program
saving a constant fraction of the second pass.
[ER198–200](erasure/sparse-cuts.md) give a lower bound
of $(4/3-o(1))n$ reads for typical orders with sublinear
workspace. This holds for constant advantage on uniform
inputs, with arbitrary adaptive reads and overwrites. Below
$5n/3$ by fixed linear slack, the vector of read counts in
**each** list separately must have linear entropy even given
the program's coins.
[ER201–203](erasure/marked-visits.md) reach three halves
for programs where one visit per address can be marked
by a sublinear-space observer of the transcript. The observer
can even make a constant number of forward or reverse scans.
At four thirds a hypothetical exact program must make it hard
to predict whether a bit observed during sampled intervals
was visited elsewhere.

**Averaging together.** In the inexpensive case, the same cells of
a partition can be named in either labeling and averaged differently.
In the expensive case, small correlations between all the parity
tests limit how much the same intermediate value can contribute to
both lists. Granting permission for one negative value changes both
counts to a single subtraction by [RU20](galactic-hints/negative-gates.md).

## Which player gets to see the randomness?

Fix a resource budget and a finite win–lose game. Let $v$ be
the optimal worst-input error when the input is chosen knowing
the algorithm's distribution but independently of the draw.

* With a channel from the sampled program to the input,
  [DT151](structural-complexity/expectation.md#dt151--the-information-needed-to-change-the-error)
  prices raising the error to $q\ge v$ at exactly $d(q\Vert v)$
  bits of mutual information. The same channel works against all
  mixtures.
* A literal $b$-bit message lets the input chooser select among
  $2^b$ tests. [DT152](structural-complexity/expectation.md#dt152--a-bit-of-information-and-a-binary-message)
  thus identifies a single run with leakage and the [shared-program
  replay](erasure/reuse.md) guarantee. Here the overlap of errors
  on different tests matters.
* Across separate programs, [DT153–154](structural-complexity/expectation.md#dt153--when-many-messages-can-share-a-budget)
  recover the information rate by sharing a message. [DT155–157](structural-complexity/rate-probes.md)
  show how hard it can be to **compute** that message. When the
  encoder observes only final answers, parity needs at least order
  $2^n/\sqrt n$ probes per program at one bit per program. Any
  fixed excess $\epsilon>0$ permits $O(1/\epsilon)$ for small
  $\epsilon$. [DT158–160](structural-complexity/rare-changes.md)
  locate the exponential regime. For positive excess,
  $\log(1+K)=\Theta(1+\min(n,\log(1/\epsilon)))$ where $K$ is
  the optimal worst-case mean probe count. The block length tends
  to infinity before $n$ grows.

A second question is how much it costs to compute expectations
themselves. [RU17–18](galactic-hints/expectations.md) turn the
family of all parity-conditioned averages into a Walsh transform.
For a real score table of size $N$, an algorithm beating
$\Theta(N\log N)$ gates must use cancellation on almost every
mask. The speedup itself follows conditionally from the OpenAI
Fourier preprint. [RU20–22](galactic-hints/negative-gates.md)
compare the number of signed operations with the range of intermediate
values. In any such fast circuit that keeps all values nonnegative,
at least $(1-o(1))N$ gates must use subtraction. If one intermediate
may go negative, a single shared subtraction suffices. This uses
exact arithmetic and unrestricted positive scaling.

## How much comes from working online?

Separate the moment a decision is due, the order in which data
can be accessed, and the obligation to clean up workspace.

| Model | What the algorithm can do | What is charged |
|---|---|---|
| [Online revision](structural-complexity/repricing.md) | Keep the entire past, commit before future requests arrive | Peak load with a limited number of price changes |
| [One-pass computation](complexity-field-test/total-cuts.md) | Defer the only answer to the end, overwrite memory | State carried across a prescribed stream order |
| [Offline reversible queries](erasure/offline-returns.md) | Start with the entire input, choose a schedule and reread | Reads to finish with a specified amount of garbage |
| [Interaction](complexity-field-test/group-powers.md) | Revisit any part of each party's local input and adapt communication | Bits exchanged between parties |

In particular, a one-pass memory lower bound need not hold with
rereading. [TM53](complexity-field-test/extra-visit.md) drops from
linear to logarithmic memory in the table size in just one extra
visit. Conversely [ER158–162](erasure/offline-returns.md) give
a constraint even if all data are available from the start. For
an exact reversible program with a fixed schedule, one final bit
and clean workspace, put an edge between two inputs if the XOR of
the answers on some two-dimensional face is one. The optimum read
count on $n$ essential variables is $n$ plus the minimum vertex
cover size. Allowing state-dependent addresses can reduce this
to logarithmic even on a complete graph. For the parity of the number
of pairs of ones, [ER163–164](erasure/offline-returns.md#er163--when-does-adaptive-addressing-save-reads)
force at least $2n-2$ exact adaptive reads and $(2-o(1))n$ even at
vanishing error. A space bound in a
read-only Turing machine with unlimited time is a separate question,
discussed in the [literature comparison](LITERATURE.md#reversibility-and-noise).

## Which costs survive a change of machine?

For **total Boolean functions** with public randomness and error at
most $1/3$ on each input, separate three questions. What can a
sender compute given the entire past? Can the sender's summary be
maintained as input arrives? Can an extra visit to an earlier input
replace the memory?

[TM44–46](complexity-field-test/total-cuts.md) construct two tasks
whose entire tables agree up to independent renaming within the
pieces of any partition into at most $k+1$ contiguous parts, for
any fixed $k$. The easy task uses three bits reversibly. The hard
task needs linear bits even with unrestricted overwrites. A
checkpoint formula determines when an erasure allowance changes
the feasible schedules.

For three blocks, compare public interactive communication with
the bits of state carried between visits. During a visit the whole
block is available. The upper bounds work reversibly and the lower
bounds allow arbitrary overwrites.

| Total task | Interactive bits | One visit per block | One extra visit to the middle block |
|---|---:|---:|---:|
| [Bilinear, $2r$ the rank of the symmetrization](complexity-field-test/three-blocks.md) | $r+O(1)$ | $r/2+O(1)$ | $r/3+O(1)$ |
| [Address lookup with $N$ entries](complexity-field-test/extra-visit.md) | $\Theta(\log N)$ | $\Theta(N)$ | $\Theta(\log N)$ |

The first row extends to $q$ changes of block at cost $r/q+O(1)$.
Even a hard input law with every pair of blocks independent suffices.
The second row attains the exponential order of the general simulation
bound. In both examples every cut between blocks admits a constant-bit
one-way randomized protocol on its own.

**Direct powers.** [TM54–56](complexity-field-test/group-powers.md)
give a model-independent obstruction within classical protocol trees.
To test $XY=Z$ in $H^n$ for a finite nonabelian group $H$, even
arbitrary interaction with public coins requires more than
$\sqrt n/4-9$ bits. Any fixed itinerary with $q$ changes of input
block and $B$ retained bits must pay this in $qB$. The proof
converts acceptance on shifted products into approximating a Boolean
function by a low-degree polynomial. Whether the true bound is
linear remains open here.

[TM58–60](complexity-field-test/split-factor.md) study the
same protocol partition before reducing it to a polynomial.
Any sublinear protocol must have three simultaneously expensive
local predicates after splitting each group element into factors.
For the order-eight example even one party with only adaptive
parity replies forces a linear cost.

## The value of revising a decision

Suppose each request has a reference allocation across $d$ banks.
The reference uses at most one unit per bank over $d$ ticks. A
controller posts positive prices. The supplier can substitute any
allocation costing no more at those prices, with each entry between
zero and one. How much capacity must each bank have? Give a
deterministic controller full knowledge of past allocations and at
most $k$ intervals of constant prices.

[DT138–141](structural-complexity/repricing.md) separate **how often**
the controller can revise prices, **when** it can do so, and **what
it knows** at that moment. Put $s=d/k$ and
$F=\ln d/\ln(2+\ln d)$. The least worst-case peak is

| Timing | Peak |
|---|---|
| Revisions scheduled in advance, using the past | $\Theta(s\ln d/\ln(1+s))$ |
| Times chosen in response to past loads | $\Theta(s+\ln d)$ |
| Adaptive times with the current reference visible | $(1+o(1))(s+F)$ |

For example, with $d/\ln d$ opportunities the first row loses a
factor of order $\ln d/\ln\ln d$ against the second. Both can retain
the entire past. At $k=d$, the last two rows separate.

**How much current information matters?** Give the controller a
$B$-bit summary of the current reference, with the question tailored
to the past. Put $L=\log_2 d$ and $p=\max(0,\log_2(d/(B+1)))$.
[DT144–147](structural-complexity/joint-preview.md) determine the
least peak up to a factor $1+o(1)$.

| Communication rule | Leading peak |
|---|---|
| $B$ bits per request | $s+F+p$ |
| $d+B$ total bits, prefix-free at each tick | $\min(s+F+p,\max(L,s+F))$ |

At $k=d$ the two costs agree to leading order as in
[DT143](structural-complexity/preview.md). At $k=\lceil d/L\rceil$
one bit on each tick costs about $2L$, while $d+1$ bits across the
run cost about $L$. The controller can commit to many early decisions
without a message, then spend the saved bits on the few banks that
have become expensive. The budget includes signaling whether a
detailed message is coming. The lower bounds allow many banks to
incur charges together. Single-bank reads would need another argument.

**What if we cannot even afford all the flags?** Give the controller
$C\le d$ bits in total with the same prefix-free convention.
[DT148–150](structural-complexity/scarce-preview.md) give the leading peak
$$
         \frac{s+L+\sqrt{(s-L)^2+4(1-C/d)sL}}{2}.
$$
When $s\sim L$, cutting the budget from $d$ to $3d/4$ bits raises the
required capacity by half. Until enough time has passed, a possible
continuation can force another $L-o(L)$ load on one of the busy banks.
The controller must budget revisions for that threat even if the
continuation never occurs.

## Classes from one restriction on memory

Suppose a computer can always reconstruct its previous state from
its new state, the tick and the letter that just arrived. How many
bits does it need to report a regular property of a stream at any
prefix? The program and clock are free. The answer changes with the
promise the computer makes.

**Exact.** [ER99–101](erasure/regular-classes.md) recover the algebraic
class $\mathbf{ER}$ as precisely the tasks costing sublinear bits.
Inside it the optimal cost is $d\log_2 n+O(1)$ for a computable integer
$d$. The same integer counts the least number of wrong guesses of
the predecessor that a constant-memory ordinary implementation must
allow in the worst case. Intersecting two properties can add their
degrees exactly. Outside the class the cost is linear.

**Randomized.** Give the program free random choices independent of
the input. [ER102–105](erasure/random-classes.md) classify all regular
tasks in two experiments. With one answer requested at a fixed time,
a backward test on possible future questions separates constant and
logarithmic memory inside $\mathbf{ER}$. With arbitrary blanks the
constant class is exactly the block groups. Requiring all answers on
each run to be right together restores the exact division into bounded,
logarithmic and linear bits. In both cases the error bound is a fixed
number between zero and one half.

**How many logarithms?** On a [family of ordered automata](erasure/random-classes.md#er106--counting-visible-changes-instead-of-transitions)
the exact coefficient counts changes of state. The simultaneous
coefficient counts changes of the answer. Consider an alternating
subsequence of length six, with blanks allowed. Reporting completion
needs six logarithms exactly and one with simultaneous error. Reporting
the parity of progress needs six in both cases. Both tasks need only
constant space for one randomized answer.

### How many continuations can reuse the same computation?

Draw one random program. Restart it on each of $b$ streams and ask for
up to $a$ unannounced prefix reports per stream. Demand that every
requested answer on the list be right together with probability at least
$1-\epsilon$. Set $T=\min(n,ab/\epsilon)$ and $B=\min(n,b/\epsilon)$.
[ER136–138](erasure/reuse-paths.md) give the optimal width for minimal
automata with reachability a partial order, an idle, and monotone
idempotent letters. It is within a constant factor of
$$
                         \max_P T^{v(P)}B^{s(P)} .
$$
Here $v$ counts transitions changing the answer and $s$ counts other
strict transitions along path $P$. Every progress step can be exposed
by a suitable continuation. A step already visible on the stream
can be tested at many times without starting a new run. The classifier
returns the pairs $(v,s)$ as `reuse_visible_silent` on this class.
For XOR on disjoint alphabets the widths multiply up to constants.

[ER135](erasure/reuse.md) compares reuse with independent restarts
by minimax. [ER141](erasure/shared-seed.md) gives a strict separation.
On three fork copies, with two runs and 76% joint success, independent
programs need coefficient 3 and replay needs 4. Replay at exactly
75% costs coefficient $7/2$.

[ER143–145](erasure/continuation-cuts.md) give a second interpretation.
The ordered formula also prices one stream with $ab$ ordinary
observations and full residual queries at $b$ cuts, capping counts
at $n$. For tasks with bounded space per individual answer there
is a test for when this comparison extends to constant reuse with
all ordinary reports requested. If two reuses cost at most a constant
times one trajectory with two residual queries at **every** fixed
success above half and below one, then all constant reuses and
all such success targets have the same width order.

[ER147–150](erasure/mistake-refresh.md) give the entire two-run
curve for fork products. The loss in supremal joint success relative
to independent programs at width $O(n^{r+1})$ is exactly one quarter
of the squared mass at $r$ in $g-1$ fair binomial trials. Refreshing
only at mistakes handles different orders on the two streams.

### Can a finite test decide stability?

[ER151–154](erasure/prediction-trees.md) realize any finite binary
prediction tree as a regular monitor. The supremal success at each
integer exponent is a fractional covering problem. For positive
tree rank $d$, stability holds iff every distribution on sets of
rank below $d$ leaves some path with coverage at most half.
This test requires one linear program.
Stability fails to compose under intersection or union.

```sh
python3 complexity/erasure/check_prediction_trees.py 00 01 10 11
python3 complexity/erasure/check_refresh.py 4 7/16
```

[ER155–156](erasure/three-runs.md) give the full-tree value for
three paths in one order and solve the four-copy cubic threshold
even when their orders differ.

### How can a machine certify progress?

[ER108–109](erasure/progress.md) give a broader reason that visible
changes matter. For every regular task with bounded reversible memory
at individual error there is a constant-memory sketch that can abstain.
On one high-probability event per word it reports the true state when
a new component is reached. Any other state it reports can reach the
truth by a continuation. Thus it can announce permanent progress
without having to remain exactly right at every intervening tick.

**Which delays cost a logarithm?** In [ER111–112](erasure/delays.md)
a block takes two states to the same destination, where it can be
repeated. Somewhere during the block, possibly at its start, the
answers differ. The maximum number of such delays along a path gives
the exact simultaneous coefficient for tasks with bounded individual
space and bounded answer changes. [ER113–115](erasure/group-layers.md)
also settle the case of central idempotents, even with unbounded
answer changes. For example ask whether all $m$ event types have
occurred, XORed with the parity of an independent letter. The exact
coefficient is $m$ and the simultaneous coefficient is one.

**What does amplification cost?** [ER117–118](erasure/forks.md)
give a six-state counterexample to the conjecture that the delay
count always suffices when individual answers use bounded space.
Two runs may agree now but have reported different answers just
before reading the same letter. Reversibility keeps them apart.

[ER119–120](erasure/fork-products.md) combine $g$ copies with a common
failure state and a parity report. The delay height stays one.
At fixed simultaneous success $\alpha\in(1/2,1)$ the coefficient is
one plus the $\alpha$-quantile of a fair binomial with $g$ trials,
away from exact cumulative probabilities. Raising the required success
between any two such constants can cost arbitrarily many extra units
of $\log_2 n$ across this family.

**At equality.** If $\alpha=\Pr[\mathrm{Bin}(g,1/2)\le r]$,
[ER125–128](erasure/all-jumps.md) give the coefficient
$$
                      r+2-\frac{1}{g-r+1}.
$$
Every reduced denominator occurs. At four copies the coefficient
jumps from 3 to $11/3$ to 4 as success passes through $11/16$.
The extra cost comes from earlier launches that the machine can
forget only at the risk of mistaking a later conflict for a valid
start. Each remaining copy multiplies the cost of limiting that risk.

The result survives [binary encoding and unknown deadlines](erasure/no-horizon.md).
[ER140](erasure/seed-algebra.md) needs only
$\log_2 n+O_g(\log\log(n+2))$ random bits through tick $n$ with
unrestricted read-only tables. The lower bound on random bits
in that note applies specifically to additive subset tests. [Moving targets](erasure/reliability-window.md) give another
way to vary the exponent, including irrational values if the requested
success itself approaches the threshold at an appropriate rate.

### Run the classifier

From the repository root, try the question “Was the first nonblank
symbol a 1?” with columns blank, 0, 1 and initial state 0.

```sh
echo '{"delta":[[0,1,2],[1,1,1],[2,2,2]],"accept":[2]}' | python3 complexity/erasure/regular_classes.py
```

The [classifier](erasure/regular_classes.py) minimizes first. Merge
witnesses give the two sources, letter index and target in the
minimized graph or its backward subset graph. It gives the exact
degree, the fixed clock-free mistake bound and both error classes.
Its simultaneous degree describes the leading coefficient in bits
relative to $\log_2 n$. A single value holds for every fixed positive
error below half. It reports an interval when the bounds differ,
which can reflect genuine dependence on error. Delay height and
the optional `closing_fork` witness give lower bounds. The group and annotated
heights are upper bounds when individual space is bounded. The latter
uses the estimated transitions as extra input to the group computation.
The backward graph may have exponentially many vertices. This is a classification
of mutable memory for a single pass with reversible steps. Ordinary
overwrite memory for all these tasks is constant.

For the family in ER119, give the copy count and error as an exact
fraction. The first three results are 3, 5/2 and 2. The fourth is 11/3.
[ER121–123](erasure/fractional.md) prove the fractional coefficient
at equality by comparing runs that visit the copies in opposite orders.
[ER124](erasure/top-jump.md) gives coefficient $g+1/2$ at
success $1-2^{-g}$ for every $g\ge2$.

```sh
for error in 1/5 1/4 1/3; do
  python3 complexity/erasure/check_forks.py 2 "$error"
done
python3 complexity/erasure/check_forks.py 4 5/16
```

## A machine can use many inputs while retaining almost nothing

Take a stream of independent fair bits $X_1,\ldots,X_n$ and a
finite machine $S_t=F_t(S_{t-1},X_t)$ with a possibly random
initial state. The rule can change at every tick. Write entropies
in bits. Two quantities are worth recording alongside peak memory.

| Quantity | Definition | How to measure it |
|---|---|---|
| Trajectory entropy given the start, $A$ | $H(S_1,\ldots,S_n\mid S_0)$ | At each step find the probability that changing the incoming bit would change the next state. Sum those probabilities. |
| Lost predecessor information, $E$ | $\sum_t H(S_{t-1}\mid S_t,X_t)$ | For each step, reveal the new state and arriving letter. Count how much uncertainty remains about the previous state. |

Both add over consecutive intervals with the inherited starting
law. A public random program is conditioned on throughout.

Start one bit at zero. A parity accumulator and a register
overwritten by every new bit each have $A=n$ and final entropy
one. Parity has $E=0$, and its state predicts only the first
input better than chance. The overwriting register has $E=n-1$
and predicts every input exactly at its arrival.

For **every** such machine, if $b_t$ is optimal prediction bias
(twice success minus one) for the arriving bit from the new state,
[ER94](erasure/hidden-histories.md#er94--a-resource-inequality-for-arbitrary-state-updates)
gives
$$
     \left(\sum_t b_t\right)^2
       \le 2\ln(2)\ A\,[H(S_n)-H(S_0)+2E].
$$
In particular, if total prediction bias must be at least $B$,
trajectory entropy at most $a>0$ and entropy growth at most $g$,
the machine must lose at least $B^2/(4a\ln 2)-g/2$ bits of
predecessor information. The bound is useful when a separate
restriction limits how many histories can occur. Lost information
here is a property of the state description. No conversion to
physical energy is assumed.

[ER98](erasure/hidden-histories.md#er98--arbitrary-letters-and-arbitrary-decisions)
extends this to arbitrary independent letters and any decisions with
rewards between zero and one. If $g_t$ is the improvement over using
the prior alone, the squared sum of improvements is at most
$\ln(2)\, A[H(S_n)-H(S_0)+2E]$. It also gives an exact decomposition
$$
 A=\sum_t I(X_t;S_t)+\sum_t I(X_t;S_{t-1}\mid S_t).
$$
The second term counts the additional information about each arriving
letter that becomes available if one can compare two successive states.

## What restrictions on observation imply for the computation

Specify a family of subsets of potential binary observations.
Require every allowed joint law to be independent of the input.
The following applies to an arbitrary finite stochastic process
generated by a hidden seed of support size $M$.

Choose any collection of features whose **pairwise products**
have input-independent means. The rank of the feature table
across all possible runs is already attained on the runs of
each individual input. The reason is that the matrix of second
moments is fixed. A linear combination that vanishes on one
input has mean square zero on every input.

* [ER92](erasure/hidden-histories.md) uses only pairs of reads.
  If individual reads separate states and any two distinct times
  are available, at most $M-1$ input positions can affect the
  machine. A single set of positions works for all input words.
* [ER93](erasure/hidden-histories.md#er93--from-more-observations-to-a-bound-on-histories)
  takes products of up to $h$ reads. If all sets of $2h$ or
  fewer reads in a list are available, the log of the number
  of possible lists is $O_h(M^{1/h})$. A fractional cover
  combines lists into a bound on whole histories.
* [ER91](erasure/hidden-histories.md#er91--waiting-costs-space-even-for-specialized-prediction)
  combines these two ideas with ER94. For reversible latest-bit
  prediction starting one bit short of maximum entropy, letting
  an observer wait between reads forces order $\log n$ extra
  bits for bias of order $1/\sqrt n$, with the constants
  specified there. This lower bound covers redesigned predictors.
* [ER96–97](erasure/approximate-observations.md) test the assumption
  of exact equality. At any fixed positive tolerance in statistical
  distance, the leading extra cost disappears. For vanishing
  tolerance a determinant inequality gives intermediate bounds.

Rank depends on the support of the hidden seed. Replacing support
size by Shannon entropy without further assumptions would need a
new argument. The privacy test is conditional on public randomness.

## The right comparison depends on who can use the answer

A measurement menu offers several probability laws indexed by
the hidden item and the chosen action. Let $\mathcal K_k$ be the
set of all conditional distributions on $k$ next states obtainable
by choosing one action and processing its reply. This finite
convex set is obtained from the menu alone.

[TM42](complexity-field-test/promise/measurement-kernels.md)
shows that equality of these sets suffices for interchangeable
measurements in **every** computation that carries at most $k$
possibilities out of the measurement, with private local choices
and no other side effects. It is necessary if all bounded payoff
tables on those choices are tested. Directed distance gives
approximate transfer, and errors compose by coupling.
[TM43](complexity-field-test/promise/measurement-kernels.md#tm43--all-small-consumers-can-agree-while-larger-ones-separate)
shows why the index $k$ matters. Two menus can agree for every
consumer through width $k$ and every time horizon while wider
consumers face constant versus vanishing bias on the same task.

For a common binary label, arbitrary fresh items within the label
and one bit of persistent memory, a smaller statistic suffices
up to constants. [TM39](complexity-field-test/promise/observation-value.md)
minimizes over pairs of item mixtures the largest relative
probability difference of a reply event, adding $1/r$ to the
denominator for $r$ rounds. This one-round calculation prices
all adaptive two-state strategies. [TM41](complexity-field-test/promise/observation-value.md#tm41--a-comparison-valid-at-all-widths)
gives a coin comparison at every width schedule when relative
and absolute separation are comparable. An unknown item reused
across rounds can invalidate this reduction.

## When a client can return to the same device

The earlier replacement results cover different kinds of
interaction. Use the strongest test your application requires.

| Client and cost model | Sufficient description | Converse or limitation |
|---|---|---|
| Fresh deterministic calls, full path reported | [DT1](structural-complexity/calls.md) uses achievable per-answer deadlines | Which deadlines hold together matters even if the caller can speculate. |
| Arbitrary interleaving, worst-case deterministic probe cost | [DT10](structural-complexity/online.md) prices the credit needed to simulate replies online | A single client can expose the entire overhead. |
| Zero error and worst expected probe cost | [DT19](structural-complexity/private-coins.md) requires one distribution explaining all experiments on each input | An explanation chosen after seeing a random question can bias the cost. |
| Many independent replacements, unique output | [DT78](structural-complexity/many-devices.md) transfers bounds for all standalone search tasks | With binary replies and constant-factor standalone transfer, cost $t$ becomes at most $O(t^3)$. [DT163](structural-complexity/exact-depths.md) forces exponent three even with exact standalone equality. [DT170](structural-complexity/deadline-levels.md) gives exponent $2+1/q$ with $q$ deadline values and bounded stretch. |

These are finite models with free local calculation. A proof of
transfer in probes need not give an efficient compiler. A useful
next test for a proposed invariant is to change one freedom of
the client, such as allowing it to revisit hidden data, and ask
whether the original proof still supplies a single consistent
strategy.
