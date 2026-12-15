# What survives when one device replaces another?

[Resources and composition](../RESOURCES.md) · [Complexity map](../README.md) · [DT results and dependencies](../RESULTS.md#dt) · [Literature](../LITERATURE.md#composition) · [Original framing](before-counting.tex)

A device has a hidden input, a menu of questions and a label determined by that input. Several different inputs may have the same label. A caller may also consult an independent helper. Correctness depends on the label and helper, while probe replies can depend on the hidden representation.

Start with [the loop](composition.md) or [when a continuation acts as a test](continuations.md). Then choose the kind of comparison you need. Here $t$ is the source cost, and replacement is in one direction, from A to B. Unless a note says otherwise, the devices are finite, local computation is free and the cost is the number of probes.

**Can many cheap predictions be composed?** [DT193–194](many-answers.md)
give the exact amortized limits for every answer and for parity.
[DT195](long-computations.md) turns parity into a test for
all deterministic callers when inputs are their own labels.
[DT196–198](count-boundaries.md) explain how OR, majority
and moving thresholds choose different single-input costs.


**Which exponent survives replacement?** [DT170](deadline-levels.md)
shows that up to $q$ distinct deadlines per search test give
sharp exponent $2+1/q$ for fixed $q$. [DT181](exact-levels.md)
attains it with exact agreement and logarithmic addresses.
[DT182](random-omissions.md) gives the randomized costs of
these same examples. [DT183 and DT189](hidden-rows.md)
recover the full exponent against randomized callers with
longer addresses. [DT177](deadline-threshold.md) and
[DT184](exact-threshold.md) settle the deterministic
threshold for a quadratic guarantee under bounded stretch
and exact deadlines respectively. Both take order $\log t$
distinct deadline values per test.
With one deadline, [DT200–201](shared-vector.md) reach
$\Omega(t^3/\log t)$ for exact standalone costs without
a helper, leaving a single logarithm in DT164.

**How accurate does a score need to be?** [DT166–169](tilted-entropy.md)
give the sharp inverse-square threshold in address length
for vanishing one-call error. [DT185–187](protected-samples.md)
resolve DT165 for one added probe by packing many names into
one leaf. [DT188 and DT191](balanced-cells.md) cover arbitrary
menus with two-sided one-call comparisons. At error $C/m^2$
on $m$-bit addresses the horizon needed for bounded randomized
cost grows as $\log(2+C)$. [DT173](universal-entropy.md)
gives the lower bound.

**Who gets to see the coins?** [DT151–154](expectation.md) and [DT155–158](rate-probes.md)
compare three costs of choosing a test after randomization. How much
does the test reveal about the sampled program? How many bits name
the test? How many probes does it take to decide which test to name?
[DT158–161](rare-changes.md) locate the exponential transition
and ask what remains between linear and quadratic work.

## From a deadline to an interaction

| What the caller may do | What determines cost | Where the description breaks |
|---|---|---|
| Return the entire path through fresh calls | [DT1–5](calls.md) keep deadlines achievable **together**. For a binary label the worst time suffices. | [DT3](masked.md) gives equal all-prior means but different loop costs with three labels. [DT8](deadlines.md) is a finite example. |
| Spend only one phase on each input | [DT6–7](partial-return.md) let the caller accept a set of possible labels. | [DT9](returning.md) makes a preview useful if the caller can return later. |
| Interleave at will, exact worst-case cost | [DT10](online.md) gives the exact additive replacement price by online simulation. | [DT13–18](replacement-cost.md) study the size and output of a witnessing client. [Total tests](unrestricted.md) can encode a search task at an extra cost. |
| Forget timing detail | [DT42–44 and DT51](forgetting.md) give a sharp quadratic envelope and bounds on the bits needed to estimate cost. | These bits estimate optimal costs. They need not encode a strategy. |
| Meet multiple additive budgets | [DT80–82](prices.md) compare fixed prices and dynamic choices. | Every scalar optimum can agree while the peak cost grows by the number of resources. |
| Revise instructions under limited feedback | [DT138–141](repricing.md) separate fixed schedules, load-triggered prices and current preview. | [DT144–147](joint-preview.md) give the joint price of limited revisions and information, including pooled budgets. [DT148–150](scarce-preview.md) finish the case of fewer bits than ticks. |
| Assign one read per bank | [DT85–89](bank-games.md) study a fixed function family with varying replica lists. | A two-replica rule composes on explicit request graphs. Three replicas permit PSPACE-complete feasibility. |
| Reuse some banks | [DT90](bank-memory.md) measures the state needed to remember past bank use. | [DT91](last-level.md) preserves the leading rate even with every available extra read. [DT92–94](one-repeat.md) study feasibility with one repeat. [DT99](path-budgets.md) gives a fixed-parameter algorithm on trees with few leaves. |
| Merge pasts with a repeat | [DT100–102](path-witnesses.md) give a leaf-parameter algorithm for arbitrary past bank sets. [DT103–106](threshold-witnesses.md) show exponential witness growth for singleton pasts. | One fixed future can need arbitrarily many pasts to witness failure, even with two bank uses per history. |
| Measure information under all priors | [DT83–84 and DT87](entropy-menus.md) compare whole-input guessing and Shannon scores without private rows. | Exact Shannon measurements recover the menu. Near equality can hide linear cost for a single bit. |

## Which standalone tests suffice?

The distinction is between **what we tested on the device alone** and **what the caller must produce**. A function has a unique correct output. A search relation may allow several. A binary probe has two possible replies even when the label alphabet is enormous.

| Standalone information | Joint requirement and assumptions | Conclusion |
|---|---|---|
| Polynomial transfer for exclusion tests | Any search task, polynomially many labels | [DT45](exclusion.md) is a complete test. For unique outputs use Boolean tests [DT46](exclusion.md#dt46--the-answer-changes-for-single-valued-tasks). |
| Exact agreement on all search costs | One replacement, any search relation, $q$ labels | [DT111–113](choice-budget.md) attain the largest order $\Theta(q)$ even for binary probes. [DT118–121](compact-rows.md) separate private storage from the length of a request. [DT128](library-loss.md) forces a standalone loss of order at least $q/\log q$ for independent plans with polynomial address length, even on a task of polynomial description chosen after the library. |
| Exact agreement on all search costs | Equality, arbitrary reply sizes | [DT52](gates.md) costs at most four versus at least $N$. One reply can carry a whole label. |
| Constant-factor transfer for all search costs | Unique output, binary replies, any number of independent replacements | [DT78](many-devices.md) gives cubic cost, quadratic if output deadlines transfer. [DT163](exact-depths.md) forces the larger exponent with exact standalone equality and a Boolean answer. |
| Constant-factor transfer for all search costs | Unique output, binary replies, one replacement | [DT50 and DT58](rectangle-transfer.md) bound B by $O(t^2)$. [DT56](private-paths.md) and [DT57](compact-lists.md) attain that order with exact agreement. |
| Exact agreement on all search costs | Either bit can be legal, binary replies | [DT54 and DT56](private-paths.md) permit exponential loss. [DT58](rectangle-transfer.md#dt58--what-if-the-output-is-ambiguous) counts regions forcing an answer. |
| Exact agreement on all functions | Unique bit, binary replies, unrestricted addresses | [DT55](functions-only.md) permits exponential loss even for equality. [DT59](functions-only.md#dt59--why-a-short-address-changes-this-example) explains why the addresses matter. |
| Polynomial transfer for functions | Short B addresses, equality or cheaply recognized rows | [DT61–62](short-equality.md) recover polynomial transfer. |
| Polynomial transfer even just for Boolean functions | Short B addresses, unique output, short helper description or full cube | [DT64](helper-size.md), [DT65 and DT67](helper-cube.md) and [DT68](conflict-core.md) give polynomial transfer, including certain mixed promises. |
| Polynomial transfer for Boolean functions | Short B addresses, unique output, many independent small-description blocks or arbitrary 2-CNF constraints | [DT69](patches.md) uses partial assignments that can be imposed on a common base. |
| Polynomial transfer for Boolean functions | Short B addresses, unique output, sparse affine probes on hidden unrestricted bits | [DT70](graph-helper.md) measures the linear combinations that surviving paths can check. Includes graph edge parities and products with DT69. |
| Polynomial transfer for Boolean functions | Short B addresses, unique output, any affine helper promise | [DT71](affine-helper.md) needs only the original depth for standalone tests. The mixed extension keeps the larger vector budget. |
| Polynomial transfer for Boolean functions | Short B addresses, unique output, orders, partitions or downward-closed promises | [DT72](relational-helper.md) combines agreeing descriptions, or varies hidden comparisons when some tests are missing. |
| Polynomial transfer for Boolean functions | Short B addresses, unique output, short hidden choice of products on a fixed partition with short block descriptions | [DT73–74](hidden-choice.md) mix completions or combine solvers. [DT75](matching-barrier.md) gives a limitation when the partition changes. |
| Polynomial transfer for Boolean functions | Short B addresses, unique output, union of 2-CNF promises with short choice and cheap tests of forced outputs | [DT76–77](path-tests.md) permit different completions on different paths, including fixed-degree answers on changing matchings. |

Short means polynomial in $t$. An address of $L$ bits permits $2^L$ distinct questions. **DT60** asks about [large promised helpers](helper-cube.md#remaining-question). **DT63** asks about [polynomial menu sizes](menu-size.md#dt63-remains-open), a logarithmic address bound. [DT66](menu-size.md) already rules out a constant factor for some such families. [DT49](exclusion.md#dt49--a-complete-test-with-no-alphabet-bound) supplies a different universal test using abandoned paths.

## Private randomness with zero error

Here the input is fixed before the coins and the cost is the worst **expected** number of probes. The client always has to be correct. These are different hypotheses from the [recent bounded-error block-composition work](../LITERATURE.md#composition).

1. [DT19–20](private-coins.md) require a common distribution of simulated inputs across experiments. [Order reversal](erasures.md) becomes possible.
2. [DT21](unattained.md) gives a supremum of $1/8$ with no finite maximizer. [DT22–23](rate.md) bound the deficit and give the product law. [DT24–25](attainment.md) decide attainment.
3. [DT26–27](accessibility.md) give a high budget for exact attainment and [force a first-question distribution](forced-law.md). [DT29](shared-budget.md) shows that independent replacements can share work when one joint certificate suffices. [DT110](pooled-access.md) shows how to use a single audit for the entire vector. [DT116–117](hamming-tests.md) give the limiting advantage at every linear budget when any superlinear external menu allowance is available. [DT123–125](sparse-certificates.md) count how many external reads are needed to verify a noisy prediction. [DT129–131](noisy-shortlists.md) give a sharp list exponent for unguided search with a noisy hint. [DT132–134](posterior-lists.md) let the replacement preview true signs and reuse them if verification fails. [DT135–137](shared-verification.md) give a logarithmic bound with shared probes and adaptive access.
4. [DT30–33](intrinsic.md) remove the helper. [A noisy address](noisy-address.md) can locate evidence. [The experiment formula](experiment-ratio.md) needs symmetry, and [DT37](prior-gap.md) separates two optimization orders.
5. [DT38–40](defect-search.md) obtain a unique Boolean witness at nine positions. The [eight-position obstructions](boolean-barriers.md) leave the general question open.

## Other entry points

[Order contexts](order-context.tex) and [collision contexts](collision-context.tex) use other ways of surrounding a problem. [Reservations](reservations.tex) asks which reads can share capacity reserved in advance. [The directory index](../RESULTS.md#dt) links the registered questions to checks and direct follow-ups. Some earlier papers predate that register.
