# What must a computation keep possible?

[Resource guide](RESOURCES.md) · [Results](RESULTS.md#open-questions) · [Earlier review](REVIEW.md) · [Project map](README.md)

**Working priorities, 15 December 2026.** Start from the
[general theorems](GENERAL.md). [Three total-input comparisons](complexity-field-test/README.md)
test what survives a change of machine. Separate the reliability required
on one stream, the number of different continuations to be tested,
and whether the random choices can be refreshed. A [path formula](erasure/reuse-paths.md)
settles ordered automata with monotone idempotent letters and an idle.
The [seed length](erasure/seed-algebra.md) of general monitors achieving
the best width is still open.

## Current work

| Question | What changed | Next discriminating experiment |
|---|---|---|
| [DT199](structural-complexity/count-boundaries.md#dt198--a-discontinuity-even-for-a-one-bit-slot) · What changes when two discoveries are needed? | For one positive, a local test may miss. For a growing threshold far from the other endpoint, exact local costs determine the rate. | Start at threshold two. Compare the tests before and after the first definite positive. |
| [DT190](structural-complexity/hidden-rows.md#dt190--what-if-addresses-have-logarithmic-length) · Do short addresses help randomized callers? | Deterministic deadline tests leave the sharp exponent $2+1/q$ intact even against private coins. The example has short private descriptions but long addresses. | Replace the many available lists by a polynomial menu, or give a randomized simulation using its limited size. |
| [ER188](erasure/advance-answers.md#what-can-still-change-the-exponent) · When do all possible requests have to survive? | With twice the loss allowance and $s$ bits between checkpoints, a long audit can force the entire exponent $2^s$. | Remove evidence from the audit, especially the index identifying which part of the answer matters. Can conditioning still force the same recombination? |
| [FC84](foundations/noisy-return.md#how-much-can-weak-correlations-reveal) · What if one changed bit proves almost nothing? | At fixed noise, adaptive probes and communication before writing a record have the same depth cost. | Let noise approach one half. Compare how cheaply the two models can locate many changes before the reference arrives. |
| [ER185](erasure/correlated-streams.md#which-nonlinear-sources-admit-the-interval-rule) · When does the interval rule extend beyond linear inputs? | A prediction costly in isolation can come free with other predictions. [ER183](erasure/one-dependency.md) settles one masked return. | Start with two overlapping nonlinear returns. Require the optimum for every capacity profile, including those with a single bottleneck. |
| [FC76](foundations/moving-tests.md#how-does-the-feedback-requirement-change-between-the-endpoints) · Can extra readings replace feedback? | Linear movement takes twice as many feedback bits to leading order with logarithmically many readings as with unrestricted readings. | Interpolate by changing the size of the blocks in the two sweeps. Compare the schedules needed for local separation and for simultaneous splits. |
| [FC63](foundations/fixed-scores.md#what-is-still-open) · Can fixed tests recover all FC60 pair scores at linear cost? | Fixed linear lists work for ordinary matching size and adjacency rank. One small extra batch suffices in general. Independent sparse masks can fail. | Use deliberate correlations between probes to expose increments, or hide a pair from those comparisons too. |
| [FC75](foundations/linear-penalty.md#what-about-wider-messages) · What fraction can nonlinear feedback save? | The maximum additive penalty is exact at every shortfall. The limiting ratio with two bits withheld is 7/6. | Test whether blocks remain extremal for the ratio with more bits withheld. |
| [FC69](foundations/seven-answers.md#why-seven-answers-per-test-suffice) · How many two-pair requests must be tested together? | The largest minimal obstruction has between three and seven answers. | Try to realize the remaining connected groups of six, or prove which groups have too few routes into their cycles. |
| [FC29](foundations/noisy-registers.md#what-is-the-cost-of-finding-the-split) · Can we recover hidden switch pairs efficiently? | [FC34](foundations/pair-threshold.md) gives the clean sample threshold. [FC35](foundations/pair-noise.md) embeds learning parity with noise using a fault in one bit. | For clean data, close the gap between linear and quadratic sample counts with polynomial decoding. For noisy data, try a converse reduction. |
| [FC82](foundations/folding.md#a-remaining-question) · What is paid on failed trials? | [FC80](foundations/order-memory.md) prices the number of available orders. A choice between two orders can replace a bit of hidden state. | Charge all feedback in a specified code, including messages sent before early stopping. Separate the information in a restart from the information in the next press. |
| [FC38](foundations/pair-noise.md#fc36--averages-can-hide-the-entire-split) · How many examples must a statistical query see together? | Queries on fewer than a fixed fraction of the number of pairs can cost exponentially many estimates. A large enough linear group works. | Determine when dependence between two lists of moves exposes their hidden coordinates. |
| [FC31](foundations/README.md#questions-that-would-change-the-theory) · Can we infer the parts from noisy readings alone? | [FC21](foundations/noisy-registers.md) assumes that the action of each move is known. | Specify how to separate candidate states, then bound prediction error after many more calls. |
| [FC12](foundations/transport.md#what-the-proof-leaves-open) · Must a fast return move identifiable bits? | [ER175](foundations/transport.md) gives a permutation within a constant depth factor for exact returns. [One possible future press](foundations/future.md) changes the required depth. | Permute two arcs independently, or allow a fixed chance of error. Test which assumptions support a permutation description. |
| [ER196–197](erasure/marked-visits.md#what-remains-of-er196-and-er197) · Can adaptive reading hide which visit matters? | Three halves of a pass is optimal if one designated read per address can be identified with sublinear space. General lower bound four thirds. | Either make the designation recoverable or give a program where its concealment buys probes. Can exact reversible computation attain three halves? |
| [RU26](galactic-hints/two-tables.md#ru26--what-predicts-the-amount-shared) · What decides how many subtractions can be shared? | Two labelings without common requested halves can share almost everything or need both budgets, assuming the Fourier speedup. | Compare the source entropy bound with what partitions can actually be computed cheaply in both labelings. |
| [DT161](structural-complexity/rare-changes.md#dt161--can-small-excess-pay-for-adaptivity) · How much work does a small excess save? | DT158–160 locate the exponential regime. With excess $1/n^2$ the mean probe count is between linear and quadratic. | Keep many possible directions after more than $n$ probes, or find a way to exploit the pairing without identifying it. |
| [RU23](galactic-hints/negative-gates.md#ru23--can-the-subtractions-have-bounded-strength) · How strong must the subtractions be? | RU20–22 give a sharp asymptotic count with all values genuine averages, conditional on fast Walsh circuits. Almost every subtraction must then produce a distribution close to uniform on an affine subspace. | Bound the coefficients of signed gates. Try building up the required strength across several gates shared by many outputs. |
| [RU19](galactic-hints/expectations.md#ru19--how-widespread-must-cancellation-be) · Does the average absolute path mass diverge? | [RU27–30](galactic-hints/path-concentration.md) force at least three units on typical rows and divergence of every higher moment of normalized endpoint weights. | Can concentration at successively smaller sets of endpoints force distinct contributions to the first moment? |
| [ER165](erasure/offline-returns.md#er165--can-constant-error-save-a-fraction-of-the-reads) · Can constant error save a fraction of the reads? | ER163–164 put pair parity between $2n-2$ and $2n-1$ adaptive clean layers at zero error and give the same leading factor at vanishing error. | At constant error, combine constraints from many input weights. The local certificate argument uses only weights zero through two. |
| [TM57](complexity-field-test/group-powers.md#tm57--what-is-missing-from-a-box-decomposition) · Does three-party multiplication in a nonabelian direct power require linear communication? | [TM58–60](complexity-field-test/split-factor.md) give a simultaneous constraint on three sides of one accepting box and a linear lower bound with one affine-reply party on the order-eight group. | Test local quadratic replies next. A single quadratic can already have high rank after a split. Which of these tests can coexist on a cheap accepting transcript? |
| [TM51](complexity-field-test/three-blocks.md#tm51--which-local-tests-have-to-agree-across-cuts) · When does interaction save more than a constant factor for group products? | For binary bilinear central extensions one rank controls both communication and memory. For [general total tasks](complexity-field-test/extra-visit.md) interaction can save an exponential factor even with matching single-cut tables. | Try extensions with several central bits. Compare testing one random linear combination of those bits with an adaptive choice of the test. |
| [ER146](erasure/continuation-cuts.md#er146--what-decides-stability) · Can we recognize when amplification is cheap? | [ER151–154](erasure/prediction-trees.md) decide this on a recognizable subclass. Even two 34-state examples with identical classifier outputs can disagree. Stability fails under intersection. | Can a finite family of prediction problems be extracted from the minimal DFA when paths merge and reopen choices? Determine the width at exactly 60% in the unstable example. |
| [ER157](erasure/three-runs.md#er157--can-order-alone-spoil-the-optimum) · Do different orders cost anything across three histories? | [Two runs](erasure/mistake-refresh.md) have a complete curve. Three in fixed order have an exact threshold formula. Four copies at cubic width attain the same supremum of $69/256$ in arbitrary order. | Bound the effect of a third history on the shared refreshes of a pair, or find a finite counterexample to the rule before asking about all reversible strategies. |
| [DT148–150](structural-complexity/scarce-preview.md) · How does the revision law change for sparse requests? | Below one bit per tick on average, a possible future forces capacity to be held in reserve. The proof charges many banks at once. | Restrict both allocations to a single nonzero coordinate. How many ticks does the same threat need, and does one preview bit already protect the selected donor? |
| [ER134](erasure/all-jumps.md#er134--which-numerators-can-occur) · Which fractions occur at fixed error? | Every denominator occurs even on binary streams, with fractional parts $1-1/q$. | Seek fractional part $1/3$ by changing the cost of gaining a little extra success. For [ER107](erasure/progress.md#what-remains-of-er107), ask whether arbitrary regular tasks also have only finitely many exceptional success levels. |
| [TM16](complexity-field-test/promise/seed-repetition.md) · Can false positives buy time? | With $O(N)$ public seeds and fixed width just after each address, even $N$ times any fixed power of $\ln N$ blocks fail. For one-sided error [TM13](complexity-field-test/promise/seed-lists.md) needs exponentially many blocks in $N$ at fixed width. | Can weak correlations be made useful on every adversarial table? First try the model with unrestricted workspace between checkpoints, then compare with streaming throughout. |
| [TM32](complexity-field-test/promise/counter-deadline.md) · How many bits suffice at $q^3$ blocks? | At $q^\alpha$ with $2\le\alpha<3$ we have $(3-\alpha)\log_2 q+O_\alpha(1)$ bits. For $\alpha>3$ the leading cost is $\log_2\log_2 q$. At equality the upper bound is $O(\sqrt{\log q})$. | Can recursively allocated time depend on the probability of reaching each counter state? Track the cumulative loss in gain per level. |
| [TM42–43](complexity-field-test/promise/measurement-kernels.md) · What must a measurement preserve across uses? | The attainable next-state laws characterize one-use substitution at each width. All small tests can agree while wider machines separate. | Can an analogous distance control repeated contact with a device whose hidden state changes with the chosen action? Compare [DT19](structural-complexity/private-coins.md). |
| [DT114](structural-complexity/library-loss.md) · Must requests be long? | Polynomial-length addresses in the independent-plan construction lose a factor at least of order $q/\log q$ on some polynomially described standalone task. | Can shared answers between plans preserve exact standalone agreement with logarithmic addresses? Separately, can the factor for the existing architecture reach order $q$? |
| [DT122](structural-complexity/shared-verification.md) · Can a linear menu attain the limiting price? | Even adaptive access and arbitrary sharing of verification probes require at least logarithmically many extra source replies at every fixed positive quantile. | Can a verifier use order $\log k$ replies to steer among certificates that all share probes? Can one transfer a decision tree without listing every branch? |
| [DT98](structural-complexity/bank-updates.md) · What does it cost to update the controller? | Slowly growing circuits suffice at the limiting rate. Any fixed excess rate needs only a constant gate budget. | Can a fixed number of gates attain the limit itself? Compare with [the spare-bit examples](update-cost/README.md). |
| [ER86](erasure/integer-vectors.md#er80--when-the-number-of-hidden-bits-grows) · How many missing bits change the prediction exponent? | Every fixed number from two upward gives $n^{-2/3}$ over widths. A logarithmic number can attain order $n^{-1/2}$. | Improve the common component bound or build a construction between doubly logarithmic and logarithmic hiding. |
| [ER87](erasure/exchangeable.md) · How much can three hidden bits use physical width? | Freely rearrangeable directions give at most linear total bias in width. General reversible programs have a quadratic upper bound. | Look for a family that changes with the tick or admits a restricted group of permutations. |
| [ER95](erasure/hidden-histories.md) · How much storage can serve two purposes? | ER91 forces at least $\lfloor d/2\rfloor\log_2 n-O_d(\log\log n)$ bits for selectable times under exact hiding. [Fixed positive error](erasure/approximate-observations.md) brings the leading coefficient down to one half. | Can the evolving logical label also hide the observations? What happens at polynomially small error? |
| [DT107](structural-complexity/threshold-witnesses.md) · How many singleton pasts can a merge need? | The maximum minimal witness for $p$ future paths lies between $2^p$ and $2(1+e)^p$. | Can a direct rounding argument handle all assignments of the repeat at once? Is the binary tree construction optimal? |
| [ER73](erasure/return-error.md#er73--how-many-labels-must-be-available) · What sets the next term in prediction gain? | At error $1/\sqrt{n\ln n}$ the leading gain saturates as the label count reaches exponent one. | Identify the logarithmic width needed to attain the second term. Separate the costs of lending slots and rounding stakes. |
| [DT99](structural-complexity/path-budgets.md) · How many future paths matter? | The movable repeat now takes $2^{O(p^2\log(p+1))}$ times polynomial work for $p$ leaves. | Can the laminar sets of leaves below nodes give a singly exponential dependence, as for [DT97](structural-complexity/continuations.md)? |
| [ER68](erasure/one-clean-bit.md#er68--how-fast-does-the-penalty-disappear) · How much does finite memory cost above the threshold? | One known bit and $m$ uniform labels approach the prediction ceiling exactly when $m/\sqrt n$ diverges. | Determine the relative error for $\sqrt n\ll m\ll n$. Exact equality needs exponentially many labels. |
| [DT192](structural-complexity/balanced-cells.md#dt191--the-least-sufficient-horizon) · How far must a Shannon test look? | At error $C/m^2$ on $m$ address bits the least sufficient horizon has order $\log C$. | Measure whether the shortfall can be forced on many leaves at once. The binary-log leading coefficient lies between $1/2$ and $1$. |
| [DT164](structural-complexity/many-devices.md#how-close-to-cubic) · What is the exact cost of simultaneous replacement? | [DT200](structural-complexity/shared-vector.md) achieves $\Omega(t^3/\log t)$ with exact standalone costs and no helper. | Can an arbitrary replacement use many simultaneous guesses to save the last logarithm? |
| [DT82](structural-complexity/prices.md#how-much-work-must-be-committed-at-once) · When may a price change? | Holding one bank choice for $C$ units gives sharp order $C\log d/\log(C\log d)$. | Keep unit reads and fix the number of opportunities to revise prices. Compare a fixed timetable with repricing triggered by load. |
| [DT60](structural-complexity/helper-cube.md#remaining-question) · Does standalone power predict joint power? | [DT76–77](structural-complexity/path-tests.md) use different completions for different paths. The theorem covers fixed-degree answers on signed matchings, including an example where the matched bit determines the output. | Either eliminate the test that a whole record forces one answer, or show that even the best choice of tree can require expensive tests. A redundant zero certificate already defeats the test on a particular tree. |
| [IS3](independent-set-search/pairing.md) · When can an archive help? | Near the first optimal width a decoder archive saves zero or one test. One bit suffices. Farther down, the saving stays bounded throughout the range of IS13. | Does one bit still suffice when the instruction deficit is proportional to $\sqrt d$? |

The feedback and helper results point to a specific hazard. A test can do different
jobs depending on what is learned later. Counting how many distinct
raw observations occur can overstate what a simulator has to
preserve. Conversely, assigning each test to a single future use
can overstate the cost of a controller.

## Next independent investigations

1. **Recognition versus naming.** [RU10](update-cost/short.md) is
   the first choice for a separate attack. Hold set size fixed
   at half the cube. Try to remove the spare bit for sets specified
   by a small circuit with a restricted interaction graph, explicitly
   charging for both the encoder and its inverse. Check whether the
   argument actually uses access to the circuit. A proof using only
   the [membership oracle](update-cost/oracle-numbering.md) would
   run into an existing obstruction.
2. **Evidence versus discovery.** In [DT35](structural-complexity/boolean-barriers.md)
   an asymmetric total Boolean function beyond ten signs is the
   first useful search target. The nine-position construction and
   symmetric eight-position tasks supply controls. Retain a verified
   lower bound for the competing device alongside any proposed algorithm.
3. **Work still owed.** Compare [retaining a command](update-cost/retention.md)
   with [the terminal price](erasure/terminal.md). Impose a cleanup
   request after any prefix and measure the minimum extra gates
   given the state and required canonical output. First look for
   two encodings with identical residuals and conditional entropy
   but sharply different cleanup costs. Gate cost and reversible
   state count should be reported separately.
4. **Other kinds of lookup.** [TM14](complexity-field-test/promise/seed-fourier.md)
   bounds the influence of individual table entries. Does the extra
   seed cost survive for inner product? A small machine can compute
   the parity of many entries, so the same first-level estimate
   does not automatically control this case.
5. **Device identification.** In the [deadline model](structural-complexity/calls.md)
   first bound how many bounded-cost clients recover the profile.
   Use [DT26](structural-complexity/accessibility.md) to test what
   breaks with private randomness.

## How to assess progress

Keep the model, result, failed inference and check together. A
counterexample to a simulation strategy can leave the underlying
theorem true, as DT75 illustrates. The feedback enumeration checks
small games independently of the formula. It does not certify the
asymptotic proof. The new arguments have not had a separate
literature or priority audit. [The full register](RESULTS.md)
retains the other open questions, including [ER62](erasure/terminal.md#what-remains).
