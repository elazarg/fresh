# What makes a computation expensive? A research review

*13 December 2026 · [Project guide](README.md) · [Research register](../research/README.md)*

> **Reading this snapshot later.** [DT29](structural-complexity/shared-budget.md)
> answers the joint-budget question below. [ER49](erasure/five.md)
> proves nonattainment for both finite five-state bounds. [The later
> composition results](structural-complexity/README.md) cover the
> role of helper promises. See the [literature comparison](LITERATURE.md)
> for priority and the [register](RESULTS.md) for current statuses.

One bit can suffice to summarize a stream at any chosen instant, yet
maintaining a summary throughout the stream can require linear memory.
Two routines can tie on worst-case time and on mean time under every
input distribution, yet take linear and quadratic time inside a loop.
A numerical solver applied to inconsistent equations can reveal the
topology of its sweep order.

These are three good reasons to read this collection. Its strongest
method is to **change one rule of a computational experiment and predict
what will change in the optimum**. Often two tasks agree on a familiar
measurement. Finding the smallest experiment that separates them
reveals what that measurement discarded.

My assessment is that several results merit independent papers. I would
lead a general talk with the one-bit cuts, send the degree boundary for
a first complexity-theory review, and seek specialist opinions on the
Kaczmarz result and the reversible-memory estimates. The device comparison
work has the most developed theory of how a component behaves inside a
larger computation.

This review covers the fifteen projects in the working directory, including
uncommitted drafts. It distinguishes results argued in the notes, checks
I ran, and research proposals. It does not establish publication priority
or certify every proof.

**Reading paths**

- [Composition](#what-survives-composition) · [Memory and update cost](#memory-maintenance-and-discovery) · [Reversibility](#how-much-of-the-past-must-survive)
- [Unexpected mathematics in algorithms](#algorithms-that-reveal-unexpected-mathematics) · [Scheduling](#when-the-model-meets-a-workload)
- [Gaps](#what-is-missing) · [Experiments](#five-experiments-worth-trying) · [Priorities](#suggested-research-order) · [Verification](#evidence-and-reproducibility)

## What the project measures

Split a computation into a history $h$ and a continuation $c$. For a
total, exact task $F$, the history leaves a function
$r_h(c)=F(h,c)$. If two such functions differ, a continuation on which
they disagree proves that the histories need distinct states. If they
agree, either history can represent the other. Reading the next symbol
just restricts the remaining function.

With a known position, unrestricted inputs, and free deterministic
transitions, **counting distinct remaining functions gives the exact
state count at every cut, simultaneously**. Taking the ceiling of its
base-two logarithm gives the persistent bits. This is the classical
starting point shared by automata, one-way communication, and ordered
decision diagrams. [The cut construction](what-crosses-the-cut/architecture.tex)
also explains the corresponding rank calculation for bilinear gates.

A concrete instance is [exact balance](complexity-return-budgets/return-budgets.tex).
A running sum deserves its own state if some remaining suffix can cancel
it. Every irreparable sum can share a rejecting state. In the
[Princeton sample](princeton-algorithm-sample/eight.tex), a forest prefix
of a cycle detector leaves its partition into connected components.
Different forests can leave exactly the same work.

The next questions give the collection its range.

| Change to the experiment | What the machine must now account for |
|---|---|
| Exclude some inputs by a promise | Which summaries can be maintained across successive cuts |
| Charge for each update | The cost of computing the next encoding |
| Make updates reversible | How many distinguishable predecessors a state must accommodate |
| Allow coins | Whether a random choice can be consulted again |
| Delay feedback | Which information can choose a test and which can only decode it |
| Put a routine inside a caller | Which answer arrives quickly and what work follows it |
| Charge for interruptions or memory residency | Whether a causal schedule can realize a capacity bound |

These questions share a method. They also have different mathematical
answers. Composition is one especially productive direction.

## What survives composition?

[The short essay](structural-complexity/composition.md) starts with a
routine that returns 0, 1, or 2. A loop continues only on 1. A step saved
on a stopping answer pays once. A step saved on 1 can pay every time
around the loop. It can therefore be rational to slow down one answer
to accelerate another.

In the [masked example](structural-complexity/masked.md), two menus
compute the same answer on the same hidden input. They have the same
optimal mean under **every** input distribution and the same optimal
worst case, $r+2$. For $r\ge3$, use fresh inputs, stop after at most $r$
calls, and require the path taken. The exact optimal worst-case costs are

$$
 4(r-1)+(r+2) \qquad\text{and}\qquad r(r+2).
$$

At $r=100$ that is **498 versus 10,200 probes**, despite an identical
standalone worst case of 102. Reading ahead into later instances cannot
close the gap. The first menu can guarantee a four-probe return on the
continuing answer while preserving the overall worst case. The second
can be forced to pay full price on every continuation. Under product
priors even the optimal *mean of the entire loop* agrees. The choice of
what to measure matters as much as the choice of caller.

### Which details can a caller safely discard?

For a deterministic decision tree $T$, let $d_T(y)$ be the greatest
depth on any input returning $y$. Keep the coordinatewise minimal
vectors of these deadlines in a set $\mathcal P$. If the work after
answer $y$ costs $c_y$, the best worst-case total is

$$
 F(c)=\min_{d\in\mathcal P}\max_y(d_y+c_y).
$$

The key is which deadlines can be achieved **together**. Taking the
best time for each answer separately can combine incompatible trees.

[The full-path theorem](structural-complexity/calls.md) proves that
this formula composes from the leaves upward for callers with fresh
independent instances and probes addressing one instance at a time.
Every distinction retained by the profile can be exposed by appending
suitable amounts of work after the different answers. For two answers
the profile reduces to the ordinary worst case. Three already permit
the loop separation.

Changing the caller's permissions gives a sequence of instructive tests.

- A caller willing to accept *any* useful fact can distinguish devices
  agreeing on the profiles of every fixed function of their answer.
  [Excluding one wrong trit](structural-complexity/partial-return.md)
  costs $n-1$ probes in one menu and one in the other.
- A caller allowed to come back after inspecting another input can
  benefit from a [preview bit](structural-complexity/returning.md)
  revealing which data will be expensive to retrieve. The optimal
  cost falls from $4h$ to $3h+1$.
- For unrestricted interleaving, [online simulation](structural-complexity/online.md)
  gives an exact comparison between devices. A simulator has to
  commit to each reply before learning the next request.

The essay also explains why coarse measures can be valuable. For the
usual polynomial-time oracle closure $\mathsf P^{\mathsf P}=\mathsf P$,
multiplying polynomial bounds is enough. In the loop, precisely that
kind of accounting can obscure a linear versus quadratic distinction.
The oracle argument counts machine steps. The loop counts probes with
free local computation. The lesson concerns the resolution required
of a cost description. Neither argument separates P from NP.

### How much work does it take to reveal an advantage?

For devices $A$ and $B$ with the same possible answers, define the
replacement price as the greatest extra cost over permitted clients,

$$
 \Delta(A,B)=\sup_C\bigl(D_B(C)-D_A(C)\bigr).
$$

In the finite deterministic model, this equals the least starting
credit needed by the online simulator. A [single Boolean test](structural-complexity/short-test.md)
on unrestricted external bits can expose the whole price for a given
pair. Its length is polynomial in the explicit tables. Independent
substitutions [add exactly](structural-complexity/replacement-cost.md).

With [private coins and zero error](structural-complexity/private-coins.md),
charge the largest expected cost on any fixed input. For each target
input, one distribution over source inputs must explain the replies
across all possible experiments. This requirement can
[reverse the comparison](structural-complexity/erasures.md).
Three results make this a particularly strong line of research.

1. [A price no finite task pays](structural-complexity/unattained.md).
   Eight signs with one minority compete with a sign hidden next to a
   blank. The latter device is cheaper for the answer alone and no
   worse in any deterministic client. Its randomized replacement price
   is exactly $1/8$. No finite client attains it. Coming within
   $\varepsilon$ costs order $1/\varepsilon$ on the source.
2. [Deciding attainment](structural-complexity/attainment.md).
   The price and whether a finite client attains it are separate
   computable quantities. A game with two possible terminal bills
   suffices for the second question. The [price solver](structural-complexity/expected_cost.py)
   and [decision procedure](structural-complexity/attainment.py)
   make both questions executable on small tables.
3. [An attained price that is expensive to use](structural-complexity/accessibility.md).
   A different family also has price $1/8$. Either device gives its
   answer in at most three probes. The surrounding task needs a source
   budget of order $1/(\varepsilon+1/F_n)$ to expose the price within
   $\varepsilon$, where $F_n$ is Fibonacci. At $n=32$, a budget under
   4,805 suffices for 99% of the advantage. Exact attainment requires
   at least 136,869,261. A [forced distribution of first questions](structural-complexity/forced-law.md)
   pins the optimum down to within five probes.

This suggests comparing devices by **the advantage a caller of budget
$r$ can actually realize**. The [general approximation rate](structural-complexity/rate.md)
gives a starting point. Can two pairs with identical prices and the
same attainment status have sharply different curves over a long
range of budgets? Does distributing a fixed caller budget among
independent replacements achieve the best joint advantage?

## Memory, maintenance, and discovery

### One bit at every cut can hide linear memory

[The promise construction](complexity-field-test/promise/timing.md)
is the clearest entry point to the project. Read two blocks, each
consisting of $m$ bits of $x$ followed by $m$ bits of $y$. The block
answer is their inner product modulo two. With an initial flag zero,
the two answers must agree. A flag one forces acceptance.

An isolated cut can ignore the block it splits. The other block is
intact on one side, and a single bit suffices to convey the necessary
information. A streaming machine must actually compute one of those
answers as the data go by. Its exact peak is $2^m+1$ states, or
$m+1$ bits on a stream of length $4m+1$. Interleave the coordinates
of each pair and constant memory suffices.

The generalization is even better. Specify a family of possible
nonempty supports for the positive blocks. The high-memory times
must hit every support. This realizes arbitrary nontrivial monotone
rules for sufficient schedules, though describing the promise can
take exponential space. Even the list of isolated cut costs together
with the optimal peak can lose the schedule.

[Public randomness](complexity-field-test/promise/fractional.md)
replaces hitting sets by fractional covers up to constants in extra
state counts. With $2^m$ agreeing blocks, a public random program
needs constant memory. [Fresh private coins](complexity-field-test/promise/private.md)
still require at least $\lceil m/2\rceil$ bits for inner product,
however many blocks arrive. The ability to revisit a random choice
is a computational resource.

### One spare bit can save exponential work

[Update cost](update-cost/README.md) asks for the largest Boolean gate
count of any one transition. Two different constructions give the
following tradeoffs.

| Purpose of the spare bit | Best peak using $s$ bits | Achievable peak using $s+1$ bits |
|---|---:|---:|
| Defer a command by keeping histories distinct | $\Theta(2^s)$ | At most three gates |
| Cache a property of the minimal state | $\Theta(2^s/s)$ | $O(s)$ gates |

The lower bounds allow every encoding at every position. The first
construction exploits a distinction the future no longer needs.
The second stores a redundant fact about the current state. These
are genuinely different ways to spend extra memory.

The unconditional gate examples use exponentially long streams, a
free clock, nonuniform programs and hard tables obtained by counting.
The objective is peak update work. There is no corresponding claim
of exponential savings in total work.

[Short streams](update-cost/short.md) bring a harder question into
view. Efficiently removing a spare bit in this model is equivalent to
two static capabilities together. One is polynomial-size circuits for
SAT. The other is efficient bijective numbering and decoding of every
efficiently recognizable set occupying half the available names.
Whether the first implies the second for visible circuits is open.
With [read-only table probes](update-cost/probes.md), a spare bit for
one tick already gives an unconditional exponential separation.

### Finding out how much memory is needed can itself be hard

[The degree boundary](what-crosses-the-cut/degree.tex) is my first
choice for a focused complexity paper. Given a sparse Boolean polynomial
over $\mathbb F_2$ and a cut, count the different functions left after
assigning the past.

- At degree two, linear algebra finds the slopes and determines which
  slopes permit both constant offsets. The notes also give an efficient
  update at the optimal rounded bit count.
- At degree three, the exact state count is SpanP-complete under
  polynomial-time metric reductions, even for one output linear in
  the future variables. Computing rounded bits is Turing-equivalent
  to projected model counting.

One extra factor lets a switch encode whether a witness satisfies
a clause. Different witnesses for the same visible assignment can
therefore produce the same remaining task. Evaluating a fully assigned
polynomial remains easy. The difficult calculation is how many
different computations its prefixes leave behind.

## How much of the past must survive?

[Erasure](erasure/README.md) begins with a register that always reports
the latest bit. Ordinarily two states suffice. Require that the old
state be recoverable from the new state and the latest input bit.
Now one can read the latest bit, undo the update, and repeat. After
$t$ bits the register must distinguish all $2^t$ histories.

The exact theory counts how many physical copies of each remaining
function are needed. For a given incoming letter, distinct predecessors
must fit without exceeding the permitted number of mergers. Different
letters can reuse the same destination slots. This gives both a lower
bound and a construction. With many copies of a task, an interval
of past work can be paid for by memory at its end and erasures along
the way. It is a particularly clear example of resources substituting
for each other.

Allow an error probability per request and the mathematics changes.
The [last-bit result](erasure/last-bit.md) gives a logarithmic correction
to the leading rate. With a free random program, even
[the order of independent jobs](erasure/order.md) can alter the
correction. In the regular bit and trit experiment the
[critical supply](erasure/sharp.md) of trits grows on the scale
$\sqrt{t\ln\ln t}$. At the critical coefficient the notes derive
[excess memory of order $(\ln\ln n)^{3/2}$](erasure/integral.md).
In a related vector-input experiment, [alternating two alphabets](erasure/portfolio.md)
keeps excess bounded at a frequency where either alone fails.

These probability arguments deserve independent review, particularly
where the estimates must hold uniformly across many time scales. The
resource here is logical storage. A physical prediction about heat would
require a further model. [Physical computation](physical-computation.md)
is a useful companion on the difference between reliable computation,
effective simulation, and efficient simulation.

### A result proposed during this review

[ER9](erasure/binary.md#next-question) asks how much reversible
storage a task can force when it has just one final Boolean output.
Let $F_k(n)$ be the largest minimum reversible state count among
$n$-bit tasks with ordinary width at most $k$. Terminal garbage counts.

| Ordinary state cap | Proposed maximum at ten bits | Limiting fraction of $2^n$ |
|---|---:|---:|
| 4 | 652 | $5/8$ |
| 5 | 678 | Between 0.6602268 and 0.6602282 |
| 6 | 686 | $343/512$ |
| 7 or more | 688 | $43/64$ |

The [review proof](erasure/ER9-review.md) runs the copy calculation
backward. A predecessor is specified by two successor functions, one
for each possible next bit. Give each successor a weight and choose
which incoming bit to count. Rank the ordered pairs by how much weight
they carry backward. Comparing prefix sums of the sorted weights
prunes the search while preserving the optimum.

The proposed unrestricted ceiling is $43\cdot 2^{n-6}$ for every
$n\ge6$. Seven ordinary states attain it. Four already force $n$ bits
after rounding, so measuring only whole bits hides the distinctions
in the table. The [checker](erasure/check_er9_review.py) reproduces the
finite calculations and the four-state induction. Independent review
and the exact five-state limiting constant remain outstanding.

## Algorithms that reveal unexpected mathematics

### A projection algorithm measures topology

Prescribe edge differences on a connected graph and repeatedly project
onto the edge equations in a fixed order. Inconsistent data prevent
a common solution. Measure the limiting correction at each edge's own
visit. The [Kaczmarz note](algorithm-first/off-contract/kaczmarz.md)
identifies the rank of the discrepancy from the least-squares edge
residual as **twice the genus of the surface induced by the sweep**.

The sweep orders the edges around each vertex. Thickening that ordered
graph produces the surface. Even a planar graph can acquire positive
genus this way. The difference between forward and reversed sweeps
has the same rank. The proof connects the kernel of a skew form to
the permutation generated by swapping endpoint labels.

A [follow-up on edge pulses](algorithm-first/off-contract/kaczmarz-quasitrees.md)
goes from rank to counting. Prescribe a unit difference on a single
edge and zero on the others. The limiting transfer on that edge is
the probability that a uniformly chosen spanning quasi-tree omits it.
Principal minors give joint omission probabilities. This is my
favourite connection across fields in the collection.

### A fixed normalization rule simulates a Boolean network

Divide each row by its third-smallest entry, counting ties. Divide
each column by its minimum. One pass realizes one synchronous update
of an arbitrary fan-in-two Boolean network under the
[specified encoding](algorithm-first/normalization/interior-periods.md).
For $d\ge2$ bits the matrix side is at most $9d$. At complete pass
boundaries the entries belong to $\{1,2,4,8,16\}$. The entire output
matrix is the encoding of the successor state, so the operation can
be repeated without an external reset.

The separate [20 by 20 example](algorithm-first/normalization/period-511.csv)
has period 511 and uses wider spacing between values. An interactive
view showing the selected row entries, column minima, and decoded
register would make this an unusually accessible demonstration.

### More results worth following

| Project | Result or lesson |
|---|---|
| [Exchange gates](algorithm-first/swap/mixed.md) | Reusable copying is possible exactly when the library lacks a common decomposition tree. Two individually noncopying comparators can jointly copy a bit. |
| [Independent-set search](independent-set-search/NOTES.md) | Adaptive depth $d$ can require $d(d+1)/2$ tests in one batch. Two batches suffice with fewer than $2d$ for $d\ge1$. [Feedback and recall](independent-set-search/one-bit.md) have distinct prices. |
| [Agreeing comparisons](complexity-field-test/promise/comparisons.md) | Two states and fresh private coins need order $2^N/N$ agreeing pairs for two-thirds success on an alphabet of size $N$. [Polynomial time](complexity-field-test/promise/amplifiers.md) needs order $\log\log N$ bits. |
| [Comparison profiles](comparison-profiles/comparison-profiles.tex) | For uniformly distributed independent gap searches, varying the penalty for depth recovers the nontrivial odd parts of the gap counts and their total power of two. |
| [Auction relaxation](auction-relaxation-gaps/NOTES.md) | Two four-by-four markets have the same multiset of all 24 matching costs but different low-temperature relaxation exponents. Connectivity between alternatives matters. |
| [Equilibrium storage](equilibrium-storage/README.md) | A public choice filters the equilibrium laws so that every allowed one-use experiment becomes a group test. Noisy recovery of a subset of $d$ points costs order $d\ln d$ answers even with adaptivity. |
| [Complexity generators](complexity-generators/NOTES.md) | Naming a case and visiting every case demand different operations. The value of this synthesis is explaining what a familiar growth rate leaves ambiguous. |
| [Galactic hints](galactic-hints/SURVEY.md) | A cut argument can fail when a program rereads input. The [seven-cycle audit](galactic-hints/followups/c7-ptolemy/AUDIT.md) illustrates how to separate a checked finite reduction from external premises. |

## When the model meets a workload

The [queueing result](queueing-scheduling/scheduling/depth-quantum.tex)
gives a single causal policy for a subcritical single-server Poisson
queue with fixed pause cost. It knows neither the job sizes nor the
load. The response time has exactly the same finite positive moments
as service time. Increasing the service quantum with recursion depth
limits how many arrivals have to wait through layers of interruptions.

The [inference scheduling study](queueing-scheduling/packing/headroom/NOTES.md)
is worth reading for its combination of a feasible schedule and a
bound on what *any* scheduler could improve. On the modeled 2023 Azure
conversation workload, with all requests waiting, it obtains 2.12605
requests per second against a ceiling of 2.19943. The remaining
throughput gain is at most 3.46% under those timing assumptions.

Two qualifications make the study more useful. A uniform timing
uncertainty of plus or minus 5% would widen that ceiling to 14.35%.
And a prompt-length band associated with long outputs on the original
trace reverses direction on the later release. A claim about the
original trace survives even when a heuristic transfers poorly.
The next useful measurement is a hardware timing envelope across
batch mixes, context lengths, and concurrent cache transfers.

## What is missing?

**A test of how far the common method reaches.** Residual functions,
deadline profiles, online simulators, and reversible copy counts solve
different problems. For each, specify what the observer may do, what
distinction the observer can detect, and how to construct an implementation
from the proposed description. Then find a change of rules that defeats
it. The composition papers already do this particularly well. The
numerical and topological projects can stand on their own.

**An account of what the machine gets for free.** Public position,
arbitrary tables, nonuniform programs, precise transition probabilities,
and replayable randomness all make good first models. For each major
separation, remove one privilege at a time. Start by charging for
program size in the spare-bit examples and for probability precision
in the two-state comparison experiment. Report storage, peak and total
work, randomness, and latency separately.

**A theory of discovering implementations.** Evaluating a task,
determining its minimum cost, constructing an optimal implementation,
and verifying optimality are four distinct problems. The cubic counting
theorem and the device solvers provide starting points. A useful next
result would identify a family where an exact cost is computable
efficiently but constructing an optimal encoding requires an additional
assumption, or give an efficient construction that rules out such a gap.

**Robustness.** Perturb matrix entries before each normalization pass
and measure time to the first decoding error. Bound how many noisy
Kaczmarz sweeps distinguish two prescribed genera when the nonzero
singular values are separated from zero. In device replacement, compare
two ways of relaxing the experiment. Allow a small probability of
answer error, or keep zero error and allow a small deficit in the price.
The current accessibility theorem addresses the second.

**Independent scrutiny.** For each candidate paper, identify established
ingredients, the precise proposed new statement, finite evidence, and
unresolved dependencies. A replay can catch mistakes in a construction.
Reviewing an asymptotic proof or assessing priority calls for different
work. The longer probability arguments and the proposed connection
between sweep corrections and graph topology deserve specialist readers.

## Five experiments worth trying

1. **Build a small complexity compiler.** Accept a truth table,
   promise, and input order. Emit optimal residual states, a reversible
   copy schedule, and a distinguishing suffix for each forced separation.
   On tiny tasks also synthesize update circuits. Cross-check against
   exhaustive enumeration. The first discovery target is the smallest
   total task where every memory-minimal implementation has a more
   expensive update than a larger one.

2. **Map which resources can substitute for one another.** Begin with
   [agreeing table lookups](complexity-field-test/promise/private.md).
   Vary the public seed length and private memory together. At constant
   width the public seed bounds differ by an additive $\log_2 m+O(1)$
   for $m$-bit addresses. Can a different protocol close that gap?
   Then compare the value of a second pass, a delayed feedback bit,
   and a bit available only to the final decoder on the same task.

3. **Use a misapplied algorithm as a measuring instrument.** The
   projection and normalization examples suggest a search strategy.
   Choose a standard algorithm, violate one hypothesis, and vary
   the order of its operations. Look for a reproducible feature of
   the resulting dynamics. A first test would ask whether differences
   between two update orders in a consensus algorithm recover a graph
   invariant that neither limiting output reveals alone.

4. **Put a price on deferred work.** Give two algorithms identical
   current answers but different obligations to clean up garbage,
   normalize a representation, or reread data. Append a mandatory
   cleanup phase at an unknown stopping time. Ask for a potential
   that lower-bounds work still owed and can be updated locally.
   [Return budgets](complexity-return-budgets/return-budgets.tex),
   [retained history](update-cost/retention.md), and
   [erasure schedules](erasure/README.md) offer three test families.

5. **Learn a device through experiments.** The replacement solver
   receives complete tables. Suppose an investigator can only run
   clients and observe their optimal costs. With known bounds on rows
   and probes, how many tests identify a device up to interchangeability?
   Begin with full returns, where deadline tests recover the profile.
   Then allow interleaving. Finally restrict the investigator's budget
   and see which distinctions from the Fibonacci example disappear.

## Suggested research order

| Priority | Direction | First deliverable |
|---:|---|---|
| 1 | Composition and device replacement | A paper from deadline profiles to online simulation, followed by a separate treatment of randomized prices, attainment, and accessibility |
| 2 | Degree boundary | A short paper with the quadratic algorithm, cubic reduction, and rounded-bit result |
| 3 | Promised streams | One exposition joining the two-block example, schedule realization, fractional covers, and the public versus private coin separation |
| 4 | Kaczmarz and topology | A specialist review of the rank and pulse theorems, with a live two-triangle demonstration |
| 5 | Short-stream update cost | A focused attack on exact numbering and a comparison of visible circuits with membership access |
| 6 | Reversible storage | Independent review of the finite extremal recurrence and a separate audit of the critical probability estimates |
| 7 | Shared tooling | A small compiler that produces explicit implementations and independently checkable lower bounds |

The best near-term investment is to finish a few of these arguments
as self-contained papers. A reader should be able to understand the
three-answer loop, the one-bit cuts, or the projection theorem without
first accepting a general theory of computation.

## Evidence and reproducibility

This is a dated record of the working directory. The initial review
ran the 112 quick checks for this subject listed in the
[workspace runner](../check.sh) at the time. **111 passed.** The
[Princeton replay](princeton-algorithm-sample/check.py) needed network
access, then rejected the downloaded Java archive because its digest
differed from the [pinned hash](princeton-algorithm-sample/sources.json).
The pin was left intact. To make the runner's offline guarantee hold,
provide a verified local snapshot or separate this replay from the
offline checks.

During the write-up the runner gained one further check,
[device accessibility](structural-complexity/check_accessibility.py).
It passed separately, as did a rerun of the
[caller checks](structural-complexity/check_calls.py). Across the two
runs this covers 113 distinct listed scripts, with 112 passing. The
original list included 25 scripts untracked by Git. With the new check
that count was 26 at write-up time. Preserve the scripts, notes and
fixtures together before expecting a clean checkout to reproduce these
results.

| Additional verification | Result |
|---|---|
| [Locked field test](complexity-field-test/README.txt) | Regenerated the numerical forecasts byte for byte, replayed the committed oracle and matched 36 of 36 triples across balance, threshold, and bracket tasks. The three families were chosen in advance. |
| [Matrix embedding](algorithm-first/normalization/boolean_embedding.py) | Verified 1,024 transitions of all 256 two-bit maps and the additional 32 seeded networks. |
| [Period check](algorithm-first/normalization/interior_periods.py) | Reproduced period 511 for both specified rank pairs. |
| [ER9 review](erasure/check_er9_review.py) | Compared all Boolean tables through four inputs with direct forward counts, constructed ten-input witnesses, and checked the 128 affine induction cases. |

The field test shows that the proposed descriptions made accurate
predictions within three chosen families. A stronger follow-up would
let an independent group choose the families too, freeze the predictions,
and retain failed cases. Those failures are likely to suggest the
next useful change to the machine model.
