# Research program · MSC2020 transfers and follow-ups

[Founding survey](../sources/missing-fields/README.md) · [Second survey](../sources/missing-fields/second/README.md) · [Workspace digest](../RESEARCH.md) · [Decision log](LOG.md) · [Status tool](track.py)

[Complexity project map](../complexity/README.md) · [Complexity results by dependency](../complexity/RESULTS.md) · [Literature comparison](../complexity/LITERATURE.md)

**What does a long computation cost per operation?**
[DT193–194](../complexity/structural-complexity/many-answers.md)
give the sharp success threshold and exponential rate for
independent answers. [DT195](../complexity/structural-complexity/long-computations.md)
identifies repeated parity as a complete test of the limiting
cost of arbitrary adaptive callers without private rows.
[DT196–198](../complexity/structural-complexity/count-boundaries.md)
give exact limits for two-sided OR, majority and moving
thresholds. DT199 asks about fixed thresholds above one.
See the [scope and literature comparison](../complexity/LITERATURE.md#which-amortized-limits-are-known).


**How much does timing matter to composition?** [DT170](../complexity/structural-complexity/deadline-levels.md)
gives sharp exponent $2+1/q$ for $q$ deadline values per search
test. [DT177](../complexity/structural-complexity/deadline-threshold.md)
settles the logarithmic threshold for a quadratic guarantee
under bounded stretch. For fixed $q$ [DT181](../complexity/structural-complexity/exact-levels.md)
gets exact agreement with logarithmic addresses. [DT182](../complexity/structural-complexity/random-omissions.md)
determines the randomized costs on those examples.
[DT183 and DT189](../complexity/structural-complexity/hidden-rows.md)
recover the full exponent against private coins with long addresses.
[DT184](../complexity/structural-complexity/exact-threshold.md)
settles the deterministic logarithmic threshold even with exact
agreement. [DT200–201](../complexity/structural-complexity/shared-vector.md)
close one of two logarithms in DT164. DT190 remains open.

**Which information scores predict cost?** [DT166–169](../complexity/structural-complexity/tilted-entropy.md)
give the one-call precision threshold.
[DT185–187](../complexity/structural-complexity/protected-samples.md)
answer DT165 for an added probe. With Shannon error $C/m^2$,
two fixed depths suffice to force bounded randomized cost.
[DT188 and DT191](../complexity/structural-complexity/balanced-cells.md)
cover nonnested menus and pin the necessary horizon to order
$\log C$ as $C$ grows. DT192 asks for the leading constant.

**Where must cancellation occur?** [RU27–30](../complexity/galactic-hints/path-concentration.md)
force concentration on rare input positions for almost
every row of a fast Walsh circuit. RU19 remains open at
bounded first moment.

**Can the cheapest implementations coexist?** [ER176–179](../complexity/erasure/correlated-streams.md)
give an exact erasure rule for linear sources and counterexamples
beyond them. [ER180–182](../complexity/erasure/compatible-cuts.md)
separate one and two extra letters of evidence. [ER183](../complexity/erasure/one-dependency.md)
characterizes a spare bit for one dependency. [ER184](../complexity/erasure/spending-loss.md)
makes a separate optimum of two states arbitrarily expensive
even with full support. [ER186–187](../complexity/erasure/advance-answers.md)
give a sharp exponent with slack and long audits. ER185 and
ER188 ask about nonlinear inputs and short audits.

**When can an observer combine two answers?** [FC78 and FC83](../complexity/foundations/noisy-return.md)
price noise and the size of a record of borrowed memory.
[FC79 and FC81](../complexity/foundations/private-addresses.md)
price access to one output before summarizing the other.
FC84 asks about vanishing correlations.

**What is the value of choosing the next test?** [FC44–48](../complexity/foundations/cascades.md)
give a linear versus quartic query separation. [FC39–41](../complexity/foundations/feedback-search.md)
recover a movement cost that composes under joint search.
[FC42–43](../complexity/foundations/local-erasure.md) characterize
possible loss budgets and the shortest erasure at minimum loss.
[FC51](../complexity/foundations/efficient-counts.md) achieves the
linear adaptive bound in polynomial time. [FC50 and FC52–56](../complexity/foundations/erasure-rate.md)
give the cost of extra speed and characterize what must stay
readable. [FC57 and FC60](../complexity/foundations/hidden-degrees.md)
remove the degree data and cover rank queries. [FC58–59 and FC61](../complexity/foundations/shared-outputs.md)
price sharing and show how one additional output can prevent
otherwise feasible erasure.

**What changes when information must be sent in a short message?**
[FC49 and FC64](../complexity/foundations/message-shape.md) separate
linear and nonlinear messages and show where the full-feedback
composition law fails. [FC62](../complexity/foundations/bounded-obstructions.md)
gives a finite bound on joint tests with two pairs per answer.
[FC65–67](../complexity/foundations/fixed-scores.md) recover graphs
in two rounds with a logarithmic message, or in one round when
small disagreements suffice.

**What if moving between tests costs work?** [FC72–74](../complexity/foundations/moving-tests.md)
separate the cost of changing the test, taking a reading and
directing the next move. [FC68 and FC70](../complexity/foundations/linear-penalty.md)
give sharp penalties for requiring a linear message. [FC71](../complexity/foundations/seven-answers.md)
reduces the compatibility bound to seven answers. FC63, FC69
and FC75–76 remain open.

**Can we tell if a common history survived?** [FC30 and FC33](../complexity/foundations/hidden-resets.md)
close the cost gap for a binary lamp and hidden resets. The
[clean sample threshold](../complexity/foundations/pair-threshold.md)
and [noisy parity reduction](../complexity/foundations/pair-noise.md)
separate the amount of data needed to identify the registers
from the cost of using that data. [FC37 and FC77](../complexity/foundations/folding.md)
separate fixed from adaptive orders. [FC80](../complexity/foundations/order-memory.md)
matches time, states and available orders throughout the range.
FC29, FC31, FC38 and FC82 remain open.

**What can a fixed reference expose?** [FC14–20](../complexity/foundations/README.md#connections-to-the-rest-of-the-workspace)
link the register question to class-observed walks, time reversal,
invisible flips, word equations and gauge groups.

**Which parts of a computation can we infer?** [Four experimental
approaches](../complexity/foundations/README.md) compare the smallest
simulation, component replacement, local transport and the effect of
preparation. [ER175](../complexity/foundations/transport.md) has a
positive answer for exact shifts. [One future press](../complexity/foundations/future.md)
can turn the two-layer example into a linear-depth task.

**Can two computations share one unit?** [ER166–170](../complexity/erasure/two-orders.md)
compare shared, additive and linear costs for leftover memory.
[ER189–191](../complexity/erasure/explicit-orders.md) exhibit
explicit conflicting orders and separate terminal garbage
from working space when rereading is allowed.
[ER192–195](../complexity/erasure/visit-counts.md) save half
the second pass adaptively. [ER198–200](../complexity/erasure/sparse-cuts.md)
force at least four thirds of a pass on typical orders.
[ER201–203](../complexity/erasure/marked-visits.md) give
the sharp three halves when visits can be designated from
the transcript with sublinear memory. ER196–197 ask for the
general cost and exact reversibility.
[RU24–26](../complexity/galactic-hints/two-tables.md) separate
two pairs of labelings with no shared requested halves.

**What happens near a resource limit?** [DT158–160](../complexity/structural-complexity/rare-changes.md)
locate the exponential scale in the probe problem. [RU20–22](../complexity/galactic-hints/negative-gates.md)
separate the number of signed operations from the range of the
values they are allowed to produce.

**How much work can optimal compression require?** [DT155–157](../complexity/structural-complexity/rate-probes.md)
give an exponential lower bound and a sharp regime just above the
optimal message rate. [RU17–18](../complexity/galactic-hints/expectations.md)
test what subtraction buys when the requested outputs are averages.

**What does the order of quantifiers cost?** [DT151–154](../complexity/structural-complexity/expectation.md)
compare mutual information, message bits and the probes needed to
compute a message about a randomized algorithm. [ER163–164](../complexity/erasure/offline-returns.md#er163--when-does-adaptive-addressing-save-reads)
bound the price of adaptive cleanup even with vanishing error.

**What if the whole input is available?** [ER158–162](../complexity/erasure/offline-returns.md)
price rereading, cleanup and adaptive addresses. [TM58–60](../complexity/complexity-field-test/split-factor.md)
ask what a low-communication protocol needs to do locally on all
three inputs at once.

**What survives a change of machine on total inputs?**
[TM44–46](../complexity/complexity-field-test/total-cuts.md) compare
entire partition tables. [TM47–53](../complexity/complexity-field-test/three-blocks.md)
compare interaction with revisiting input. [TM54–57](../complexity/complexity-field-test/group-powers.md)
turn a communication budget into a bound on approximate degree.

**Which results survive a change of algorithm?** [The general guide](../complexity/GENERAL.md)
separates theorems about finite state updates, observation restrictions,
and substitution in arbitrary continuations. [ER91–98](../complexity/erasure/hidden-histories.md)
remove the fixed-mask assumption from the observation lower bound.
[TM39–43](../complexity/complexity-field-test/promise/observation-value.md)
start from an arbitrary finite measurement menu.

**What can be scheduled?** [TM36–38](../complexity/complexity-field-test/promise/counter-deadline.md)
price memory against a fixed polynomial deadline. [ER88–90](../complexity/erasure/observation-times.md)
price the choice of when to observe a reversible register.
[IS11–13](../complexity/independent-set-search/pairing.md) locate
the first optimal instruction width and the contribution of one
archived bit. [DT135–137](../complexity/structural-complexity/shared-verification.md)
give a logarithmic lower bound even for adaptive verification.

**What can time buy back?** [TM25–35](../complexity/complexity-field-test/promise/menu-memory.md)
price the working states needed to combine signs from a restricted
menu. Time can compensate for scarce states, but the
[menu and its randomness](../complexity/complexity-field-test/promise/menu-entropy.md)
impose independent limits. [DT129–131](../complexity/structural-complexity/noisy-shortlists.md)
price a search guided by noisy signs. [DT132–134](../complexity/structural-complexity/posterior-lists.md)
use perfect samples twice, first to search and then to simulate.

**How many questions have to be available?** [TM20–24](../complexity/complexity-field-test/promise/linear-bank.md)
contrast exact identification from means with access to a restricted
set of measurements. [DT123–125](../complexity/structural-complexity/sparse-certificates.md)
give a sharp external read count in a prediction experiment.
[DT126–128](../complexity/structural-complexity/library-loss.md)
bound the cost of approximating every standalone task with one
fixed library of plans.

**What must be large, and when?** [DT118–121](../complexity/structural-complexity/compact-rows.md)
compress stored inputs while proving a lower bound on request
length in the same construction. [DT116–117](../complexity/structural-complexity/hamming-tests.md)
find the limiting price at every linear source budget.
[TM17–19](../complexity/complexity-field-test/promise/seed-repetition.md)
bound the effect of weak evidence even with unlimited space
between checkpoints.

**When can one resource pay for another?** [DT111–113](../complexity/structural-complexity/choice-budget.md)
settle the largest loss after matching every standalone search cost.
[TM11–15](../complexity/complexity-field-test/promise/seed-fourier.md)
price replayable randomness and [IS8–10](../complexity/independent-set-search/wide.md)
find schedules where a complete archive has zero value.
[DT110](../complexity/structural-complexity/pooled-access.md) uses
one audit across independent devices. See [the next comparisons](../complexity/FRONTIERS.md).

**When is one more look decisive?** [ER77–80](../complexity/erasure/integer-vectors.md)
settle the prediction exponent for every fixed number of hidden
bits. [ER84–85](../complexity/erasure/two-times.md) find a sharp
threshold when a reader compares two moments. [DT103–106](../complexity/structural-complexity/threshold-witnesses.md)
show that a merge can require exponentially many histories to
certify failure.

**What can the next user detect?** [ER69–73](../complexity/erasure/return-error.md)
give separate prices for changing borrowed memory and disturbing
its distribution. [ER74–76](../complexity/erasure/local-marginals.md)
vary how many bits an observer can inspect. [DT100–102](../complexity/structural-complexity/path-witnesses.md)
count histories needed to prove that a common policy cannot exist.

**Which part of memory has to come back?** [ER63–67](../complexity/erasure/one-clean-bit.md)
compare returning a random register with preserving its distribution.
[DT99](../complexity/structural-complexity/path-budgets.md) settles
the movable repeat question for trees with few leaves.

**Can two pasts share one state?** [DT95–97](../complexity/structural-complexity/continuations.md)
compare a fixed path with a branching continuation. [DT98](../complexity/structural-complexity/bank-updates.md)
charges for the circuits maintaining a compressed history.

**What if the controller can reread?** [DT91](../complexity/structural-complexity/last-level.md)
removes the time limit from the leading memory law. [DT92–94](../complexity/structural-complexity/one-repeat.md)
find a sharp change in feasibility with one extra unit of capacity.

**What has to be remembered after computing a bit?** [DT90](../complexity/structural-complexity/bank-memory.md)
prices the memory of earlier resource use. [DT85–89](../complexity/structural-complexity/bank-games.md)
study the difficulty of making the choices. [DT83–84 and DT87](../complexity/structural-complexity/entropy-menus.md)
separate exact recovery scores from the ability to answer a particular question.

**What composes?** [Seven resources](../complexity/RESOURCES.md)
and four different substitution guarantees. [DT78–79](../complexity/structural-complexity/many-devices.md)
separate search cost from search deadlines. [DT80 and DT82](../complexity/structural-complexity/prices.md)
separate prices fixed in advance from choices that can be
revised as a computation runs. DT81 settles the exponent.
DT181 settles exact preservation for each fixed number of deadlines.

**When is early feedback worth more?** [IS6–7](../complexity/independent-set-search/stages.md)
give different optimal costs to arrival schedules with equal
total capacity. [DT76–77](../complexity/structural-complexity/path-tests.md)
let a simulated input depend on the path taken, provided a
standalone test can detect when a set of inputs forces one answer.

**What is worth keeping for later?** [Current priorities](../complexity/FRONTIERS.md)
pair the [delayed bit](../complexity/independent-set-search/delay.md)
with [hidden choices](../complexity/structural-complexity/hidden-choice.md).
The [matching example](../complexity/structural-complexity/matching-barrier.md)
distinguishes disagreement on raw probes from disagreement that
matters to the answer.

**A cost measured in extra ticks.** [Rational certificates](../complexity/erasure/curve-certificate.md)
place the scaled reversible prediction bias at width $\sqrt n$
between 0.914018 and 0.915244. For $n\ge W^2$ and growing $W$,
[ER60](../complexity/erasure/long-horizon.md) gives nearly the
same penalty throughout, equivalent to about $0.093W^2$ extra
ticks in the denominator. [ER61](../complexity/erasure/terminal.md)
proves convergence to one constant as both $W$ and $n/W^2$
diverge. A schedule for the final part of the game determines it.

**Which hidden information can change during a simulation?**
[DT72](../complexity/structural-complexity/relational-helper.md)
handles orders and partitions even when many pairs cannot be
compared, plus downward-closed families with arbitrary exclusions.

**Why does a reversible register have a critical curve?**
[The exact wager equivalence](../complexity/erasure/wagers.md)
turns the cost into a fair game with integer stakes. It gives
[a common limit](../complexity/erasure/scaling.md) at square-root
width, [certified approximation](../complexity/erasure/scaling-upper.md)
and [explicit bounds](../complexity/erasure/unit-starts.md).

**Do dense parity constraints defeat transfer?** [DT71](../complexity/structural-complexity/affine-helper.md)
handles every affine promise. After measuring a small set of
shared dependencies, one legal word can meet many paths at once.
The standalone test stays within the original depth.

**How much memory goes into maintaining a prediction?** With $W$
reversible states and $L=\ln(W/\sqrt n)$ diverging sublinearly,
[ER52](../complexity/erasure/threshold.md) gives optimal latest-bit
bias asymptotic to $\sqrt{2L/n}$. Near chance, reversible storage
can exceed the information needed for the answers by a growing factor.

**When can the helper be very large?** [DT69](../complexity/structural-complexity/patches.md)
gives polynomial transfer for products of small-description
blocks and 2-CNF constraints. [DT70](../complexity/structural-complexity/graph-helper.md)
adds sparse parity observations. A caller can measure the constraints
that matter even if it can never read the hidden variables.

**When do yes-or-no tests suffice?** With polynomial-length
addresses on the replacement, preserving polynomial costs for
standalone Boolean functions preserves every unique joint output
if the independent helper has [a short description](../complexity/structural-complexity/helper-size.md)
or supplies [independent coordinates](../complexity/structural-complexity/helper-cube.md), even
arbitrarily many. [DT68](../complexity/structural-complexity/conflict-core.md)
combines them. A short projection need only preserve the constraints
that prevent conflicting outputs. Separately, [menu sizes](../complexity/structural-complexity/menu-size.md)
have a sharp linear threshold for a constant replacement factor.

**What does a probe address buy?** Two binary devices can
[agree on every standalone function](../complexity/structural-complexity/functions-only.md)
while equality with an independent input costs $t$ versus
$2^{\Theta(t)}$. [Polynomial address length](../complexity/structural-complexity/short-equality.md)
rules out that jump for equality. A [quadratic gap](../complexity/structural-complexity/compact-lists.md)
survives even with short addresses, polynomial private storage
and exact agreement on every standalone search task.

**How much does uniqueness buy?** With binary probes, devices
that agree on every standalone search cost can differ
[quadratically for a unique bit](../complexity/structural-complexity/rectangle-transfer.md) and
[exponentially for a choice between two bits](../complexity/structural-complexity/private-paths.md).
[DT51](../complexity/structural-complexity/forgetting.md#dt51--growing-the-alphabet-and-the-cost-together)
bounds how much timing information a caller needs as the number
of answers grows.

**Which resources survive composition?** [DT42–44](../complexity/structural-complexity/forgetting.md) give the sharp cost of forgetting branch times and the bits needed to estimate costs. [DT45–46 and DT49](../complexity/structural-complexity/exclusion.md) test polynomial replacement with and without a bound on the number of answers. [DT47–48](../complexity/structural-complexity/commitment.md) exhibit an interaction invisible to every standalone search task.

**Can a guess help compute a unique bit?** [DT39–40](../complexity/structural-complexity/defect-search.md) give a total monotone Boolean example at nine positions and prove the cutoff for ORs of disjoint ANDs. [DT38](../complexity/structural-complexity/boolean-barriers.md) narrows the search at eight. Independently, [DT37](../complexity/structural-complexity/prior-gap.md) separates the optimization orders for devices lacking symmetry.

**Can noisy information be useful on its own?** [DT31](../complexity/structural-complexity/noisy-address.md) settles the intrinsic comparison on search relations. A cheap guess locates an exact certificate. [DT32–33](../complexity/structural-complexity/experiment-ratio.md) reduce the optimal relative cost under symmetry to a single-device experiment. [Exact optimizer](../complexity/structural-complexity/check_experiment_ratio.py).

**What belongs to the problem itself?** [DT30–31](../complexity/structural-complexity/intrinsic.md) vary how much external information can enter the task. [DT29](../complexity/structural-complexity/shared-budget.md) separates joint budgets from independent ones. In a separate [check of the review](../complexity/erasure/five.md), five-state reversible memory has a limit neither finite bound ever attains.

**How expensive is it to use a constant advantage?** [One eighth of a query](../complexity/structural-complexity/accessibility.md) is attained but requires a surrounding computation exponentially expensive in the number of probes. [Every maximizer](../complexity/structural-complexity/forced-law.md) induces the same first-question distribution on hard inputs. [Finite checks](../complexity/structural-complexity/check_accessibility.py).

**Can a finite computation realize the entire price?** [DT24](../complexity/structural-complexity/attainment.md) gives a decision procedure. A final bill with two possible values suffices to test attainment. [DT25](../complexity/structural-complexity/attainment-size.md) gives a single-exponential time upper bound on explicit tables. [Decision code](../complexity/structural-complexity/attainment.py).

**Can a worse device be better for every task?** [Private coins](../complexity/structural-complexity/private-coins.md) force a common distribution of simulated inputs. They can [reverse the comparison across all tasks](../complexity/structural-complexity/erasures.md). A [one-eighth surcharge](../complexity/structural-complexity/unattained.md) is approached by longer and longer computations but never attained. The [rate](../complexity/structural-complexity/rate.md) is sharp. [Exact solver](../complexity/structural-complexity/expected_cost.py).

**When can one device replace another?** [Online simulation](../complexity/structural-complexity/online.md) computes the sharp extra query budget for all interleaved clients. [One bit on a polynomial-length unrestricted input](../complexity/structural-complexity/short-test.md) can expose the whole cost. [Independent replacements](../complexity/structural-complexity/replacement-cost.md) add exactly. [Converting search into a bit](../complexity/structural-complexity/unrestricted.md) is the key step. A [separate note](../complexity/physical-computation.md) explores what physical assumptions support effective computation.

**Which running times survive composition?** [Full returns](../complexity/structural-complexity/calls.md) require a finite set of output deadlines. [Two loops](../complexity/structural-complexity/masked.md) take linear and quadratic time despite identical standalone worst-case and all-prior mean costs. [Partial returns](../complexity/structural-complexity/partial-return.md) need a richer description. [One preview bit](../complexity/structural-complexity/returning.md) separates even that description once a client may return to a device.

**Games as storage.** [ES1–4](../complexity/equilibrium-storage/README.md) settle the noisy reconstruction order for KFOL's one-use experiments. [ES5–6](../complexity/equilibrium-storage/addresses.md) give a sharp change at one additional state when the game is an input symbol. [TM10](../complexity/complexity-field-test/promise/ordered.md) improves the three-state lower exponent to $2/7$. [ER45–46](../complexity/erasure/portfolio.md) extend the recurrence integral to vector inputs and show why different alphabets can work better together. [ER47](../complexity/erasure/switching.md) allows the weaker direction to change infinitely often.

**From a crossing test to a memory cost.** [The critical schedule](../complexity/erasure/integral.md) needs order $(\ln\ln n)^{3/2}$ extra bits. [The register](../complexity/erasure/critical-register.md) attains the cost integral through the next threshold and its iterated refinements. ER44 asks for a leading constant.

**Time for one bit.** [Agreeing comparisons](../complexity/complexity-field-test/promise/comparisons.md) take order $2^N/N$ pairs at two-thirds success with one bit and fresh private coins. The alphabet size is $N$. [Any fixed number of states](../complexity/complexity-field-test/promise/repetition.md) still requires superpolynomial time. [Polynomial time](../complexity/complexity-field-test/promise/amplifiers.md) needs order $\log\log N$ bits. TM9 asks for the three-state exponent.

**The exact threshold and a different use of memory.** [ER38](../complexity/erasure/sharp.md) matches the necessary coefficient for regular trit supply on the two strict sides. [ER40](../complexity/erasure/endpoint.md) shows the excess diverges at equality. [Feedback and recall](../complexity/independent-set-search/feedback.md) have different prices. With one bit of feedback, [an exact formula](../complexity/independent-set-search/one-bit.md) covers every archive size.

**How often can the machine recover?** [One register across many scales](../complexity/erasure/bridge.md) closes ER34. [Bounds for arbitrary schedules](../complexity/erasure/envelope.md) locate the threshold for bounded excess within constant factors. [ER39](../complexity/erasure/coefficient.md) gives a necessary coefficient above 21.6409 at quarter error.

**When does information arrive?** With a free random program, [two independent jobs](../complexity/erasure/order.md) can cost a factor of order √n more states in one order. [A trit at every square](../complexity/erasure/squares.md) still costs logarithmic excess. [A criterion across scales](../complexity/erasure/scales.md) characterizes all schedules with smaller order of growth. The [binary construction](../complexity/erasure/quota.md) leaves ER7 open for a private seed.

**The cost of remembering how you answered.** With opposing drifts, [half a logarithm is hidden](../complexity/erasure/hidden.md) even given the final state and the random program. An [exact report](../complexity/erasure/audit.md) costs precisely that much up to a constant with a free tape. [Nonuniform schedules](../complexity/erasure/balance.md) explain why optimizing error frequencies alone misses this obstruction.

**When randomness runs out.** A [short random beginning](../complexity/erasure/prefix.md) suffices for an arbitrary fixed continuation, and probability rounding forces its length to grow. ER22 also separates uniform seeds from free programs at an explicit irrational tolerance.

**Randomness from input.** [Seventeen states](../complexity/erasure/first.md) show what uniform earlier letters can buy. [A fully deterministic register](../complexity/erasure/bootstrap.md) attains iterated logarithmic overhead in the opposing-drift case. ER21 asks if the correction can be bounded. ER14 keeps the stronger pointwise requirement.

**Regulating fluctuations.** [Equality with a free random tape](../complexity/erasure/equality.md) admits constant excess memory exactly when two optimal answer strategies have opposite drifts. With four letters just one tolerance in the open interval from zero to one half needs logarithmic excess. ER14 asks what happens when the tape is charged.

**The cost of forgetting.** [Exact computations](../complexity/erasure/README.md) have a memory requirement for every interval. [A reversible register](../complexity/erasure/last-bit.md) with an error allowance has a sharp leading rate and a necessary logarithmic correction. The [upper bound extends to every finite question table](../complexity/erasure/flat.md). ER12 asks whether all positive rates need that correction.

**Probe budgets and numbering.** [Preprocessing versus peak reads](../complexity/update-cost/advice.md) now has matching bounds up to constants. [Sharing a probe budget](../complexity/update-cost/pooled.md) changes the leading rate of success. [Exact numbering with membership queries](../complexity/update-cost/oracle-numbering.md) needs growing quantifier depth, leaving RU10 open for visible circuits.

**Short streams.** With read-only table access, [one bit for one tick](../complexity/update-cost/probes.md) replaces an exponential search with one probe. In the ordinary gate model [two static problems](../complexity/update-cost/short.md) characterize when a spare bit can always be eliminated efficiently.

**Extra memory and work.** [One spare bit](../complexity/update-cost/README.md) can lower peak update work exponentially. RU4 gives a sharp removal theorem. RU5 gives a conditional short-stream result.

**Computation and information.** The [complexity map](../complexity/README.md) connects the projects. TM1–TM3 show how one-bit cuts can hide linear memory, which times need it, and what changes if coins can be consulted again.

**XOR barriers.** The [first worst distance](../sources/missing-fields/second/thue_morse.md) encodes the Thue–Morse sequence. A countable family of tests has [jointly algebraically independent limiting distances and barriers](../sources/missing-fields/second/independence.md). Varying one probability gives [dense rational switches](../sources/missing-fields/second/switches.md).

**Random clocks.** With waiting times discarded, [two exponential stages always retain a visible arrow, but three can erase it](../time/blind-sampling/gamma.md). [Mixing two safe clocks](../time/blind-sampling/mixture.md) can also erase it. The general comparison in BS10 is a test on Laplace transforms.

**Fixed clocks.** [Three clocks share one arrow of time](../time/blind-sampling/README.md). The same integers can control which observers learn each parameter of [a random rotation](../time/blind-sampling/rotation.md). The [short-window calculation](../time/blind-sampling/contrast.md) improves the signal by over 125 orders of magnitude, but it remains small.

**BR4, BR6 and RG4 are solved.** [Every fixed history length](../sources/missing-fields/second/fixed_length.md) has the same leading degree cost. At length two the [extra cost relative to divisor counting](../sources/missing-fields/second/surcharge.md) has a sharp asymptotic. The [experimental thresholds](../sources/missing-fields/second/ratio.md) have unbounded ratio even on planar graphs. [Four neighbors suffice and three do not](../sources/missing-fields/second/layers.md) for bounded pair threshold with unbounded readout threshold. The next questions are BR8 and RG7.

**CO14 is solved.** [Eight symmetric states](../observation/emergent-observability/eight.md) suffice for the first autonomous binary observation to have nonzero memory and appear at any prescribed power. The matrices are rational, strictly positive and invertible. A [second family](../observation/emergent-observability/eight.md#keeping-all-eigenvalues-apart) even keeps the eigenvalues uniformly separated.

**Start with CO18.** [Eight is minimal for the construction using disjoint groups](../observation/emergent-observability/four.md#eight-is-minimal-for-constructions-using-disjoint-groups-of-states). The [three-state classification](../observation/emergent-observability/memory.md) leaves the unrestricted symmetric invertible minimum between four and eight. A four-state example after two copies must leak information to some proper subset of inputs. With a rational eigenbasis it also needs distinct counts giving the same spectral product.

**CO19 has two partial answers.** At a fixed row-distance cap the [full-degree memory bound is sharp](../observation/emergent-observability/gap.md). For readouts invariant under reordering the copies, an exponential upper bound follows by reducing to a binary alphabet. The unrestricted memory question remains open.

The primary experiment is to decide finiteness for individual rational chains. Ramsey theory is the companion project because it studies the maps used in that decision. Random reconstruction and clocks are the next independent bets. Games, incentives and arithmetic have explicit return points. This register covers both surveys, while [INDEX.md](../INDEX.md) and [RESEARCH.md](../RESEARCH.md) cover earlier projects.

## Work register

Each ID is permanent. Follow its link for definitions, proof or experiment. The last column names the computation that exercises the entry's examples. A successful run never promotes a claim to a proof. Review scope is recorded in the decision log. Written proofs remain drafts.

| ID | State | Needs | Claim or next test | Check |
|---|---|---|---|---|
| CO1 | proof | - | [Biased prime cycles first admit a binary readout at p−1 copies. Generic positive chains on at least three letters never do.](../sources/missing-fields/copies.md) | survey |
| CO2 | proof | CO1 | [Classify positive symmetric rational three-state chains outside two residual families using constant configurations.](../observation/emergent-observability/NOTES.md#three-states) | chains |
| CO3 | exact | CO2 | [Compare the classifier with exhaustive one- and two-copy tests on two rational grids. CO6 completes the six outstanding relabellings.](../observation/emergent-observability/NOTES.md#census) | chains |
| CO4 | proof | CO2 | [Kernel divisibility excludes the first six powers of the outstanding chain. The bound grows with the kernel coefficients.](../observation/emergent-observability/NOTES.md#a-lower-bound-at-fixed-alphabet-size) | chains |
| CO5 | exact | CO4 | [At seven copies the layer and subset-sum tests leave only size 875 up to complement.](../observation/emergent-observability/NOTES.md#the-first-outstanding-instance) | chains |
| CO9 | exact | CO5 | [Aggregating the 128 equations by letter counts admits an integer solution. This shortcut cannot rule out size 875.](../observation/emergent-observability/NOTES.md#count-relaxation) | seven |
| CO6 | proof | CO3,CO5,CO9 | [The two-block table satisfies all 128 constraints and all 2,187 original rows. The threshold is exactly seven.](../observation/emergent-observability/NOTES.md#seven-copies-suffice) | seven |
| CO7 | proof | CO2 | [The three-state collision at weights one and two gives no binary readout at any power.](../observation/emergent-observability/memory.md#the-original-collision) | memory |
| CO8 | proof | CO1 | [With a positive memory floor, mixed differences give a finite decision procedure and tolerate small uniform errors.](../observation/emergent-observability/NOTES.md#memory-floor) | chains |
| CO10 | proof | CO4 | [A forced probability mass excludes the first nine powers for kernel (2,5,−7).](../observation/emergent-observability/NOTES.md#the-next-kernel) | chains |
| CO11 | ready | CO6,CO10 | [Test the surviving sizes 42875 and 49049 at ten copies, or find a uniform obstruction.](../observation/emergent-observability/NOTES.md#the-next-kernel) | - |
| CO12 | proof | CO1 | [Every finite threshold occurs on four states and on five reversible states at fixed spectrum with entries bounded below.](../observation/emergent-observability/fixed-size.md#two-chains) | coins |
| CO13 | proof | CO12 | [Determine all output probabilities for both families by a minimal-polynomial test.](../observation/emergent-observability/fixed-size.md#the-entire-set-of-attainable-probabilities) | coins |
| CO14 | proof | CO8,CO12 | [Every finite first appearance with nonzero memory occurs on eight symmetric invertible states. Every first bit in the family is balanced.](../observation/emergent-observability/eight.md) | eight |
| CO15 | ready | CO6,CO12 | [Do three states or four reversible states realize arbitrarily late finite thresholds?](../observation/emergent-observability/fixed-size.md#scope-and-next-test) | - |
| CO16 | proof | CO7 | [For strictly positive real symmetric three-state chains, persistent observations appear at one or two copies or never.](../observation/emergent-observability/memory.md#classification) | memory |
| CO17 | proof | CO14 | [Nonintegral costs give unbounded thresholds with simple, uniformly separated spectra.](../observation/emergent-observability/eight.md#keeping-all-eigenvalues-apart) | eight |
| CO18 | active | CO14,CO16 | [Determine the least dimension for unbounded finite thresholds on strictly positive rational symmetric invertible chains.](../observation/emergent-observability/eight.md#next-tests) | - |
| CO19 | ready | CO8,CO14 | [Bound the best memory at onset under fixed contraction. Is exponential decay necessary?](../observation/emergent-observability/eight.md#next-tests) | - |
| CO20 | proof | CO14,CO16 | [Four states cannot delay an observation independent of all proper subsets beyond two copies.](../observation/emergent-observability/four.md#no-late-onset-with-independence-from-proper-subsets) | four |
| CO21 | proof | CO16 | [On four states with a rational eigenbasis, a later bit requires distinct eigenvector counts yielding one spectral product.](../observation/emergent-observability/four.md#one-spectral-count-vector-cannot-work) | four |
| CO22 | proof | CO14 | [Eight states are necessary when the expansion uses one centered group-supported eigenvector per position.](../observation/emergent-observability/four.md#eight-is-minimal-for-constructions-using-disjoint-groups-of-states) | four |
| CO23 | proof | CO8,CO14 | [At full degree the supremum of onset memory is the row-distance cap raised to the threshold.](../observation/emergent-observability/gap.md#a-sharp-bound-when-all-inputs-interact) | gap |
| CO24 | proof | CO8 | [For permutation-invariant observations on any alphabet, the degree deficit is bounded by the largest binary deficit up to that length.](../observation/emergent-observability/gap.md#an-exponential-upper-bound-when-copy-order-is-irrelevant) | gap |
| RA1 | proof | - | [Quadratic observations on noisy bits have Ramsey degree 13 at unit speed for at least four intermediate outputs.](../sources/missing-fields/ramsey.md) | survey |
| RA2 | proof | RA1 | [Classify all integer speeds and final levels via the influence identity, including overlapping supports.](../observation/emergent-observability/ramsey.md#counting-colors) | overlap |
| RA3 | exact | RA2 | [Verify the identity and count ordered pullback types on two overlapping eight-bit maps.](../observation/emergent-observability/ramsey.md#overlapping-example) | overlap |
| RA4 | proof | CO8,RA2 | [Sufficiently accurate single and pair marginals force the entire quotient to be exact, uniformly in dimension.](../observation/emergent-observability/ramsey.md#an-error-gap-independent-of-dimension) | overlap |
| RA5 | proof | RA4 | [Overlapping majorities improve the parity upper bound for every integer speed. The example is optimal from three bits to two at speed one and correlation 1/2.](../observation/emergent-observability/ramsey.md#an-error-gap-independent-of-dimension) | overlap |
| RA6 | ready | RA5 | [Is the majority example optimal over all dimensions? Start with a single output at speed one.](../observation/emergent-observability/ramsey.md#an-error-gap-independent-of-dimension) | - |
| LA1 | proof | - | [Random cell revelation forces a group law when at most one label remains unseen, with high probability.](../sources/missing-fields/tables.md) | survey |
| LA2 | ready | LA1 | [Extend the elementary abelian reconstruction algorithm to unknown abelian type. Test the ambiguity of invariant factors first.](../sources/missing-fields/tables.md#why-this-might-be-a-subject) | - |
| CL1 | proof | - | [Universal finite-clock comparison with a one-sample term forces polynomial divisibility with nonnegative quotient.](../sources/missing-fields/clocks.md) | survey |
| CL2 | ready | CL1 | [Separate the displayed quadratic and cubic clocks by rational devices or prove universal inclusion.](../sources/missing-fields/clocks.md#the-next-problem) | - |
| GA1 | proof | - | [Affine binary games realize the product of two symmetric groups on all their equilibria.](../sources/missing-fields/games.md) | - |
| GA2 | numeric | GA1 | [Track five roots on three generating loops. Numerical continuation tests the example only.](../sources/missing-fields/games.md#1-two-inverse-functions) | survey |
| GA3 | parked | GA1 | [Bound rational coefficient bit lengths while retaining regularity and logarithmic player count.](../sources/missing-fields/games.md#what-the-inverse-problem-adds) | - |
| IN1 | proof | - | [Planar hidden circulation scales with area. In higher dimension dust can conceal failure of convexity alone.](../sources/missing-fields/holes.md) | survey |
| IN2 | parked | IN1 | [Compare the circulation per area of an ellipse with the disk calibration.](../sources/missing-fields/holes.md#neighbors-and-tests) | - |
| AR1 | proof | - | [Known rank reductions give linear additive local gaps, while exponential rates of powers agree.](../sources/missing-fields/arithmetic.md) | survey |
| AR2 | parked | AR1 | [Bound or separate the rational to worst-local rank ratio on powers of a single tensor. Track the fields of definition.](../sources/missing-fields/arithmetic.md) | - |
| BR1 | proof | - | [Two complete histories can have an arbitrarily large length gap at degree within a factor eight of the lower bound.](../sources/missing-fields/second/gaps.md) | second |
| BR2 | proof | - | [Prescribe any finite nonempty multiset of atomic generation counts at least two with full support.](../sources/missing-fields/second/generations.md) | second |
| BR3 | proof | BR1,BR2 | [The minimum degree for r two-stage histories has log asymptotic to log r times log log r divided by log 2.](../sources/missing-fields/second/cost.md) | cost |
| BR4 | proof | BR3,BR6 | [The extra degree over the divisor-count minimum exceeds every polylogarithmic factor, with a sharp log asymptotic.](../sources/missing-fields/second/surcharge.md) | length |
| BR5 | proof | BR2 | [A near-identity quadratic adds exactly one compulsory generation at either end.](../sources/missing-fields/second/extension.md) | cost |
| BR6 | proof | BR3,BR5 | [Every fixed length at least two has the same leading degree cost for r histories.](../sources/missing-fields/second/fixed_length.md) | length |
| BR7 | exact | BR3 | [Certify a million two-stage histories by counting divisors in an explicit interval.](../sources/missing-fields/second/cost.md) | cost |
| BR8 | ready | BR6 | [Determine the leading cost for length equal to the ceiling of the square root of log r.](../sources/missing-fields/second/fixed_length.md) | - |
| RG1 | proof | - | [Connected experiments have exact thresholds on trees and cycles.](../sources/missing-fields/second/regions.md) | second |
| RG2 | exact | RG1 | [Pair separation first fails to predict the threshold on seven vertices.](../sources/missing-fields/second/regions.md) | second |
| RG3 | proof | RG2 | [The deficit grows linearly on planar graphs, even at maximum degree three. A two-hub family has exact thresholds t+2 and 2t+2.](../sources/missing-fields/second/graph_growth.md) | growth |
| RG4 | proof | RG3 | [Two blocks separate every matching on a planar family with readout threshold t+2 on 5t+2 vertices.](../sources/missing-fields/second/ratio.md) | ratio |
| RG5 | proof | RG4 | [Planar two-vertex layers keep pair threshold two at maximum degree four and give an exact linear readout threshold.](../sources/missing-fields/second/layers.md) | layers |
| RG6 | proof | RG5 | [At maximum degree three the pair threshold must diverge, at least linearly for planar graphs.](../sources/missing-fields/second/layers.md) | layers |
| RG7 | ready | RG6 | [Is the readout to pair threshold ratio bounded on all connected graphs of maximum degree three?](../sources/missing-fields/second/layers.md) | - |
| XB1 | proof | - | [One path minimizes the rejection profile for every mixture of binary XOR tests.](../sources/missing-fields/second/barriers.md) | second |
| XB2 | ready | XB1 | [Can a ternary path minimize both the three-input and four-input barriers?](../sources/missing-fields/second/barriers.md) | - |
| XB3 | proof | XB1 | [The Thue–Morse constant gives the exact first worst step by rounding. A digit substitution handles infinitely many mixtures.](../sources/missing-fields/second/thue_morse.md) | digits |
| XB4 | proof | XB3 | [All the limiting positions and heights of this family are jointly algebraically independent.](../sources/missing-fields/second/independence.md) | digits |
| XB5 | proof | XB3 | [Two dense sets of rational mixtures give corners and rational unique maxima respectively. An exact grid criterion resolves the corners.](../sources/missing-fields/second/switches.md) | digits |
| XB6 | ready | XB4,XB5 | [Is there a dense set of rational mixing probabilities with jointly algebraically independent limiting positions and heights?](../sources/missing-fields/second/switches.md) | - |
| CT1 | proof | - | [Equal-sum incidence ranks characterize recovery and a nine-player trade defeats the disjoint collision test.](../sources/missing-fields/second/coalitions.md) | second |
| CT2 | ready | CT1 | [Can the largest weight of a recovering schedule be $o(2^n)$?](../sources/missing-fields/second/coalitions.md) | - |
| CT3 | proof | CT1 | [A binary base admits at most two small extra weights. Two work exactly when their trailing zero counts agree.](../sources/missing-fields/second/coalitions.md) | second |
| BS1 | proof | - | [Blind sampling intervals of a visible arrow form a finite union of positive multiple sets.](../time/blind-sampling/classification.md) | sampling |
| BS2 | proof | BS1 | [Independent reciprocal periods and the first visible order jointly bound the number of hidden states.](../time/blind-sampling/classification.md#how-many-hidden-states) | sampling |
| BS3 | proof | BS1,BS2 | [Prescribe every blind period and the first distinguishing order within a constant factor of the state bound for independent periods.](../time/blind-sampling/construction.md) | sampling |
| BS4 | proof | BS3 | [Any monotone authorization rule for pooling periodic observations can be realized with a single fixed binary sensor.](../time/blind-sampling/sharing.md) | sampling |
| BS5 | ready | BS4,BS9 | [Optimize the remaining coefficient in the best span-eight experiment under the three-clock rule.](../time/blind-sampling/contrast.md#bs5--what-remains) | - |
| BS6 | proof | BS4 | [One angle carries a distinct parameter for each nonsingleton coalition, hidden from all moments through any prescribed degree.](../time/blind-sampling/rotation.md) | rotation |
| BS7 | ready | BS6 | [Optimize the leading constant for power budgets at fixed coalition count and growing moment depth.](../time/blind-sampling/rotation.md) | - |
| BS8 | exact | BS6 | [The least possible largest power is 240 in the four-parameter example with blindness through degree 18.](../time/blind-sampling/rotation.md#a-small-optimal-example) | rotation |
| BS9 | proof | BS4 | [An exact integer generator improves the four-reading signal. The optimal rate-floor exponent is 64.](../time/blind-sampling/contrast.md) | contrast |
| BS10 | proof | - | [Random-clock blindness implies blindness for another clock universally exactly when every Laplace transform collision persists.](../time/blind-sampling/random-waits.md) | waits |
| BS11 | proof | BS10 | [Gamma clocks have a sharp safety threshold at shape two and an exact minimum state count for erasure.](../time/blind-sampling/gamma.md) | waits |
| BS12 | proof | BS10,BS11 | [For an unsafe gamma clock, only integer shape multiples at the same rate always preserve blindness.](../time/blind-sampling/gamma.md) | waits |
| BS13 | proof | BS10 | [All mixtures of two-stage clocks are safe precisely up to rate ratio 7 plus 4 times the square root of 3.](../time/blind-sampling/mixture.md) | waits |
| BS14 | proof | BS11,BS13 | [A fair coin mixing two safe clocks erases the arrow in a fourteen-state chain.](../time/blind-sampling/mixture.md) | waits |
| BS15 | ready | BS14 | [Determine the minimum state count for erasure by a mixture of two-stage exponential clocks.](../time/blind-sampling/mixture.md#bs15--how-many-states-does-mixing-need) | - |
| TM1 | proof | - | [Any monotone memory schedule is realizable. Without a mandatory block, every isolated cut costs exactly one bit.](../complexity/complexity-field-test/promise/timing.md) | timing |
| TM2 | proof | TM1 | [Fractional hitting sets characterize the state budgets for public randomness up to constants.](../complexity/complexity-field-test/promise/fractional.md) | timing |
| TM3 | proof | TM1,TM2 | [Arbitrarily many agreeing blocks with private coins reduce to weak one-block computation within two states.](../complexity/complexity-field-test/promise/private.md) | timing |
| TM4 | proof | TM3 | [At N agreeing blocks, a list of O(N log N) public programs suffices for address lookup and inner product at constant width.](../complexity/complexity-field-test/promise/private.md#tm4--how-many-random-bits-must-be-available-twice) | - |
| TM5 | proof | TM3 | [With two states and fresh coins, comparison at error e takes order ((1−e)/e)^N divided by N agreeing pairs.](../complexity/complexity-field-test/promise/comparisons.md) | comparisons |
| TM6 | proof | TM5,TM8 | [Three states still require at least exp(Ω(N^(1/4))) agreeing comparisons for two-thirds success.](../complexity/complexity-field-test/promise/repetition.md) | repetition |
| TM7 | proof | TM6 | [The memory in bits for polynomially many comparisons is of order log log N. Four states suffice for exp(O(√N)) pairs.](../complexity/complexity-field-test/promise/amplifiers.md) | repetition |
| TM8 | proof | TM3 | [The deterministic one-word width gives a private repetition lower bound via a spanning tree and Steinberger’s theorem.](../complexity/complexity-field-test/promise/repetition.md#matching-the-effect-of-a-transition) | repetition |
| TM9 | ready | TM7,TM10 | [Can three states beat exponential time, and what is the sharp exponent at each width?](../complexity/complexity-field-test/promise/amplifiers.md#the-remaining-gap) | - |
| TM10 | proof | TM8 | [Mixing earlier inputs improves the three-state comparison lower exponent to 2/7 and gives 2/(w²−2) at fixed width w.](../complexity/complexity-field-test/promise/ordered.md) | ordered |
| TM11 | proof | TM4 | [With no false positives a width w seed can target at most w−1 addresses per block on the hard inputs.](../complexity/complexity-field-test/promise/seed-lists.md#tm11--one-sided-error-forces-address-lists) | seed_lists |
| TM12 | proof | TM11 | [A random subset of the public seeds forces a column coverage bound even with arbitrary seed weights.](../complexity/complexity-field-test/promise/seed-lists.md#tm12--how-seldom-a-random-subset-covers-a-column) | seed_lists |
| TM13 | proof | TM12 | [With no false positives, m plus constant public bits need order m states at N blocks or exponentially many blocks at fixed width.](../complexity/complexity-field-test/promise/seed-lists.md#tm13--matching-schedules-from-linear-to-exponential-time) | seed_lists |
| TM14 | proof | TM12 | [Even with two-sided error and fresh private coins, constant-width table lookup at N blocks needs order N log N public seeds.](../complexity/complexity-field-test/promise/seed-fourier.md) | seed_fourier |
| TM15 | proof | TM14 | [With O(N) public seeds, two-sided error still needs growing width at N blocks or a superlinear number of blocks at fixed width.](../complexity/complexity-field-test/promise/seed-fourier.md#tm15--what-survives-if-time-or-memory-grows) | - |
| TM16 | ready | TM13,TM19 | [Can two-sided error asymptotically save states or agreeing blocks at O(N) public seeds?](../complexity/complexity-field-test/promise/seed-repetition.md#consequences-and-limits) | - |
| TM17 | proof | TM15 | [Under a fixed sum of squared relative changes, many weak transitions have limited effect at fixed width. The bound depends on the largest change.](../complexity/complexity-field-test/promise/seed-repetition.md#tm17--distinguishing-a-sequence-of-perturbed-transitions) | seed_repetition |
| TM18 | proof | TM17 | [With O(N) public seeds and constant checkpoint width, every polylogarithmic factor on N blocks is insufficient even with unlimited work and storage between checkpoints.](../complexity/complexity-field-test/promise/seed-repetition.md#tm18--replaying-seeds-with-long-gaps-between-checkpoints) | seed_repetition |
| TM19 | proof | TM18 | [At O(N) public seeds and N times a fixed power of log N blocks, checkpoint width is at least order log log N divided by log log log N.](../complexity/complexity-field-test/promise/seed-repetition.md#tm19--when-width-and-time-both-grow) | - |
| TM20 | proof | TM18 | [Any N of 4N exact means of four-state probes recover the addressed bit. Every uniform fresh probe has advantage 1/(4N).](../complexity/complexity-field-test/promise/seed-probes.md#tm20--one-bit-from-a-trigonometric-polynomial) | seed_probes |
| TM21 | proof | TM20 | [For this cosine bank, access to fewer than order √(N/log N) distinct probes per run cannot give constant advantage even with unlimited repetitions.](../complexity/complexity-field-test/promise/seed-probes.md#tm21--a-limit-on-the-number-of-probes-accessible-to-one-run) | seed_probes |
| TM22 | proof | TM21 | [With all cosine probes available, fresh choices and a majority suffice in 12N² blocks in the sign-only interface.](../complexity/complexity-field-test/promise/seed-probes.md#tm22--what-fresh-randomness-can-do) | seed_probes |
| TM23 | proof | TM20 | [In a perturbed bank, any 3N/2 of 4N means determine the answer even over mixtures of addresses. Five checkpoint states implement each fixed probe.](../complexity/complexity-field-test/promise/linear-bank.md#tm23--a-bank-of-individually-weak-measurements) | linear_bank |
| TM24 | proof | TM23,TM22 | [For the perturbed bank the number of probes accessible per run must grow linearly in N, regardless of memory and repetitions.](../complexity/complexity-field-test/promise/linear-bank.md#tm24--why-repetitions-cannot-replace-missing-probes) | linear_bank |
| TM25 | proof | TM24,TM29 | [In the original cosine bank constant advantage requires order N different available probes and order N² blocks. Together they suffice.](../complexity/complexity-field-test/promise/menu-entropy.md) | menu_entropy |
| TM26 | proof | TM21 | [A localized polynomial admits a correction whose size is controlled by squared projection onto the available frequencies.](../complexity/complexity-field-test/promise/cosine-menus.md#tm26--localize-a-signal-and-interpolate-only-its-small-part) | cosine_menus |
| TM27 | proof | TM26 | [A common hidden table distribution bounds advantage by order q/N at every horizon in the original cosine bank.](../complexity/complexity-field-test/promise/cosine-menus.md#tm27--hide-the-correction-in-legal-table-averages) | cosine_menus |
| TM28 | proof | TM27 | [Clipping a rescaled vote attains order q/N advantage after Nq blocks.](../complexity/complexity-field-test/promise/cosine-menus.md#tm28--attaining-the-order-by-clipping-the-average) | cosine_menus |
| TM29 | proof | TM28 | [The optimal advantage at any horizon r is of order min(q,√r)/N. Order N/q possible menus suffice and are necessary for positive advantage.](../complexity/complexity-field-test/promise/menu-entropy.md#tm29--time-menu-size-and-number-of-possible-menus) | menu_entropy |
| TM30 | proof | TM29 | [After deleting the most probable cN/q menus the remaining probability multiplies both the time and menu upper bounds.](../complexity/complexity-field-test/promise/menu-entropy.md#tm30--removing-the-most-likely-menus) | menu_entropy |
| TM31 | proof | TM30 | [A fixed fraction of optimal advantage costs order log(N/q) bits of menu entropy at large N/q. A matching curve includes rare menu choices.](../complexity/complexity-field-test/promise/menu-entropy.md#tm31--pricing-the-entropy-of-the-choice) | menu_entropy |
| TM32 | ready | TM38 | [At exactly q³ blocks is order log log q working bits sufficient to reach order q/N advantage?](../complexity/complexity-field-test/promise/counter-deadline.md#tm38--allocate-the-deadline-from-the-bottom-up) | - |
| TM33 | proof | TM29 | [At the shortest time scale q², attaining order q/N advantage costs order q persistent states.](../complexity/complexity-field-test/promise/menu-entropy.md#tm33--memory-at-the-turning-point) | menu_entropy |
| TM34 | proof | TM7 | [A tree of NOR gates has a uniform bound on all nonlinear coefficients at the inverse scale of its derivative.](../complexity/complexity-field-test/promise/menu-memory.md#tm34--a-tree-for-changing-biases) | menu_memory |
| TM35 | proof | TM34,TM31 | [At each fixed width w at least two, optimal cosine advantage is of order min(q,log(2r)^(w−2))/N. Polynomial time costs asymptotically log log q bits.](../complexity/complexity-field-test/promise/menu-memory.md#tm35--fixed-memory-at-every-horizon) | menu_memory |
| TM36 | proof | TM33 | [A lazy counter with a slot per active state has linear gain of order m and absolute degree-j coefficient sum at most (Cm)^j.](../complexity/complexity-field-test/promise/counter-deadline.md#tm36--a-counter-with-one-active-state-per-slot) | counter_deadline |
| TM37 | proof | TM36,TM35 | [The recursive counter retains its linear gain up to constants on changing streams when averaged over the menu.](../complexity/complexity-field-test/promise/counter-deadline.md#tm37--the-errors-stay-bounded-through-recursion) | counter_deadline |
| TM38 | proof | TM37 | [At q^α blocks, working bits cost (3−α) log₂ q up to bounded error for 2 ≤ α < 3. At cubic time O(√log q) bits suffice. Above cubic the leading cost is log₂ log₂ q.](../complexity/complexity-field-test/promise/counter-deadline.md#tm38--allocate-the-deadline-from-the-bottom-up) | counter_deadline |
| TM39 | proof | TM3 | [One bit of memory gives optimal bias within universal factors of an event separation at scale 1/r for every finite measurement menu and horizon r.](../complexity/complexity-field-test/promise/observation-value.md#tm39--one-bit-prices-evidence-at-frequency-one-over-time) | observation_value |
| TM40 | proof | TM39 | [An optimal equal-prior coin classifier can be monotone at every prescribed width schedule. Scaling the coin bias costs a bounded factor.](../complexity/complexity-field-test/promise/observation-value.md#tm40--ordered-decisions-preserve-arbitrary-width-schedules) | observation_value |
| TM41 | proof | TM40,TM38 | [Two separations of the measurement table give a coin comparison for all width schedules and transfer the polynomial deadline law under a bounded ratio.](../complexity/complexity-field-test/promise/observation-value.md#tm41--a-comparison-valid-at-all-widths) | observation_value |
| TM42 | proof | TM39 | [The directed distance between attainable next-state laws equals the worst loss in any one-use continuation with a bounded message and composes under repeated use.](../complexity/complexity-field-test/promise/measurement-kernels.md#tm42--the-set-of-possible-next-state-laws) | observation_value |
| TM43 | proof | TM42,TM41 | [Agreement for every width-k machine at every horizon and on the entire event separation curve can miss a constant versus vanishing bias gap at larger widths.](../complexity/complexity-field-test/promise/measurement-kernels.md#tm43--all-small-consumers-can-agree-while-larger-ones-separate) | observation_value |
| TM44 | proof | - | [For any fixed number of cuts, all local tables of two total tasks can be isomorphic while randomized memory differs by a linear amount.](../complexity/complexity-field-test/total-cuts.md#tm44--hide-a-computation-from-every-small-partition) | total_cuts |
| TM45 | proof | TM44 | [Any nontrivial monotone family of marked partitions can detect the memory separation on total inputs.](../complexity/complexity-field-test/total-cuts.md#tm45--prescribing-which-partitions-detect-the-cost) | total_cuts |
| TM46 | proof | TM45 | [A backward capacity calculation and sums of bits determine checkpoint feasibility with scheduled erasure up to additive overhead.](../complexity/complexity-field-test/total-cuts.md#tm46--what-survives-when-overwriting-is-allowed) | total_cuts |
| TM47 | proof | - | [Half the rank of the symmetrization suffices up to constant bits for a three-party bilinear task.](../complexity/complexity-field-test/three-blocks.md#tm47--the-part-of-a-bilinear-form-that-three-parties-must-communicate) | three_blocks |
| TM48 | proof | TM47 | [Even with interaction the same rank cost is necessary under a pairwise independent input law.](../complexity/complexity-field-test/three-blocks.md#tm48--a-lower-bound-even-with-interaction) | three_blocks |
| TM49 | proof | TM48 | [On any fixed itinerary, reversible memory divides the rank cost by the number of changes of block.](../complexity/complexity-field-test/three-blocks.md#tm49--reversible-reuse-on-any-itinerary) | three_blocks |
| TM50 | proof | TM48 | [The rank law can hold on binary streams with isomorphic single-cut tables and a constant-space comparison task.](../complexity/complexity-field-test/three-blocks.md#tm50--a-binary-stream-with-identical-cut-tables) | three_blocks |
| TM51 | ready | TM49,TM53 | [For which groups does interactive communication predict one-scan reversible memory up to constant factors?](../complexity/complexity-field-test/three-blocks.md#tm51--which-local-tests-have-to-agree-across-cuts) | - |
| TM52 | proof | - | [A reversible whole-block scan simulates arbitrary interaction with at most exponential memory overhead.](../complexity/complexity-field-test/extra-visit.md#tm52--an-exponential-simulation-bound) | - |
| TM53 | proof | TM52,TM44 | [An extra visit can save an exponential factor even with constant randomized communication at every isolated cut.](../complexity/complexity-field-test/extra-visit.md#tm53--the-exponential-dependence-is-necessary) | extra_visit |
| TM54 | proof | - | [A protocol for three group elements yields a weighted sum of local functions on commutator shifts.](../complexity/complexity-field-test/group-powers.md#tm54--from-communication-to-a-weighted-sum-of-local-functions) | group_powers |
| TM55 | proof | TM54 | [Testing a three-party product in the nth direct power of any finite nonabelian group requires at least order square root of n bits.](../complexity/complexity-field-test/group-powers.md#tm55--approximate-degree-forces-communication) | group_powers |
| TM56 | proof | TM55 | [The weighted decomposition alone admits a Chebyshev approximation at the square-root scale.](../complexity/complexity-field-test/group-powers.md#tm56--why-the-same-estimate-stops-at-square-root) | group_powers |
| TM57 | ready | TM56 | [Can a common partition into transcript boxes force a linear lower bound for nonabelian direct powers?](../complexity/complexity-field-test/group-powers.md#tm57--what-is-missing-from-a-box-decomposition) | - |
| TM58 | proof | TM60 | [Any sublinear group product protocol must have simultaneous exponential nonnegative rank across three local splits on a constant mass of accepting runs.](../complexity/complexity-field-test/split-factor.md#tm58--the-local-test-and-the-transcript-bound) | split_factor |
| TM59 | proof | TM58 | [On the order-eight group a single party restricted to adaptive parity replies forces linear communication.](../complexity/complexity-field-test/split-factor.md#tm59--the-parity-obstruction-on-eight-elements) | split_factor |
| TM60 | proof | - | [An entropy proof of the high-error disjointness rectangle estimate supplies a common pair of test distributions.](../complexity/complexity-field-test/split-factor.md#tm60--the-rectangle-estimate-used-above) | split_factor |
| DT1 | proof | - | [The minimal per-answer depth vectors characterize worst-case costs of all fresh calls returning the full path, even with speculative queries.](../complexity/structural-complexity/calls.md) | calls |
| DT2 | proof | DT1 | [For binary answers the caller needs only the worst-case count.](../complexity/structural-complexity/calls.md#dt2--why-the-third-answer-matters) | calls |
| DT3 | proof | DT1 | [Three answers permit linear versus quadratic loops despite equal worst times and equal optimized means and exponential penalties under every prior.](../complexity/structural-complexity/masked.md) | calls |
| DT4 | proof | DT3 | [A gap g hidden from exponential costs of base z needs at least z to the g inputs. Three replies per question attain the leading exponent.](../complexity/structural-complexity/sensitivity.md) | calls |
| DT5 | proof | DT1 | [For binary identification questions all-prior mean measurements recover every reduced depth vector.](../complexity/structural-complexity/calls.md#dt5--when-all-priors-really-do-suffice) | calls |
| DT6 | proof | DT2 | [Every function of a trit has the same optimal depth under both menus. Excluding one possible answer takes one probe versus n−1.](../complexity/structural-complexity/partial-return.md) | calls |
| DT7 | proof | DT6 | [Partial deadlines give a finite complete invariant when probing one input must finish before the next begins.](../complexity/structural-complexity/partial-return.md#dt7--a-finite-test-for-using-partial-information) | calls |
| DT8 | exact | - | [Seven inputs hide a feasible deadline vector from all optimal mean measurements.](../complexity/structural-complexity/deadlines.md) | calls |
| DT9 | proof | DT7 | [A preview bit invisible to every single-phase test saves h−1 queries with one return to the device.](../complexity/structural-complexity/returning.md) | calls |
| DT10 | proof | DT9 | [The least initial credit for online simulation equals the maximum extra cost of replacement over all interleaved clients.](../complexity/structural-complexity/online.md) | online |
| DT11 | ready | DT4 | [Can binary replies achieve the sharp exponent for hiding a deadline from exponential penalties?](../complexity/structural-complexity/sensitivity.md#open-issue) | - |
| DT12 | proof | DT9 | [If the required answer fixes every probe reply, testing each question separately suffices for arbitrary interleaving.](../complexity/structural-complexity/returning.md#dt12--a-case-where-even-unlimited-returns-are-easy) | - |
| DT13 | proof | DT10 | [One Boolean client with a polynomial-length promised binary input exposes the entire cost of replacement.](../complexity/structural-complexity/boolean-test.md) | online |
| DT14 | proof | DT13,DT6 | [A one-bit task attains the full gap of n−1 probes for the trit menus, with costs 3n and 2n+1.](../complexity/structural-complexity/replacement-cost.md) | online |
| DT15 | proof | DT13 | [Replacement costs add under independent products. An unchanged helper cancels.](../complexity/structural-complexity/replacement-cost.md#dt15--additivity-and-cancellation) | online |
| DT16 | proof | DT10,DT18 | [A single total Boolean test of polynomial length detects every positive replacement cost.](../complexity/structural-complexity/short-test.md) | composition |
| DT17 | proof | DT14 | [Two independent parities already realize the optimal trit gap with a total Boolean task.](../complexity/structural-complexity/replacement-cost.md#dt17--two-unrestricted-parities) | online |
| DT18 | proof | DT10 | [Adding a fixed offset to any finite search cost gives a Boolean cost. One total Boolean test per source detects every positive replacement cost.](../complexity/structural-complexity/unrestricted.md) | online |
| DT19 | proof | DT10 | [With private coins and zero error, simulation must explain every experiment by the same distribution of source inputs. A finite linear program gives the exact supremum.](../complexity/structural-complexity/private-coins.md) | expected |
| DT20 | proof | DT19 | [The replacement order can reverse for all callers when private coins become available and cost is measured in worst expectation.](../complexity/structural-complexity/erasures.md) | composition |
| DT21 | proof | DT19,DT20 | [Two finite devices have replacement price 1/8, unattained by every finite client. Approaching it to within ε costs order 1/ε.](../complexity/structural-complexity/unattained.md) | composition |
| DT22 | proof | DT19,DT21 | [At source budget r the general deficit is at most a pair-dependent constant divided by r. This order is sharp.](../complexity/structural-complexity/rate.md) | - |
| DT23 | proof | DT19,DT15 | [Independent randomized replacement costs add even when the supremum is unattained.](../complexity/structural-complexity/rate.md#dt23--independent-prices-still-add) | - |
| DT24 | proof | DT22 | [Finite attainment is decidable using a game with two terminal charges and rational linear inequalities.](../complexity/structural-complexity/attainment.md) | attainment |
| DT25 | proof | DT24 | [Deciding attainment on explicit tables takes at most singly exponential time. A double exponential bounds the external menu of some attaining client.](../complexity/structural-complexity/attainment-size.md) | - |
| DT26 | proof | DT19,DT20,DT21 | [With O(n) rows and probes, a fixed gap of 1/8 requires order F_n queries to realize fully and order 1/(ε+1/F_n) to within ε.](../complexity/structural-complexity/accessibility.md) | accessibility |
| DT27 | proof | DT26 | [Every maximizer induces the same Fibonacci distribution of first probes under hard inputs. Its optimal budget is pinned within five queries.](../complexity/structural-complexity/forced-law.md) | accessibility |
| DT28 | ready | DT26,DT25 | [Can the minimum attaining cost reach an exponential in the dense table bit length?](../complexity/structural-complexity/accessibility.md#what-grows-exponentially) | - |
| DT29 | proof | DT23,DT27 | [For k copies of one fixed pair, a constant total deficit costs order k jointly and order k² separately. The Fibonacci family gives the analogous separation at exact attainment.](../complexity/structural-complexity/shared-budget.md) | shared |
| DT30 | proof | DT29 | [Every hard external input at full advantage admits an output valid for every sign vector. The minimum external menu has order k + F_n.](../complexity/structural-complexity/intrinsic.md) | shared |
| DT31 | proof | DT30 | [On total search relations with no external input, the eight-sign device achieves ratios arbitrarily close to 9/8. No finite task attains it.](../complexity/structural-complexity/noisy-address.md) | noisy |
| DT32 | proof | DT31,DT20 | [For binary devices transitive within each answer, one experiment determines the sharp intrinsic ratio against erasures.](../complexity/structural-complexity/experiment-ratio.md) | experiment |
| DT33 | proof | DT32 | [For one minority sign the reversal starts at seven positions. At three the optimum needs adaptive stopping.](../complexity/structural-complexity/experiment-ratio.md#dt33--a-threshold-and-a-genuinely-adaptive-optimum) | experiment |
| DT34 | ready | DT32 | [Without symmetry is the minimum over pairs of row laws still the sharp ratio coefficient?](../complexity/structural-complexity/experiment-ratio.md#where-symmetry-enters) | - |
| DT35 | ready | DT31 | [Can the eight-sign source beat the erasure device on a total Boolean function of the signs alone?](../complexity/structural-complexity/noisy-address.md#parameters-and-scope) | - |
| DT36 | ready | DT31 | [How small can a witnessing block be and what is the limiting maximum advantage per copy?](../complexity/structural-complexity/intrinsic.md#dt31--the-intrinsic-comparison) | - |
| DT37 | proof | DT32 | [Three probes and six rows separate the two optimization orders. Beating the lower expression requires correlations in every hard answer distribution.](../complexity/structural-complexity/prior-gap.md) | prior |
| DT38 | proof | DT31 | [At eight positions a Boolean reversal is impossible through ten signs, for any symmetric function, or if every certificate fixes at least 5k/26 signs.](../complexity/structural-complexity/boolean-barriers.md) | defects |
| DT39 | proof | DT33 | [The exact expected price per good literal while finding a unique defect is 1/2 + 2/m + 1/m² for a word with one minority.](../complexity/structural-complexity/defect-search.md) | defects |
| DT40 | proof | DT39 | [The noisy device wins on a total Boolean function at nine positions. This is sharp for ORs of disjoint ANDs.](../complexity/structural-complexity/defect-search.md#comparing-the-boolean-costs) | defects |
| DT41 | ready | DT37 | [For the six-row device can correlated signs force a ratio above the smaller bound?](../complexity/structural-complexity/prior-gap.md#when-the-smaller-bound-already-suffices) | - |
| DT42 | proof | DT1 | [Forgetting branch times can turn T into T(T+1)/2. Among downward budget classes containing linear cost, stability forces every polynomial.](../complexity/structural-complexity/forgetting.md) | forgetting |
| DT43 | proof | DT1 | [The worst full-path cost ratio is the least multiplicative factor matching all feasible deadline vectors.](../complexity/structural-complexity/forgetting.md#dt43--what-if-we-can-afford-a-constant-factor) | forgetting |
| DT44 | proof | DT43 | [For fixed q answers the sharp constant-factor summary length is (q−1) log log D plus bounded terms. Growing alphabets can require exponentially many bits.](../complexity/structural-complexity/forgetting.md#dt44--how-many-bits-must-an-approximate-summary-keep) | forgetting |
| DT45 | proof | DT7 | [With polynomially many possible answers, exclusion costs characterize polynomial replacement in every interleaved search client.](../complexity/structural-complexity/exclusion.md) | exclusion |
| DT46 | proof | DT45,DT6 | [For single-valued clients on polynomial answer alphabets the corresponding complete tests are Boolean functions.](../complexity/structural-complexity/exclusion.md#dt46--the-answer-changes-for-single-valued-tasks) | exclusion |
| DT47 | proof | DT45 | [Two devices tie on every standalone relation but cost 3 versus N with one lookup table. Two tagged copies also suffice.](../complexity/structural-complexity/commitment.md) | exclusion |
| DT48 | proof | DT47 | [The separation survives binary probes and a variant charging uniform callers for writing and executing requests to finite private services.](../complexity/structural-complexity/commitment.md#dt48--charging-for-the-requests) | exclusion |
| DT49 | proof | DT10 | [A path search permitting abandoned attempts characterizes polynomial substitution at arbitrary alphabet size.](../complexity/structural-complexity/exclusion.md#dt49--a-complete-test-with-no-alphabet-bound) | exclusion |
| DT50 | proof | DT47,DT49 | [For a unique bit, standalone search transfer costs at most logarithmically many rounds in a monochromatic cover size.](../complexity/structural-complexity/rectangle-transfer.md) | rectangles |
| DT51 | proof | DT44 | [One minimum-product timing profile bounds summary length by (q−1) log(1+log D) plus a single exponential in q.](../complexity/structural-complexity/forgetting.md#dt51--growing-the-alphabet-and-the-cost-together) | forgetting |
| DT52 | proof | DT50 | [With arbitrary replies, identical standalone costs allow a sharp logarithmic gap in the answer count for equality.](../complexity/structural-complexity/gates.md#dt52--an-equality-test) | rectangles |
| DT53 | proof | DT52 | [Protecting partial reads gives a quadratic equality gap with binary probes and constant-factor standalone transfer.](../complexity/structural-complexity/gates.md#dt53--binary-replies) | rectangles |
| DT54 | proof | DT53 | [Allowing both bits as valid on some inputs restores an exponential gap with binary probes.](../complexity/structural-complexity/gates.md#dt54--two-permissible-outputs) | rectangles |
| DT55 | proof | DT46,DT50 | [Identical costs of all standalone functions permit an exponential jump for equality with binary replies.](../complexity/structural-complexity/functions-only.md) | transfer |
| DT56 | proof | DT54 | [One private path per strategy gives identical standalone costs for both binary separations, even with arbitrary jumps.](../complexity/structural-complexity/private-paths.md) | rectangles |
| DT57 | proof | DT56,DT55 | [The exact quadratic equality gap survives polynomial addresses, polynomial storage and polynomial probe evaluation.](../complexity/structural-complexity/compact-lists.md) | transfer |
| DT58 | proof | DT50,DT54 | [Forbidden regions control transfer for relations. Unique outputs of arbitrary range still have quadratic transfer for binary probes.](../complexity/structural-complexity/rectangle-transfer.md#dt58--what-if-the-output-is-ambiguous) | rectangles |
| DT59 | proof | DT55 | [In the grouped example a linear equality lower bound needs nearly linear address length on the replacement.](../complexity/structural-complexity/functions-only.md#dt59--why-a-short-address-changes-this-example) | transfer |
| DT60 | ready | DT77,DT72 | [Do arbitrary large promised helpers defeat polynomial transfer for unique bits with short B addresses?](../complexity/structural-complexity/helper-cube.md#remaining-question) | - |
| DT61 | proof | DT59 | [Short B addresses and polynomial transfer of standalone functions imply polynomial transfer for any equality client.](../complexity/structural-complexity/short-equality.md) | transfer |
| DT62 | proof | DT61 | [The same holds whenever individual nonconstant rows can be recognized cheaply, including sparse Boolean columns.](../complexity/structural-complexity/short-equality.md#dt62--cheap-recognition-of-individual-rows) | transfer |
| DT63 | ready | DT66 | [Does the exact quadratic gap persist with polynomial menu sizes? Unbounded loss is possible.](../complexity/structural-complexity/menu-size.md#dt63-remains-open) | - |
| DT64 | proof | DT62 | [For helpers with polynomial description length, short addresses and function transfer suffice for any unique output.](../complexity/structural-complexity/helper-size.md) | helpers |
| DT65 | proof | DT64 | [An unrestricted helper bit string can be arbitrarily long. Progress counts unread positions on opposite leaves.](../complexity/structural-complexity/helper-cube.md) | helpers |
| DT66 | proof | DT57 | [Linear menu sizes bound the replacement factor. Any unbounded monotone allowance above linear can permit unbounded loss.](../complexity/structural-complexity/menu-size.md) | helpers |
| DT67 | proof | DT65 | [Boolean standalone tests alone suffice for DT64 and DT65 by encoding sparse disagreements.](../complexity/structural-complexity/helper-cube.md#dt67--standalone-bits-already-suffice) | helpers |
| DT68 | proof | DT67 | [Keeping just enough of the promise to rule out conflicting paths suffices if that projection has a short description.](../complexity/structural-complexity/conflict-core.md) | helpers |
| DT69 | proof | DT68 | [Standalone bit transfer suffices for arbitrary products of small-description blocks and 2-CNF promises.](../complexity/structural-complexity/patches.md) | patches |
| DT70 | proof | DT69 | [Transfer also holds for sparse parity probes on hidden independent bits, including every graph of edge differences.](../complexity/structural-complexity/graph-helper.md) | patches |
| DT71 | proof | DT70 | [All affine helper promises transfer. Integral projection ranks allow a single frozen test at the original depth.](../complexity/structural-complexity/affine-helper.md) | rank_helper |
| DT72 | proof | DT71 | [Standalone tests transfer for hidden orders and partitions even with incomplete comparison menus, and for arbitrary downward-closed bit promises.](../complexity/structural-complexity/relational-helper.md) | relational |
| DT73 | proof | DT69 | [A hidden choice among exponentially many products transfers with a common block partition and short descriptions per block and choice.](../complexity/structural-complexity/hidden-choice.md) | hidden_choice |
| DT74 | proof | DT73 | [Solvers on K subpromises give a solver on their union at the sum of costs plus one source run.](../complexity/structural-complexity/hidden-choice.md#a-union-rule-with-no-common-partition) | - |
| DT75 | proof | DT74,DT68 | [A hidden matching defeats common and sparse witnesses on a fixed source tree even though the task transfers.](../complexity/structural-complexity/matching-barrier.md) | hidden_choice |
| DT76 | proof | DT75,DT69 | [Path-by-path agreement suffices for unions of 2-CNF promises if testing a record for a forced answer is cheap.](../complexity/structural-complexity/path-tests.md) | path_tests |
| DT77 | proof | DT76 | [Hidden signed matchings transfer for fixed binary polynomial degree or known monotone directions on each mode.](../complexity/structural-complexity/path-tests.md#when-the-predicate-is-cheap) | path_tests |
| DT78 | proof | DT58,DT56 | [Separate search bounds suffice for any number of independent replacements with a unique result. Timed search gives a sharp quadratic bound.](../complexity/structural-complexity/many-devices.md) | many |
| DT79 | proof | DT42,DT7 | [Identical costs for all standalone search tasks still allow a four-label loop to rise from T to T(T+1)/2.](../complexity/structural-complexity/branch-search.md) | many |
| DT80 | proof | - | [With d simultaneous budgets, agreement at every fixed price can lose d. Unit local replicas lower the sharp loss to order log d / log log d.](../complexity/structural-complexity/prices.md) | prices |
| DT81 | proof | DT78,DT79,DT56 | [Every standalone search can transfer with uniformly vanishing relative overhead while one Boolean task on independent devices requires nearly cubic depth.](../complexity/structural-complexity/hidden-bank.md) | hidden_bank |
| DT82 | proof | DT80 | [If one reply can commit C units to a resource, the worst peak grows as C log d / log(C log d) despite unit reads.](../complexity/structural-complexity/prices.md#how-much-work-must-be-committed-at-once) | prices |
| DT83 | proof | - | [Thresholds maximize whole-input guessing and every list size at every prior and budget, yet a specified bit can require logarithmically many reads.](../complexity/structural-complexity/entropy-menus.md) | entropy_menus |
| DT84 | proof | DT83 | [Exact one-read Shannon scores over all priors recover the binary menu without private rows. Balanced tests have sharp resolution.](../complexity/structural-complexity/entropy-menus.md#dt84--one-exact-shannon-experiment-per-proposed-split) | entropy_menus |
| DT85 | proof | DT80 | [One parity choosing a second batch makes unit bank feasibility NP-complete with three replicas, even with unrestricted read order.](../complexity/structural-complexity/bank-games.md#dt85--one-feedback-bit) | bank_games |
| DT86 | proof | DT85 | [With repeated feedback the placement problem is PSPACE-complete for a fixed Boolean function family and up to three replicas per bit.](../complexity/structural-complexity/bank-games.md#dt86--repeated-feedback) | bank_games |
| DT87 | proof | DT84 | [Arbitrarily accurate inverse-polynomial Shannon agreement at every prior and depth can hide one versus linear cost with short addresses.](../complexity/structural-complexity/entropy-menus.md#dt87--near-equality-at-every-prior-and-budget) | entropy_menus |
| DT88 | proof | DT86 | [With at most two replicas, feasible bank configurations at every node of an explicit request graph are described by positive 2-CNF.](../complexity/structural-complexity/bank-games.md#dt88--two-replicas-close-under-composition) | bank_games |
| DT89 | proof | DT86 | [One-read capacities can force linear controller memory even when all remaining Boolean output functions at the cut agree.](../complexity/structural-complexity/bank-games.md#dt89--remembering-where-the-reads-went) | bank_games |
| DT90 | proof | DT88,DT89,DT83 | [With limited bank reuse and optimal time, covering codes give the exact cut cost and the asymptotic peak memory rate.](../complexity/structural-complexity/bank-memory.md) | bank_games |
| DT91 | proof | DT90 | [The peak memory rate survives every extra read permitted by the bank limits.](../complexity/structural-complexity/last-level.md) | last_level |
| DT92 | proof | DT86,DT88 | [With two options per request, one designated bank of capacity two makes feasibility PSPACE-complete.](../complexity/structural-complexity/one-repeat.md#dt92--one-designated-bank) | one_repeat |
| DT93 | proof | DT92 | [Allowing the controller to choose which bank to read twice also gives PSPACE-complete feasibility.](../complexity/structural-complexity/one-repeat.md#dt93--the-controller-may-choose-the-repeat) | one_repeat |
| DT94 | proof | DT93 | [On explicit compulsory trees either one-repeat problem is NP-complete and polynomial for a fixed number of leaves.](../complexity/structural-complexity/one-repeat.md#dt94--how-the-possible-futures-are-represented) | one_repeat |
| DT95 | proof | DT88 | [A branching continuation can separate histories that every fixed path accepts together. Pairwise compatibility suffices with unit banks and two choices.](../complexity/structural-complexity/continuations.md) | continuations |
| DT96 | proof | DT95,DT93 | [With one allowed repeat every proper subfamily can merge while the full family fails, even on explicit trees.](../complexity/structural-complexity/continuations.md#dt96--one-repeat-removes-every-fixed-bound) | continuations |
| DT97 | proof | DT94 | [With p leaves and a designated bank of capacity c, projection gives a search with at most 2 to the cp leaves times polynomial work.](../complexity/structural-complexity/continuations.md#dt97--few-possible-paths-with-a-designated-bank) | continuations |
| DT98 | proof | DT91 | [Polynomial-time construction and slowly growing per-step circuits attain the leading controller memory rate.](../complexity/structural-complexity/bank-updates.md) | continuations |
| DT99 | proof | DT94,DT97 | [A movable repeat on an explicit tree is fixed-parameter tractable in the leaf count via overlapping budgets on soft clauses.](../complexity/structural-complexity/path-budgets.md) | path_budgets |
| DT100 | proof | DT96 | [With one repeat on a fixed future path, two singleton pasts suffice to witness failure. Pasts of size two have no finite witness bound.](../complexity/structural-complexity/path-witnesses.md#dt100--one-fixed-path) | path_witnesses |
| DT101 | proof | DT99 | [When added unary constraints break a multi-budget 2-CNF problem, a subset bounded in the total budget suffices.](../complexity/structural-complexity/path-witnesses.md#dt101--a-small-set-of-pins) | path_witnesses |
| DT102 | proof | DT100,DT101 | [Leaf count bounds witness size for singleton pasts and parameterizes the merge algorithm for arbitrary past sets.](../complexity/structural-complexity/path-witnesses.md#dt102--how-many-pasts-are-needed) | path_witnesses |
| DT103 | proof | DT106 | [No polynomial in the leaf count bounds the number of singleton histories needed to witness a failed merge.](../complexity/structural-complexity/threshold-witnesses.md) | threshold_witnesses |
| DT104 | proof | DT101 | [A minimal incompatible family of unary constraints has size at most twice exp(k) for any downward closed rule allowing at most k binary clause violations.](../complexity/structural-complexity/threshold-witnesses.md#dt104--rounding-almost-unanimous-choices) | threshold_witnesses |
| DT105 | proof | DT104 | [With k disjoint clause budgets of one, 2^(k+1) unary constraints can all be indispensable.](../complexity/structural-complexity/threshold-witnesses.md#dt105--exponential-lower-bound-for-pins) | threshold_witnesses |
| DT106 | proof | DT102,DT104,DT105 | [For p future paths the maximum minimal obstruction with singleton histories is between 2^p and 2(1+e)^p.](../complexity/structural-complexity/threshold-witnesses.md#dt106--from-colors-to-histories) | threshold_witnesses |
| DT107 | ready | DT106 | [Are the binary tree witnesses extremal for unary constraints and singleton histories?](../complexity/structural-complexity/threshold-witnesses.md#dt106--from-colors-to-histories) | - |
| DT108 | proof | DT29 | [The replacement advantage is at most one eighth times the expected number of touched coordinates on a worst simulation input.](../complexity/structural-complexity/pooled-access.md#dt108--necessary-budgets) | pooled_access |
| DT109 | proof | DT108 | [The shared prefix task has exact target cost M+9k/2. The same lower bound survives certificates issued after reading the packets.](../complexity/structural-complexity/pooled-access.md#dt109--one-ordinary-prefix-suffices) | pooled_access |
| DT110 | proof | DT109 | [One audit across k devices reaches gap at least k/8−1 at cost at most 35k/8+1. Fibonacci devices can dispense with the fixed prefix at k ≥ 64S−7.](../complexity/structural-complexity/pooled-access.md#dt110--when-can-the-fixed-prefix-disappear) | pooled_access |
| DT111 | proof | DT47 | [At q labels the maximal loss under exact agreement on every standalone relation has linear order in q.](../complexity/structural-complexity/choice-budget.md) | choice_budget |
| DT112 | proof | DT111 | [The number of distinct slots reachable after a lookup gives the exact cost. Identical request counts can hide a linear versus square-root separation.](../complexity/structural-complexity/choice-budget.md#dt112--how-many-different-tests-can-still-be-reached) | choice_budget |
| DT113 | proof | DT111,DT56 | [The linear loss in label count survives binary probes and equality of every standalone optimum via adjacent miss and hit weights.](../complexity/structural-complexity/choice-budget.md#dt113--the-same-linear-loss-with-one-bit-per-probe) | choice_budget |
| DT114 | ready | DT128,DT121 | [Can a different binary device give a linear loss with polynomially many probes available and all standalone optima equal?](../complexity/structural-complexity/library-loss.md) | - |
| DT115 | proof | DT117 | [One probe per device is the least limiting source cost for full limiting per-device advantage on the eight-sign pair.](../complexity/structural-complexity/hamming-tests.md#dt117--the-whole-limiting-budget-curve) | hamming_tests |
| DT116 | proof | DT110 | [Binary tests of Hamming distance give source cost at most k plus order √k and replacement cost at least 9k/8 minus order √k.](../complexity/structural-complexity/hamming-tests.md#dt116--a-finite-bound-with-binary-external-probes) | hamming_tests |
| DT117 | proof | DT116,DT108 | [At source budget ρk the limiting price per copy is min(ρ,1)/8 under any superlinear external menu allowance.](../complexity/structural-complexity/hamming-tests.md#dt117--the-whole-limiting-budget-curve) | hamming_tests |
| DT118 | proof | DT113,DT57 | [A delayed binary plan admits polynomial block lengths and polynomial private storage even with exponentially long probe addresses.](../complexity/structural-complexity/compact-rows.md#dt118--a-binary-plan-that-fits-in-polynomial-space) | compact_rows |
| DT119 | proof | DT118 | [Sharing lookup bits on polynomial graphs preserves the linear gap with a polynomial helper and polynomial private storage throughout.](../complexity/structural-complexity/compact-rows.md#dt119--a-polynomial-helper-with-exponentially-many-possible-lookups) | compact_rows |
| DT120 | proof | DT119 | [Even adaptive use of a sublibrary of independent plans needs exponentially many address bits to match all standalone search optima.](../complexity/structural-complexity/compact-rows.md#dt120--why-pruning-the-plans-cannot-finish-the-job) | compact_rows |
| DT121 | proof | DT119 | [With polynomial address length, the linear gap survives exact agreement on standalone optima witnessed by programs within a prescribed polynomial clock.](../complexity/structural-complexity/compact-rows.md#dt121--which-standalone-programs-require-that-library) | - |
| DT122 | ready | DT137 | [Can a linear external menu attain full limiting advantage at unit slope using logarithmic or heavier sublinear verification?](../complexity/structural-complexity/shared-verification.md#dt137--adaptive-access-needs-logarithmically-many-extra-replies) | - |
| DT123 | proof | DT115,DT31 | [Full limiting advantage at unit slope and linear menu forces sublinear entropy of the certificate on any near-hard distribution.](../complexity/structural-complexity/sparse-certificates.md#dt123--counting-partial-assignments-including-their-addresses) | sparse_certificates |
| DT124 | proof | DT123 | [For uniform signs, prediction within k/8 plus sublinear errors needs k minus sublinear certificate entropy even with sublinear verification work.](../complexity/structural-complexity/sparse-certificates.md#dt124--why-recovering-the-prediction-costs-a-whole-bit-per-sign) | sparse_certificates |
| DT125 | proof | DT124,DT116 | [For these prediction tasks k/log₂(m/k) expected external reads are sharp to leading constant when the logarithm diverges and is sublinear in k.](../complexity/structural-complexity/sparse-certificates.md#dt125--matching-the-count-with-one-test-per-block) | sparse_certificates |
| DT126 | proof | DT120 | [A covering family can be made sparse against many selection rules at once, even after blacklisting half the labels.](../complexity/structural-complexity/library-loss.md#dt126--a-family-of-tests-missed-by-many-selection-rules) | library_loss |
| DT127 | proof | DT126 | [Protecting one label per nearly completed edge defeats adaptive combinations of partial plans.](../complexity/structural-complexity/library-loss.md#dt127--preventing-combinations-of-partial-plans) | library_loss |
| DT128 | proof | DT127,DT121 | [Independent plans with polynomial address length lose a factor at least of order q/log q on some polynomially described standalone task.](../complexity/structural-complexity/library-loss.md#dt128--the-cost-of-limiting-request-length) | library_loss |
| DT129 | proof | DT125 | [Under uniform signs and expensive unguided search among M addresses, a noisy list needs expected length at least M to the power 7/16 minus vanishing exponent.](../complexity/structural-complexity/noisy-shortlists.md#dt129--an-unguided-search-bound) | noisy_shortlists |
| DT130 | proof | DT129 | [General binary feedback and rejection-only submissions have different necessary lengths after noisy sampling.](../complexity/structural-complexity/noisy-shortlists.md#dt130--what-counts-as-a-submission) | noisy_shortlists |
| DT131 | proof | DT130 | [The largest block sum example attains the noisy list exponent 7/16 but the target can use a vanishing sample of perfect signs.](../complexity/structural-complexity/noisy-shortlists.md#dt131--a-sharp-noisy-list-can-still-be-easy-for-the-replacement) | noisy_shortlists |
| DT132 | proof | DT130 | [A posterior-weighted search transfers cheap noisy lists to a partial exact observation under arbitrary joint priors.](../complexity/structural-complexity/posterior-lists.md#dt132--transferring-a-list-by-a-posterior-calculation) | posterior_lists |
| DT133 | proof | DT132,DT31 | [Retaining the first mask during fallback saves 9/32 times k per unit of early success probability, up to lower-order and verification costs.](../complexity/structural-complexity/posterior-lists.md#dt133--pay-for-a-preview-only-once) | posterior_lists |
| DT134 | proof | DT133,DT123,DT131 | [Full limiting price at unit slope rules out even occasional success of sublinear-cost noisy lists when total checking cost is linear.](../complexity/structural-complexity/posterior-lists.md#dt134--what-a-hard-search-would-have-to-reveal) | posterior_lists |
| DT135 | proof | DT132 | [A partial preview recovers all frequently requested probes in a small hidden set with polynomial overhead.](../complexity/structural-complexity/shared-verification.md#dt135--transferring-the-probes-that-matter-often) | shared_verification |
| DT136 | proof | DT135,DT134 | [Arbitrarily many certificates may share physical probes. Full replacement price still forbids cheap noisy searches for sufficiently narrow certificates.](../complexity/structural-complexity/shared-verification.md#dt136--many-candidate-checks-using-the-same-physical-probes) | shared_verification |
| DT137 | proof | DT136 | [With a linear menu and full limiting price, even adaptive source verification needs order log k or more additional replies at every fixed positive quantile.](../complexity/structural-complexity/shared-verification.md#dt137--adaptive-access-needs-logarithmically-many-extra-replies) | shared_verification |
| DT138 | proof | DT80,DT82,DT139,DT140 | [Fixed timetables, adaptive starts and preview of the current reference have three different optimal peak laws.](../complexity/structural-complexity/repricing.md#dt138--three-timing-rules) | repricing |
| DT139 | proof | DT80 | [A tournament inside fixed intervals forces a larger peak than changing prices in response to actual loads.](../complexity/structural-complexity/repricing.md#dt139--fixed-timetables-and-feedback-from-past-loads) | repricing |
| DT140 | proof | DT80 | [Two stages of sparse price changes attain the full preview order even with arbitrarily small fractional requests.](../complexity/structural-complexity/repricing.md#dt140--using-the-current-reference-sparingly) | repricing |
| DT141 | proof | DT138 | [With k price intervals and current preview the optimal peak is asymptotic to d/k plus ln d over ln ln d uniformly in k.](../complexity/structural-complexity/repricing.md#dt141--the-two-costs-add-to-leading-order) | repricing |
| DT142 | proof | DT141 | [With B bits of preview per tick the additional term in the peak bound has order log of one plus d over B+1.](../complexity/structural-complexity/preview.md#dt142--bits-of-preview-versus-opportunities-to-react) | repricing |
| DT143 | proof | DT142 | [At unrestricted revision frequency, B bits per tick and d+B total instantaneous bits give the same sharp leading peak.](../complexity/structural-complexity/preview.md#dt143--per-tick-and-total-communication-have-the-same-leading-law) | repricing |
| DT144 | proof | DT145,DT146,DT147 | [All three costs add to leading order with a per-tick cap. Pooling bits across ticks can save a factor of two.](../complexity/structural-complexity/joint-preview.md) | joint_preview |
| DT145 | proof | DT141,DT143 | [Loading a few banks while preserving their full reference budgets lets all three lower bounds apply to one winner.](../complexity/structural-complexity/joint-preview.md#dt145--three-contributions-on-a-single-winning-bank) | joint_preview |
| DT146 | proof | DT142,DT143 | [Sparse resets with nearly doubling prices match the sum of revision, preview and rounding costs uniformly.](../complexity/structural-complexity/joint-preview.md#dt146--prices-with-few-revisions-and-sparse-messages) | joint_preview |
| DT147 | proof | DT145,DT146 | [The leading peak for a total budget of at least one bit per tick on average is the smaller of two explicit costs.](../complexity/structural-complexity/joint-preview.md#dt147--pooling-communication-changes-the-leading-cost) | joint_preview |
| DT148 | proof | DT149,DT150 | [With fewer total bits than ticks, the leading peak obeys a square-root law at the revision threshold.](../complexity/structural-complexity/scarce-preview.md#dt148--a-square-root-law) | scarce_preview |
| DT149 | proof | DT145,DT147 | [An unused continuation forces the controller to reserve capacity on almost all loaded banks.](../complexity/structural-complexity/scarce-preview.md#dt149--a-threat-from-a-possible-future) | scarce_preview |
| DT150 | proof | DT146,DT147 | [Moving many banks together on a threshold crossing attains the shared revision budget.](../complexity/structural-complexity/scarce-preview.md#dt150--refresh-many-banks-when-one-becomes-urgent) | scarce_preview |
| DT151 | proof | - | [In every finite binary game the exact mutual information cost to raise optimal error from v to q is binary relative entropy.](../complexity/structural-complexity/expectation.md#dt151--the-information-needed-to-change-the-error) | expectation |
| DT152 | proof | ER135,DT151 | [A binary message selects between two tests on one sampled program. For parity on at least two bits it is strictly weaker than one bit of mutual information.](../complexity/structural-complexity/expectation.md#dt152--a-bit-of-information-and-a-binary-message) | expectation |
| DT153 | proof | DT151,DT152 | [Pooling message bits across separate programs attains the information rate for a prescribed fraction of failures.](../complexity/structural-complexity/expectation.md#dt153--when-many-messages-can-share-a-budget) | expectation |
| DT154 | proof | DT153 | [At the optimal message rate, finding parity failures through final answers requires at least linearly many probes per tree in the worst case.](../complexity/structural-complexity/expectation.md#dt154--the-cost-of-computing-the-message) | expectation |
| DT155 | proof | DT156 | [At the exact information rate, encoding parity failures requires exponentially many probes per row.](../complexity/structural-complexity/rate-probes.md#dt155--exact-rate-requires-exponentially-many-probes) | rate_probes |
| DT156 | proof | DT154 | [Optimal compression imposes simultaneous weight equalities before every adaptive probe, even with interleaving.](../complexity/structural-complexity/rate-probes.md#dt156--what-optimal-compression-forces-at-every-probe) | rate_probes |
| DT157 | proof | DT154 | [A small excess message rate permits bounded probes per row, with a sharp inverse dependence and leading constant when the excess dominates the reciprocal input length.](../complexity/structural-complexity/rate-probes.md#dt157--paying-a-little-extra-for-the-message) | rate_probes |
| DT158 | proof | DT157,DT160 | [Exponential work at the encoder occurs exactly at exponentially small message excess for parity failures.](../complexity/structural-complexity/rare-changes.md#dt158--the-exponential-scale) | rare_changes |
| DT159 | proof | DT156 | [Excess rate bounds a mixture divergence at chosen local histories and controls squared weight changes along many edges.](../complexity/structural-complexity/rare-changes.md#dt159--a-divergence-budget-at-a-chosen-observation) | rare_changes |
| DT160 | proof | DT159 | [Removing low-degree vertices and integrating a cube boundary bound controls the probability of selecting lost points.](../complexity/structural-complexity/rare-changes.md#dt160--a-large-remaining-graph-controls-the-next-choice) | rare_changes |
| DT161 | ready | DT158 | [Does inverse-square message excess require quadratically many probes, or can adaptive probes save a factor?](../complexity/structural-complexity/rare-changes.md#dt161--can-small-excess-pay-for-adaptivity) | - |
| DT162 | proof | DT81 | [The cubic exponent is necessary with logarithmic probe addresses, polynomial-size private inputs and a unique Boolean result.](../complexity/structural-complexity/omitted-column.md#dt162--the-cubic-exponent-with-logarithmic-addresses) | omitted_column |
| DT163 | proof | DT162 | [Exact equality of all standalone search depths permits a nearly cubic change in the cost of a total Boolean answer.](../complexity/structural-complexity/exact-depths.md) | exact_depths |
| DT164 | ready | DT200,DT201,DT78 | [Does simultaneous replacement under constant-factor search transfer require cubic cost or is a logarithmic saving universal?](../complexity/structural-complexity/many-devices.md#how-close-to-cubic) | - |
| DT165 | proof | DT185,DT173 | [At inverse-square precision, agreement of all optimal Shannon scores rules out growing randomized cost for one added predicate.](../complexity/structural-complexity/protected-samples.md) | protected_samples |
| DT166 | proof | DT84 | [For one missing split with side sizes a at most b, optimizing the prior gives a maximum Shannon gap of order 1/(a²b).](../complexity/structural-complexity/tilted-entropy.md#dt166--the-best-prior-for-exposing-a-missing-split-up-to-constants) | tilted_entropy |
| DT167 | proof | DT166 | [One-call Shannon comparisons to precision ε for all priors give a randomized replacement with worst-input error O((εm²)^(1/3)) for m-bit addresses.](../complexity/structural-complexity/tilted-entropy.md#dt167--from-approximate-scores-to-replacing-an-actual-call) | tilted_entropy |
| DT168 | proof | DT167,DT87 | [The inverse-square precision threshold for constant one-call error is sharp even testing all priors and all budgets.](../complexity/structural-complexity/tilted-entropy.md#dt168--the-fixed-error-threshold-is-sharp-even-with-all-budgets) | tilted_entropy |
| DT169 | proof | DT166,DT167 | [A polynomial-size menu forces the cube-root exponent on the Shannon gap up to address factors, with exact scores from depth two onward.](../complexity/structural-complexity/tilted-entropy.md#dt169--the-exponent-in-the-error-bound-is-also-necessary) | tilted_entropy |
| DT170 | proof | DT78,DT56,DT81 | [Testing every search problem with up to q distinct deadlines gives sharp simultaneous replacement exponent 2+1/q under bounded stretch.](../complexity/structural-complexity/deadline-levels.md) | deadline_levels |
| DT171 | proof | DT167 | [The least address length for universal one-call Shannon error ε has order log log N plus the minimum of N and the inverse square root of ε.](../complexity/structural-complexity/universal-entropy.md#dt171--the-address-length-for-universal-one-call-scores) | universal_entropy |
| DT172 | proof | DT171,DT83 | [At inverse-square precision one-call Shannon scores can hide a predicate costing order log N even with randomized error.](../complexity/structural-complexity/universal-entropy.md#dt172--a-hidden-bit-at-the-inverse-square-threshold) | universal_entropy |
| DT173 | proof | DT172 | [The same hidden cost survives comparison at all priors through any fixed finite range of budgets, with a constant depending on that range.](../complexity/structural-complexity/universal-entropy.md#dt173--every-fixed-finite-range-of-budgets-can-be-fooled-together) | universal_entropy |
| DT174 | proof | DT181 | [For each fixed number of deadline values the sharp substitution exponent survives exact preservation.](../complexity/structural-complexity/exact-levels.md#paying-exactly) | exact_levels |
| DT175 | proof | DT181 | [The cubic exponent with exact standalone agreement is possible with logarithmic probe addresses and polynomial private representations.](../complexity/structural-complexity/exact-levels.md#devices-and-prices) | exact_levels |
| DT176 | proof | DT170 | [Even c log t divided by log log t deadline values per test can leave the quadratic ratio unbounded for c below one half, with vanishing relative overhead.](../complexity/structural-complexity/deadline-levels.md#dt176--when-can-one-guarantee-quadratic-cost) | deadline_levels |
| DT177 | proof | DT176,DT52,DT53 | [A logarithmic number of distinct deadlines per search test is necessary and sufficient to force a quadratic bound under bounded stretch.](../complexity/structural-complexity/deadline-threshold.md) | deadline_threshold |
| DT178 | proof | - | [Approximating unrestricted Shannon optima for every prior and depth within ε needs address length at least of order the smaller of N and 1/ε.](../complexity/structural-complexity/anchor-entropy.md#dt178--an-all-budget-obstruction-to-looking-unrestricted) | anchor_entropy |
| DT179 | proof | DT178,DT166 | [At inverse-square precision against unrestricted probes, every predicate has bounded randomized cost with one-sided error.](../complexity/structural-complexity/anchor-entropy.md#dt179--what-one-call-agreement-forces-on-small-sets) | anchor_entropy |
| DT180 | proof | DT179 | [Testing Shannon scores at just two depths against the menu adding one predicate bounds its worst-input randomized cost by order log m for m address bits.](../complexity/structural-complexity/anchor-entropy.md#dt180--testing-two-budgets-forces-a-logarithmic-simulator) | anchor_entropy |
| DT181 | proof | DT170,DT163 | [Exact deadline transfer gives sharp exponent 2+1/q for fixed q even with logarithmic addresses, by localizing the helper label.](../complexity/structural-complexity/exact-levels.md) | exact_levels |
| DT182 | proof | DT181 | [On the exact hierarchy examples, zero-error expected depth and bounded-error depth reduce the replacement exponent to 1+1/q.](../complexity/structural-complexity/random-omissions.md) | random_omissions |
| DT183 | proof | DT182,DT170 | [Private randomness cannot improve the sharp exponent 2+1/q under exact agreement of deterministic search tests with q distinct deadline values.](../complexity/structural-complexity/hidden-rows.md) | hidden_rows |
| DT184 | proof | DT181,DT177,DT56 | [Even exact agreement on deadline tests needs order log t distinct deadline values to guarantee quadratic cost, with unrestricted finite menus.](../complexity/structural-complexity/exact-threshold.md) | exact_threshold |
| DT185 | proof | DT180 | [At depths one and ceil(log₂(100m)), errors C/m² and b(C)/m suffice for bounded randomized cost of an extra predicate.](../complexity/structural-complexity/protected-samples.md#dt185--a-bounded-cost-simulator) | protected_samples |
| DT186 | proof | DT185 | [Priors supported on linearly many names in the address length suffice. Sublinear support cannot guarantee a bounded simulation.](../complexity/structural-complexity/protected-samples.md#dt186--how-many-names-must-the-score-tests-use) | protected_samples |
| DT187 | proof | DT185,DT186 | [Packing several names per leaf permits a fixed second depth once the precision constant is fixed.](../complexity/structural-complexity/protected-samples.md#dt187--a-fixed-second-depth-suffices-once-the-precision-constant-is-known) | protected_samples |
| DT188 | proof | DT187,DT172 | [Two Shannon tests suffice even for menus with no inclusion if the one-call comparison goes both ways. The simulator cost is polynomial in the precision constant.](../complexity/structural-complexity/balanced-cells.md) | balanced_cells |
| DT189 | proof | DT183,DT57 | [The hidden-row lower bound survives polynomial private descriptions and polynomial-time probe evaluation, with long addresses.](../complexity/structural-complexity/hidden-rows.md#dt189--how-much-private-memory-do-the-lists-require) | hidden_rows |
| DT190 | ready | DT189,DT182 | [Do logarithmic probe addresses force a smaller randomized replacement exponent under exact agreement of deterministic deadline tests?](../complexity/structural-complexity/hidden-rows.md#dt190--what-if-addresses-have-logarithmic-length) | - |
| DT191 | proof | DT188,DT173 | [With Shannon error C/m² the least sufficient test horizon grows as log C. Its leading coefficient lies between a half and one for binary logarithms.](../complexity/structural-complexity/balanced-cells.md#dt191--the-least-sufficient-horizon) | balanced_cells |
| DT192 | ready | DT191 | [What is the leading constant for the least sufficient Shannon horizon?](../complexity/structural-complexity/balanced-cells.md#dt191--the-least-sufficient-horizon) | - |
| DT193 | proof | - | [The exact one-copy mean is the sharp hard-cap threshold for all answers and for Boolean XOR, with exponential decay below it and exact mean limits.](../complexity/structural-complexity/many-answers.md#dt193--four-limits-and-a-strong-converse) | many_answers |
| DT194 | proof | DT193 | [For every finite relation the one-copy discounted score gives the entire exponential success rate up to polynomial factors, including worst inputs.](../complexity/structural-complexity/many-answers.md#dt194--the-whole-success-exponent-at-a-fixed-budget) | many_answers |
| DT195 | proof | DT193,DT188 | [Repeated parity prices arbitrary long adaptive replacement exactly in the limit. Exponentially close Shannon scores can still hide an unbounded rate on whole cubes.](../complexity/structural-complexity/long-computations.md) | long_computations |
| DT196 | proof | - | [Two-sided OR has an exact amortized cost determined by a one-sided test with the rescaled miss allowance.](../complexity/structural-complexity/count-boundaries.md#dt196--two-sided-or) | count_boundaries |
| DT197 | proof | DT193 | [Majority and arbitrary moving boundaries far from both endpoints have exact cap and mean rates determined by the most expensive boundary proportion.](../complexity/structural-complexity/count-boundaries.md#dt197--majority-and-moving-count-boundaries) | count_boundaries |
| DT198 | proof | DT196,DT197 | [A growing sublinear threshold can force the full exact negative-input price even when detecting one positive costs strictly less.](../complexity/structural-complexity/count-boundaries.md#dt198--a-discontinuity-even-for-a-one-bit-slot) | count_boundaries |
| DT199 | ready | DT198 | [What are the two-sided amortized rates for at least k positives with fixed k greater than one?](../complexity/structural-complexity/count-boundaries.md#dt198--a-discontinuity-even-for-a-one-bit-slot) | - |
| DT200 | proof | DT183,DT181 | [With exact standalone costs and no helper, simultaneous replacement can take order at least t³/log t via first disagreement in a hidden order.](../complexity/structural-complexity/shared-vector.md) | shared_vector |
| DT201 | proof | DT200 | [On a variant allowing short lists per flag query a matching algorithm learns a logarithmic block per pass.](../complexity/structural-complexity/shared-vector.md#dt201--a-matching-algorithm-for-a-variant) | shared_vector |
| ES1 | proof | - | [One public choice filters KFOL's equilibrium packing. Every one-use experiment acts as a group test or a constant.](../complexity/equilibrium-storage/README.md) | storage |
| ES2 | proof | ES1 | [Independent flips force a sharp d ln d divided by the binary divergence for recovering d stored bits.](../complexity/equilibrium-storage/README.md#es2--a-sharp-noise-cost-across-all-subsets) | storage |
| ES3 | proof | ES2 | [Noisy equilibrium reconstruction requires the logarithmic factor even for adaptive contexts.](../complexity/equilibrium-storage/README.md#es3--unrestricted-reconstruction) | storage |
| ES4 | proof | ES3 | [Any fixed number of occurrences per experiment still requires the logarithmic factor.](../complexity/equilibrium-storage/README.md#es4--charging-for-repeated-uses) | storage |
| ES5 | proof | ES1,TM3 | [With d+1 states and no false positives, detection of agreeing address answers never exceeds 1/d in the worst case.](../complexity/equilibrium-storage/addresses.md) | addresses |
| ES6 | proof | ES5 | [Allowing both errors gives linear repetition time at d+1 states, proved sharp by cube containment.](../complexity/equilibrium-storage/addresses.md#es6--how-much-can-a-block-improve-the-decision) | addresses |
| ES7 | ready | ES4 | [Can logarithmically many game occurrences per answer achieve linear query cost?](../complexity/equilibrium-storage/README.md#reproduction-and-next-question) | - |
| ES8 | ready | ES6 | [How fast may false positives vanish while retaining linear time at minimum width?](../complexity/equilibrium-storage/addresses.md#next-question) | - |
| ES9 | proof | ES6,TM3 | [In r agreeing words the output gap is at most one minus the r-th power of the one-word gap deficit.](../complexity/equilibrium-storage/addresses.md#a-general-consequence-for-repetition) | - |
| RU1 | proof | - | [One spare bit lowers peak gate count from order 2^s to three on long total streams.](../complexity/update-cost/delay.md) | updates |
| RU2 | proof | - | [Even a deterministic cache can save order 2^s/s gates.](../complexity/update-cost/cache.md) | updates |
| RU3 | proof | RU1 | [Bounded-size updates force the extra bit to retain nearly a full bit of history for a long prefix.](../complexity/update-cost/retention.md) | updates |
| RU4 | proof | RU1,RU2 | [Sharp worst-case gate cost of removing extra wires and extra state names together.](../complexity/update-cost/removal.md) | updates |
| RU5 | proof | - | [A short-stream reduction from computing a certified bit gives a conditional separation from hard permutation inversion.](../complexity/update-cost/witness.md) | updates |
| RU6 | proof | RU5 | [Short-stream bit removal is equivalent to small SAT circuits plus efficient exact numbering. Any superpolynomial gap implies PP lacks polynomial circuits.](../complexity/update-cost/short.md) | short |
| RU7 | proof | RU6 | [A polynomial fraction of free names removes the numbering obstacle under the SAT assumption. Exponentially many empty names can still allow the SAT reduction.](../complexity/update-cost/slack.md) | short |
| RU8 | proof | RU5 | [On short streams one spare bit replaces an exponential search by a single table probe, even against substantial preprocessing advice.](../complexity/update-cost/probes.md) | short |
| RU9 | proof | RU8 | [Shortest remaining rows first is optimal for every discovery threshold. Whole-table advice is determined up to logarithmic additive terms.](../complexity/update-cost/search.md) | short |
| RU10 | ready | RU6,RU7 | [Does polynomial circuit size for SAT alone imply efficient exact numbering when the membership circuit can be inspected?](../complexity/update-cost/short.md) | - |
| RU11 | proof | RU8,RU9 | [With d missing advice bits the optimal peak number of table probes is of order 1 plus d divided by the address length.](../complexity/update-cost/advice.md) | local |
| RU12 | proof | RU8 | [With separate sparse probe budgets, searching only the requested row is asymptotically optimal for joint success.](../complexity/update-cost/local.md) | local |
| RU13 | proof | RU9,RU12 | [Pooling changes the logarithmic gain coefficient from one to the positive root of x = 2 times one minus exp of negative x.](../complexity/update-cost/pooled.md) | local |
| RU14 | proof | RU6,RU7 | [In the membership-access model the required quantifier depth depends sharply on the fraction of unused names.](../complexity/update-cost/oracle-numbering.md) | local |
| RU15 | ready | RU11,RU12 | [Find the leading worst-case advice saving when a single probe per input tick is allowed.](../complexity/update-cost/advice.md#what-remains) | - |
| RU16 | ready | RU12 | [Can cross-row probes ever strictly increase the probability of getting all bits right under equal separate budgets?](../complexity/update-cost/local.md) | - |
| RU17 | proof | RU18 | [Averaging all parity-conditioned scores costs order N log N nonnegative gates. The signed problem is equivalent to a Walsh transform up to linear cost.](../complexity/galactic-hints/expectations.md#ru17--averaging-versus-signed-arithmetic) | means |
| RU18 | proof | - | [A rescaled volume bound forces large canceling path contributions for almost every mask in any asymptotically faster circuit for conditional averages.](../complexity/galactic-hints/expectations.md#ru18--where-cancellation-must-occur) | means |
| RU19 | ready | RU17 | [Can a speedup keep the mean sum of absolute path products bounded?](../complexity/galactic-hints/expectations.md#ru19--how-widespread-must-cancellation-be) | - |
| RU20 | proof | RU18 | [One negative intermediate value and one subtraction suffice to simulate any linear circuit with nonnegative outputs at linear overhead.](../complexity/galactic-hints/negative-gates.md#ru20--one-negative-value-can-serve-all-outputs) | negative_gates |
| RU21 | proof | RU17 | [With all intermediate values nonnegative, asymptotically faster parity-conditioned averages require at least one subtraction per input up to lower order.](../complexity/galactic-hints/negative-gates.md#ru21--an-entropy-bound-when-every-value-is-nonnegative) | negative_gates |
| RU22 | proof | RU20,RU21 | [Grouping masks nearly attains the subtraction bound given fast Walsh circuits. Most optimal signed gates must produce near-uniform distributions on affine subspaces.](../complexity/galactic-hints/negative-gates.md#ru22--approaching-one-subtraction-per-input) | negative_gates |
| RU23 | ready | RU22 | [Can linearly many subtractions of bounded strength suffice for faster computation with all values genuine averages?](../complexity/galactic-hints/negative-gates.md#ru23--can-the-subtractions-have-bounded-strength) | - |
| RU24 | proof | RU22,RU25 | [Two parity tables without any common requested half can share almost all subtractions using common intermediate averages.](../complexity/galactic-hints/two-tables.md#ru24--disjoint-requests-that-share-almost-everything) | two_tables |
| RU25 | proof | RU21 | [Small cross-correlations force twice the single subtraction budget, with field cubing as an explicit example.](../complexity/galactic-hints/two-tables.md#ru25--when-the-second-labeling-costs-a-full-second-budget) | two_tables |
| RU26 | ready | RU24,RU25 | [Which common partitions determine the subtraction cost of a pair of labelings?](../complexity/galactic-hints/two-tables.md#ru26--what-predicts-the-amount-shared) | - |
| RU27 | proof | RU18 | [Stopping paths at gates with heavy traffic bounds the unsigned path mass concentrated on rare input positions of any selected Walsh rows.](../complexity/galactic-hints/path-concentration.md#ru27--a-bound-for-every-selection-of-outputs) | path_concentration |
| RU28 | proof | RU27 | [Any speedup over N log N requires absolute path mass at least three up to vanishing error for almost every output.](../complexity/galactic-hints/path-concentration.md#ru28--consequences-for-fast-circuits) | path_concentration |
| RU29 | proof | RU28 | [Two units of canceling mass must concentrate on a vanishing fraction of endpoints per typical row. Every normalized higher moment diverges at a quantitative rate.](../complexity/galactic-hints/path-concentration.md#ru29--concentration-even-with-unbounded-total-mass) | path_concentration |
| RU30 | proof | RU27,RU28 | [Under bounded mean absolute mass the mutual information between the endpoints of a path sampled by absolute weight grows at least logarithmically in the speedup.](../complexity/galactic-hints/path-concentration.md#ru30--the-two-ends-of-a-random-path-become-dependent) | path_concentration |
| ER1 | proof | - | [Counting copies of residuals gives all minimum state counts under local erasure caps.](../complexity/erasure/README.md#counting-copies) | erasure |
| ER2 | proof | ER1 | [Reversible width is the exponential of the largest sum of terminal and predecessor entropies.](../complexity/erasure/README.md#an-entropy-formula) | erasure |
| ER3 | proof | ER1 | [Interval inequalities characterize all memory and erasure rates for joint copies.](../complexity/erasure/README.md#the-schedule-theorem) | erasure |
| ER4 | proof | - | [The least feasible channel capacity gives the leading storage cost of answering one question about the latest letter.](../complexity/erasure/noisy.md) | erasure |
| ER5 | proof | ER4 | [A reversible last-bit register with fixed error has a logarithmic correction to its leading memory cost.](../complexity/erasure/last-bit.md) | erasure |
| ER6 | proof | ER1 | [The largest reversible widths for two, three and four ordinary states grow at Fibonacci, tribonacci and full binary rates.](../complexity/erasure/binary.md) | erasure |
| ER7 | ready | ER5 | [Does the last-bit volume lower bound give the correct width within a constant factor with a private seed?](../complexity/erasure/last-bit.md) | - |
| ER8 | proof | ER4,ER5,ER10 | [Every finite question table admits reversible updates with at most logarithmic overhead.](../complexity/erasure/flat.md) | erasure |
| ER9 | proof | ER6 | [Backward recurrence gives every finite maximum for one final bit, with formulas for four, six and at least seven states.](../complexity/erasure/ER9-review.md) | extremes |
| ER10 | proof | ER4,ER5 | [Logarithmic overhead suffices for reversible tables admitting an optimal channel with positive information variance in each row.](../complexity/erasure/feedback.md) | erasure |
| ER11 | proof | ER4,ER5 | [A common tilted score law forces logarithmic overhead for multiple questions, including equality on six letters.](../complexity/erasure/volume.md) | erasure |
| ER12 | ready | ER8,ER11 | [Does every positive-capacity question table require a logarithmic correction under reversible updates?](../complexity/erasure/volume.md#more-examples-and-the-remaining-gap) | - |
| ER13 | proof | ER11 | [For equality on three letters an adaptive backward tree defeats the logarithmic gain in the counting argument.](../complexity/erasure/three.md) | erasure |
| ER14 | ready | ER8,ER13,ER15 | [Determine the three-letter equality overhead at quarter error when all randomness must be in the initial state.](../complexity/erasure/three.md#the-remaining-question) | - |
| ER15 | proof | ER13 | [With a free random tape, opposing drifts allow a complete reversible equality register with constant overhead.](../complexity/erasure/transport.md) | tape |
| ER16 | proof | ER11 | [Different centered score laws with positive variances still force logarithmic overhead.](../complexity/erasure/centered.md) | tape |
| ER17 | proof | ER15,ER16 | [Free-tape equality has a drift criterion for all alphabets and a single exceptional tolerance at four letters.](../complexity/erasure/equality.md) | tape |
| ER18 | proof | ER15,ER17 | [Averaging over independent uniform past letters permits bounded overhead with bounded initial entropy for opposing drifts.](../complexity/erasure/source.md) | source |
| ER19 | proof | ER18 | [A deterministic start costs at most iterated logarithmic overhead with opposing drifts and a uniform past.](../complexity/erasure/bootstrap.md) | source |
| ER20 | proof | - | [A deterministic three-letter register needs exactly 17 states at the first saving under a uniform past.](../complexity/erasure/first.md) | source |
| ER21 | ready | ER19 | [Is constant excess sufficient for deterministic equality registers with opposing drifts and a uniform past?](../complexity/erasure/bootstrap.md#what-the-result-leaves-open) | - |
| ER22 | proof | ER15,ER18 | [Logarithmically many uniform trits are necessary and sufficient before an arbitrary continuation at quarter error and logarithmic excess.](../complexity/erasure/prefix.md) | source |
| ER23 | ready | ER22 | [What is the leading coefficient for the least hidden random prefix at quarter error?](../complexity/erasure/prefix.md) | - |
| ER24 | proof | ER22 | [Reweighting arbitrary private seeds bounds the number of initial states needed at a quadratic irrational tolerance.](../complexity/erasure/reweight.md) | audit |
| ER25 | proof | ER24 | [Bounded-entropy schedules can pass all reweighting tests and still require the entire word.](../complexity/erasure/balance.md) | audit |
| ER26 | proof | ER13,ER15 | [With bounded excess, half a logarithm of uncertainty about the number of larger sheets remains given the final state and all random choices.](../complexity/erasure/hidden.md) | audit |
| ER27 | proof | ER26,ER18,ER19 | [Reporting the exact sheet count costs half a logarithm with a free random program or a uniform past and bounded initial entropy.](../complexity/erasure/audit.md) | audit |
| ER28 | ready | ER27 | [How does the online cost change if the final count need only be recovered within a prescribed interval?](../complexity/erasure/audit.md#how-much-precision-is-worth-paying-for) | - |
| ER29 | ready | ER24,ER25 | [How few distinct initial states can pass all the reweighting tests at the quadratic irrational tolerance?](../complexity/erasure/balance.md) | - |
| ER30 | proof | ER5,ER15,ER31 | [Reordering independent jobs on bits and trits changes optimal width by a factor of order min(k+1, √n).](../complexity/erasure/order.md) | order |
| ER31 | proof | ER5 | [A free random program attains the last-bit counting bound within a constant factor.](../complexity/erasure/quota.md) | order |
| ER32 | proof | ER30 | [A trit before every square-numbered bit still costs logarithmic excess even though every prefix passes the separate count test.](../complexity/erasure/squares.md) | order |
| ER33 | proof | ER32 | [A criterion on geometric scales characterizes all schedules with sublogarithmic excess.](../complexity/erasure/scales.md) | order |
| ER34 | proof | ER33,ER37 | [A trit count growing as the three-quarter power of the bit count suffices for bounded excess.](../complexity/erasure/envelope.md) | envelope |
| ER35 | proof | ER33 | [Batch timing alone realizes intermediate excesses including the square root of a logarithm and the iterated logarithm.](../complexity/erasure/scales.md#programming-the-excess-by-timing-alone) | order |
| ER36 | proof | ER37 | [The transition to bounded excess for regular schedules occurs at √(t log log t), up to constant factors.](../complexity/erasure/envelope.md) | envelope |
| ER37 | proof | ER32,ER15,ER30 | [For any schedule the same scale sum bounds excess from both sides with different constants in the exponential.](../complexity/erasure/envelope.md#a-scale-sum-for-arbitrary-schedules) | envelope |
| ER38 | proof | ER36,ER39 | [The critical coefficient for regular supply is the square root of twice the tilted binary variance divided by the smaller trit drift.](../complexity/erasure/sharp.md) | sharp |
| ER39 | proof | ER32 | [The smaller trit drift gives an explicit necessary coefficient at the threshold, above 21.6409 at quarter error.](../complexity/erasure/coefficient.md) | envelope |
| ER40 | proof | ER38 | [At the critical coefficient itself, excess memory diverges.](../complexity/erasure/endpoint.md) | sharp |
| ER41 | proof | ER40 | [The excess at the critical coefficient has order (ln ln n)^(3/2).](../complexity/erasure/integral.md) | integral |
| ER42 | proof | ER41 | [The next threshold in squared trit supply has coefficient 3/2, with divergence at equality.](../complexity/erasure/critical-register.md) | integral |
| ER43 | proof | ER42 | [On regular curves the classical crossing integral for a fair random walk also measures excess memory.](../complexity/erasure/integral.md#a-random-walk-decides-boundedness) | integral |
| ER44 | ready | ER43 | [Can the order estimate for the excess be improved to a leading constant at the critical coefficient?](../complexity/erasure/integral.md) | - |
| ER45 | proof | ER43,ER17 | [The recurrence integral survives simultaneous vector inputs, a variance clock and two cumulative drift sums.](../complexity/erasure/portfolio.md) | portfolio |
| ER46 | proof | ER45 | [Alternating three-letter and five-letter inputs keeps excess bounded at a frequency where either alone fails.](../complexity/erasure/portfolio.md#er46--a-separation-at-quarter-error) | portfolio |
| ER47 | proof | ER45 | [The smaller cumulative drift suffices even when the weaker direction switches infinitely often.](../complexity/erasure/switching.md) | portfolio |
| ER48 | ready | ER47 | [Can the same integral cost survive plateaus longer than the central rank scale?](../complexity/erasure/switching.md#a-schedule-without-limiting-proportions) | - |
| ER49 | proof | ER9 | [With five states neither finite bound reaches the limiting fraction. The uncertainty at least halves every three steps.](../complexity/erasure/five.md) | five |
| ER50 | ready | ER49 | [Is the limiting fraction of reversible states at ordinary width five rational?](../complexity/erasure/five.md#what-is-left) | - |
| ER51 | proof | ER4 | [With W reversible states and a free random program, the best guaranteed last-bit bias is asymptotic to (W−1)/n for 2 ≤ W = o(√n).](../complexity/erasure/small-width.md) | small_width |
| ER52 | proof | ER51 | [Above square-root width, optimal reversible prediction bias is asymptotic to √(2 ln(W/√n)/n) when ln(W/√n) diverges sublinearly.](../complexity/erasure/threshold.md) | threshold |
| ER53 | proof | ER55 | [When W/√n approaches a positive constant, √n times optimal bias converges to a continuous curve given by a supremum of finite games.](../complexity/erasure/scaling.md) | wagers |
| ER54 | proof | ER52 | [The scaled bias at width a√n stays strictly below a for every fixed a > 0, by a finite-time dispersion bound.](../complexity/erasure/critical-width.md) | threshold |
| ER55 | proof | ER54 | [Reversible prediction and fair bounded integer wagers have the same attainable per-tick guarantees, with an exact finite LP.](../complexity/erasure/wagers.md) | wagers |
| ER56 | proof | ER53 | [Smoothed finite game values give convergent certified upper bounds on the critical curve.](../complexity/erasure/scaling-upper.md) | smoothing |
| ER57 | proof | ER53 | [Random start times and a trigonometric dual bound give a cubic deficit near zero and 6/7 ≤ F(1) < 0.976.](../complexity/erasure/unit-starts.md) | smoothing |
| ER58 | ready | ER59 | [Which nearest hundredth is correct for F(1)? The verified interval still straddles 0.915.](../complexity/erasure/curve-certificate.md#remaining-questions) | - |
| ER59 | proof | ER56,ER57 | [Rational surfaces bound F(1) within 0.002 and give a narrow band over every smaller width factor.](../complexity/erasure/curve-certificate.md) | curve |
| ER60 | proof | ER59 | [The correction in the denominator is about 0.093 W² extra ticks uniformly over all horizons at least W² as W grows.](../complexity/erasure/long-horizon.md) | curve |
| ER61 | proof | ER60,ER57 | [The normalized extra time converges jointly. The cubic coefficient is determined by prices affordable from every starting capital.](../complexity/erasure/terminal.md) | terminal |
| ER62 | ready | ER61 | [Does a final schedule of length O(W²) attain the full limiting excess at each width?](../complexity/erasure/terminal.md#what-remains) | - |
| ER63 | proof | ER55 | [With one clean bit and m uniform labels the betting game starts at m with cap 2m. The label can stay uniform after every prefix.](../complexity/erasure/one-clean-bit.md#er63--preserving-a-uniform-law) | clean_bit |
| ER64 | proof | ER63,ER51 | [Returning any part of the label exactly at the end removes that part from the useful width.](../complexity/erasure/one-clean-bit.md#er64--returning-the-actual-label) | clean_bit |
| ER65 | proof | ER63 | [Near equality in the random walk bound holds exactly when m divided by the square root of the horizon diverges.](../complexity/erasure/one-clean-bit.md#er65--the-width-for-near-equality) | clean_bit |
| ER66 | proof | ER65 | [At odd horizons the denominator of the first majority stake exactly determines which label counts attain equality.](../complexity/erasure/one-clean-bit.md#er66--exact-equality-at-odd-horizons) | clean_bit |
| ER67 | proof | ER65 | [Ties halve the leading number of random bits needed for exact equality at even horizons.](../complexity/erasure/one-clean-bit.md#er67--exact-equality-at-even-horizons) | clean_bit |
| ER68 | ready | ER65 | [How quickly does the relative prediction loss vanish above the square root threshold?](../complexity/erasure/one-clean-bit.md#er68--how-fast-does-the-penalty-disappear) | - |
| ER69 | proof | ER52,ER64 | [A fixed endpoint event has covariance of order at most the fourth root of time with any Lipschitz test of a reverse signed walk.](../complexity/erasure/return-error.md#er69--a-single-trajectory-and-a-reverse-walk) | return_error |
| ER70 | proof | ER69 | [Count terminal slots to bound prediction under simultaneous identity and distribution tests.](../complexity/erasure/return-error.md#er70--counting-slots-for-failed-returns) | return_error |
| ER71 | proof | ER63,ER65 | [Two disjoint groups of states use failures and spare slots separately. A symmetric construction prevents unwanted double occupation.](../complexity/erasure/return-error.md#er71--a-construction-in-two-disjoint-blocks) | return_error |
| ER72 | proof | ER70,ER71 | [The two return budgets give a sharp uniform asymptotic formula when the label count grows faster than time.](../complexity/erasure/return-error.md#er72--the-two-budgets-have-different-scales) | return_error |
| ER73 | proof | ER72,ER52 | [At the error that doubles bias, the exponent of the label count determines every intermediate gain.](../complexity/erasure/return-error.md#er73--how-many-labels-must-be-available) | return_error |
| ER74 | proof | ER63,ER51 | [Uniformity on every set missing one bit forces parity. Missing two permits just the signed full parity and its single omissions.](../complexity/erasure/local-marginals.md#er74--what-can-remain-hidden) | local_marginals |
| ER75 | proof | ER74 | [When every set missing two bits is uniform, total bias is bounded by both physical width and a constant times the cube root of time.](../complexity/erasure/local-marginals.md#er75--a-bound-independent-of-the-number-of-physical-bits) | local_marginals |
| ER76 | proof | ER75 | [Two touched bits per tick attain the optimal order. Affine updates attain the leading coefficient below the cube root threshold.](../complexity/erasure/local-marginals.md#er76--one-operation-per-tick-suffices-for-the-order) | local_marginals |
| ER77 | proof | ER76,ER79 | [Every fixed number of hidden bits from two upward gives optimal bias of order n to the power minus two thirds over all widths.](../complexity/erasure/integer-vectors.md) | integer_vectors |
| ER78 | proof | ER74 | [A common component of many integral vectors can be split off across all continuations while preserving their inner products.](../complexity/erasure/integer-vectors.md#er78--separating-a-common-component-across-every-continuation) | integer_vectors |
| ER79 | proof | ER78,ER75 | [The total mass spent on splits is bounded. Rank and quadratic potentials then bound the total bias independently of width.](../complexity/erasure/integer-vectors.md#er79--paying-for-every-split) | integer_vectors |
| ER80 | proof | ER77,ER65 | [The exponent persists up to doubly logarithmic hiding. A parity block with logarithmically many hidden bits reaches the walk bound.](../complexity/erasure/integer-vectors.md#er80--when-the-number-of-hidden-bits-grows) | integer_vectors |
| ER81 | proof | ER74 | [With a fixed number of hidden bits, a family of directions admitting all swaps up to signs has size at most linear in physical width.](../complexity/erasure/exchangeable.md#er81--orbit-size-from-a-snapshot) | exchangeable |
| ER82 | proof | ER81 | [With three bits hidden, a freely rearrangeable family has at most physical width plus half its binary logarithm plus a constant.](../complexity/erasure/exchangeable.md#er82--three-hidden-coordinates) | exchangeable |
| ER83 | proof | ER82,ER76 | [On such a family with three bits hidden, the leading total prediction bias below the cube root scale equals the growing physical width.](../complexity/erasure/exchangeable.md#er83--a-cost-bound-for-arbitrary-schedules-on-the-family) | exchangeable |
| ER84 | proof | ER74 | [Inspect s bits before a step and one after. Hiding the input permits a response exactly when 2w ≥ 3(s+1) for w physical bits.](../complexity/erasure/two-times.md#er84--exactly-when-a-response-is-possible) | two_times |
| ER85 | proof | ER84,ER65 | [Alternating two parity masks sustains near-optimal global prediction with logarithmic extra width under the comparison test.](../complexity/erasure/two-times.md#er85--sustained-prediction-just-above-the-threshold) | two_times |
| ER86 | ready | ER80 | [How many unseen bits suffice to change the snapshot prediction exponent?](../complexity/erasure/integer-vectors.md#er80--when-the-number-of-hidden-bits-grows) | - |
| ER87 | ready | ER79,ER83 | [With three missing bits, can arbitrary reversible updates earn superlinear total bias in the physical width?](../complexity/erasure/integer-vectors.md#er80--when-the-number-of-hidden-bits-grows) | - |
| ER88 | proof | ER85 | [Fourier support of products of masks controls a transcript of multiple observations in a universal reversible encoding.](../complexity/erasure/observation-times.md#er88--a-mask-criterion-for-a-sequence-of-observations) | observation_times |
| ER89 | proof | ER88 | [For consecutive looks periodic parity masks attain the orthogonal array bound under divisibility.](../complexity/erasure/observation-times.md#er89--consecutive-looks-and-the-cost-of-a-period) | observation_times |
| ER90 | proof | ER89 | [Letting the observer choose d times costs floor(d/2) log₂ n base bits to leading order in the same encoding for fixed read counts.](../complexity/erasure/observation-times.md#er90--the-cost-of-waiting-between-observations) | observation_times |
| ER91 | proof | ER90,ER93,ER94 | [Selectable times cost logarithmically many extra bits even for specialized reversible predictors with one known bit.](../complexity/erasure/hidden-histories.md#er91--waiting-costs-space-even-for-specialized-prediction) | hidden_histories |
| ER92 | proof | ER88 | [Input-independent observable moments bound rank across all runs. With M hidden starts, at most M−1 input positions can affect state under selectable pair observations.](../complexity/erasure/hidden-histories.md#er92--the-observation-family-and-the-rank-of-its-moments) | hidden_histories |
| ER93 | proof | ER92 | [A fractional cover by lists with every 2h reads allowed bounds the entropy of entire histories via their degree-h Hilbert functions.](../complexity/erasure/hidden-histories.md#er93--from-more-observations-to-a-bound-on-histories) | hidden_histories |
| ER94 | proof | ER63 | [For arbitrary finite state updates, trajectory entropy and lost predecessor information bound total prediction bias.](../complexity/erasure/hidden-histories.md#er94--a-resource-inequality-for-arbitrary-state-updates) | hidden_histories |
| ER95 | ready | ER91,ER97 | [What is the leading storage coefficient for specialized reversible prediction under selectable observations at exact and intermediate accuracy?](../complexity/erasure/hidden-histories.md#er91--waiting-costs-space-even-for-specialized-prediction) | - |
| ER96 | proof | ER92,ER94 | [With small observational error a determinant bound limits the probability of detectable changes along any path.](../complexity/erasure/approximate-observations.md#er96--a-bound-for-observable-changes-on-any-input-path) | hidden_histories |
| ER97 | proof | ER96,ER91 | [At fixed positive error the optimal leading memory for one-known-bit prediction drops to half log₂ n even at selectable times and with exact snapshot uniformity.](../complexity/erasure/approximate-observations.md#er97--fixed-error-changes-the-leading-cost) | hidden_histories |
| ER98 | proof | ER94 | [For arbitrary independent letters, trajectory entropy and predecessor loss bound the sum of improvements on all bounded current-letter decisions.](../complexity/erasure/hidden-histories.md#er98--arbitrary-letters-and-arbitrary-decisions) | hidden_histories |
| ER99 | proof | ER1 | [A weighted path in the minimal DFA gives the precise polynomial degree of exact reversible width. Internal collisions force exponential width.](../complexity/erasure/regular-classes.md#er99--a-degree-computed-from-the-task) | regular_classes |
| ER100 | proof | ER99 | [The degree equals the fewest worst-case mistakes in reconstructing predecessors with constant ordinary memory. Removing the clock can add one.](../complexity/erasure/regular-classes.md#er100--a-second-meaning-for-the-degree) | regular_classes |
| ER101 | proof | ER99,ER100 | [The strict polynomial levels have sharp additive intersection bounds and inverse substitution rules. Their union recovers ER.](../complexity/erasure/regular-classes.md#er101--a-strict-hierarchy-and-composition-rules) | regular_classes |
| ER102 | proof | ER101,ER103,ER104 | [Forward and backward collisions classify reversible memory for all regular languages at individual bounded error.](../complexity/erasure/random-classes.md#er102--two-tests-determine-the-individual-error-class) | random_classes |
| ER103 | proof | ER99 | [Decoding from a state or a whole permutation forces linear or logarithmic bits respectively, even with a free random program.](../complexity/erasure/random-classes.md#er103--what-information-does-a-reversible-machine-send) | random_classes |
| ER104 | proof | - | [Sparse witnesses in products of subsets of finite groups give a constant reversible sketch for every block group.](../complexity/erasure/random-classes.md#er104--a-reversible-sketch-for-every-block-group) | random_classes |
| ER105 | proof | ER102 | [With simultaneous error, bounded, logarithmic and linear memory coincide in order with exact memory for every regular language.](../complexity/erasure/random-classes.md#er105--requiring-all-answers-on-one-run) | random_classes |
| ER106 | proof | ER105,ER99 | [On ordered automata with monotone idempotent letters and an idle, state changes price exact memory and answer changes price simultaneous memory.](../complexity/erasure/random-classes.md#er106--counting-visible-changes-instead-of-transitions) | random_classes |
| ER107 | ready | ER115,ER120 | [What determines the simultaneous exponent in general, including tasks for which individual answers need logarithmic memory?](../complexity/erasure/progress.md#what-remains-of-er107) | - |
| ER108 | proof | ER102,ER104 | [For regular tasks with bounded individual space a reversible sketch can always certify a predecessor or abstain, with exact answers at component entries, on one high probability event.](../complexity/erasure/progress.md#er108--a-sketch-that-never-gets-ahead) | progress |
| ER109 | proof | ER108,ER106 | [The number of answer changes bounds simultaneous degree for block groups with finite variation. Idempotent letters make the bound exact.](../complexity/erasure/progress.md#er109--visible-changes-price-simultaneous-answers) | progress |
| ER110 | proof | ER102,ER109 | [One reversible counter suffices for simultaneous reliability at any fixed number of marked observations of tasks with bounded individual memory.](../complexity/erasure/progress.md#er110--one-counter-can-serve-many-marked-observations) | progress |
| ER111 | proof | ER109 | [The longest chain of repeatable blocks with an observable difference forces a polynomial width lower bound even from acyclic live sources.](../complexity/erasure/delays.md#er111--a-lower-bound-by-delayed-blocks) | group_layers |
| ER112 | proof | ER111,ER108 | [Delay height is the exact simultaneous exponent for bounded answer changes when individual answers take bounded space.](../complexity/erasure/delays.md#er112--bounded-answer-changes) | group_layers |
| ER113 | proof | ER108,ER111 | [Finite group separators within levels give a simultaneous space upper bound with a polynomial-time optimal level assignment.](../complexity/erasure/group-layers.md#er113--group-separation-within-levels) | group_layers |
| ER114 | proof | ER113,ER111 | [Delay height is the exact simultaneous exponent for live monoids with central idempotents, including all commutative regular tasks.](../complexity/erasure/group-layers.md#er114--central-idempotents) | group_layers |
| ER115 | proof | ER112,ER113 | [Annotating transitions with the progress estimates combines the two upper bounds and can strictly improve group separation.](../complexity/erasure/group-layers.md#er115--use-what-the-sketch-actually-reports) | group_layers |
| ER116 | refuted | ER115,ER117 | [Delay height suffices for all live block groups.](../complexity/erasure/group-layers.md#er116--does-the-delay-bound-suffice-for-every-block-group) | fork_products |
| ER117 | proof | ER111,ER115 | [A six-state live block group has delay height one and simultaneous degree two at every fixed error below half.](../complexity/erasure/forks.md#er117--a-six-state-counterexample) | fork_products |
| ER118 | proof | ER117 | [Two repeated blocks with a shared suffix can force quadratic width through disagreement on a previous report.](../complexity/erasure/forks.md#er118--detecting-this-obstruction-in-other-tasks) | fork_products |
| ER119 | proof | ER117 | [For independent copies with a common failure state, a binomial quantile determines the degree away from ties.](../complexity/erasure/fork-products.md#er119--a-binomial-law-for-a-family-of-regular-languages) | fork_products |
| ER120 | proof | ER119 | [The supremal success curve implies arbitrarily large additive gaps in the coefficient between any two fixed positive error tolerances below half.](../complexity/erasure/fork-products.md#er120--a-resource-curve-for-amplification) | fork_products |
| ER121 | proof | ER122,ER123 | [Exactly three quarters simultaneous success costs width Θ(n^(5/2)) on the same 26-state language.](../complexity/erasure/fractional.md#er121--the-first-endpoint) | fractional_width |
| ER122 | proof | ER120 | [Comparing opposite orders of the two copies forces a half-power penalty at the endpoint.](../complexity/erasure/fractional.md#er122--a-collision-in-one-order-costs-success-in-the-other) | fractional_width |
| ER123 | proof | ER119 | [Sampling possible opening ticks for the second exception exactly offsets missed conflicts at width O(n^(5/2)).](../complexity/erasure/fractional.md#er123--a-small-chance-of-saving-both-exceptions) | fractional_width |
| ER124 | proof | ER121 | [At success 1−2^(−g), every product of g ≥ 2 copies needs width Θ(n^(g+1/2)).](../complexity/erasure/top-jump.md#er124--the-last-jump-before-exact-computation) | fractional_width |
| ER125 | proof | ER127,ER128 | [At the r-th binomial threshold the memory coefficient is r+2−1/(g−r+1). Every reduced denominator occurs above half success.](../complexity/erasure/all-jumps.md#er125--the-price-at-every-binomial-threshold) | all_jumps |
| ER126 | proof | ER119,ER124 | [Inverting a hypothetical closing letter gives consistent predictions and a loss budget across different tests.](../complexity/erasure/all-jumps.md#er126--a-prediction-determined-by-the-machine-state) | all_jumps |
| ER127 | proof | ER126 | [Bounding repeated collisions one phase at a time forces a multiplicative cost for the remaining default choices.](../complexity/erasure/all-jumps.md#er127--how-repeated-collisions-multiply-the-cost) | all_jumps |
| ER128 | proof | ER123 | [Choosing the first active copies as exceptions lets the monitor release all unused default sums at once.](../complexity/erasure/all-jumps.md#er128--how-to-save-an-extra-case-without-keeping-the-unused-sums) | all_jumps |
| ER129 | proof | ER125 | [The two sides of a moving reliability target have different width laws and meet at a common power scale.](../complexity/erasure/reliability-window.md#er129--approaching-a-threshold-from-either-side) | all_jumps |
| ER130 | proof | ER129 | [Logarithmically many public random bits suffice throughout a neighborhood of each threshold with unrestricted program tables.](../complexity/erasure/reliability-window.md#er130--how-much-of-the-random-program-must-be-sampled) | all_jumps |
| ER131 | proof | ER125 | [Sampling the first exception attains all fixed thresholds without an announced deadline.](../complexity/erasure/no-horizon.md#er131--the-horizon-need-not-be-announced) | all_jumps |
| ER132 | proof | ER131 | [A binary encoding preserves all these coefficients even without a known horizon.](../complexity/erasure/no-horizon.md#er132--two-input-letters-suffice) | all_jumps |
| ER133 | proof | ER130,ER131 | [A growing random index of logarithmic length suffices at the thresholds simultaneously for all stopping times.](../complexity/erasure/no-horizon.md#er133--one-growing-random-index-for-all-deadlines) | all_jumps |
| ER134 | ready | ER125,ER132 | [Can a binary regular task at fixed success realize fractional part one third, or an irrational coefficient?](../complexity/erasure/all-jumps.md#er134--which-numerators-can-occur) | - |
| ER135 | proof | ER120 | [Minimax prices reuse of one strategy on a list. Even two runs can raise the logarithmic coefficient by an unbounded amount across tasks.](../complexity/erasure/reuse.md#er135--what-reuse-forces-on-a-single-run) | reuse_paths |
| ER136 | proof | ER99,ER111 | [On every finite-degree regular language a weighted path counts tests along a stream and tests on separate continuations.](../complexity/erasure/reuse.md#er136--a-lower-bound-for-arbitrary-regular-languages) | reuse_paths |
| ER137 | proof | ER106,ER136 | [For ordered automata with monotone idempotent letters and an idle, the weighted path formula is tight for all report, run and error budgets.](../complexity/erasure/reuse-paths.md#er137--two-prices-for-progress) | reuse_paths |
| ER138 | proof | ER137 | [The maximizing path can switch as reuse grows. Independent alphabets with XOR multiply the widths up to constants.](../complexity/erasure/reuse-paths.md#er138--one-path-can-replace-another-as-the-expensive-one) | reuse_paths |
| ER139 | proof | ER133 | [For additive tests of nonempty subsets the field characteristic changes the leading random index length.](../complexity/erasure/seed-algebra.md#er139--a-finite-question-about-a-random-sum) | seed_algebra |
| ER140 | proof | ER139 | [At every binomial threshold one growing seed with log₂ n plus O(log log n) bits achieves the optimal width without an announced deadline.](../complexity/erasure/seed-algebra.md#er140--one-random-index-with-leading-coefficient-one) | seed_algebra |
| ER141 | proof | ER135,ER125 | [For b reuses on g fork copies the last threshold moves to 1−b/2^g and the half logarithm persists for b up to 2^(g−1).](../complexity/erasure/shared-seed.md#er141--the-last-threshold-for-a-reused-program) | reuse_paths |
| ER142 | proof | ER147 | [The supremal success on two four-copy streams at cubic width is 7/16 even in different orders.](../complexity/erasure/shared-seed.md#er142--when-can-a-program-simulate-independent-runs) | refresh |
| ER143 | proof | ER137 | [On one stream, asking every continuation question at one cut can cost less than asking one at each of many cuts.](../complexity/erasure/continuation-cuts.md#er143--a-single-stream-can-realize-both-prices) | reuse_paths |
| ER144 | proof | ER143,ER141,ER102 | [Two actual histories can cost more than two full residual observations on one history, even when two independent starts are cheap.](../complexity/erasure/continuation-cuts.md#er144--when-is-a-different-history-essential) | reuse_paths |
| ER145 | proof | ER144,ER135 | [With bounded individual space, two reuses test stability under every constant amplification and every constant number of reuses.](../complexity/erasure/continuation-cuts.md#er145--two-reuses-test-stability-under-amplification) | - |
| ER146 | ready | ER145 | [Can a finite test on the minimal automaton decide whether amplification changes the width order?](../complexity/erasure/continuation-cuts.md#er146--what-decides-stability) | - |
| ER147 | proof | ER148,ER150 | [The complete two-run curve has thresholds given by products of adjacent binomial tails.](../complexity/erasure/mistake-refresh.md#er147--the-complete-two-run-curve) | refresh |
| ER148 | proof | ER126,ER127 | [Opposite first predictions force a loss budget for each individual word at equality.](../complexity/erasure/mistake-refresh.md#er148--the-lower-bound-uses-opposite-first-arms) | refresh |
| ER149 | proof | - | [Refreshing after mistakes suffices for optimal prediction on two lists even in different orders.](../complexity/erasure/mistake-refresh.md#er149--refresh-only-on-a-mistake) | refresh |
| ER150 | proof | ER149,ER128,ER141 | [A reversible monitor can refresh without recording the order of correct guesses, even at the exact threshold.](../complexity/erasure/mistake-refresh.md#er150--implementing-the-rule-reversibly) | refresh |
| ER151 | proof | ER126 | [Every finite binary prediction tree gives a regular task with supremal success determined by a fractional cover at each integer degree.](../complexity/erasure/prediction-trees.md#er151--a-finite-game-for-reversible-memory) | prediction_trees |
| ER152 | proof | ER151,ER145 | [One finite cover test decides stability under amplification in the prediction tree family.](../complexity/erasure/prediction-trees.md#er152--deciding-stability-on-these-languages) | prediction_trees |
| ER153 | proof | ER152 | [Two 34-state tasks with identical general classification have different amplification costs.](../complexity/erasure/prediction-trees.md#er153--equal-worst-mistake-counts-give-different-classes) | prediction_trees |
| ER154 | proof | ER117,ER119,ER132 | [Amplification stability is not closed under binary regular intersection or union.](../complexity/erasure/prediction-trees.md#er154--stability-fails-under-intersection) | - |
| ER155 | proof | ER151,ER149 | [Three paths in a full prediction tree are hardest when they split as soon as possible.](../complexity/erasure/three-runs.md#er155--three-paths-in-a-full-tree) | three_runs |
| ER156 | proof | ER155,ER147 | [On three four-copy runs cubic width gives supremum 69/256, with exponent 11/3 at equality.](../complexity/erasure/three-runs.md#er156--four-copies-in-arbitrary-order) | three_runs |
| ER157 | ready | ER156 | [Can changing the order of questions on three runs ever lower optimal success?](../complexity/erasure/three-runs.md#er157--can-order-alone-spoil-the-optimum) | - |
| ER158 | proof | - | [A clean reversible read schedule works exactly when interacting variables have overlapping read intervals.](../complexity/erasure/offline-returns.md#er158--when-the-same-return-must-work-for-two-paths) | offline_returns |
| ER159 | proof | ER158 | [The exact clean oblivious read cost is the number of essential inputs plus the vertex cover number of the interaction graph.](../complexity/erasure/offline-returns.md#er159--the-exact-read-cost-is-a-vertex-cover) | offline_returns |
| ER160 | proof | ER1,ER159 | [One-pass terminal multiplicities determine the read versus garbage tradeoff. No third read is needed.](../complexity/erasure/offline-returns.md#er160--allowing-garbage-reduces-exactly-to-one-pass-problems) | offline_returns |
| ER161 | proof | ER158,TM47 | [For quadratic functions on clean schedules covering all inputs, a rank after deletions gives optimal randomized success.](../complexity/erasure/offline-returns.md#er161--a-different-rank-controls-random-clean-computation) | offline_returns |
| ER162 | proof | ER159 | [Adaptive reversible addressing can reduce the clean cost on a complete interaction graph from linear to logarithmic.](../complexity/erasure/offline-returns.md#er162--choosing-the-address-from-the-state) | offline_returns |
| ER163 | proof | ER162 | [Twice the certificate size minus sensitivity bounds clean adaptive reads from below and settles the leading factor for pair parity.](../complexity/erasure/offline-returns.md#er163--when-does-adaptive-addressing-save-reads) | offline_returns |
| ER164 | proof | ER163 | [Even vanishing error just on weights zero through two forces asymptotically twice as many adaptive clean layers as variables.](../complexity/erasure/offline-returns.md#er164--a-local-test-with-errors) | offline_returns |
| ER165 | ready | ER161,ER164 | [Does constant error permit a fractional saving in clean adaptive reads for pair parity?](../complexity/erasure/offline-returns.md#er165--can-constant-error-save-a-fraction-of-the-reads) | - |
| ER166 | proof | ER163,ER167,ER168 | [Two one-bit reversible tasks on shared data can share the bit or require linear leftover space together, even for their XOR.](../complexity/erasure/two-orders.md#er166--the-price-of-one-common-run) | two_orders |
| ER167 | proof | - | [Two alternately ordered triangular matrices can retain linear rank across every balanced cut after XOR.](../complexity/erasure/two-orders.md#er167--two-triangular-matrices-that-stay-hard-across-all-cuts) | two_orders |
| ER168 | proof | ER161,ER162 | [High rank on balanced cuts and small bias on large faces force linear space with adaptive addresses and a small linear reread allowance.](../complexity/erasure/two-orders.md#er168--a-cut-argument-when-the-addresses-themselves-are-adaptive) | two_orders |
| ER169 | proof | ER191,ER192 | [Adaptive addresses save half the second pass for every pair, including the typical pairs for which fixed schedules cannot.](../complexity/erasure/visit-counts.md) | visit_counts |
| ER170 | proof | ER162 | [On disjoint three-bit tasks returning the odd triple or an even symbol, one garbage bit per block is necessary even with adaptive interleaving.](../complexity/erasure/two-orders.md#er170--one-bit-per-block-even-under-adaptive-interleaving) | two_orders |
| ER171 | proof | - | [Two records give identical laws for entire local response tables. Mixed differences recover the triples. One arrangement admits a fast collective return.](../complexity/erasure/one-record.md#er171--two-locally-indistinguishable-records) | one_record |
| ER172 | proof | ER171 | [Reflecting the middle arc within halves forces linear depth for the same reversible shift even at two-thirds success.](../complexity/erasure/one-record.md#er172--a-lower-bound-from-incompatible-motions) | one_record |
| ER173 | proof | ER172 | [For a linear record, optimal depth is of order one plus the longest interval of independent columns.](../complexity/erasure/one-record.md#er173--when-a-linear-record-leaves-room-to-move) | one_record |
| ER174 | proof | ER172,ER173 | [Two independent records on disjoint bits each permit a fast shift. Their conjunction can require linear depth.](../complexity/erasure/one-record.md#er174--two-individually-easy-returns-can-conflict) | one_record |
| ER175 | proof | ER171,ER172,ER173 | [For every middle permutation the least exact depth is of order the least displacement of a triple permutation of winding −1, with linear fallback.](../complexity/foundations/transport.md#a-prediction-from-the-geometry-of-a-record) | fc_transport |
| ER176 | proof | ER94,ER98 | [With a correlated source the local predecessor loss splits into fully conditioned predictive loss and two nonnegative information terms.](../complexity/erasure/correlated-streams.md#er176--loss-depends-on-who-checks-the-erased-state) | correlated_streams |
| ER177 | proof | ER176 | [For any linear bit stream, audit horizon and memory profile, interval packing gives the exact minimum loss even allowing nonlinear updates.](../complexity/erasure/correlated-streams.md#er177--the-exact-optimum-for-linear-streams) | correlated_streams |
| ER178 | proof | ER176 | [Equal entropies on every interval permit a linear gap in optimal local loss. A hidden selector gives the exact memory curve.](../complexity/erasure/correlated-streams.md#er178--identical-interval-entropies-and-different-erasure-costs) | correlated_streams |
| ER179 | proof | ER177 | [Every packing optimum can be attained even when predicting one return alone needs one plus half the repeat count rounded up in spare bits.](../complexity/erasure/correlated-streams.md#er179--an-expensive-prediction-can-be-free-alongside-others) | correlated_streams |
| ER180 | proof | ER176 | [At minimum possible loss a conflict graph gives the width at each tick separately. All optima coexist for zero or one extra audit letter or for full support.](../complexity/erasure/compatible-cuts.md#er180--which-histories-may-share-a-state) | compatible_cuts |
| ER181 | proof | ER180 | [For h extra audit bits the sharp next width under a previous minimum is q^(2^(h−1)) per display with individual minimum q.](../complexity/erasure/compatible-cuts.md#er181--the-exact-price-of-minimizing-one-tick-too-soon) | compatible_cuts |
| ER182 | proof | ER181 | [Even on a full-support binary source with small fixed excess loss, minimizing earlier width can force order r cubed next where order r squared suffices separately.](../complexity/erasure/compatible-cuts.md#er182--a-gap-with-full-support-and-a-fixed-error-allowance) | compatible_cuts |
| ER183 | proof | ER178,ER180 | [With one dependency and a uniform law on proper intervals, one spare bit suffices exactly for a class of local XOR sums, with quantitative stability.](../complexity/erasure/one-dependency.md#er183--an-exact-and-stable-test-for-one-spare-bit) | one_dependency |
| ER184 | proof | ER182 | [At fixed excess and full support, separate width two can become unbounded under the preceding minimum. The whole tradeoff has order 1 + N/w².](../complexity/erasure/spending-loss.md#er184--a-sharp-width-tradeoff-at-fixed-total-excess) | spending_loss |
| ER185 | ready | ER177,ER178,ER179,ER183 | [Which nonlinear sources with deterministic or fresh conditional bits attain every interval packing optimum?](../complexity/erasure/correlated-streams.md#which-nonlinear-sources-admit-the-interval-rule) | - |
| ER186 | proof | ER184,ER181 | [Any fixed positive slack bounds the later width by order q^(2^s) under the preceding optimum, for fixed audit horizon and separation s.](../complexity/erasure/advance-answers.md#er186--a-finite-upper-bound-with-any-positive-slack) | advance_answers |
| ER187 | proof | ER186,ER182 | [At separation s and audit length at least 2s, the exponent 2^s is necessary even on full-support binary streams with twice the small individual loss allowance.](../complexity/erasure/advance-answers.md#er187--the-table-exponent-is-necessary) | advance_answers |
| ER188 | ready | ER187 | [Does the worst exponent for simultaneous widths decrease for shorter audits, especially with no extra letters?](../complexity/erasure/advance-answers.md#what-can-still-change-the-exponent) | - |
| ER189 | proof | ER167,ER168 | [A polynomial-time construction of conflicting orders forces linear rank across every balanced cut using two paths through an expander.](../complexity/erasure/explicit-orders.md#er189--an-explicit-answer-to-the-rank-question-of-er169) | explicit_orders |
| ER190 | proof | ER163,ER166 | [One leftover bit saves half of a second pass on every pair of these orders with linear workspace.](../complexity/erasure/explicit-orders.md#er190--saving-half-the-second-pass) | explicit_orders |
| ER191 | proof | ER167,ER168 | [For typical orders, saving a fixed fraction of the second pass needs linear working space or linear entropy in the sets of addresses read in a constant number of blocks.](../complexity/erasure/explicit-orders.md#er191--most-orders-need-nearly-two-visits-with-small-working-memory) | explicit_orders |
| ER192 | proof | ER190 | [A chunk parity correction gives exact adaptive computation of both answers in three half-passes and square-root space for every pair of orders.](../complexity/erasure/visit-counts.md#er192--the-parity-that-cancels-half-the-visits) | visit_counts |
| ER193 | proof | ER192 | [Two random bits give reversible XOR with success at least three quarters in three half-passes and logarithmic space.](../complexity/erasure/visit-counts.md#er193--reversible-schedules-with-a-small-chance-of-running-late) | visit_counts |
| ER194 | proof | ER191,ER193 | [Linear variation in the total visit counts is necessary for saving a fixed fraction of the second pass on typical orders with sublinear space.](../complexity/erasure/visit-counts.md#er194--how-much-variation-in-visit-counts-is-essential) | visit_counts |
| ER195 | proof | ER192,ER193 | [Complementing coefficients gives similar adaptive savings for two procedures with nonlinear bit emissions and arbitrary permutations.](../complexity/erasure/visit-counts.md#er195--which-tasks-admit-the-same-saving) | visit_counts |
| ER196 | ready | ER201,ER202,ER199,ER192 | [Can an adaptive algorithm beat three half-passes with sublinear memory when it cannot identify a designated visit to each bit?](../complexity/erasure/marked-visits.md#what-remains-of-er196-and-er197) | - |
| ER197 | ready | ER190,ER193 | [Can exact reversible computation attain the same three half-passes with sublinear working memory for every pair?](../complexity/erasure/visit-counts.md) | - |
| ER198 | proof | ER194,ER200 | [With sublinear working memory on typical orders, constant advantage needs at least four thirds of a pass asymptotically, on both lists at once.](../complexity/erasure/sparse-cuts.md) | sparse_cuts |
| ER199 | proof | ER198 | [Below five thirds of a pass by fixed slack, visit counts on each list require linear entropy even allowing each bit to help predict its own count.](../complexity/erasure/sparse-cuts.md#the-task-and-bounds) | sparse_cuts |
| ER200 | proof | ER191 | [For typical alternating orders, sampling a small fraction of the columns retains nearly full rank on any fixed small linear set of rows with high probability.](../complexity/erasure/sparse-cuts.md#er200--almost-full-rank-from-a-sparse-sample) | sparse_cuts |
| ER201 | proof | ER198,ER192 | [Three half-passes are optimal on typical orders when a sublinear-memory observer can mark one visit per address even retrospectively.](../complexity/erasure/marked-visits.md#er201--a-sharp-bound-when-visits-have-designated-roles) | marked_visits |
| ER202 | proof | ER203 | [An exact four-thirds algorithm would hide whether an observed bit was read elsewhere even from a predictor seeing almost the entire input.](../complexity/erasure/marked-visits.md#er202--how-much-can-a-local-view-predict) | marked_visits |
| ER203 | proof | ER198,ER200 | [Weighting sampled sets by local scores gives a quadratic bound on total predicted exclusivity.](../complexity/erasure/marked-visits.md#er203--a-weighted-estimate-on-the-sampled-addresses) | marked_visits |
| FC1 | proof | - | [Commutation and deletion recover the finest split of the smallest predictive machine. Separate registers have an exact extra-state cost.](../complexity/foundations/parts.md#recovering-the-factors-from-experiments) | fc_parts |
| FC2 | proof | FC1 | [Adding sensors can reverse the separation of two controls logarithmically many times in the number of physical states.](../complexity/foundations/parts.md#how-often-can-more-observations-reverse-the-answer) | fc_parts |
| FC3 | proof | FC2 | [Two-bit sensors allow at most two reversals on independent flips. Three-bit sensors in five consecutive sites allow arbitrarily many.](../complexity/foundations/parts.md#a-threshold-for-local-sensors) | fc_parts |
| FC4 | proof | - | [For fresh mixtures of reversible controls and an invariant full-support preparation, the least distinguishing reading count is even. One call attains it.](../complexity/foundations/replacement.md#the-even-law) | fc_replacement |
| FC5 | proof | FC4 | [The output support cap of one call gives a sharp logarithmic reading bound even against arbitrary adaptive reuse.](../complexity/foundations/replacement.md#how-many-readings-can-be-needed) | fc_replacement |
| FC6 | proof | FC1,FC4 | [With parity lamps, a covering radius determines the worst reading threshold. With singleton and pair lamps a matching gives it.](../complexity/foundations/replacement.md#new-readings-without-new-states) | fc_replacement |
| FC7 | proof | FC4 | [Reversible components outside the trusted control family can require arbitrarily many readings even when deterministic.](../complexity/foundations/replacement.md#when-the-controls-are-incomplete) | fc_replacement |
| FC8 | proof | ER172,ER173 | [Bounded-depth shift with pointwise return at fixed success is characterized by one common high-mass set with locally restricted projections.](../complexity/foundations/audit.md#when-exact-return-permits-a-fast-shift) | fc_audit |
| FC9 | proof | FC8 | [Nonuniform preparations with matching interval entropies through half the ring can need logarithmic versus linear depth.](../complexity/foundations/audit.md#equal-interval-entropies-can-hide-exponentially-different-costs) | fc_audit |
| FC10 | proof | ER171,ER173,FC1 | [Returning the predictive state of any lamp bank has an interval criterion. For majority records one possible future press already forces linear depth.](../complexity/foundations/future.md#which-state-has-to-come-back) | fc_future |
| FC11 | proof | FC10,ER172 | [On the aligned ring the optimal error under k random future press opportunities scales as the smaller of one and k divided by depth.](../complexity/foundations/future.md#a-quantitative-experiment-with-random-presses) | fc_future |
| FC12 | ready | ER175,FC11 | [Do the permutation and depth bounds survive less regular geometry or constant error?](../complexity/foundations/transport.md#what-the-proof-leaves-open) | - |
| FC13 | proof | FC1 | [Deadline tables determine a unique finest parallel split without common central periods. For bit translations a formula counts every irreducible split.](../complexity/foundations/deadlines.md#a-symmetry-that-obstructs-identification) | fc_deadlines |
| FC14 | proof | FC13 | [An alternative fully refined split exists exactly when one factor has a nonzero map to another factor’s common central periods killing its point stabilizer.](../complexity/foundations/shears.md#exact-ambiguity-criterion) | fc_shears |
| FC15 | proof | FC14 | [When corrections cannot propagate through two maps, a product of Hom sizes counts all splits. Gauge and word-equation groups give explicit families.](../complexity/foundations/shears.md#counting-the-splits-when-periods-cannot-pass-through-two-maps) | fc_shears |
| FC16 | proof | FC4 | [A single known step reveals cyclic bias with two readings unless shifting twice preserves the marking.](../complexity/foundations/pair-dials.md#the-same-dials-test-the-direction-of-time) | fc_pair_dials |
| FC17 | proof | FC10 | [Pair readings after individual flips identify every sign pattern up to sign on an odd abelian group exactly when the tested addresses affinely generate it.](../complexity/foundations/pair-dials.md#how-many-sites-must-be-available-for-test-flips) | fc_pair_dials |
| FC18 | proof | FC17,FC11 | [Adding the readings after one preannounced flip makes the best success probability of a shallow shift exponentially small in circumference divided by depth.](../complexity/foundations/pair-dials.md#one-fixed-address-changes-the-cost-of-transport) | fc_pair_dials |
| FC19 | proof | FC4 | [With partial control of a class-observed walk, the uncontrolled quotient dimension determines the sharp call horizon for distinguishing device menus.](../complexity/foundations/class-readers.md#exact-equivalence-and-the-price-of-a-missing-direction) | fc_class_readers |
| FC20 | proof | FC19 | [Two positive rational walks with identical histories at every horizon, unrelated by any relabelling, can be distinguished by adding a shared reference call.](../complexity/foundations/class-readers.md#rational-ambiguity-beyond-any-relabelling) | fc_class_readers |
| FC21 | proof | FC3,FC6,FC14 | [Local margins certify recovery of the finest parallel split from corrupted deadline tables on a known transitive action.](../complexity/foundations/noisy-registers.md#fc21--stability-for-transitive-permutation-actions) | fc_noisy_registers |
| FC22 | proof | FC21 | [Hidden switch pairs have minimum total variation separation 1/9. A linear number of allowed examples suffices and is necessary even with a fixed fraction of replacements below 1/18.](../complexity/foundations/noisy-registers.md#fc22--sharp-separation-and-learning-from-positive-examples) | fc_noisy_registers |
| FC23 | proof | FC22 | [Quadratic relations recover hidden switch pairs in polynomial time from a quadratic number of clean examples.](../complexity/foundations/noisy-registers.md#fc23--polynomial-time-with-clean-samples) | fc_noisy_registers |
| FC24 | proof | FC4,FC20 | [At equilibrium a minimal distinguishing set of controls on n hidden states has at most 2n−3 labels. Positive rational menus attain the bound.](../complexity/foundations/coalitions.md#fc24--the-directed-bound) | fc_coalitions |
| FC25 | proof | FC24 | [Individual normality or reverse access lowers the sharp bound to n−1 controls. Simple positive spectra alone still allow 2n−3.](../complexity/foundations/coalitions.md#fc25--what-access-to-the-reverse-buys) | fc_coalitions |
| FC26 | proof | FC25 | [Every upward-closed family excluding the empty set occurs as the sets distinguishing two positive rational symmetric menus through one lamp.](../complexity/foundations/coalitions.md#fc26--which-sets-can-detect-a-change) | fc_coalitions |
| FC27 | proof | FC24 | [If every smaller set passes, the probability of k consecutive calls without a reset bounds adaptive transcript distance. The bound is sharp at k calls.](../complexity/foundations/coalitions.md#fc27--how-much-of-a-long-test-survives-random-erasure) | fc_coalitions |
| FC28 | proof | FC27 | [With hidden resets and one binary lamp, the least calls needed for constant advantage among pairs requiring k buttons has exponential rate reciprocal to the survival probability.](../complexity/foundations/coalitions.md#fc28--recognizing-a-history-that-survived) | fc_coalitions |
| FC29 | ready | FC22,FC23,FC34,FC35 | [Can polynomial time recover hidden pairs from linearly many clean samples? Can we approach the robust decoding cost of noisy parity?](../complexity/foundations/noisy-registers.md#what-is-the-cost-of-finding-the-split) | - |
| FC30 | proof | FC28,FC32 | [When k distinct buttons are necessary and each press survives with probability p, visible and hidden resets have the same optimal cost of order p to the power −k, even charging for preparations and readings.](../complexity/foundations/hidden-resets.md#the-precise-comparison) | fc_hidden_resets |
| FC31 | ready | FC21 | [When only noisy lamp histories are available, what assumptions allow robust inference of the action and its independent parts?](../complexity/foundations/README.md#questions-that-would-change-the-theory) | - |
| FC32 | proof | FC28 | [With free preparations and readings, rare starts reduce the overhead above the exponential call bound to at most an iterated logarithm.](../complexity/foundations/coalitions.md#fc32--when-fresh-preparations-cost-nothing) | fc_coalitions |
| FC33 | proof | FC25,FC30 | [Pairwise transfer on a ring and a record of continuity attain the optimal hidden-reset time with only quadratically many states and symmetric kernels.](../complexity/foundations/hidden-resets.md#fc33--how-much-hidden-memory-does-the-test-need) | fc_hidden_resets |
| FC34 | proof | FC22,FC23 | [Recovering r scrambled switch pairs at any fixed confidence takes 4r/log₂(4/3) clean examples up to an additive constant.](../complexity/foundations/pair-threshold.md#fc34--the-transition-in-clean-sample-size) | fc_pair_learning |
| FC35 | proof | FC22 | [Efficiently recovering the hidden pairs with independent noise on one known bit would solve learning parity with noise at the same rate.](../complexity/foundations/pair-noise.md#fc35--a-single-unreliable-bit) | fc_pair_learning |
| FC36 | proof | FC23,FC34 | [For hidden pairs, even unrestricted statistical tests on groups of fewer than a fixed fraction of r clean moves need exponentially many inverse-polynomial-tolerance queries. Groups of linear size suffice.](../complexity/foundations/pair-noise.md#fc36--averages-can-hide-the-entire-split) | fc_pair_learning |
| FC37 | proof | FC33 | [A binary lamp and an adaptive order of button presses attain optimal hidden-reset time with only linearly many states.](../complexity/foundations/folding.md#fc37--linear-states-with-adaptive-button-order) | fc_folding |
| FC38 | ready | FC36 | [What is the least group size for polynomially many statistical queries to recover hidden switch pairs?](../complexity/foundations/pair-noise.md#fc36--averages-can-hide-the-entire-split) | - |
| FC39 | proof | FC1,FC26 | [Two button laws indistinguishable on every proper control set from zero require exactly 2ⁿ−1 fixed presses from a uniform start. A message independent of the answer reduces this to order 2^(n/2).](../complexity/foundations/feedback-search.md#fc39--the-price-of-directing-a-search) | fc_feedback_search |
| FC40 | proof | FC39 | [One walk attains all minimum costs for visiting prescribed numbers of distinct candidates in a binary affine space. This determines the feedback cost at every testing advantage to within 11n+1 presses.](../complexity/foundations/feedback-search.md#fc40--the-cost-to-visit-any-number-of-candidates) | fc_feedback_search |
| FC41 | proof | FC40 | [Greedy basis weights merge under independent extensions and are exactly what all joint travel costs distinguish. One-dimensional partners recover the whole list.](../complexity/foundations/feedback-search.md#fc41--what-survives-composition) | fc_feedback_search |
| FC42 | proof | - | [In the single-pair identity model with rows of size at most q+1, loss budgets for any finite function are feasible exactly under a q-ary prefix inequality at each output.](../complexity/foundations/local-erasure.md#fc42--the-precise-cost-is-a-prefix-code) | fc_local_erasure |
| FC43 | proof | FC42 | [At minimum loss, erasing q^h pair states needs exactly 2h−2 ticks for h at least two. The same holds for minimum mean loss under uniform inputs.](../complexity/foundations/local-erasure.md#fc43--a-sharp-time-bound-at-minimum-loss) | fc_local_erasure |
| FC44 | proof | FC1 | [In a critical system of binary comparisons, counts after simultaneous restrictions determine the entire deletion rule up to exchanging observers with observed names. A single extra row test removes the ambiguity.](../complexity/foundations/cascades.md#fc44--every-ambiguity-in-the-counts-is-a-global-reversal) | fc_cascades |
| FC45 | proof | FC44 | [For n at least eight, deleting up to n−4 names per test is necessary and sufficient to recover the rule up to reversal.](../complexity/foundations/cascades.md#fc45--the-sharp-size-of-a-simultaneous-intervention) | fc_cascades |
| FC46 | proof | FC44 | [With only single-name deletions and up to s extra rows suppressed per test, exact recovery costs order n²/s + n log n adaptive counts.](../complexity/foundations/cascades.md#fc46--what-if-the-experiment-separates-observers-from-objects) | fc_cascades |
| FC47 | proof | FC45,FC46 | [Linear adaptive count queries recover the rule up to reversal, via a general reconstruction bound for scores additive on disconnected sets of a bounded-degree graph with known weighted degrees.](../complexity/foundations/cascades.md#fc47--linear-query-complexity-with-feedback) | fc_cascades |
| FC48 | proof | FC45,FC47 | [The same recovery task with all tests fixed in advance requires and admits order n⁴ counts. Some pairs disagree on just four of the 2ⁿ possible tests.](../complexity/foundations/cascades.md#fc48--the-cost-of-fixing-all-queries-in-advance) | fc_cascades |
| FC49 | proof | FC40,FC41 | [The worst additive cost of requiring the sole feedback bit to be linear grows as Θ(2^(4n/7)) in the arbitrary binary baseline experiment.](../complexity/foundations/message-shape.md#fc49--the-cost-of-insisting-on-one-parity) | fc_message_shape |
| FC50 | proof | FC43 | [Without a loss limit, erasure capacity in T ticks grows as 3^(T/3) at three contacts per row and q^(T/2) at q+1 contacts for q at least three, up to constant factors.](../complexity/foundations/erasure-rate.md#fc50--only-three-contacts-give-a-speedup-in-the-leading-term) | fc_erasure_rate |
| FC51 | proof | FC47,FC48,FC53 | [A deterministic polynomial-time decoder attains the optimal linear adaptive count bound for critical observers. The fixed-query cost remains quartic.](../complexity/foundations/efficient-counts.md#fc51--linear-queries-with-efficient-decoding) | fc_efficient_counts |
| FC52 | proof | FC50 | [For three contacts the exact asymptotic erasure rate is the same under maximum loss and uniform mean loss. The curved part runs from 1/2 to 5/9 lost observations per tick.](../complexity/foundations/erasure-rate.md#fc52--the-entire-frontier-for-three-contacts) | fc_erasure_rate |
| FC53 | proof | FC47 | [Given bounded group degrees and distinct neighbor groups at every vertex, maximum matching sizes on unions of independent groups recover all edge multiplicities in deterministic polynomial time and linear queries.](../complexity/foundations/efficient-counts.md#fc53--recovering-a-graph-from-matching-sizes-on-groups) | fc_efficient_counts |
| FC54 | proof | FC50 | [At full speed erasing N initial pairs requires order N objects. Each further tick can add order M inputs up to order M² capacity on M objects.](../complexity/foundations/erasure-rate.md#fc54--the-joint-law-of-time-and-object-count) | fc_erasure_rate |
| FC55 | proof | FC54 | [Requiring a fixed final pair reduces three-contact capacity from exponential to quadratic in time with ample objects. Four or more contacts retain the full joint time and space bound.](../complexity/foundations/erasure-rate.md#fc55--does-the-final-state-have-to-keep-moving) | fc_erasure_rate |
| FC56 | proof | FC55 | [At three contacts, a persistent display permits full erasure speed exactly when its reader equates two disjoint pairs. Otherwise capacity is at most quadratic in time.](../complexity/foundations/erasure-rate.md#fc56--exactly-which-readers-force-slow-erasure) | fc_erasure_rate |
| FC57 | proof | FC53,FC60 | [Group matching queries still recover all edge multiplicities in deterministic polynomial time and linear queries given only a degree bound and distinct neighbor groups at each vertex.](../complexity/foundations/hidden-degrees.md#fc57--matching-queries-without-the-degrees) | fc_hidden_degrees |
| FC58 | proof | FC56 | [Two persistent answers with two disjoint pairs each can both erase at full speed exactly when their supports share at most one name. Otherwise at least one capacity is at most quadratic in time.](../complexity/foundations/shared-outputs.md#fc58--two-answers-with-two-pairs-apiece) | fc_shared_outputs |
| FC59 | proof | FC58 | [For arbitrarily many requested answers every proper subset can run at full speed while the full set cannot. With two pairs per answer, three requests already defeat pairwise testing.](../complexity/foundations/shared-outputs.md#fc59--pairwise-tests-and-arbitrarily-large-obstructions) | fc_shared_outputs |
| FC60 | proof | FC53 | [For scores additive on separated sets and subadditive on independent sides of a cut, a deterministic polynomial-time algorithm recovers pair scores of bounded weighted degree in linear queries. This includes principal adjacency ranks.](../complexity/foundations/hidden-degrees.md#fc60--learning-pair-values-from-subadditive-counts) | fc_hidden_degrees |
| FC61 | proof | FC58 | [Universally legal tests with one partner recover exactly the four names of a two-pair answer. Adaptive recovery costs n²/6 + O(n) tests. Fixed lists need all pairs except order n^(3/2).](../complexity/foundations/shared-outputs.md#fc61--learning-the-support-by-trying-partners) | fc_shared_outputs |
| FC62 | proof | FC58,FC59 | [With two disjoint representations per answer a uniform bound on the number of answers per test suffices to certify full speed. A compatible intersection graph has no induced path on thirteen answers.](../complexity/foundations/bounded-obstructions.md#fc62--a-finite-bound-for-two-pairs-per-answer) | fc_bounded_obstructions |
| FC63 | ready | FC60,FC65,FC66,FC67 | [Is there a fixed deterministic list of linear size recovering pair scores for every instrument satisfying FC60?](../complexity/foundations/fixed-scores.md#what-is-still-open) | - |
| FC64 | proof | FC49 | [Two systems with identical full-feedback travel for every prefix and every partner have a limiting press cost ratio of 20/17 when two syndrome bits are withheld.](../complexity/foundations/message-shape.md#fc64--when-a-complete-cost-profile-stops-predicting-cost) | fc_message_shape |
| FC65 | proof | FC47 | [At bounded degree, linear fixed lists recover pair scores if every disagreement has a bounded witness. Examples include maximum matching size and principal adjacency rank on ordinary graphs.](../complexity/foundations/fixed-scores.md#fc65--one-list-for-scores-determined-by-the-induced-graph) | fc_fixed_scores |
| FC66 | proof | FC65 | [For arbitrary rational component scores and bounded pair weights and degrees, a linear first batch and O(n^η) further tests for any fixed positive η recover all pair scores. Logarithmically many bits select the second batch.](../complexity/foundations/fixed-scores.md#fc66--a-second-batch-below-any-prescribed-positive-power) | fc_fixed_scores |
| FC67 | proof | FC60,FC66 | [Typical linear lists of independent sparse or half-density tests fail to distinguish all monotone FC60 instruments even at degree fourteen. The instrument may be chosen last.](../complexity/foundations/fixed-scores.md#fc67--when-the-instrument-can-be-chosen-last) | fc_fixed_scores |
| FC68 | proof | FC64,FC70 | [With two bits withheld from the syndrome, linear feedback costs at most 7/6 of optimal travel. Three-button blocks attain this ratio in the limit.](../complexity/foundations/linear-penalty.md#fc68--the-linear-penalty-with-two-bits-withheld) | fc_linear_penalty |
| FC69 | ready | FC71 | [The largest minimal incompatible request with two disjoint pairs per answer has size between three and seven. What is its exact size?](../complexity/foundations/seven-answers.md#why-seven-answers-per-test-suffice) | - |
| FC70 | proof | FC41,FC64 | [With t bits withheld and m targets per syndrome, the maximum extra travel from linear feedback is (2^t − 1 − t)(m − 1), allowing the rank to vary.](../complexity/foundations/linear-penalty.md#fc70--exact-additive-penalty-at-every-shortfall) | fc_linear_penalty |
| FC71 | proof | FC62 | [Every compatible connected request with two disjoint representations per answer has at most six answers. Testing all groups of up to seven suffices.](../complexity/foundations/seven-answers.md#fc71--every-compatible-connected-request-has-at-most-six-answers) | fc_seven_answers |
| FC72 | proof | FC60 | [Visiting every ordered separation of two constant-size sets takes linear switch flips if either size is one and order n log n otherwise.](../complexity/foundations/moving-tests.md#fc72--which-patterns-are-expensive-to-visit) | fc_moving_tests |
| FC73 | proof | FC72,FC39 | [To distinguish two disjoint edges from a four-vertex path by matching readings, b feedback bits give optimal deterministic movement Θ(n + n log(n)/2^b).](../complexity/foundations/moving-tests.md#fc73--the-price-of-directing-a-moving-experiment) | fc_moving_tests |
| FC74 | proof | FC73 | [At linear movement cost, limiting the reader to logarithmically many readings raises the required feedback from log log n to 2 log log n bits up to additive constants.](../complexity/foundations/moving-tests.md#fc74--when-taking-readings-also-costs-something) | fc_moving_tests |
| FC75 | ready | FC68,FC70 | [Is the limiting ratio of linear to unrestricted travel on the block examples sharp for every fixed feedback shortfall?](../complexity/foundations/linear-penalty.md#what-about-wider-messages) | - |
| FC76 | ready | FC74 | [How many schedules suffice for linear movement with intermediate reading budgets on the four-name decision?](../complexity/foundations/moving-tests.md#how-does-the-feedback-requirement-change-between-the-endpoints) | - |
| FC77 | proof | FC27,FC33 | [At optimal time the number of available button orders times the number of states must grow at least quadratically, even with early restarts.](../complexity/foundations/folding.md#fc77--how-much-order-choice-can-replace-hidden-states) | fc_folding |
| FC78 | proof | ER171,ER173 | [A noisy copy of borrowed memory gives a sharp depth and variation law for every size of joint record of the two returned strips.](../complexity/foundations/noisy-return.md#fc78--what-the-shifted-data-reveal) | fc_noisy_return |
| FC79 | proof | FC78 | [With fixed positive correlation and noise, a b-bit summary of shifted data alone gives least depth of order square root n plus b.](../complexity/foundations/private-addresses.md#fc79--the-cost-of-separating-the-two-outputs-before-summarizing) | fc_noisy_return |
| FC80 | proof | FC37,FC77 | [The time, state count and number of possible orders for hidden resets have a matching tradeoff from one order through k.](../complexity/foundations/order-memory.md#fc80--trading-order-choices-for-hidden-states) | fc_order_memory |
| FC81 | proof | FC79 | [At fixed noise, r adaptive probes or r bits of conversation before writing a b-bit record add order min(r,2^b) inside the depth formula.](../complexity/foundations/private-addresses.md#fc81--how-much-of-the-auxiliary-strip-must-the-writer-inspect) | fc_noisy_return |
| FC82 | ready | FC80 | [What is the cost of feedback in the reset experiment if the charge includes decisions on abandoned trials?](../complexity/foundations/folding.md#a-remaining-question) | - |
| FC83 | proof | FC78,FC81 | [For noise p up to one quarter, the depth without a summary is of order min(n,√(n/p)). Joint messages and limited access have sharp extensions.](../complexity/foundations/noisy-return.md#fc83--when-does-a-nearly-perfect-copy-act-like-a-perfect-one) | fc_noisy_return |
| FC84 | ready | FC78,FC81,FC83 | [Do adaptive probes and communication still cost the same depth when the reference correlation vanishes?](../complexity/foundations/noisy-return.md#how-much-can-weak-correlations-reveal) | - |
| IS1 | proof | - | [With fixed feedback alphabet the two-batch price of decoder memory is determined to within a constant for every archive size.](../complexity/independent-set-search/feedback.md) | feedback |
| IS2 | proof | IS1 | [One feedback bit admits an exact formula and whole-part first tests on the hardest graph.](../complexity/independent-set-search/one-bit.md) | feedback |
| IS3 | ready | IS13 | [Does one archived bit still suffice when the instruction width falls below the optimum threshold by order square root of depth?](../complexity/independent-set-search/pairing.md#is13--crossing-half-the-depth) | - |
| IS4 | proof | IS2 | [One delayed feedback bit has an exact price. Splitting a part can beat every whole-part first batch.](../complexity/independent-set-search/delay.md) | delayed |
| IS5 | proof | IS4 | [Without an archive a delay of about 29 percent of adaptive depth costs only bounded extra work.](../complexity/independent-set-search/delay.md#how-long-is-waiting-almost-free) | delayed |
| IS6 | proof | IS5,IS1 | [For a fixed number of feedback bits and linear total delay, prefix capacities determine the cost within bounded error.](../complexity/independent-set-search/stages.md) | stages |
| IS7 | exact | IS6 | [Of 101 equal-capacity schedules at adaptive depth 600, the unique best arrivals are 118 and 241.](../complexity/independent-set-search/stages.md#an-exact-comparison-at-depth-600) | loads |
| IS8 | proof | IS7 | [With at least d+1 instructions and one common delay an integer minimum gives the optimum for every archive size.](../complexity/independent-set-search/wide.md#is8--an-exact-formula-when-the-instruction-arrives-all-at-once) | wide |
| IS9 | proof | IS8 | [Enough descendant leaves under each early prefix eliminate all benefit from recall even for staged arrivals.](../complexity/independent-set-search/wide.md#is9--eliminating-the-archive-under-staged-arrivals) | wide |
| IS10 | proof | IS9 | [A square-root correction prices early bits. At a single delay ℓ proportional to d and smaller than d, optimal cost needs d/2 + √(ℓ/2) instructions up to order d^(1/4).](../complexity/independent-set-search/wide.md#is10--the-first-correction-when-width-grows) | wide |
| IS11 | proof | IS10 | [The least number of instructions attaining optimal cost has an exact integer formula for a common linear delay below depth.](../complexity/independent-set-search/pairing.md) | pairing |
| IS12 | proof | IS11 | [One archived bit saves exactly one test on an infinite family, including depth 20,604.](../complexity/independent-set-search/pairing.md#is12--an-infinite-family-that-needs-the-archive-bit) | pairing |
| IS13 | proof | IS11 | [Across a square-root window about half depth the cost is determined up to a bounded number of tests uniformly in archive size.](../complexity/independent-set-search/pairing.md#is13--crossing-half-the-depth) | pairing |

## How to work here

Run these commands from the repository root. The first validates the register and shows the current queue. The second includes deferred work and finished results. The third runs the computations for one track and its dependencies. Replace `CO` by a single ID or `all` to change the scope.

~~~sh
.venv/bin/python -B research/track.py
.venv/bin/python -B research/track.py --all
.venv/bin/python -B research/track.py --check CO
~~~

* Use the register above as the single editable queue. `active` marks the current priority, `ready` another available problem, `parked` a deliberate deferral. Use `blocked` for an unresolved dependency. A priority does not imply a background process.
* `proof` points to a written argument, `exact` to a finite exact computation, `numeric` to numerical evidence and `refuted` to a counterexample. Record a false conjecture and the counterexample together. A refuted premise cannot justify a downstream proof. Preserve the original ID when closing a question. Split off a new ID if the result covers only a subcase.
* A contributor taking a task marks it active and records scope in [LOG.md](LOG.md). On handoff add the result, assumptions, failed approaches, reproduction command and next decision. Keep large derivations with the topic. Link from the register and update the digest for substantial results.
* Give new experiments deterministic inputs or seeds. Keep example checks separate from general proofs. Register new scripts in `track.py` and the workspace `check.sh`. The `survey` check replays the PDF inventory and seven baseline examples. The `second` check covers the four later proposals, with `cost` and `length` for branching and `growth`, `ratio` and `layers` for graphs.
* For CO18 and CO19 separate the first nonconstant readout from the first one with memory. Record the actual gap at onset. A sequence of larger thresholds with no proof of finiteness belongs under lower bounds.
