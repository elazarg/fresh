# How the complexity results compare with the literature

**Checked 14 December 2026** · [Map](README.md) · [Results by dependency](RESULTS.md) · [Earlier review](REVIEW.md)

The 14 December update covers reversible regular monitoring, recursive counters, observation times, moment ranks and finite-memory testing. This is a targeted comparison of theorem statements and models. The recent work below includes preprints. Dates on arXiv items refer to initial submission unless marked otherwise. A matching theorem can settle a local question. A similar exponent, a matching title or a finite replay alone cannot establish priority.

## Predicting correlated inputs and checking borrowed memory

[ER176–179](erasure/correlated-streams.md) use a conditional
entropy account with explicit cleanup and evidence available
only to the auditor. [Boyd, Mandal and Crutchfield](https://arxiv.org/abs/1708.03030)
connect discarded correlations to thermodynamic modularity.
The account here by itself predicts no work or heat.
[Forney's shortest bases](https://arxiv.org/abs/0910.4336)
relate active spans to minimal linear realizations. ER177
optimizes partial savings under arbitrary capacities and
allows nonlinear implementations of a linear source.

[ER180](erasure/compatible-cuts.md) at zero extra letters uses
the predictive equivalence of [Shalizi and Crutchfield](https://arxiv.org/abs/cond-mat/9907176)
at finite times, plus the current display. With side information
a single cut is an instance of [characteristic graph coloring
for computing](https://pmc.ncbi.nlm.nih.gov/articles/PMC11049120/).
The value to recover is the conditional law after the side
information. Compatibility and closure under successors are
classical issues in [minimizing incompletely specified machines](https://doi.org/10.1109/TEC.1959.5222697).
The specific questions here are how the number of free letters
affects compatibility across adjacent cuts and what happens
at [nonzero total excess](erasure/spending-loss.md).

[FC78 and FC83](foundations/noisy-return.md) use a noisy
comparison of sparse changes. Compare the square-root scale
in [Bloch's covert communication model](https://arxiv.org/abs/1503.08778)
and the projection method in [communication-constrained inference](https://proceedings.mlr.press/v99/acharya19a.html).
[FC79 and FC81](foundations/private-addresses.md) use the
[modified Toeplitz hash family](https://arxiv.org/pdf/1101.0064)
with a seed supplied by the returned auxiliary bits. Here a
change is forced by an exact local reversible shift. The writer
may see part of the seed through adaptive probes or a protocol.
The later reviewer sees it all.

[ER186–187](erasure/advance-answers.md) keep the first
memory optimum and allow positive slack for the two times
together. The construction uses the familiar idea of fixing
a quadratic statistic on integer vectors from
[Behrend's construction in Zhao's notes, section 2.5](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/).
Here the whole Gram matrix is fixed. Orthogonality of the
Walsh signs then prevents recombination of answer lists
from different arrays. The conclusion concerns near-optimal
causal encodings of a finite stream.

## Experiments and computational parts

Three starting models come from manuscripts in the companion
collection `alien`. Each local note restates its experiment and
identifies the inputs from that manuscript. The comparisons below
are partial. No priority claim is intended.

* [FC39–41](foundations/feedback-search.md) use the potential
  representation from *Questions that change their answers*.
  [Van Zanten](https://repository.tudelft.nl/file/File_f913e2cb-254d-40a6-b90e-1486aa2646b5?preview=1#page=1)
  gives the equal-weight basis criterion for a constant-change
  listing of a linear code. The reflected Gray order in FC40 uses
  the same idea. The local questions concern every prefix length
  when weights vary, a comparison of two devices under uncertain
  preparation, and identification of the weights by composition.
  [FC49 and FC64](foundations/message-shape.md) change the
  problem to choosing a partition. A cell can be a nonlinear
  union of cosets. The path through the six-button example
  is given explicitly and the bounds use the geometry of
  the allowed moves between cosets.
  [FC68 and FC70](foundations/linear-penalty.md) attach
  formal incidence vectors to those moves. Greedy elimination
  gives a tree on syndromes together with independent returns
  to the kernel. Counting the lifted components at each
  distance gives the bound for nonlinear cells.
* [FC42–43](foundations/local-erasure.md) start with the single
  identified pair in *One Mistake*. The prefix inequality and
  expected length bounds are classical [source coding](https://www.cs.helsinki.fi/group/cosco/Teaching/Information/2014/lectures/lecture3a.pdf).
  The realization of every allowed vector of costs by one fixed
  system and the time obstruction from four shared histories
  require properties of the local rule.
* [FC44–48](foundations/cascades.md) use the circle, duality and
  extinction example of *The Last Difference*. FC44 asks for a
  converse to duality. FC46 is [pool-size constrained group
  testing](https://arxiv.org/abs/2004.03119) with exactly two
  targets per label and strong constraints across labels. The
  counting proof checks that these constraints still permit the
  stated lower bound. For [additive graph queries, Grebinski
  and Kucherov](https://doi.org/10.1007/s004530010033) obtain
  linear nonadaptive cost at bounded degree. The FC47 score is
  a matching size on two occurrences per name. It adds across
  disconnected sets and can saturate inside a connected set.
  The quartic lower bound in FC48 concerns recovery of the
  **directions** up to global reversal, beyond recovery of
  the weighted undirected graph.

[FC51 and FC53](foundations/efficient-counts.md) now make the
linear adaptive bound efficient in the observer model. Detecting
matrices and polynomial decoding of bounded-integer subset sums
are established tools. See [Bshouty's account of spring-scale
weighing](https://www.cs.mcgill.ca/~colt2009/papers/004.pdf#page=2)
and the [discussion of detecting matrices in Knop, Pilipczuk and
Wrochna](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.44/LIPIcs.STACS.2019.44.pdf#page=5).
The local step to compare is converting **matching sizes on
unions of groups** into exact subset sums. A short list of
partitions and known degrees certify enough groups in each stage.
The algorithm addresses this narrower score model within FC47.

[FC50 and FC52–56](foundations/erasure-rate.md) also use classical
ingredients. The middle of the tradeoff curve is a binary type
count, and exponential weighting bounds the mean loss by convexity.
The matching converse needs a separate argument for the geometry
of reachable pairs. The three-contact threshold for persistent
readings concerns the single identified pair of *One Mistake*.
It gives no energy bound for a physical device.

[FC57 and FC60](foundations/hidden-degrees.md) remove the need
for degree data in the matching model. Compare the
[quantitative reconstruction survey of Bouvel, Grebinski and Kucherov](https://monge.univ-mlv.fr/~koutcher/PAPERS/BouvelGrebinskiKucherov05.pdf#page=9).
An additive edge count can be split freely. FC60 searches for
subsets where an initially subadditive instrument permits the
same operation. The result for principal adjacency rank concerns
an integer reply. An [MIS oracle](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2025.66)
returns an entire maximal independent set, a different observation.

[FC65–67](foundations/fixed-scores.md) address fixed lists for
component scores. Compare [Bshouty and Mazzawi on additive
hypergraph queries](https://arxiv.org/abs/1001.0405), where the
unknown weights contribute whenever their bounded-size edges
are contained in the query. A matching size on a path can
have interactions of unbounded order. For example, the
alternating subset sum on the entire path is nonzero at
every length of at least two vertices. Indeed, contributions
from maximal selected runs cancel unless all vertices outside
the run neighbor it. For length $j\ge3$ the sum with the
full-set sign positive is
$\lfloor j/2\rfloor-2\lfloor(j-1)/2\rfloor+\lfloor(j-2)/2\rfloor$.
FC65 uses bounded witnesses to a **difference between two
instruments**, allowing this unbounded order. The general
two-batch result permits arbitrary scores on connected sets.

[FC72–74](foundations/moving-tests.md) use standard
[perfect hash families and universal sets](https://people.engr.tamu.edu/shsze/shsze/papers/kpath.pdf#page=5).
For a fixed number of active names, logarithmically many
colorings suffice to give each possible support separate
colors somewhere. Here a sequence of tests costs the sum
of its Hamming distances, including movement from empty.
The lower bounds use a monochromatic rectangle of flip
histories and a count of pairs of names that must both
receive attention on one schedule. These are different
costs from the number of rows in a separating family.

[FC58–59](foundations/shared-outputs.md) concern compatibility
of persistent outputs under the specific pair update. The
[FC61 partner experiment](foundations/shared-outputs.md#fc61--learning-the-support-by-trying-partners)
reduces to [group testing with a threshold](https://proceedings.mlr.press/v151/cheng22a/cheng22a.pdf#page=6)
of two on pools of exactly two, with four marked names. The
query bounds use standard [extremal graph theory](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf),
including Turán's theorem, the common-neighbor bound and a finite
plane construction. We make no priority claim for these search
bounds. The question here is why compatibility with another
computation supplies precisely that test.
[FC62](foundations/bounded-obstructions.md) returns to the
row dynamics. Its path argument depends on three contacts
and the two disjoint representations per answer. The numerical
bound then follows by counting distance layers in a graph of
bounded degree.

[FC71](foundations/seven-answers.md) instead groups the
display edges and uses the requirement of a route into
each cycle to exclude large connected requests.

[FC1–3](foundations/parts.md) start with ordinary deterministic
minimization and disjoint factorization of labelled transition
systems. [Devillers, `3](https://fi.episciences.org/8859/pdf#page=7)
gives uniqueness of prime factors in a more general setting. The
local questions concern how the factors change as **sensors** are
added, including the two-site versus three-site distinction.

[FC13](foundations/deadlines.md) compares all transformations
available by each deadline. For bit translations, a period of the
one-tick set gives vertices with equal closed neighborhoods in the
one-tick Cayley graph. Compare the known uniqueness of coordinates
for thin strong product graphs in [Hellmuth et al., Theorem 2.3](https://link.springer.com/content/pdf/10.1007/s11786-009-0073-y.pdf#page=4).
FC13 requires the **same actions** to factor on the same states
at all deadlines. Its sufficient symmetry test includes transitive
nonabelian actions.

[Littman, Sutton and Singh](https://papers.neurips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf)
give predictive representations based on tests. Short identifiers
appear in [Wigderson and Yehudayoff](https://www.math.ias.edu/~avi/PUBLICATIONS/WigdersonYe_ML2016.pdf).
[FC4–7](foundations/replacement.md) ask for the minimum **total
readings** against adaptive reuse of a component, with invariant
preparation and fresh samples from the control group. Removing
the restriction on components breaks the deterministic bound.

[FC8–9](foundations/audit.md) use reversible encoding, with the
helper construction of [Barenco et al., Lemma 7.3](https://arxiv.org/pdf/quant-ph/9503016#page=19).
[Schulman and Vazirani](https://users.cms.caltech.edu/~schulman/Papers/heat-engine.pdf)
study extracting nearly pure bits from a bias. Here the question
is which correlated preparations permit a fast reversible shift
with pointwise restoration. [FC10–11](foundations/future.md) connect
predictive equivalence to local transport via ER173 and compare
one randomly drawn future with the requirement to handle all of them.

[ER175](foundations/transport.md) uses the determinant winding idea
from [Gross et al., Proposition 5](https://arxiv.org/pdf/0910.3675#page=17).
The steps to review are extracting a binary matrix on triples from
a nonlinear circuit and turning one determinant term into a physical
permutation even if two partners lie close together. Neither the
finite replays nor this targeted comparison establish priority.

### Which earlier arguments transfer?

[FC14–15](foundations/shears.md) build on the off-diagonal projections
of FC13. The applications use the explicit commutator maps of
the earlier group constructions. [FC16–18](foundations/pair-dials.md)
combine a reflection identity from the invisible-flips project
with the reversible window bound. [FC19–20](foundations/class-readers.md)
use the short zero-sum relations in the class-walk project.
That note already identifies the even-dimensional horizon with
a known separating Noether number. The questions for review here
are what partial controls and multiple devices do to the observable
equivalence, and why a two-dimensional center changes the rational
case. See the [cross-project guide](foundations/README.md#connections-to-the-rest-of-the-workspace).

### Incomplete tables and shared controls

[Hellmuth et al.](https://arxiv.org/abs/1705.03823) develop local
approaches to strong product graph factorization motivated by
approximate products. [FC21](foundations/noisy-registers.md) keeps
a known transitive group action and measures errors on whole moves
at multiple deadlines. The guarantee is coarsening of the true
coordinates for every close rival. The two margins test different
failures, mixing registers and splitting a register.

For the sample model compare [Painsky, Rosset and Feder](https://arxiv.org/abs/1809.05815)
on linear independent component analysis over finite fields.
[FC22–23](foundations/noisy-registers.md#fc22--sharp-separation-and-learning-from-positive-examples)
target exact recovery of independent two-dimensional blocks with
three possible values per block. The distributional distance,
the number of samples and the cost of decoding are distinct issues.

[Kiefer, Theorem 2.3](https://arxiv.org/pdf/2009.01217#page=4)
gives the classical short distinguishing word bound for weighted
automata. [FC24](foundations/coalitions.md) centers the representation
first. The issues for review are sharpness in **distinct labels**
with positive stochastic kernels, and the smaller bound from
recovering Gram matrices under adjoint access or normality. The
clock experiments [BS4](../time/blind-sampling/sharing.md) and
[BS9](../time/blind-sampling/contrast.md) already have arbitrary
authorization rules and a signal suppressed by resets. FC26–28
use active interventions, allow adaptive testing and charge the
calls required for constant distinguishability with hidden resets.
These comparisons leave priority open.

### Learning the split and detecting a reset

[FC30 and FC33](foundations/hidden-resets.md) compare optimal
detection costs with and without the reset coin. The lower
bound is the earlier factorization by reset intervals. The upper
bound needs a sum over all ways of splicing partial readings
and a small implementation preserving the joint views of two
successive edges and the lamp. The optimization ranges over
pairs of machines as well as experiments.

[FC37 and FC77](foundations/folding.md) combine a tree of
adaptive permutations with a lower bound using ranks of
prefix and suffix probability matrices. The key constraint
is vanishing disagreement on **every** shorter experiment.
[FC80](foundations/order-memory.md) matches the tradeoff by
varying the number of starts concentrated by the tree and
the size of the word used to detect breaks in continuity.
These bounds concern two known candidates, stationary
preparation and unobserved independent resets.

[FC34](foundations/pair-threshold.md) uses a second moment count
for pairs of parity functions that avoid one output. A shared
parity can create a large dependence between these events. The
lower bound restricts its two observed frequencies before
counting, then checks whether many alternate explanations also
prevent decoding the split.

[Blum, Kalai and Wasserman](https://arxiv.org/abs/cs/0010022)
study learning parity with random label noise and the limitations
of statistical queries. The [FC35 reduction](foundations/pair-noise.md)
requires uniform parity covariates, while an allowed switch pair
has just three possible values. The linear map followed by
rejection and conditional sampling handles this difference in
law. The result is conditional and supplies no time lower bound.

[Feldman and Ghazi](https://arxiv.org/abs/1703.00066) study how the
power of statistical queries varies with the number of samples in
each query, including exponential gaps in general learning problems.
[FC36](foundations/pair-noise.md#fc36--averages-can-hide-the-entire-split)
uses random linear coordinates and independence of two short
sample lists to locate the order of the required group size for
this particular distribution family. These targeted comparisons
do not establish priority.

## Local transport and an untouched record

The [notebook experiment](what-is-returned.md) asks how to tell
whether one process can replace another while leaving the rest
of the apparatus in place. The question of which counterfactual
changes a physical implementation supports has a long history.
See [Chalmers on implementing a computation](https://zoo.cs.yale.edu/classes/cs471/13s/13s-papers/chalmers-computation.pdf).

[Gross, Nesme, Vogts and Werner](https://arxiv.org/abs/0910.3675)
classify one-dimensional quantum information flow using an index
and identify shifts as basic examples. Opposite shifts cancelling
by local swaps is familiar in this setting.
[Yin, Lucas and Stephen](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.109.052419)
bound the time for a shift unitary on a finite ring with Hamiltonian
interactions. [Kutin, Moulton and Smithline](https://cjtcs.cs.uchicago.edu/articles/2007/1/contents.html)
give linear-depth nearest-neighbor circuits for arbitrary invertible
binary linear maps on a line.

The comparison to check for [ER171–174](erasure/one-record.md) is
more specific. In a finite classical reversible circuit, only the
data motion is prescribed. A second strip can undergo **any** change
consistent with one external bit at the end. The lower bound tests
agreement on uniform inputs and allows nonlinear gates. The linear
case relates the cost to *local* column independence of the record.
These are proof drafts. The references establish context, with
priority for these particular statements unresolved.

## What changes the assessment

| Local target | Assessment | Practical consequence |
|---|---|---|
| [Seven-cycle bound](galactic-hints/followups/c7-ptolemy/c7_ptolemy_bound.md) | **Superseded numerical target.** The exact exponent is already in [Wang et al., Corollary 17](https://arxiv.org/pdf/2611.37796#page=21). | Retain the Ptolemy argument as a short certificate. Drop the pursuit of the numerical improvement. |
| [ES2](equilibrium-storage/README.md#es2--a-sharp-noise-cost-across-all-subsets) | **Lower bound follows from earlier work.** See [Hintze et al., Theorem 3](https://arxiv.org/pdf/2411.03839#page=6). | Credit the threshold. Review the game reduction, the finite layer inequality and multiple occurrences separately. |
| [DT2](structural-complexity/calls.md) | **Established special case in the overlapping model.** [Montanaro](https://arxiv.org/abs/1302.4207) handles general outer relations with Boolean inner relations. | Lead with the multi-answer timing obstruction, the observation rule and the interleaved comparison. |
| [DT19–29](structural-complexity/private-coins.md) | **Close new comparison.** [Suruga](https://arxiv.org/abs/2608.04152) identifies a zero-error quantity inside an amortized bounded-error product. | A fixed independent output product is an external benchmark. DT29 allows one joint output obligation. |
| [DT50–68](structural-complexity/README.md#which-standalone-tests-suffice) | **Different quantifiers.** Recent randomized composition bounds compare a block composition with a product of costs. | Test whether a simulation works for every caller, including arbitrary private representations, before transferring such a bound. |
| [TM1](complexity-field-test/promise/timing.md) | **Established mechanism, stronger quantitative question.** Compatibility and transition closure are old in incomplete-machine minimization. | Focus review on realization of arbitrary monotone schedules with one-bit isolated cuts. |
| [RU1–4](update-cost/README.md) and [ER38–47](erasure/integral.md) | **Model-sensitive comparisons.** Gate counts, cell probes and reversible state counts charge different operations. | Keep the nonuniform stream length, treatment of randomness and uniformity of asymptotic error estimates visible. |

## Expectation and information

[Expectation transformers](https://academic.oup.com/jigpal/article-abstract/7/6/779/773975)
already use quantitative predicates to combine chance with adversarial
choice. [Stochastic satisfiability](https://ijcai.org/proceedings/2017/96)
includes random and existential quantifiers. The fixed-budget game
here uses [finite minimax](https://cs.uwaterloo.ca/~eblais/cs860/w25/minimax).

[DT151](structural-complexity/expectation.md) uses the familiar
comparison of an event under the joint law and the product of its
marginals, as in [Esposito, Gastpar and Issa](https://arxiv.org/abs/1912.01439).
The converse is binary data processing. The useful extra step is
that reweighting a minimax input law reaches the bound row by row.
The literal message model in DT152 is precisely the strong model of
[Alon, Emek, Feldman and Tennenholtz](https://web.math.princeton.edu/~nalon/PDFS/leakage7.pdf#page=4).
Their work also puts the leakage function before the mixture in a
separate weak model. The interpretation of ER135 as a list of tests
uses the strong order.

[Mikkelsen, section 8](https://arxiv.org/pdf/1511.05886#page=44) proves
advice lower bounds for repeated matrix games, with sharp tradeoffs
in specific games. DT153 is a direct random covering argument for
binary games with a separate program per coordinate. Its finite
estimate treats arbitrary increasing events. [Boda and Narayan](https://user.eng.umd.edu/~prakash/papers/Boda_Narayan_IT_2017.pdf)
study rate distortion from sampled sources. In [DT154](structural-complexity/expectation.md#dt154--the-cost-of-computing-the-message)
the encoder can make interleaved adaptive probes of deterministic
decision trees and the decoder must name inputs on which they fail.
The hidden-coordinate lower bound is a proof draft. These comparisons
do not establish priority.

[DT155–157](structural-complexity/rate-probes.md) sharpen the
probe comparison at the optimal message rate. The local condition
is extracted by the chain rule for relative entropy, including
visits to other rows between two probes of the same row. The
cube estimate is a weak consequence of [Harper's vertex
isoperimetry](https://www.hse.ru/data/2016/11/24/1113029206/Concentration%20inequalities.pdf#page=224)
with a self-contained induction. The rates use free computation
between experiments and allow a shared random list.

[DT158–160](structural-complexity/rare-changes.md) use a sparse
random alteration of a constant row. The estimates use the elementary
cube edge bound, the level-set proof of a Cheeger inequality and
relative entropy at a stopping time. Their conclusion concerns the
encoder's probe count in the particular model of DT155.

## Composition

[DT111–113](structural-complexity/choice-budget.md) compare **all**
standalone search optima with one interleaved relation. The upper
bound comes directly from DT45. The lower bound shares labels across
rows and uses adjacent Hamming weights for binary replies. It concerns
finite probe menus with free addresses. [DT118–121](structural-complexity/compact-rows.md) separate stored
input length from request length using a dictionary as in DT57,
graphs of low-degree polynomials with bounded intersections and a
packing of subsets. The address lower bound is specific to
independent plans. [DT108–110](structural-complexity/pooled-access.md) refine
the constants and audit timing in the existing [DT29](structural-complexity/shared-budget.md)
joint task. The linear versus quadratic budget comparison is already
in DT29. [DT116–117](structural-complexity/hamming-tests.md) optimize
the limiting advantage over a changing task family. The lower bound
uses binomial concentration along the trajectory with every test
forced false. The adaptive solver can learn from failures on the
actual trajectory.

[DT123–125](structural-complexity/sparse-certificates.md) use
entropy of partial assignments and concentration around a noisy
sample. The near-one-bit requirement comes from the sublinear
verification budget, which limits how many predictions can be
selected after the sample. [DT126–128](structural-complexity/library-loss.md)
use deferred exposure of random sets. The claim is a limitation
on one library architecture and allows nonuniform advice.

[DT129–131](structural-complexity/noisy-shortlists.md) use the
two-point hypercontractive inequality with a direct proof near
exponent one. The sharpness example ranks noisy block sums.
[DT132–134](structural-complexity/posterior-lists.md) use the
classical less-noisy comparison of a binary symmetric channel
and an erasure channel. See [Makur and Polyanskiy](https://arxiv.org/abs/1609.06877)
for the chi-squared characterization and [Makur and Zheng](https://arxiv.org/abs/1510.01844)
for the operator convex version. The application needs a priced
random list, control of overlapping valid answers, and a fallback
that reuses the observations.

[DT135–137](structural-complexity/shared-verification.md) prove
the required reverse hypercontractive estimate on a full-support
binary pair directly and tensorize it. This transfers frequently
used individual probes. Packing disjoint remainders then handles
overlapping certificates. The adaptive lower bound pays for
unrolling the tree, which limits its reach to logarithmic depth.

### Rereads and conditional placement

[DT104](structural-complexity/threshold-witnesses.md#dt104--rounding-almost-unanimous-choices)
gives a direct witness bound by rounding rows of assignments.
It only uses downward closure and a cardinality bound on
violations. The earlier algorithmic cut arguments below are
still needed for deciding feasibility. The new upper bound
on witness size has no algorithmic assumption.

[DT100–102](structural-complexity/path-witnesses.md) use a
standard inconsistent cycle of binary constraints to exhibit a
large minimal family. The bounded case with one prior use per
history needs a further argument. A failed multi-budget cut
search still certifies failure after deletion of most of its
unary constraints, even when this destroys its internal flows.

[DT99](structural-complexity/path-budgets.md) combines the
path restrictions of [Kratsch et al., Multi-budgeted Directed
Cuts](https://link.springer.com/article/10.1007/s00453-019-00609-1)
with the reduction of Almost 2-SAT to a cut with forbidden pairs
in [Kim et al., Directed Flow-Augmentation, Section 4](https://pure.royalholloway.ac.uk/files/44944261/stoc_cr.pdf#page=9).
A missed request incurs one charge on each path below it. Using
a single arc with all those colors permits a deterministic search
in the total path budget. The note gives the proof for this
combination and makes no priority claim for the general cut method.

[DT91](structural-complexity/last-level.md) uses the DT90
covering upper bound. Its lower bound compares two suffixes
beginning just before the last previously untouched routing
level. [DT92–94](structural-complexity/one-repeat.md) encode
quantified exact-one and not-all-equal constraints. Hardness
of quantified Boolean constraints has an established
[classification, Theorem 4.1](https://eccc.weizmann.ac.il/report/2005/024/download/#page=5).
The feature to compare is the representation by requests with
at most two possible locations, one allowed repeat, and a total
function forcing the required order. The proofs include direct
reductions. There has been no independent priority audit.

### Entropy, feedback and capacity

[DT83–84 and DT87](structural-complexity/entropy-menus.md)
use the [guessing interpretation of min-entropy](https://arxiv.org/abs/0807.1338).
[Alvim et al.](https://homepages.dcc.ufmg.br/~msalvim/publications/2012-CSF.pdf)
explain why a task-specific gain can differ from whole-secret
recovery. The local question varies the available binary menu
and optimizes anew at every prior and budget. The quantitative
argument to check is the uniform approximation by affine grouping
and a short list of exceptions.

[DT166–169](structural-complexity/tilted-entropy.md) allow the
target split to be slightly biased. The conversion combines
finite minimax and a small empirical witness with an entropy
gap for one requested binary call. Compare the classical
[small-support strategy argument of Lipton and Young](https://arxiv.org/abs/cs/0205035).
The dependence on address length and the menu constructions
matching score bounds at **every** depth are the specific
comparisons here.

[DT171–173](structural-complexity/universal-entropy.md)
ask how small a single binary menu can be while approximating
the unrestricted best entropy for **every** prior. The
unrestricted benchmark at depth $t$ is entropy maximization
over functions into $2^t$ bins. Compare
[Cicalese, Gargano and Vaccaro](https://arxiv.org/abs/1712.07906)
on entropy bounds for functions of a random variable. The
additional step here is to exhibit one small collection of
partitions that works uniformly and to measure how expensive
a specified predicate can remain. The finite-horizon estimate
has a constant depending on the horizon.

[DT178–180](structural-complexity/anchor-entropy.md) turn the
tables around. A test puts equal masses on individual names
and reserves one share for a distribution over other names.
The leaf estimate is the entropy deficit from uniformity
written as a sum of nonnegative terms. The step to check is
packing these distinguished names into the available menu
under the hypothesis that the two classes are hard to tell
apart. The logarithmic conclusion uses nesting of the menus.

[DT185–187](structural-complexity/protected-samples.md) combine
a shattering count with a uniform empirical approximation.
The count follows the Sauer–Shelah argument, included in the
note. The use of a protected sample allows the tree to keep
using different probes without accumulating losses at each
split. [DT188](structural-complexity/balanced-cells.md) uses
a version of the [dense model argument of Reingold, Trevisan,
Tulsiani and Vadhan](https://people.seas.harvard.edu/~salil/research/pseudodense-abs.html).
A cell of one probe tree need only have appreciable probability.
The other menu may be unable to recognize it. We just require
a matching distribution supported on the opposite sign, which
permits a short minimax proof. This gives a two-depth
score comparison even without nesting.

[DT85–89](structural-complexity/bank-games.md) build on the
[decision tree degree bound](https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf).
[Two-stage robust matching](https://drops.dagstuhl.de/storage/00lipics/lipics-vol207-approx-random2021/LIPIcs.APPROX-RANDOM.2021.12/LIPIcs.APPROX-RANDOM.2021.12.pdf#page=19)
already uses three-dimensional matching with two scenarios.
For three replicas we use [Döcker et al., Corollary 8.3](https://arxiv.org/pdf/2611.31145#page=33)
from a November 2026 preprint. The feature to compare separately
is the forced order in an unrestricted Boolean computation,
including the repeated-choice construction and the two-replica
closure rule. [DT90](structural-complexity/bank-memory.md)
uses classical [binary covering code bounds](https://pure.tue.nl/ws/files/2274131/425174.pdf#page=52)
after deriving the prediction requirement. Priority for these
reductions and bounds in this exact model has not been established.

### Where the recent composition arguments overlap

[DT78](structural-complexity/many-devices.md) concerns a single
outer task and any number of simultaneous replacements. A direct
sum would require all component answers. [DT79](structural-complexity/branch-search.md)
uses partial answers with deadlines and multiple legal outputs.
Both arguments still require independent review.

[DT81](structural-complexity/hidden-bank.md) answers the
exponent question in this replacement model. [DT162](structural-complexity/omitted-column.md)
uses a finite binary code in which any prescribed set of
positions can be held at zero up to a size limit. Compare
[Gabizon and Shaltiel on defective memories](https://www.cs.haifa.ac.il/~ronen/online_papers/defects_full.pdf).
The use here is to delay the choice of a private row in
one of many independently represented copies. The lower
bound changes the probe interface. It has no implications
by itself for deterministic versus randomized decision trees
on one common interface.

[DT163](structural-complexity/exact-depths.md) pays for a
private key by testing a batch of guesses predicted from a
standalone strategy. [DT170](structural-complexity/deadline-levels.md)
uses a different construction. Its upper bound rounds the
stopping times in DT78. Its lower bound combines the private
paths of DT56 with a tree of representatives. Compare the
[composition theorem for randomized query complexity](https://theoryofcomputing.org/articles/v019a009/).
The comparison in DT170 quantifies over all standalone
search relations with up to $q$ distinct output deadlines,
then bounds deterministic depth for a caller of independent
devices. It allows unbounded probe descriptions and free local
work. The proof drafts have no priority claim.

[DT177](structural-complexity/deadline-threshold.md) uses
a covering construction. Compare [Naor, Schulman and Srinivasan
on universal sets](https://users.cms.caltech.edu/~schulman/Papers/splitters.pdf).
Here rows forced to be all ones and rows with a prescribed
sparse pattern have different costs. A bound on the sum of
these costs replaces a bound on the number of coordinates.
[DT181](structural-complexity/exact-levels.md) achieves exact
transfer at any fixed number of deadlines with polynomial
menus. [DT182](structural-complexity/random-omissions.md) isolates
the benefit of coins hidden from the input on these examples.
[DT183 and DT189](structural-complexity/hidden-rows.md)
use a shared hidden list to prevent this saving and standard
[bounded independence by interpolation](https://people.seas.harvard.edu/~salil/pseudorandomness/pseudorandomness-published-Dec12.pdf#page=75)
to limit private descriptions. [DT184](structural-complexity/exact-threshold.md)
combines exact transfer with the growing-deadline lower bound.
All these standalone comparisons use deterministic tests.
[DT200–201](structural-complexity/shared-vector.md) use a common
vector and the first disagreement in a hidden order. The
hidden order is part of a label. A device need only provide
a hit when that disagreement designates it. The proof uses
the ability to add other hits freely to transfer standalone
search costs.

[DT80 and DT82](structural-complexity/prices.md) use the grouping
construction in [Lattanzi, Lavastida, Moseley and Vassilvitskii,
Online Scheduling via Learned Weights, `6.1](https://www.andrew.cmu.edu/user/moseleyb/papers/weights.pdf).
The online rounding obstruction and its logarithmic scale have
precedent. Here a fixed Boolean function must force a comparable
load even when the algorithm can look ahead and inspect arbitrary
entries of an input table. The first read of each entry determines
a consistent adversarial choice. Independent data bits enforce the
reads. The upper bound is an exponential potential argument. A
broader priority search remains open.

**Changing prices.** [DT138–143](structural-complexity/repricing.md)
isolate a sequential controller with observed reference charges.
[Feldman, Fiat and Roytman](https://cs.tau.ac.il/~alanr/publications/makespanpricing.pdf)
study a job choosing a machine by completion time plus posted price.
Here the supplier can choose any vector passing a linear comparison,
including a charge on several banks at once. The per-request versus
whole-run distinction also occurs in
[Boyar et al.'s survey of online advice](https://imada.sdu.dk/u/lenemf/Research/adviceSurvey.pdf#page=7).
DT143 gives the encoder only the current reference and past, with
a prefix-free code at each history. Its leading comparison does
not address an oracle that sees the future. The limited revisions,
the current information budget, and their combined cost are the
claims needing further comparison.

[DT144–147](structural-complexity/joint-preview.md) address both
limits together. In particular the comparison between a cap of $B$
bits and a total of $d+B$ counts the cost of signaling at every
history with more than one possible message. These laws concern
the supplier's linear price test under arbitrary vector loads.
[DT148–150](structural-complexity/scarce-preview.md) extend the same
model to $C\le d$ total bits. The specific claims to compare are the
capacity reserved against an unused continuation and the matching
schedule that revises several prices together.

### Four different experiments

For the new helper results see [DT69](structural-complexity/patches.md)
and [DT70](structural-complexity/graph-helper.md). The 2-CNF
extension uses classical [majority closure](https://users.soe.ucsc.edu/~kolaitis/bio11/papers11/siamjc09.pdf#page=5).
The linear extension uses the [span criterion for observations](what-crosses-the-cut/probes.tex).
The comparison to assess separately is the use of these facts to
transfer an arbitrary unique task by buying a few observations and
applying standalone Boolean tests across private representations.

[DT71](structural-complexity/affine-helper.md) replaces the
sparse representation by the [projection rank of an almost
affine code](https://arxiv.org/pdf/1601.01504#page=3).
The new argument to review is the choice of conditioning set
and the use of integral deficits to obtain a common helper
input for sampled paths on both sides of the color split.

[DT72](structural-complexity/relational-helper.md) applies the
classical [strong amalgamation property](https://sites.math.rutgers.edu/~cherlin/Paper/HOG-MHG_I.pdf#page=32)
to common extensions of sampled paths. With missing comparisons,
it instead uses several hidden structures agreeing on the
available probes. Distinguish the structural property from the
transfer of query costs.

- **A direct sum** requires every answer on independent inputs. [Jain, Klauck and Santha](https://arxiv.org/abs/1004.0105) give deterministic and randomized decision-tree results. [DT15](structural-complexity/replacement-cost.md) and [DT23](structural-complexity/rate.md) ask about the change in optimal cost when devices are replaced. The client class and the supremum matter.
- **Block composition** asks for an outer function or relation on inner answers. [Montanaro](https://arxiv.org/abs/1302.4207) gives the deterministic Boolean-inner theorem. The [loop](structural-complexity/masked.md) retains a full path with three-valued components, and [DT1](structural-complexity/calls.md) tracks which branch times a single tree can achieve together.
- **Comparison of experiments** asks whether one observation can simulate another across decision problems. [De Oliveira on Blackwell's theorem](https://www.sciencedirect.com/science/article/abs/pii/S0899825617302270) is a close conceptual precedent. In [DT10](structural-complexity/online.md) the caller chooses probes and may interrupt. [DT19](structural-complexity/private-coins.md) adds adversarial private rows, a common trace law and a price in maximum expected probes under exact correctness.
- **Polynomial transfer** asks which cheap standalone tests suffice to control all joint tasks. [DT64–68](structural-complexity/conflict-core.md) use the number of available probe addresses and the helper promise. Compare the certificate argument for total functions in the [Buhrman–de Wolf survey](https://homepages.cwi.nl/~rdewolf/publ/qc/dectree.pdf) with [DT65](structural-complexity/helper-cube.md). There, touching an opposite leaf decreases its unread positions, but a separate argument must obtain the needed vector of tests on the replacement.

### Recent query results

| Source | Statement to compare | Boundary of the comparison |
|---|---|---|
| [Al-Dhalaan and Ben-David, 12 Jan 2026](https://arxiv.org/abs/2601.08073) | Under recursive composition of a Boolean function, the zero-error composition limit is the maximum of the bounded-error and certificate limits. | The limit takes roots as recursion depth grows. [DT21](structural-complexity/unattained.md) takes a supremum of additive differences over finite clients. |
| [Suruga, 4 Aug 2026](https://arxiv.org/abs/2608.04152) | Expected randomized cost per copy at joint error $\varepsilon$ converges to $(1-\varepsilon)$ times the one-copy zero-error expected cost for a fixed total relation. | See the fixed-client deduction below. Do not interchange the limit and a supremum over clients. |
| [Meiburg, 22 Oct 2026, Theorem 1.1](https://arxiv.org/pdf/2610.31638#page=1) | On some total Boolean families, bounded-error $R(f\circ g)$ is smaller than $R(f)R(g)$ by a factor of order $\log R(g)$. | This contradicts a constant-factor lower product rule. It does not contradict the deterministic Boolean result or exact expected-cost additivity for separate tasks. |
| [Pednekar and Podder, 5 Nov 2026, Theorem 15 and Corollary 2](https://arxiv.org/pdf/2611.08574#page=15) | The preprint claims $\Omega(R(f)R(g)/\log(n+1))$ for possibly partial Boolean functions, with $n$ the outer arity. | Both claims can hold. The two logarithms use different parameters. Neither paper compares two implementations agreeing on all standalone relations. |
| [Kothari, 2 Dec 2026, Theorem 1](https://arxiv.org/pdf/2612.04325#page=1) | The preprint gives $D(f)=O(R(f)^{2.943})$ for total Boolean functions, improving the classical cubic estimate. | The same function is evaluated under two randomness conventions. [DT57](structural-complexity/compact-lists.md) compares two deterministic devices. Its promised representations are substantive. |
| [Dektiarev, 2 Dec 2026](https://arxiv.org/abs/2612.04697) | Ordered fooling sets yield exact costs for equality, disjointness and greater-than in adversarial half-duplex communication. | Compare the crossed inputs of [DT58](structural-complexity/rectangle-transfer.md#dt58--what-if-the-output-is-ambiguous). Communication rounds and local probes have different prices. |

### Which amortized limits are known?

Use a fixed finite total relation on a subset of a Boolean
cube. All answers must be correct together, with allowed
failure probability $\varepsilon$. The distributional convention
uses a fixed product prior. The randomized convention requires
a guarantee on every tuple. The following comparison is with
[Suruga's August 2026 preprint, Theorem 1](https://arxiv.org/pdf/2608.04152#page=3)
and [open questions in Section 1.4](https://arxiv.org/pdf/2608.04152#page=6).
Here $D_\mu$ and $R_0$ both denote one-copy **expected** costs
at zero error, under the prior and in the worst-input sense
respectively. Take $0<\varepsilon<1$.

| Equation | Quantity per copy | Status in that version | Limit in [DT193](structural-complexity/many-answers.md) |
|---|---|---|---|
| (3) | Distributional mean | Bounds on lower and upper limits | $(1-\varepsilon)D_\mu$ |
| (4) | Randomized mean | Exact limit proved | $(1-\varepsilon)R_0$ |
| (5) | Distributional cap | Bounds on lower and upper limits | $D_\mu$ |
| (6) | Randomized cap | Bounds on lower and upper limits | $R_0$ |

The main prior tool is the [discounted score and its tensorization
in Ben-David and Blais, Lemma 5](https://arxiv.org/pdf/2512.08268#page=8).
See also [Agarwal, Ben-David and Blais, Lemma 5.2](https://arxiv.org/pdf/2609.12164#page=25)
for the information-cost setting. DT193 uses a finite envelope
at zero discount to isolate the exact price. [DT194](structural-complexity/many-answers.md#dt194--the-whole-success-exponent-at-a-fixed-budget)
adds a lower bound matching the discounted upper bound to
polynomial factors. The key issue for worst-case success
is finding a common distribution of algorithms without
knowing the positions or frequencies of the input names.
A polynomial-size set of histograms suffices for fixed $X$.

For XOR compare [Brody, Kim, Lerdputtipongporn and Srinivasulu](https://www.theoryofcomputing.org/articles/v019a011/),
who relate the cost up to constant factors to the one-copy
cost at a much smaller error, even when the inner task varies.
The sharp limit here holds for fixed inner task.
[DT195](structural-complexity/long-computations.md) passes to
a family by fixing a witness for the lower bound and obtaining
a uniform tail bound for the upper bound via restarts.

[DT196–198](structural-complexity/count-boundaries.md) use
the one-sided test cost of [Suruga, Theorem 2](https://arxiv.org/pdf/2608.04152#page=16)
for two-sided OR. The proof extracts a local randomized test
from query frequencies conditioned on the final no answer.
For majority and moving boundaries it instead compares the
transcript laws on neighboring Hamming layers. These are
proposed answers in the finite query model. None establishes
a quantum or communication analogue. The literature check
is incomplete and the arguments need independent scrutiny.


**A consequence for a fixed client.** Suppose A, B and the helper all use binary probes, and the helper's full reply vector determines its input. Encode each input by its whole legal reply vector. Distinct device representations with identical vectors have the same label by [DT10](structural-complexity/online.md#model). The helper assumption prevents hidden differences in legal output sets from disappearing when error is allowed. On this finite domain the allowed outputs of a fixed client $C$ form a total relation, in the sense of [Suruga's definition](https://arxiv.org/pdf/2608.04152#page=7). Every legal input has an allowed output. Under those conventions let $E_X(k,\varepsilon)$ be the maximum expected cost optimized over algorithms for $k$ independent copies using device $X$, with all answers required and joint failure at most $\varepsilon$. Applying the paper's limit separately and subtracting gives

$$
\lim_{k\to\infty}\frac{E_B(k,\varepsilon)-E_A(k,\varepsilon)}{k}
=(1-\varepsilon)(R_B(C)-R_A(C)).
$$

Here $R_X(C)$ denotes the [DT19 zero-error price of the fixed task](structural-complexity/private-coins.md). The table uses $R$ for bounded error. This deduction from the preprint applies to binary reply vectors. Counting a multi-valued reply as one bit would change it. In [DT29](structural-complexity/shared-budget.md) the task itself may change with $k$ and one coordinate can discharge several obligations.

## Streams and promises

[TM39–41](complexity-field-test/promise/observation-value.md)
concern robust classification at a finite horizon. Compare
[compound hypothesis testing with finite memory](https://doi.org/10.1016/S0019-9958(79)90402-9)
on time-invariant rules and [Ho, Tay, Quek and Chong](https://arxiv.org/abs/1501.05847)
on robust tandem decisions. Here an action can depend on the
persistent state and public clock. The one-bit comparison uses
an event ratio regularized by inverse horizon. The hard mixtures
are common to all actions. Its guarantees allow the underlying
item to vary independently within the label on every round.

[TM42](complexity-field-test/promise/measurement-kernels.md)
uses the classical [Blackwell order, restricted decision orders
and Le Cam deficiency](https://www.mdpi.com/1099-4300/27/1/29).
The application compares menus of selectable experiments with
a bound on the outgoing message alphabet. For TM43 the statistical
loss of quantization is known. [Pensia, Jog and Loh](https://arxiv.org/abs/2206.02765)
prove tight logarithmic losses for communication-constrained binary
testing. The comparison here grants the menu of every possible
small partition, yielding exact equality for all narrow consumers
and every horizon.

The key external ingredient in [TM14–15](complexity-field-test/promise/seed-fourier.md)
is the first-level Fourier mass estimate for ordered branching programs
of [Steinke, Vadhan and Wan, Section 6](https://theoryofcomputing.org/articles/v013a012/v013a012.pdf#page=41).
Restrict to the largest coefficients before applying their estimate.
The normalized tail then controls the Hellinger distance accumulated on
a common sequence of addresses. [TM17–19](complexity-field-test/promise/seed-repetition.md)
apply the same first-level theorem at a different scale. Each bit
now perturbs an entire transition between checkpoints. Grouping
transitions by strength removes the need for a width bound during
table processing. The one-sided [TM11–13](complexity-field-test/promise/seed-lists.md)
use only reachable states and a coverage argument. The scheduling
subproblem is a form of [zero-error list recovery](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2023.99)
with one forbidden symbol per position. Here the permitted number
of surviving words is a constant fraction of the schedule size.

[Residual states](what-crosses-the-cut/architecture.tex) are the finite-horizon version of distinguishing states by suffixes. For partial behavior, [Villa, Kam, Brayton and Sangiovanni-Vincentelli, Theorem 2.1](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-17.pdf#page=8) relate implementations to closed covers. The relevant old distinction is between compatibility of a group and a choice of groups closed under transitions. [The three-symbol example](complexity-field-test/promise/tradeoff.tex) displays it. TM1 makes position public and varies the allowed width across layers. [Du et al.](https://theoryofcomputing.org/articles/v019a010/) separate numbers of players in one-way communication for streaming applications. Their partition model supplies another reason to specify the boundary being priced.

**Total inputs and local tables.** [Du et al.](https://theoryofcomputing.org/articles/v019a010/)
study the number of players and product distributions in one-way
communication. [TM44–46](complexity-field-test/total-cuts.md)
use contiguous pieces in a fixed order. The comparison preserves
whole tables up to independent local permutations, including on
inconsistent words. The hard law is correlated. [Efremenko, Kol,
Saxena and Zhang](https://eccc.weizmann.ac.il/report/2026/060/)
study white-box adversarial streaming. Here random choices are
independent of a fixed input, and the caller cannot inspect state.

**Group products and interaction.** [Gowers and Viola](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2022.80)
study three-party group multiplication, including abelian groups,
affine groups and lamplighters. Testing $XY=Z$ is equivalent to
testing a product against the identity by locally inverting $Z$.
[TM47–50](complexity-field-test/three-blocks.md) use standard
alternating-form reduction and a signed matrix representation.
The specific comparison is the additive-constant rank formula
and its realization by reversible updates along an itinerary.
[TM53](complexity-field-test/extra-visit.md) uses a short pointer
chase. Round elimination is classical, as in [Miltersen et al.](https://www.brics.dk/RS/94/41/index.html).
See also [the ITCS 2025 bounds](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2025.75).
The comparison here keeps all single-cut tables locally isomorphic
to a constant-space task. Priority for these refinements is unverified.

**Direct group powers.** [Gowers and Viola, Theorem 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol215-itcs2022/LIPIcs.ITCS.2022.80.pdf#page=3)
give $\Omega(\log n)$ for the three-party identity test in $H^n$
with nonabelian $H$ and ask about $\Omega(n)$. Their
[full version](https://eccc.weizmann.ac.il/report/2021/017/download/)
develops the group Fourier and mixing estimates. Approximate degree
of OR is classical, see the [Buhrman–de Wolf survey](https://homepages.cwi.nl/~rdewolf/publ/qc/dectree.pdf).
[TM54–56](complexity-field-test/group-powers.md) use all patterns
of commutator shifts and bound the total weighted contribution
of the local functions across a protocol partition. This yields
$\Omega(\sqrt n)$ and a matching rate for the relaxation. The proof
is a draft. This comparison with Theorem 7 does not establish the
best bound elsewhere in the literature.

**Testing a split input.** The discussion following Theorem 7 of
[Gowers and Viola](https://drops.dagstuhl.de/storage/00lipics/lipics-vol215-itcs2022/LIPIcs.ITCS.2022.80.pdf#page=3)
notes the four-party reduction from disjointness. The high-error
rectangle estimate used in [TM58–60](complexity-field-test/split-factor.md)
is a form of [Braun, Fiorini, Pokutta and Steurer's refinement](https://www.dsteurer.org/paper/approxlp/)
of Razborov's lemma. Here translating and cyclically rotating the
commutator construction lets us choose the split party separately
at each leaf of one three-party protocol. The same no distribution
is used throughout.

[Brody and Verbin](https://www.cs.swarthmore.edu/~brody/papers/CoinProblemFullVersion.pdf) and [Steinberger](https://doi.org/10.1109/CCC.2013.33) study discrimination of product distributions by bounded-width programs. [TM6–10](complexity-field-test/promise/repetition.md) explicitly invoke this machinery. Here the changing words agree on a value, the machine gets fresh private coins, and the lower bound must hold against arbitrary legal words. Use [TM10](complexity-field-test/promise/ordered.md) for the improved three-state exponent $2/7$ rather than the earlier $1/4$.

[TM20–22](complexity-field-test/promise/seed-probes.md) and
[TM23–24](complexity-field-test/promise/linear-bank.md) change the
observation model. The comparison uses exact polynomial interpolation
and a coupling of coefficients shared across a whole stream. The
inputs have the same marginal law for each seed within each label
experiment. The coupling can vary with the menu. A lower bound in
this sign-only model does not cover general streaming algorithms.

[TM26–31](complexity-field-test/promise/menu-entropy.md) use
projection onto the available angles, followed by a random
translation shared across blocks. A modified projection kills the
most probable menus exactly. For memory, [Braverman, Garg and Zamir,
Lemma VI.13 and its consequence](https://ieee-focs.org/FOCS-2021-Papers/pdfs/FOCS2021-5stbVHiOp5jRHWlSl41FkR/205500b068/205500b068.pdf#page=11)
give the cubic size bound for distinguishing biased coins.
TM33 applies it after amplifying small advantage with a stopped
walk. [TM34–35](complexity-field-test/promise/menu-memory.md)
use Steinberger's product-distribution bound and the classical
alternating tree strategy from TM7. The additional step controls
nonlinear terms when conditioning on a menu can reverse the sign
of the individual biases.

[TM36–38](complexity-field-test/promise/counter-deadline.md)
adapt the recursive bias amplifier of
[Braverman, Garg and Zamir, sections II and V](https://ieee-focs.org/FOCS-2021-Papers/pdfs/FOCS2021-5stbVHiOp5jRHWlSl41FkR/205500b068/205500b068.pdf#page=4).
Their separation of active and dormant states makes widths add.
Here a coupling for a lazy walk controls the absolute coefficients
when successive sign biases can change direction. Sharing input
slots at the bottom prices a fixed polynomial deadline and gives
a subpolynomial state count at exactly cubic time.

Two recent examples clarify why the legal future belongs in the model.

* [He and Yu, 7 Dec 2026](https://arxiv.org/abs/2612.10650) study histories with equal current softmax output but different partition mass. A bounded common suffix can expose that difference. Compare [return budgets](complexity-return-budgets/return-budgets.tex), where the suffix can only repair some balances. The attention result uses approximation and a specified dictionary.
* [Cheung, Tsai and Yen, 1 Dec 2026](https://arxiv.org/abs/2612.02143) give a one-pass DFS-tree space separation between insertion-only and turnstile streams. This is a useful stress test for the [algorithm sample](princeton-algorithm-sample/eight.tex). The output is a tree and the updates are graph operations. It does not establish the one-bit cut assertion.

## Counting and representation

[Projected model counting](https://arxiv.org/abs/1507.07648) counts visible assignments admitting a witness. This supplies the counting target in [degree.tex](what-crosses-the-cut/degree.tex). What needs checking in that draft is the bounded-degree encoding, the one-call reduction for exact width and the multiple calls for rounded bits. [Cheng et al.](https://arxiv.org/abs/2510.06775) use decision diagrams to simulate quantum circuits. Compare quadratic cut coordinates and retained phases. An exact count of distinct Boolean residuals at one fixed cut is a more specific question.

[Hu, Kuszmaul, Liang and Zhou, 27 Nov 2026](https://arxiv.org/abs/2611.36873) obtain a redundancy lower bound for dynamic values on a fixed key set. [Blelloch et al., 6 Aug 2026](https://arxiv.org/abs/2608.06077) study dynamic dictionaries measured against gap entropy. The [update model](update-cost/README.md) prices peak fan-in-two gates with free position-specific wiring. Its hard examples use long nonuniform streams. [RU8–16](update-cost/probes.md) instead limit access to a table. Check the denominators before comparing the words “one extra bit”.

[Lu's stable sorting preprint](https://arxiv.org/abs/2612.00043) shows how two prediction schedules with the same frequencies can require very different comparison totals under lookahead deadlines. [Comparison profiles](comparison-profiles/comparison-profiles.tex) keep the input law and vary a depth penalty. [Complexity generators](complexity-generators/NOTES.md) is a synthesis that motivates both questions about what a scalar count loses.

## Reversibility and noise

**Two orders.** [Beame, Jayram and Saks](https://homes.cs.washington.edu/~beame/papers/branch.pdf)
give exponential size lower bounds for branching programs at
length $(1+\epsilon)n$. [Ajtai](https://theoryofcomputing.org/articles/v001a008/v001a008.pdf)
handles arbitrary constant multiples of $n$ for a different
function. Variable-order conflicts are familiar from work on
[decision diagrams with changing orders](https://drops.dagstuhl.de/storage/00lipics/lipics-vol066-stacs2017/LIPIcs.STACS.2017.43/LIPIcs.STACS.2017.43.pdf).
[ER166–168](erasure/two-orders.md) focus on the XOR of **two
relabelings of one width-four reversible program**. The upper
bound at $2n$ prevents an all-linear-length lower bound here.
ER168 compares uniform error,
space at one specified layer and, for reversible machines, terminal
storage even with unbounded workspace.

[ER189–191](erasure/explicit-orders.md) make the balanced-cut
obstruction explicit. The construction uses the
[Gabber–Galil expander bound, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69)
and [Oum's fundamental graph identity, Proposition 3.1 here](https://www.labri.fr/perso/courcell/Textes1/BC-Oum%282007%29.pdf#page=8).
The remaining steps arrange two alternating orders and
estimate rank through the component counts of their edge
sets. The near-two-pass lower bound uses typical orders and a
different submatrix property. It allows adaptive schedules
having low entropy in a coarse record of address sets.

[ER192–195](erasure/visit-counts.md) exploit a parity correction
available because each optional bit also occurs in a mandatory
role. For the necessity of variation in the number of visits,
compare [Beame, Saks, Sun and Vee, Sections 4.1 and 4.5](https://homes.cs.washington.edu/~beame/papers/randomts.pdf#page=11)
on embedded rectangles. The additional argument recovers
the shared addresses from one side's transcript and predictions
of total visit counts. It allows an address's own bit as free
input to its predictor. The bound concerns this pair of tasks
and a restriction on the variability of access, with no claim
of a general branching-program lower bound.

[ER198–200](erasure/sparse-cuts.md) return to the same
rectangle method. A sampled set of columns retains almost
all the row rank at a smaller scale. Each input appears in
many rectangles, with inverse multiplicity determined from
the outside intervals alone. This gives the ratio of two
binomial coefficients in the four-thirds bound. The estimates
apply to typical pairs of alternating orders. Priority for
these quantitative bounds has not been established.
[ER201–203](erasure/marked-visits.md) restrict candidate
sets using designated reads and weight the two sides of a
rectangle by local predictions. The three-halves lower bound
requires recoverable designations. The prediction bound at
four thirds assumes exact computation.

**What can rereading change?** [Bennett](https://www.cs.princeton.edu/courses/archive/fall04/cos576/papers/bennett73.html)
uses copying and running a computation backwards to restore auxiliary
storage. [Lange, McKenzie and Tapp](https://doi.org/10.1006/jcss.1999.1672)
simulate deterministic Turing space reversibly when there is no
matching time requirement. [Barrington's permutation programs](https://people.cs.umass.edu/~barring/publications/bwbp.pdf)
allow repeated input queries and polynomial length for bounded
width on nonuniform NC¹. [ER158–162](erasure/offline-returns.md)
instead optimize the number of individual reads with unrestricted
temporary space, canonical outputs and a fixed schedule, then allow
terminal garbage or adaptive addresses. The triangular completion
formula in ER160 is a special case of classical minimum rank
completion, see [Woerdeman](https://arxiv.org/abs/math/0608130).
The common-return argument also occurs in the
[Multitubes rooted transport theorem](https://github.com/elazarg/multitubes/blob/main/Maths/Multitubes/Exact.lean).
The quantitative read formulas are proof drafts. Priority has
not been established.


**Regular tasks.** The algebraic boundaries have precedents.
[Barloy, Fact 6.42](https://www.barloy.name/pdfs/these.pdf#page=150)
identifies componentwise injectivity with $\mathbf{ER}$.
[Golovkins, slide 14](https://www.lu.lv/fileadmin/user_upload/lu_portal/projekti/datorzinatnes_pielietojumi/publikacijas/konferences/Golovkins_1_5.pdf#page=14)
reports the block-group characterization for classical acceptance by
probabilistic reversible automata. [Gaysin and Volkov, Proposition 1
and Theorem 2](https://nevporyadke.github.io/PDF/Block-groups_and_Hall_relations_AG_MV.pdf#page=3)
state the Margolis–Pin and Henckell–Rhodes results used in ER102 and ER104.
[ER99–101](erasure/regular-classes.md) price the number of copies
needed as the horizon grows, with a clock. [ER102–106](erasure/random-classes.md)
allow arbitrary horizon-dependent random programs and separate individual
and simultaneous success. The state versus permutation lower bounds,
polynomial degrees and simultaneous coefficients are the quantitative
claims to check for overlap. No priority claim.

**Visible changes.** [ER108–109](erasure/progress.md) reuse the
block-group representation above. For the classical class of Boolean
combinations of subsequence tests see
[Masopust and Krötzsch](https://lmcs.episciences.org/7475/pdf).
[Schmitz and Wagner](https://arxiv.org/abs/cs/9809118)
study the Boolean hierarchy over positive subsequence tests.
ER109's example distinguishes alternation under arbitrary insertions
from alternation along one run. The quantitative claim concerns
reversible memory for simultaneous answers.

**Recurring changes.** [ER113 and ER115](erasure/group-layers.md)
use [Place and Zeitoun, Theorem 8](https://arxiv.org/pdf/2205.01632#page=5)
for the finite group separation test, including its inverse edges
and cancellation paths. [Amarilli and Paperman](https://lmcs.episciences.org/12431/pdf#page=2)
discuss the established variety $\mathbf{ZE}$ of central idempotents
and distinguish it from $\mathbf{ZG}$. The claims here to assess
separately are the operational meaning of the delay height, the
[bounded-change proof](erasure/delays.md), group separation at a
chosen memory cost, and the use of sketch estimates as annotations.
These checks do not establish priority.

**Amplification.** Probability hierarchies for recognition of regular
languages have precedents. [Ambainis, Bonner, Freivalds and Kikusts](https://arxiv.org/abs/quant-ph/9904066)
study one-way quantum finite automata. [ER117–120](erasure/fork-products.md)
ask for the polynomial width of classical reversible programs with a
free clock and random program, requiring correctness throughout the
run. The [common closing letter](erasure/forks.md), the binomial
success bound, its matching supremum and the [fractional cost of
attaining it](erasure/fractional.md) are the specific arguments
to check for overlap. No priority claim.

**Fractional widths.** [Lee, Pyne and Vadhan](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX/RANDOM.2023.44)
study simulations and separations for regular and permutation
branching programs. Here the stream order is fixed and the event of
success covers all prefix readouts on a word. The claims to compare
are the [price at every binomial threshold](erasure/all-jumps.md)
and the [two different rates of approach](erasure/reliability-window.md).
The sampling in ER130 is a standard concentration argument. In
[ER131–133](erasure/no-horizon.md) the issues are maintaining the
same coefficient with no deadline and extending a single random
index across deadlines. These comparisons do not establish novelty.

**Reuse and observation.** [Hoza's work on adaptive randomness reuse](https://arxiv.org/abs/1611.00783)
considers randomized estimates. Here the caller sees only Boolean
reports with a unique correct trace. [ER135](erasure/reuse.md)
is a finite minimax and union-bound argument. The specific results
to compare are the [two observation budgets](erasure/reuse-paths.md)
and [shifted success threshold under replay](erasure/shared-seed.md).
The ordered class adds monotonicity and idempotence to the reachability
order discussed by [Masopust and Krötzsch](https://lmcs.episciences.org/7475/pdf).

**Prediction trees.** [Filmus, Hanneke, Mehalel and Moran](https://proceedings.mlr.press/v195/filmus23a.html)
characterize optimal expected mistakes by randomized Littlestone
dimension using shattered trees. [ER151](erasure/prediction-trees.md)
specifies the bit order, bounds the probability of exceeding a budget,
and allows several paths under the same rule. The Strahler recurrence
and fractional covering duality are standard. The local questions
are how prediction costs translate to reversible states and whether
a [change of order](erasure/mistake-refresh.md) requires storing the
history of correct guesses. This comparison does not settle priority.

**Addition and seed length.** [ER139](erasure/seed-algebra.md)
uses the elementary abelian case of the classical Davenport constant,
with the standard group algebra proof as in [Antoniou](https://math.osu.edu/sites/math.osu.edu/files/What_is_2018_Davenport_Constant.pdf#page=4).
The static construction amounts to blocking followed by a random
linear code. ER140 applies this count to nested indices across
deadlines with changing moduli. No general lower bound on randomness
for all reversible programs is claimed.

**Cost of forgetting.** [Kıyak and Say, Theorem 8](https://arxiv.org/pdf/2204.06025#page=14)
give linear worst-case energy cost for irreversible regular languages
on fixed automata. Their measure charges ambiguous incoming transitions
even when the same predecessor is used repeatedly. ER100 charges a
mistake only if the nominated predecessor is wrong. For “ever seen a 1”
the only mistake need be on the first 1.

**One observation or two.** [ER77–80](erasure/integer-vectors.md)
use the Fourier characterization of snapshot uniformity discussed
below. Their further step is a decomposition into integer vectors
that respects every future continuation. [ER81–83](erasure/exchangeable.md)
ask when a common set of directions admits all swaps. For
[ER84](erasure/two-times.md) the fraction two thirds has an
important static precedent. The [bound discussed by Krotov and
Vorob'ev](https://arxiv.org/abs/1812.02166) limits the strength
of a nonconstant unbalanced correlation-immune Boolean function
on $w$ bits to $2w/3-1$. In the special case that a new bit is
fair and independent of every allowed old view, restricting the
initial half-cube to one value of that bit gives exactly a
quarter-cube of the required strength. ER84 allows a new bit to be
correlated with previous observations, requiring only that its
joint law with them be the same for both inputs. The proof
uses the signed difference of the two responses. ER85 constructs
a sequence of reversible updates. Priority is unverified.

[ER92–94](erasure/hidden-histories.md) use the kernel of a moment
matrix on the union of the supports of the runs. The down-set
argument is a coarse Hilbert function estimate. [Golovnev, Guo,
Hatami, Nagargoje and Yan](https://zeyuguo.bitbucket.io/papers/hilbert.pdf)
give the sharp extremal theory on finite grids. The causal
restriction on responsive positions and the prediction inequality
use different facts, respectively a last changing column and a
conditional entropy calculation. [ER96–97](erasure/approximate-observations.md)
use the standard log determinant potential and a random table
construction related to [almost independent random variables](https://johanhastad.se/almostindep.pdf).
The proof must protect transcripts even when the observer can read
the base bits themselves.

[ER88–90](erasure/observation-times.md) translate observation
times in a reversible encoding into degree conditions for products
of masks. The static bounds use the [Bierbrauer–Friedman array
bound](https://digitalcommons.mtu.edu/michigantech-p/3719/),
orthogonality and the [binary BCH construction](https://www.math.toronto.edu/swastik/courses/rutgers/codes-S16/lec5.pdf#page=5).
The necessity argument tests every logical update supported by
the encoding. It does not lower-bound specialized predictors.

[ER69–73](erasure/return-error.md) use the clipped probability
bounds of [ER52](erasure/threshold.md) twice. In reverse time a
single endpoint event has small covariance with a Lipschitz test
of a walk. In forward time the clipped mass is limited by the
probability of failure to restore an initial label. This gives
different prices for identity and uniformity. [ER74–76](erasure/local-marginals.md)
use the [Xiao–Massey criterion](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI431.pdf#page=1)
for uniform projections. The dynamic question concerns the bias
sustainable across a whole sequence of reversible updates.
These are local proofs with no priority claim.

[ER63–67](erasure/one-clean-bit.md) ask which properties of an
initial state are resources. The [Past Hypothesis](https://plato.stanford.edu/entries/time-thermo/)
motivates varying the boundary condition. Here the entropy
deficit stays fixed at one bit. The mathematical comparison
is between preserving a uniform marginal and restoring an
individual label. [Buhrman et al., Catalytic space](https://iuuk.mff.cuni.cz/~koucky/papers/catalytic.pdf)
require restoration of the auxiliary contents in a different
computation model. ER64 uses reversible updates, a fixed stream
and a free program seed to prove that exact restoration removes
the gain for this task. It would be wrong to infer the same for
general catalytic algorithms. The prediction bound itself uses
the elementary correlation of a bounded variable with a fair
walk. The distinctive questions here concern the reversible
realization, uniform guarantees at all ticks and finite widths
for equality. Priority for these statements is unverified.

[Reversible ordered branching programs](https://arxiv.org/pdf/quant-ph/0403164) and [Kıyak and Say on energy complexity](https://arxiv.org/abs/2204.06025) provide predecessors for the injectivity and merger models. [ER1–3](erasure/README.md#counting-copies) vary the machine with the horizon and allow a different merger cap at each public tick. [ER9](erasure/ER9-review.md) and [ER49](erasure/five.md) optimize the number of reversible states under ordinary width caps with terminal garbage charged. [Palazzo and Roversi, 6 Dec 2026](https://arxiv.org/abs/2612.09705) study a zero-garbage reversible programming model for bijections. Its cleanup obligation is quite different.

The leading rate in [ER4](erasure/noisy.md) for the last bit is the familiar binary information expression. [Nayak's random access bound](https://arxiv.org/abs/quant-ph/9904093) gives relevant information-theoretic background. The additional obligation is to answer immediately while each update remains invertible given the current input. [ER43](erasure/integral.md) explicitly uses the [classical crossing integral](https://arxiv.org/abs/1408.1790) for a separate random walk. The proposed quantitative link to storage excess, especially the uniform estimates across scales, is where review should concentrate. Neither the crossing test nor a logical state count predicts physical heat.

[ER51](erasure/small-width.md) changes the regime to a slowly growing number of states. The sum of the latest-bit prediction biases is at most $W-1$ at width $W$. Reverse the program and apply [Braverman et al., Lemma 4](https://www.math.ias.edu/files/Braverman_Rao_Raz_Yehudayoff.pdf#page=6) to the start-state indicator. The note uses random adjacent swaps and randomly shifts the schedule to approach that bound **uniformly** over ticks when $W=o(\sqrt n)$. Its two-state case separates reversible updates from a classical [random access code](https://arxiv.org/abs/0810.2937), even if we give the latter [feed-forward information](https://www.eecs.umich.edu/techreports/systems/cspl/cspl-351.pdf#page=1) in reverse order. The weight bound and the ordinary code are established ingredients.

[ER52](erasure/threshold.md) splits probabilities at a cutoff before
applying the dispersion bound to the large part and an entropy bound
to the small part. It also constructs a walk on levels with increasing
numbers of states. [Cohen, Doron and Goldgraber, July 2026](https://arxiv.org/abs/2607.18168)
use branching-program weights in pseudorandom generator analysis.
Their target is the seed length for fooling a final test. ER52 allows a
free random program and prices simultaneous guarantees for individual
readout times. A priority search for the sharp weak-bias regime
remains outstanding.

[Mertens and Zamir](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/maximal-variation-of-a-bounded-martingale/6658F899F9792EA2516A39854317B6FA)
and [Neyman](https://arxiv.org/abs/1208.3164) give the relevant
martingale variation background. [ER55](erasure/wagers.md)
uses time weights, symmetric integer stakes and one initial coin.
[ER53](erasure/scaling.md) keeps the clock independent of the bet
to transfer guarantees at each time. Compare the simultaneous
per-tick objective, the reversible implementation and the
growing cap separately when checking priority.

[ER59](erasure/curve-certificate.md) tests two polynomial surfaces
directly against discrete games. The Bernstein bounds use the
usual nonnegative partition of unity. The simultaneous treatment
of arbitrary tick prices in the lower certificate and the
[uniform horizon argument](erasure/long-horizon.md) are points
for independent review. [ER61](erasure/terminal.md) uses the
same renewal weights as ER57 with a different stopping level.
The main comparison to check there is between one starting
capital and affordability from every capital at the cut.

## Group testing and feedback

[IS8–10](independent-set-search/wide.md) compare instruction width
with decoder storage under the same graph restriction and arrival
schedule. The width threshold prices enough instructions to achieve
the unlimited-width optimum. It need not be the threshold where
an archive first ceases to help.
[IS11–13](independent-set-search/pairing.md) refine the threshold
for a common delay using a weight bound for packing the private
batches. The lower bound permits arbitrary splits in the first
tests. Matching it needs only two archive labels near the threshold.

[Hintze, Krieg, Scheftelowitsch and Zhu, COLT 2025](https://proceedings.mlr.press/v291/hintze25a.html) give exact linear-regime noisy group-testing thresholds. Their [Theorems 1 and 3](https://arxiv.org/pdf/2411.03839#page=5) imply lower bounds for the all-subsets experiment by choosing a suitable fixed density. [The local deduction](equilibrium-storage/README.md#what-the-group-testing-thresholds-already-imply) spells out the quantifiers and also gives the nonadaptive comparison. Key local issues are [ES1](equilibrium-storage/README.md#es1--a-public-choice-removes-every-unwanted-law), which constrains every allowed game context, and [ES4](equilibrium-storage/README.md#es4--charging-for-repeated-uses), which bounds the number of sensitive deletions. [ES5–9](equilibrium-storage/addresses.md) measure storage before a query arrives, a different experiment.

[Katona on search in rounds](https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.09281.6) is a starting point for batching. In [independent-set search](independent-set-search/NOTES.md) the graph is known, the vertex is hidden and tests must be independent sets. In [Black, Roy and Soriano, 8 Dec 2026](https://arxiv.org/abs/2612.13902), a nearest-neighbor query returns an entire point of a hidden set, with adversarial ties. Both trade adaptive rounds against total queries. The reply alphabets and reconstruction goals differ.

## Algorithms and dynamics

- [Cook, Filmus and Le](https://arxiv.org/abs/1208.2721) provide the comparator-circuit baseline. The [swap library](algorithm-first/swap/mixed.md) allows rules on larger alphabets and specific resources for constants and unused outputs. The [normalization embedding](algorithm-first/normalization/interior-periods.md) uses a different instruction set. Neither makes a class separation follow from a copying gadget.
- [The Kaczmarz priority note](algorithm-first/off-contract/kaczmarz.md#evidence-and-priority) distinguishes the classical [inconsistent-system analysis](https://math.haifa.ac.il/yair/numermath1983reprint.pdf) from the proposed equality of correction rank and twice the genus of the **sweep-induced** surface. The [quasi-tree extension](algorithm-first/off-contract/kaczmarz-quasitrees.md) concerns the same response. A specialist comparison with prior cycle-space formulas remains outstanding.
- [Cameron's spanning-tree analysis](https://arxiv.org/abs/1402.2869) supplies a low-temperature spectral precedent for [auction gaps](auction-relaxation-gaps/NOTES.md). The local comparison fixes the walk construction, changes the law producing the marginals and exhibits equal cost histograms with distinct relaxation exponents. The matrix normalization project above has different update rules.

## Scheduling

[Scully's 2019 question, p. 2](https://ziv.codes/scully_open_2019/scully_open_2019.pdf#page=2) asks about finite mean response across subcritical loads. The [local proof draft](queueing-scheduling/scheduling/depth-quantum.tex) gives a size-blind construction under fixed pause cost. It does not prove optimality or analyze the particular policy conjectured in that paper. [Ramakrishna, Peng and Scully, May 2026](https://arxiv.org/abs/2605.01522) derive response distributions for class-based priority with stochastic preemption costs. Distinguish a guarantee for one policy class from the existence question.

[Ni and Tripathi, October 2026](https://arxiv.org/abs/2610.33923) treat dynamic inference memory and state-dependent preemption. The [local finite-cache model](queueing-scheduling/packing/cache/finite-cache.tex) constrains eviction and release timing. [Trace replay](queueing-scheduling/packing/headroom/NOTES.md) uses specified timing fits. Bounds conditional on a timing model and an input trace should stay separate from queueing theorems or direct hardware measurements.

## Tensor prices

[Wang, Cao, Li and Gao, 27 Nov 2026](https://arxiv.org/pdf/2611.37796#page=21) give $m-1+1/(4(m-2))$ for a unit odd cycle. At $m=7$ this is $121/20$, below the [local conditional upper bound](galactic-hints/followups/c7-ptolemy/c7_ptolemy_bound.md) of $49/8-2^{-17}$. The [8 December review](../sources/public-results-2026-12-08.md#graph-tensors--a-closed-numerical-target-and-an-open-conversion-problem) already caught this. The [finite audit](galactic-hints/followups/c7-ptolemy/AUDIT.md) concerns the rational certificate and explicitly leaves external premises unaudited.

For a more recent comparison see [Bronder, 6 Dec 2026](https://arxiv.org/abs/2612.10117). A four-point metric inequality on the Petersen graph and its conditional tensor consequence are distinct claims. For the [five-site conversion question](galactic-hints/followups/price-geometry-six-points/README.md), controlling a ratio on the **same** prices is stronger than optimizing the numerator and denominator separately. An exact rank formula for either graph alone does not give that ratio.

[Conditional expectations](galactic-hints/expectations.md) use
[OpenAI's Fourier theorem](https://github.com/openai/math/blob/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/build/intro.tex)
over the reals. RU17's signed exponent is an immediate transfer,
conditional on the preprint. RU18 uses the classical
[Morgenstern argument](https://www.cs.tau.ac.il/~shpilka/publications/SY10.pdf#page=49)
after normalizing each node by its largest incoming path product.
The question about total absolute path products differs from
restricting unitary gates as in [Ailon](https://cjtcs.cs.uchicago.edu/articles/2013/12/contents.html).
See the [earlier survey](galactic-hints/NOTES.md) for the tensor,
counting and multiplication results and [the release history](https://github.com/openai/math/blob/main/history.md)
for the December extensions. Results outside this repository were
checked at the level of statements and models.

[RU27–30](galactic-hints/path-concentration.md) use the
spectral norm of a sign matrix to bound correlation on a
rectangle, as in the classical discrepancy method. The proof
stops the backward path distribution at high-traffic gates
and partitions each resulting rank-one contribution by its
entry sizes. The conclusions concern absolute products
**before** cancellation, with unrestricted real gates.
These implications of a speedup do not depend on accepting
a particular fast algorithm.

[RU20–22](galactic-hints/negative-gates.md) use an elementary
signed decomposition and the graph construction of a binary
[partial spread](https://epub.uni-bayreuth.de/id/eprint/2924/1/upper_bounds_partial_spreads_arxiv.pdf).
The question counts gates with negative coefficients in exact real
linear circuits. Normalizing all nonnegative signals is what permits
the entropy lower bound. Bounded negations in Boolean circuits have
a different gate set and accounting rule. No priority claim is made
for the conversion or the entropy argument.

[RU24–25](galactic-hints/two-tables.md) compare two labelings
of the same real table. The small Walsh correlation for cubing
in odd dimension is the classical [Gold spectrum](https://link.springer.com/article/10.1007/s12095-021-00541-8).
The application uses this correlation to control the entropy
contributions of shared intermediate distributions. The fast
constructions use the same external premise as RU22.

## How to update this comparison

1. Start from a registered question or a specific theorem. Record the domain, quantifier over inputs, allowed output, error model, unit of cost and asymptotic parameter. For comparisons of devices, also specify whether the client is fixed before taking a limit.
2. Check the [complexity](https://arxiv.org/list/cs.CC/recent), [algorithms](https://arxiv.org/list/cs.DS/recent) and [information theory](https://arxiv.org/list/cs.IT/recent) listings, [ECCC](https://eccc.weizmann.ac.il/) and the corresponding proceedings. Check revisions and withdrawals on the primary record. Search older work by the mathematical object as well as by the local name.
3. Link the theorem or page, give the parameter substitution or the missing hypothesis, and update the affected note. Distinguish a result that implies the local claim from one that only shares a technique.
4. Keep the history in the [decision log](../research/LOG.md). Update [the register](../research/README.md#work-register) only when the actual work status changes. Regenerate the index after register edits.

Coverage is strongest for query composition, group testing and the specific tensor correction. All sections are selective. External statements have not been independently proof-checked here.
