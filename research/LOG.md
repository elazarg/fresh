# Decision log

[Live register and commands](README.md). Append dated entries. Keep the full argument with the topic and refer to its permanent ID here.

## 12 December 2026 · Launch

**Scope.** Registered the seven [MSC transfers](../sources/missing-fields/README.md). The survey favored LA for its hitting-time theorem. This first round prioritizes CO because it offers both individual rational inputs with no genericity shortcut and a second use for the same methods in RA. LA2 and CL2 can proceed independently. GA3, IN2 and AR2 wait for a concrete coefficient bound, a geometry beyond disks or a fixed tensor family respectively. No novelty or peer-review claim is attached to registration.

**CO2–CO5.** Switched from searching binary partitions to testing an eigenfunction on three constant words. The method classified the whole denominator-12 grid. The denominator-21 exceptions are six names for one kernel problem. A congruence on layers around a constant word and one exact subset-sum exclusion reduced its seven-copy case to size 875. The case of nonzero rational eigenvalues with coincident products needs a separate argument (CO7).

**CO6 and CO9.** Summing the equations by how many second-type factors occur leaves eight equations in integer counts. A feasible count vector survives even with the forced layers. Its entries are recorded and verified directly. Summing erased the compatibility conditions between different placements of the same letters. Resume with the [128 original constraints](../observation/emergent-observability/experiments/seven.py), preserving that information. An earlier solver experiment on smaller powers timed out at four and five. The divisibility proof now covers both.

**CO8 and RA1–RA6.** The mixed-difference bound handles a positive memory gap. It gives no control over the kernel examples because their output memory is zero. For the noisy cube, allowing shared inputs seemed to threaten the 13-color lower bound. Exact conditional moments prevent any edge from flipping two output bits. Orthogonality then proves the influence formula and settles the speed question for every integer speed and final level. The contrast test for singles and pairs then gave a positive error gap uniform in dimension. Exhausting three bits to two at correlation 1/2 exposed overlapping majority maps. They beat the parity construction at every speed. The optimal gap across dimensions is open.

**Replay.** Run `.venv/bin/python -B research/track.py --check all` from the repository root. Inputs are fixed. This covers the survey, the rational grids, the count relaxation and the overlapping quotient examples. These are local checks by the authoring agent. Independent review remains outstanding.

## 12 December 2026 · Seven copies and an unbounded family

**CO6 closed.** The missing seven-copy indicator exists. A CP-SAT search used independent rotations on blocks of lengths four and three, reducing the 2,187 variables to 264. A single seven-cycle would contradict the possible constant words. The [saved table](../observation/emergent-observability/experiments/seven.txt) passed all 128 product constraints and direct evaluation of every original transition row. The default check does not need the solver. An optional run with OR-Tools 9.15.6755 reproduced the table. The six formerly open cases on the denominator-21 grid all have threshold seven.

**CO10–CO11.** For kernel $(2,5,-7)$ the forced layers alone carry too much probability at powers eight and nine. At ten they leave two candidates. Several cyclic block searches either excluded their own symmetry or reached a time limit. No unrestricted conclusion follows. Preserve all placements of each letter when searching. The next three-state experiment should use the lower bound to eliminate patterns before imposing symmetry.

**CO12–CO13.** Changing the input alphabet made the worst-case question tractable. Fair and biased flips give both a readout and a modular lower bound. Splitting one fair symbol permits a reversible realization via a signed row. Making the signed perturbation vanish at both endpoint parameters preserves the obstruction. This settles unboundedness even at fixed spectrum and with all entries bounded below. The exact probability criterion uses [the established partition-polynomial theorem](https://sites.cos.unt.edu/~mauldin/papers/no137.pdf#page=5). The new arguments still need independent review.

**Priority.** CO14 asks whether *persistent* readouts can arrive arbitrarily late at fixed dimension. The new chains cannot help directly because every nonconstant readout has zero memory. CO7 tests a specific rank-three alternative. CO11 and CO15 concern the smallest dimensions for the zero-memory phenomenon and remain available independently.

**Replay.** Run `.venv/bin/python -B research/track.py --check all`. For a fresh search add `--search` to `observation/emergent-observability/experiments/seven.py` in an environment with OR-Tools. The solver is optional. No search result is trusted without direct arithmetic.

## 12 December 2026 · Persistent observations

**CO7 and CO16.** The eigenvalue collision at weights one and two does not produce a binary readout. Passing to an additive eigenvalue equation allows rational approximation while retaining a specified indicator. A root of unity of order $2^{1+v_2(a-b)}$ separates the two centered lines, even for two odd weights. Reduction modulo two promotes the resulting reflection to an exact letter symmetry. Its commutator with the additive operator forces rotations. This closes the persistent problem on all strictly positive symmetric three-state chains. The implementation accepts rational inputs. The singular zero-memory problem remains open in general.

**Failed approach to CO14.** On two signed pairs, giving the two local signs different decay rates and reading the first sign of the second type does not work. Selecting a position tests the other tags, which also evolve. The same defect affects a six-state variant. We withdrew those candidate constructions. In the successful design every chosen tensor factor is a local character. A tensor product automatically vanishes on the wrong tag pattern.

**CO14 and CO17.** The [eight-state construction](../observation/emergent-observability/eight.md) turns the question into finding a sum attainable for every tag pattern. Averaging squared coefficients at every tag bias forces this condition even for functions that ignore some coordinates in some terms. The prescribed observable has gap $67^{-m}q^{m\bmod2}$. Nonintegral costs then give thresholds $5t-1$ while keeping the spectral lines separated. These are written proofs with local arithmetic checks, pending independent review.

**Priority.** CO18 asks for the least possible dimension in the symmetric invertible setting. The current interval is four through eight. CO19 asks how large the onset gap can be under a fixed mixing bound. This is a quantitative follow-up to CO8. Both questions concern nonzero memory. The original zero-memory dimension question remains under CO15.

**Replay.** `.venv/bin/python -B research/track.py --check all` includes the two new test files. Direct tensor tests include every starting word for the first five constructed powers. Enumeration of small tag costs and of partitions through two copies only tests finite instances.

## 12 December 2026 · Smaller alphabets and larger gaps

**CO18, CO20–CO22.** We tested which features of the eight-state example have to change to reduce the dimension. A line with constant conditional mean on every group forces the denominator of that mean to divide every group size. The few possible partitions below eight cannot support the construction without an earlier one-copy bit. The unrestricted minimum is still between four and eight. On four states, examine indicators with nonconstant line sums. When eigenvectors are rational, search for actual coincidences of spectral products before attempting partitions. The restriction to a single count vector is now excluded.

**CO19, CO23–CO24.** We tuned the eight-state eigenvalues by keeping the prime tests for the counts while letting the eigenvalues approach a common scale. At cap 1/2 and threshold 100 the example retains over 99.6% of the full-degree upper bound, which itself is just $2^{-100}$. The tuning does not maintain uniform spectral separation. For reordering-invariant readouts the degree deficit transfers to a two-letter restriction. The prime argument is elementary. The stronger asymptotic estimate in the note uses a preprint. A general obstruction must address order-sensitive functions with sublinear degree.

**Reproduction.** Run `.venv/bin/python -B research/track.py --check all`. New finite checks cover 529 integral frames, all 576 Latin squares of order four, exact tensor evaluations of tuned chains through four copies, and symmetric degree tables. These computations exercise the arguments. The new proofs await independent mathematical review.

## 12 December 2026 · Second MSC survey

**Scope.** Added [four directions](../sources/missing-fields/second/README.md)
after revisiting the PDF. The first survey remains a record of the initial
seven. CO18 stays active. For an independent project, start with BR3.

**BR1–BR3.** The first signed-polynomial construction gave arbitrary gaps
between two lengths. An exact search then produced lengths 2, 3 and 5 at
degree 2048. Using the normalized quadratic coefficient to encode the order
of admissible cuts gave arbitrary multisets, including multiplicities.
The support cost remains open. Review the right-factor argument and the
interval signs independently before making a priority claim.

**RG, XB and CT.** Connected experimental design gave a conjecture that
failed only after the search reached seven vertices. Keep that witness for
future attempts to amplify the gap. The binary reconfiguration problem has
a common optimal path for every mixture of arities. Try the ternary version
next. Marginal game recovery becomes a condition on equal-sum families.
The nine-player example rules out using only pairs of disjoint collisions.

**Replay.** `.venv/bin/python -B research/track.py --check BR` includes the
shared checks for all four tracks. These use exact polynomial arithmetic,
integer ranks and finite enumeration. The printed barrier decimals are
rounded after optimization.

## 12 December 2026 · Cost and separation, work started

BR3 studies the least support for a prescribed number of two-stage
histories. The independent review covers BR1, BR2 and the exclusion of
unexpected polynomial cuts. In parallel RG3 tests whether products of
the seven-vertex device witness amplify under graph attachment. Both
tracks will retain exact checks alongside their general arguments.

## 12 December 2026 · Two open questions resolved

**BR3, BR7.** Right degrees restricted to powers of two force exponential
growth. Switching to arbitrary divisors and putting the positivity
thresholds on opposite sides of the cut gives a sharp logarithmic
asymptotic. [The degree proof](../sources/missing-fields/second/cost.md)
also compares with the minimum allowed by the divisor count and gives
explicit bounds for one million histories. Independent review checked
BR1, BR2, both sign thresholds, the Laurent obstruction for the initial
odd construction and the leading divisor estimates. The extension to all
integers, the explicit perturbation bounds and the finer comparison with
the arithmetic minimum are subsequent deductions.

**BR5.** A quadratic close enough to the identity can be added at either
end with no new histories. At equal probability of one or two children
this fails in a degree-90 example. [BR6](../sources/missing-fields/second/extension.md)
asks how much the third generation can improve the cost of multiplicity.
BR4 retains the sharper comparison question for two generations.

**RG3.** The parallel graph investigation resolved the shared-variable
problem by using disjoint copies with external hubs. A first independent
set bound already gave an unbounded gap. Controlling unmatched vertices
exposed at each root then gave exact thresholds on two families and a
linear gap at maximum degree three. [RG4](../sources/missing-fields/second/graph_growth.md)
asks for a universal ratio bound. The two-hub examples approach two.

**Reproduction.** Run `.venv/bin/python -B research/track.py --check all`.
The new checks recover small polynomial cuts from coefficients, verify
the million-history divisor counts and enumerate all 232 local matchings
at each of two graph roots. The asymptotic claims and graph family
arguments are written proofs. The checks do not establish priority.

## 12 December 2026 · Fixed lengths and ratios, work started

BR6 tests whether the extra interior cuts at length three improve the
leading degree cost. The approach combines the lattice of complex right
factors with the classification of polynomial collisions. Independent
review covers the earlier cost argument and the new counting step.
In parallel, RG4 looks for pieces attached by several vertices that can
keep the pair threshold bounded under repetition.

## 12 December 2026 · Fixed lengths, extra cost and the degree threshold

**BR6.** [The fixed-length argument](../sources/missing-fields/second/fixed_length.md)
covers every fixed length at least two, with a uniform extension to
subpolynomial lengths in the logarithm of the history count. Independent
review checked the earlier degree and compulsory-generation arguments,
the obstruction from exchanging coprime blocks and the counting step for
arbitrary fixed length. The power case requires checking the position
of the block inside the original chain. Looking only at the extremes
would leave a gap.

**BR4.** The independent review led to the [matching lower
bound](../sources/missing-fields/second/surcharge.md) for the extra
degree over the minimum allowed by divisor counting. It uses the same
exchange obstruction, applied to two nested cuts and a large family of
independently varying primes. The next problem BR8 concerns lengths
growing as the square root of the logarithm of the count. Composing
two-stage examples could accidentally introduce additional histories.

**RG4–RG6.** The parallel graph work found a five-vertex piece with two
terminals. One auxiliary matching handles all requested matchings.
[Two hubs](../sources/missing-fields/second/ratio.md) yield an exact
unbounded ratio at bounded diameter. Moving to a chain of pairs replaced
the high-degree hubs. A product of determinants and single-layer differences
gives the lower bound. Interpolation between fixed layers gives the exact
threshold. [The degree-three obstruction](../sources/missing-fields/second/layers.md)
uses disjoint sets with matching boundaries. The unresolved ratio question
RG7 now concerns nonplanar graphs of maximum degree three.

**Reproduction.** Run `.venv/bin/python -B research/track.py --check all`.
BR4 and BR6 share the algebra and counting checks. RG4 checks the local
interpolation corners and matchings for the first two graphs. RG5 checks
rank and invisible products through five layers. RG6 tests the boundary
construction on small graphs. These finite tests supplement the written
arguments. This round does not establish publication priority.

## 12 December 2026 · Broad search

Compare unrelated questions before choosing the next project. The
candidates include participation schedules, stability under rearranging
a periodic drive, joint power traces of a rotation and the dependence
of time reversal on the sampling clock. The clock question has both
a candidate classification and a mechanism for sharing information
among several observers. Develop and test that construction first.

## 12 December 2026 · Three clocks and one random angle

**Search decisions.** The periodic oscillator problem already has drives
with a stability difference despite matching all local counts up to any
fixed order. No new invariant for that comparison emerged in this pass.
A second avenue tried to compress the binary weights of CT2. [CT3](../sources/missing-fields/second/coalitions.md)
shows exactly why adding many small weights cannot work. We kept this
negative result and moved the main effort to the time and rotation
questions. No extension of the most recent graph or branching bounds
was needed.

**BS1–BS4.** Instead of varying the sensor word as in the two-step
reset example, vary only the sampling interval of one fixed bit.
The first useful step was grouping the sampled exponentials. That
restricts all blind periods and gives a state lower bound after
separating the dimensions used by successive readings. The construction
uses rotations linked by the sign operator. One even transfer when
the number of periods is even ensures that reversing the whole traversal
changes its sign. [Clocks as shares](../time/blind-sampling/sharing.md)
uses commensurable periods. The independent-frequency lower bound has
a different hypothesis.

**BS6–BS8.** The [rotation branch](../time/blind-sampling/rotation.md)
uses a fixed Fourier frequency per coalition and the gcd of its powers.
Giving all powers a large common linear term with different offsets
delays every low-order moment at once. This also supplies a single
list of integers that works for any clock access rule. The finite
optimum 240 refers to the specific density and degree in BS8.

**Checks and limitations.** Run `.venv/bin/python -B research/track.py --check BS`
for the two new scripts. A 190-digit matrix exponential caught a decimal
error in the draft damping exponent, corrected to −312.37. The small
contrast motivates BS5. Other tests include the 166 nonconstant
monotone rules on four observers, exact frequency searches and 1,183
binary participation schedules. All 17 scripts in the research register
passed. The proofs for this round have not had independent review.
Searches of nearby literature were selective and do not establish priority.

## 12 December 2026 · Stronger signal and random waits, work started

BS5 is testing shorter accessible windows and the effect of a common
minimum jump rate. A separate direction compares random clocks when
their waiting times are discarded. We will test whether a universal
rule for detecting time direction can be read from their Laplace transforms.

## 12 December 2026 · Random waits and a shorter contrast experiment

**BS5 and BS9.** The initial common damping bound and window of span
24 left a tiny signal. Varying the rotation planes within the sign
eigenspaces and using the shortest pooled span gave a [generator with
integer entries up to scale](../time/blind-sampling/contrast.md).
The rate-floor exponent is sharp. The coefficient is not optimized,
so BS5 stays open.

**BS10–BS12.** Changed the protocol to independent waits with the
timestamps discarded. The hidden transition is a matrix function.
The [comparison proof](../time/blind-sampling/random-waits.md) realizes
a separated pair of complex frequencies on hidden cycles and marks
only two states. The first approach to the gamma threshold also used
two extra marked states. Rotating or scaling a resonant plane inside
one directed cycle removes that overhead and gives the [exact minimum
dimension](../time/blind-sampling/gamma.md).

**BS13–BS15.** A divided difference controls all mixing distributions
over a bounded interval of rates. A [fourteen-state example](../time/blind-sampling/mixture.md)
uses a repeated Fourier mode and a zero of the derivative of the
mixture transform. Both constituent clocks reveal the arrow. The
mixed clock gives exactly the same hidden transition as a baseline
with reversible binary output. BS15 asks whether fewer states suffice.
The bounds are seven through fourteen.

**Reproduction and limits.** Run `.venv/bin/python -B research/track.py --check BS`.
Integer checks verify the contrast example. High-precision matrix
evaluations exercise the continuous-time arguments, with the general
identities established in the notes. These drafts have not had
independent review, and the literature checks do not establish priority.

## 12 December 2026 · Search beyond random clocks

**Scope.** XB3 takes the unexplained sequence of worst distances in XB1.
Test whether its binary digits obey an exact substitution rule and whether
the same structure controls other arities. Alternatives considered include
the state cost in BS15 and the additive cost in CT2. CO18 stays open.

**Extension.** XB4 asks whether the barrier heights are algebraically
independent even together with the densities. Encode the area under
the binary digit map by an ordered double sum and seek a linear
Mahler system at one half.

**Continuing across mixtures.** XB5 tests the competing effects of
the continuous quadratic term and the jumps in the digit map. A
reflection comparison on each binary interval may decide the full
set of worst distances, including ties.

**XB3.** The [four-input count](../sources/missing-fields/second/thue_morse.md)
becomes an integral of binary digits read in base four. The stationary
equation pairs digits without carries. The first worst step is exactly
the rounded multiple of half the Thue–Morse constant, with a shifted
digit rule for four-input probabilities 1, 1/3, 1/7, 1/15 and so on.

**XB4.** Encoding the area by ordered pairs gives two series for each
test. Subtracting a quadratic expression decouples their recursions.
The [proof](../sources/missing-fields/second/independence.md) compares
leading terms of rational functions and uses Nishioka's theorem for
specialization at one half. This proves joint algebraic independence
for every finite collection from the stated family.

**XB5.** A [reflection comparison](../sources/missing-fields/second/switches.md)
finds the limiting peaks. I first expected a grid containing the
reflection center to see both peaks. With 8192 entries, 43 of 44
reachable switches through depth seven give only the central peak.
Comparing with a single neighbor supplies the exact resolution
criterion. The rational example at probability 10/11 and the tie at
4/7 illustrate two dense sets. XB6 asks whether the independent family
can also be made dense. XB2 still concerns a different alphabet.

**Reproduction.** Run `.venv/bin/python -B research/track.py --check XB`.
Checks include the finite profile through dimension 16, series
coefficients through degree 200, and switches through depth seven.
The proof drafts have not received independent review. The source
search verified the transcendence theorem and does not establish priority.

## 13 December 2026 · The timing of memory

**Scope.** Survey the complexity projects. TM1 takes the earlier
one-bit promise separation as a starting point. Test the extremal gap
and the possibility of prescribing which time intervals must have high
memory. Compare deterministic and randomized machines on the same task.

**Extension.** TM2 tracks bounded error via affinity through fresh
inputs. TM3 asks whether the prefix guesses in that construction can
be made with fresh coins and no free replay. Test by looking at convex
hulls of possible state distributions for a single block.

**TM1.** The [timing theorem](../complexity/complexity-field-test/promise/timing.md)
uses arbitrary allowed supports of inner products. A single flag
reserves one state and makes the isolated cut costs identical whenever
there is no mandatory block. The earlier three-symbol example
separates separately optimized messages from compatible updates.
Two agreeing blocks give a linear gap in bits. The initial solver
model of all binary layers was slow. Folding unconstrained layers
into finite lookup tables gives a direct check of the two caps.

**TM2 and TM3.** [Public coins](../complexity/complexity-field-test/promise/fractional.md)
give fractional hitting sets for state counts, up to constants. My
first prefix-guess argument needed the guessed bits again when the
second input arrived. Charging for their retention led to the
[private-coin theorem](../complexity/complexity-field-test/promise/private.md).
The proof uses convex separation, then independently restarted trials
with two extra states. The inner-product application uses Forster's
sign-rank lower bound. The table application needs only linear algebra.
TM4 asks about the remaining additive log gap in public seed length.

**Reproduction.** Run `.venv/bin/python -B research/track.py --check TM`.
All 21 register scripts passed. These are checks of examples. The new
drafts have no independent review or claim of historical priority.
The [reading guide](../complexity/README.md) surveys the existing
projects without rechecking every older proof.

## 13 December 2026 · The cost of minimal memory

**Scope.** RU1 takes the extra-bit question in the complexity guide.
Use total binary streams, public position, and general Boolean gates.
Separate worst update cost from total work, and distinguish retaining
irrelevant history from a redundant encoding of just the residual.

**Split.** RU1 delays a permutation by keeping the command that
selected it. RU2 runs the opposite experiment. Compute a property
of the current state *before* the command and keep a deterministic
cache, with no extra distinctions between histories. RU3 asks how
long an implementation of RU1 must keep the extra distinction.

**RU4.** Can the cache example reach the largest possible saving
when the extra wires never distinguish equivalent histories?
Try a general sorted dictionary for the possible physical names,
then compare with a permutation acting inside small blocks.

**RU5.** A suffix can contain a witness to a hard bit. Test whether
mandatory merging before a witness arrives computes that bit from
state equality. This approach needs a hardness assumption but uses
short streams.

**RU1 and RU2.** A single hard permutation costs nothing between
freely named layers. Compare alternative paths through the same
short window instead. Two flips constrain the freedom to permute
squares in [RU1](../complexity/update-cost/delay.md). One cycle
leaves only a choice of origin in [RU2](../complexity/update-cost/cache.md).
The first machine postpones its work, while the second prepares
the answer ahead of time without refining the residual partition.
The three-gate schedules use external reversible synthesis results.
The unrestricted examples are long and nonuniform.

**RU3 and RU4.** For the delay family each merger reveals a permutation
entry, up to a twofold multiplicity. The [retention proof](../complexity/update-cost/retention.md)
counts gate programs by tracking live sources, including large
intermediate layers. The [general compiler](../complexity/update-cost/removal.md)
uses rank and select on primary names plus a second dictionary for
the extra ones. Block permutations and a restricted delayed
permutation separately attain the two terms in the upper bound.

**RU5.** Instead of trying to place a large table in a short
program, let the suffix supply a certificate. Comparing the smaller
machine's states reveals the certified bit. The [reduction](../complexity/update-cost/witness.md)
is unconditional. The short-stream superpolynomial or exponential
gap requires a corresponding nonuniform circuit assumption. The
construction reserves one data position for storing the test mode
during verification. The initial test for the two compared rows
omitted the common data-mask part of one row. Restoring that part
makes the full-row comparison agree for all 24 two-bit permutations.

**Reproduction.** Run `.venv/bin/python -B research/track.py --check RU`.
The checks cover small examples, partial matches, dictionary access
and explicit counting bounds. They do not certify any particular
large permutation as hard. No independent review or priority claim.

## 13 December 2026 · What short streams would imply

**Scope.** RU6 asks for the circuit consequences of a short-stream
gap. Try a compiler based on counting first representatives and a
reverse construction that saturates a layer using one global count
instead of certificates for both answers.

**Branches.** RU7 looks at fractional slack in the state count using
balanced hashing. RU8 prices probes to a fixed read-only table,
including a charge for precomputed information about the table.
Keep results in the probe model separate from ordinary gates.

**RU9.** The transcript bound in RU8 works for every adaptive probe
strategy. Try to sharpen it to the exact maximum on the uniform
table distribution via the order in which rows are searched.

**RU6.** The [equivalence](../complexity/update-cost/short.md)
uses one global count as nonuniform advice to turn an arbitrary
existence predicate into a forced merge. A second single-cut test
uses coordinate readouts to recover the inverse of a numbering.
In the reverse direction, decide reachability and equivalence by
satisfiability queries, mark least representatives and extend them
to a half-sized set by a hardwired cutoff. Only the numbering step
then needs a separate hypothesis. A superpolynomial short-stream
gap implies PP lacks polynomial-size circuits. The basic gate gap
remains open without assumptions. RU10 tracks the numbering question.

**RU7.** With an inverse-polynomial fraction of the names free,
[hashing](../complexity/update-cost/slack.md) and small-bucket
enumeration suffice under the SAT hypothesis. Conversely the
reduction from SAT survives exponentially many vacant names by
replicating each tested pair and selecting a common list of replicas.
The bounds do not meet.

**RU8–RU9.** Changed the charged resource to probes of a fixed
read-only table. [One tick of slack](../complexity/update-cost/probes.md)
permits waiting until the input supplies a column. The lower bound
charges advice about the table and simulates two prefixes for each
row. [Exact success probabilities](../complexity/update-cost/search.md)
also give advice bounds for the different problem of recovering the
whole vector. Transferring that upper bound to a single requested row
would need a new argument. RU11 concerns this remaining distinction.

**Reproduction.** Run `.venv/bin/python -B research/track.py --check RU`.
All 23 register checks passed. The finite tests include 768 verifier
and replication settings, all 70 half-sized sets on three bits, every
one-bit address table and stream, and the optimum over adaptive probe
decisions in 250 small settings. The proofs remain drafts without
independent review. No priority claim.

## 13 December 2026 · How much can one probe buy?

**Scope.** RU11 takes the advice threshold of the single-tick
stream. Compare a row-by-row prediction strategy to the actual
joint success limit under local query caps. Keep RU10 separate
unless the same argument applies to exact numbering.

**Split.** RU12 bounds the probability of getting every hidden bit
right with separate budgets, allowing arbitrary cross-row probes.
RU13 compares it with the pooled budget of RU9. Both will measure
the improvement over pure guessing on a logarithmic scale.

**RU10 side experiment.** Test exact numbering under membership
access with short existential and universal queries, and separate
that restricted form of the question from input circuits that can
be inspected. Compare with exact threshold and parity lower bounds.

**RU11.** Comparing the two command paths suggested assigning
different lists to them and storing the answer with a common
offset. The final probe supplies enough evidence to undo that
offset. The [advice bound](../complexity/update-cost/advice.md)
gives the peak up to constants for every advice deficit. In the
sparse range the leading saving is sharp for growing peak budgets.
At a single probe per tick the worst-case covering loss remains
unsettled (RU15).

**RU12–RU13.** Using the pooled optimum as a bound would lose the
leading constant. In the [separate-tree proof](../complexity/update-cost/local.md)
a naive transcript needs the identity of all rows involved. By
running the trees in either order, early discoveries allow dropping
some of these labels. Independent replacement positions justify
the replay even when the omitted indices are unknown. The
[pooled proof](../complexity/update-cost/pooled.md) changes the
distribution of search ranks up to the first overshoot. RU16 asks
whether separate cross-row queries ever help strictly at finite size.

**RU14.** The [membership-only result](../complexity/update-cost/oracle-numbering.md)
uses Rossman's parity formula lower bound. OR over advice and check
the two naming circuits together. The first accepting padding
recovers exact weight even with a gap. For the upper bound, random
shifts make small buckets addressable in both directions, unlike
an arbitrary hash with unknown preimages. This does not settle RU10
for inspectable circuits. It gives a restriction on approaches to it.

**Reproduction.** Run `.venv/bin/python -B research/track.py --check RU`.
All 24 registered checks passed. Finite tests include exhaustive
adaptive trees on two rows of three cells, record replay, an exact
root bracket and all 70 balanced eight-entry tables. These are
drafts without independent review or a priority claim.

## 13 December 2026 · Reconstructing the previous state

**Scope taken, ER1.** Start with total finite streams. Charge the
alphabet needed to restore a state given its successor and the current
letter. Look for exact memory requirements, schedules for many copies,
and small tasks where the output tells us very little about this cost.

**Additional scope, ER10.** Try a correction depending on the
accumulated information in the answer sheets. Target logarithmic
overhead for reversible registers under a positive variance condition.

**Handoff, ER1–ER6 and ER10.** [The new branch](../complexity/erasure/README.md)
charges the maximum number of reachable predecessors given the
successor and the letter. With total inputs, public time and free
transition tables, one recurrence solves every exact cut. Its
unrounded version gives an entropy formula and all rate constraints
for simultaneous copies. The guessed single-copy sufficiency of
the interval bounds fails. With three ordinary states the required
width can grow linearly while the bounds stay below four. For
binary inputs and one final bit, two and three ordinary states
have sharp Fibonacci and tribonacci recurrences. Four can force
retention of the first n minus one bits.

**Allowing error.** Charge all persistent state, including the
private seed. Each fixed request must be accurate, with no guarantee
for selecting a request after seeing the state. A channel capacity
minimized over allowable answer distributions gives the leading
rate for the latest-letter task. Sampling independent answers in
the existence proof leaves a large fluctuation reserve. For one
bit, sampling errors without replacement and packing slots by error
count gives logarithmic overhead. A volume bound forces that order.
ER10 also gets logarithmic overhead with feedback for reversible
tables admitting an optimum with positive row variances. It needs
an extra state coordinate because the probability of a sheet now
depends on the accumulated cost.

**Next decision.** ER7 asks for the exact logarithmic correction,
ER8 for removing the variance condition, and ER9 for a sharp finite
Boolean extremum. These are proof drafts without independent review.
The notes link related automata and information theory results.
Priority is unestablished. Logical erasure alone gives no physical
cost law.

**Reproduction.** All 25 checks in
`.venv/bin/python -B research/track.py --check all` passed.
Use `--check ER` for the new branch. This includes direct transition
search on every three-bit truth table under 16 schedules, all
four-bit tables for the small-width extrema, integer slot bounds,
and exact marginal checks on 256 sequences of feedback rows.

## 13 December 2026 · Do some questions defeat feedback?

**Scope taken, ER8.** Test whether a row with constant information
density forces more than logarithmic overhead for a reversible
register. Try changing the allocation of destination states as a
function of the accumulated cost.

**Additional scope, ER11.** Extend the volume lower bound to
several possible questions. Account for the machine adaptively
selecting answer sheets when its paths are read in reverse.

**Additional scope, ER13.** Analyze the three-letter equality
problem when the backward count can use two different optimal
sheet sizes. Separate a limitation of this proof from an actual
width upper bound.

**Handoff, ER8.** [The general upper bound](../complexity/erasure/flat.md)
is now logarithmic above the leading term for every fixed finite
question table, positive error allowance and reversible updates.
The argument keeps the initial randomness in memory and allows
arbitrary transition tables. The deadline argument alone cannot
tilt a constant likelihood ratio. We occasionally draw outside
that row's support and coordinate which draws use cheap existing
slots by a cyclic phase. The number of such events is recoverable
backwards. Reserving more slots as this count grows makes it
possible to stop feedback before the deadline. This does not
tighten the bound for arbitrary erasure schedules.

**Handoff, ER11 and ER13.** A [common distribution of tilted scores](../complexity/erasure/volume.md)
at the maximizing answer sheets forces at least half a logarithm
of extra memory up to a constant. The six-letter equality example
satisfies the condition. For [three letters](../complexity/erasure/three.md)
at the same quarter error, two maximizing sizes have opposite
mean scores. Choosing adaptively between them saturates the elementary
bound on an unconstrained backwards tree. This defeats a direct
generalization of the count. It gives no construction of a machine
with constant overhead. ER12 is the general lower-bound question
and ER14 is this specific test case.

**Reproduction.** All 25 registered checks passed with
`.venv/bin/python -B research/track.py --check all`. The ER checks
include rational tests of the phase and inverse rules on synthetic
rows, 4096 event histories, all 64 six-letter sheets, and direct
versus tilted counts on finite trees. These tests check parts of
the arguments. They are no substitute for independent proof review.
No literature priority claim.

## 13 December 2026 · Can opposing fluctuations cancel in a machine?

**Scope taken, ER14.** Test the three-letter example under joint
reversible updates and accuracy for every prefix. Look for
constraints that cannot be seen from a single terminal state.

**Split, ER15.** Keep all the prefix and reversibility requirements.
Allow a program drawn once from a distribution and available throughout
without storage charges. Try to realize an entire family of backward
trees by a recursion on probability vectors. Keep ER14 separate.

**Related scope, ER16 and ER17.** Seek a lower bound uniform in
the choice of centered score distributions. Test the resulting
criterion across the family of equality queries.

**Handoff, ER15–ER17.** The [classification for equality](../complexity/erasure/equality.md)
covers fixed finite alphabets and fixed errors strictly between zero
and one half, with a choice of program available free throughout.
Opposing drifts allow bounded excess. If all maximizing sheets have
zero drift, the excess has logarithmic order. At four letters that
happens at exactly one interior tolerance. The constants can grow
when approaching it. This concerns excess memory over a changing
linear term.

**Why the construction works.** A single backwards tree did not
establish simultaneous feasibility. The construction works with a
sorted distribution of slot masses and assigns the negative drift
to the upper quantile. Unconditional swaps of unequal slots can
miss their target masses. Use partial swaps, reducing the mass
moved in groups with large spans, and pay the summable accuracy
loss with one randomly placed exact read. In the other direction
the counting argument uses a potential stable under all centered
score laws in the finite family, including different variances.

**Still open, ER14.** The bounded-excess construction needs a
program choice available at every step. Its initial slot has
bounded entropy, which leaves the entropy of the program itself
uncontrolled. This does not settle whether an initial state alone
suffices at the same width. ER12 also remains open. No claim of
priority or independent proof review.

**Reproduction.** All 26 registered checks passed with
`.venv/bin/python -B research/track.py --check all`. Use
`--check ER` for this topic. The new checks exercise nine layers
on four finite examples with exact rational probabilities. The
first test parameters skipped partial swaps in two examples, so
the final examples require that branch. The three-letter quarter
error check uses a nearby rational tilt with accuracy slack. It
tests the finite routing, not the asymptotic optimal constant.
The four-letter root is enclosed using rational series bounds.
The discrete potential check is a numerical sample.

## 13 December 2026 · Where can randomness come from?

**Scope taken, ER18.** Keep the letter and question worst case and
test whether averaging over earlier independent uniform letters can
replace a free tape. Separate the earlier input, initial random state
and randomness supplied during the run. Keep pointwise ER14 open
unless the stronger guarantee is proved.

**Split, ER19.** Distinguish a single charged initial state of
bounded entropy from a completely deterministic start. Study
initializing a long block from the previous block's final state.

**Additional scope, ER20.** Find an exact small example of
deterministic reuse and derive a direct destination count to
certify its optimality.

**Additional scope, ER22.** Interpolate between the input source and
the fixed-word requirement. Charge for a random initial segment and
require accuracy on each subsequent fixed continuation. Test how
the granularity of attainable error probabilities affects storage.

**Handoff, ER18–ER20.** The [source construction](../complexity/erasure/source.md)
makes the current letter choose a cyclic shift. Averaging that
letter prepares the next distribution. We can replace the free
random tape at bounded overhead with one initial draw of bounded
entropy if the drifts oppose. Rounding every incoming mass separately
would break its group total. Round all but one on a common grid and
let one small entry absorb the difference. The distinct exceptional
masses contract. [A deterministic start](../complexity/erasure/bootstrap.md)
uses a shorter block to initialize the next and incurs at most
iterated logarithmic overhead. The proof bounds the largest atom
of the joint terminal state by its marginal, with exponent c/2
sufficient for recursion. [Seventeen states](../complexity/erasure/first.md)
give an exact small instance.

Only earlier letters are averaged, independently and uniformly.
The current letter, requested comparison and time are arbitrary.
ER21 asks whether deterministic initialization can have bounded
overhead. The source assumption is essential to these proofs.

**Handoff, ER22.** [A random prefix](../complexity/erasure/prefix.md)
of logarithmic length suffices to handle an arbitrary fixed continuation
within logarithmic excess at quarter error on three letters. Since
the available error probabilities are multiples of one over a power
of three, the same order is necessary. At a particular irrational
tolerance the precision bound applies to every number of equally
likely distinct initial states. This gives a logarithmic separation
from free random programs. It leaves the general private distribution
in ER14 open. ER23 asks for the optimal leading prefix length.

**Finite tests.** The new source checks use exact rational
arithmetic with a binary grid and fixed tilts. The first six-tick
example failed at 729 slots. With tilt 9 and grid parameter 32,
729 slots miss the target and 4374 meet it. These tests include
the failed configuration and a four-tick success. They test
routing and approximation of the initial distribution, with
the exact prefix carried separately. They are not width lower
bounds. The tests also cover all paths of the 17-state construction,
fractional prices for two to nine letters and precision inequalities
for 10000 seed sizes and 101 prefix lengths.

**Reproduction.** All 27 registered checks passed with
`.venv/bin/python -B research/track.py --check all`. Use
`--check ER` for this project. The arguments are drafts without
independent review. Priority is unestablished.

## 13 December 2026 · Arbitrary seed probabilities

**Scope taken, ER24 and ER25.** Retain the fixed-word guarantee and
let initial probabilities vary. Optimize the entropy argument over
alternative seed laws. Test how many of the resulting constraints
can hold simultaneously with bounded seed entropy. Keep the cost
of actual reversible transitions separate.

**Split, ER26.** Test the ability to predict the number of pair
sheets from final memory. Compare reverse paths with a fixed count,
even when the times at which a pair was used are adaptive.

**Additional scope, ER27.** Use the probability vectors of ER15 to
store an exact retrospective count with near-optimal width. Verify
reversibility and correctness of the count even on exceptional paths.

**Handoff, ER24 and ER25.** The [change of seed law](../complexity/erasure/reweight.md)
test works for arbitrary positive weights and any support size.
At error sqrt(5) minus two the number of possible initial states
must grow at least as the logarithm of the horizon divided by its
second logarithm to get within logarithmic excess.
That does not imply unbounded initial entropy. A [level construction](../complexity/erasure/balance.md)
rounds over seed weights and over time to meet the original
per-request error bounds with logarithmically many seeds of bounded
entropy. Even the full exponential sum in ER24 is bounded. The
relative sheets still expose every letter when the seed is known.
This identifies a failure of the test rather than a solution of
ER14. ER29 asks for the best support bound for the test itself.

**Handoff, ER26 and ER27.** A machine operating within a constant
of the optimum has to hide [half a logarithm of its sheet count](../complexity/erasure/hidden.md)
even given the final state and random program. The proof fixes the
count in a backwards walk, recovering a binomial concentration
bound despite adaptive choices. For shorter windows one must keep
the incoming state's log probability in the estimate. The theorem
about the whole count uses independent uniform letters. It applies
whether accuracy is required on every word or averaged over the past.

[An exact shutdown report](../complexity/erasure/audit.md) costs
that half logarithm up to a constant with a free random program,
and with a charged initial draw under a uniform past. A constant
width counter range around the mean on the square-root scale
would leave a nonvanishing exit risk. Giving the counter more
space farther from shutdown makes those risks summable. All
exceptional paths remain reversible with an exact report. The
deterministic uniform-past construction incurs an additional
iterated logarithm upper bound. ER28 asks about a report with
a tolerance interval. None of these free-tape or source results
settles the unrestricted private-seed pointwise question.

**Reproduction.** All 28 registered checks passed with
`.venv/bin/python -B research/track.py --check all`. The new
`audit` check covers exact reverse path sums, rounding over 15
seed levels at horizon 21717, reverse probabilities grouped by
terminal state and count, and all 243 words in a five-tick exit
and correction example. The examples check ingredients of the
proofs. Independent review and a priority assessment are outstanding.

## 13 December 2026 · Does the order of independent tasks matter?

**Scope taken, ER30 and ER31.** Compare the two orders of a binary
block and a three-letter block at quarter error, with public times
and a free random program. Test whether the second-order cost of
one task can be absorbed by the other. Separate a sharp last-bit
bound with free randomness from the private-seed question ER7.

**Additional scope, ER32.** Test the prediction from looking at
one prefix at a time on a schedule with a trit just before every
square-numbered bit. Compare it with putting all trits first.

**Additional scope, ER33.** Compare a lower bound counting
scales with few trits against several independent copies of
the two-block construction. Seek a criterion for sublogarithmic
excess across arbitrary schedules.

**Additional scope, ER35.** Test the sharp excess for schedules
that bring the trit count up to the square root of the next
milestone's bit count in a single batch.

**Results, ER30 and ER31.** [Two independent jobs](../complexity/erasure/order.md)
have a sharp order effect. For n bits and k trits, doing the
trits first saves a factor comparable to min(k+1, √n) in states.
The trit job can prepare a prescribed distribution over the
planned number of future binary errors. The two orders have the
same linear cost. This uses reversible updates given the letter,
a free random program and a guarantee at each fixed request.
The binary tolerance can be any fixed p strictly between zero
and one half. The trit tolerance is one quarter.

[Counting integer slots backwards](../complexity/erasure/quota.md)
avoids the polynomial loss of the earlier exit construction.
Bounding the total probability of a rounding failure alone
would leave room for errors at too many different times.
The last failed test has a simple cancellation. The first
failed test leaves the suffix uniform. Combining them controls
the sum of the individual excess error probabilities. This
attains the last-bit volume bound with free randomness.
The original private-seed question ER7 remains open.

**Results, ER32, ER33 and ER35.** The guess that a sufficient
supply of trits at every prefix removes the logarithmic cost
fails on [the square schedule](../complexity/erasure/squares.md).
A backwards score can escape at many geometric scales. Using
the cumulative trit count in the radius of the potential
accounts for very large early batches as well. Pairing this
lower bound with a disjoint allocation of trits to bit jobs
gives [a criterion for sublogarithmic excess](../complexity/erasure/scales.md)
on arbitrary schedules. With fixed lengths, batching up to
successive milestones realizes a cost of order the number of
batches up to additive constants. ER34 asks whether the remaining
double logarithm in the upper bound for trit counts growing as
the three-quarter power can be removed.

**Reproduction and review.** All 29 registered checks passed
with `.venv/bin/python -B research/track.py --check all`.
[The new check](../complexity/erasure/check_order.py) enumerates
error words for 337 starting groups and checks a nonuniform
handoff with 846 slots. A toy walk with integer control illustrates
the scheduling effect. Its probabilities are illustrative only.
The script also checks 127296 allocation cases and all 2048
milestone sets on twelve scales. Markdown links in the erasure
notes and the shell syntax of check.sh passed validation. The
asymptotic arguments are proof drafts. This round did not include
independent review or a literature priority check.

## 13 December 2026 · Can a single register absorb many fluctuations?

**Scope taken, ER34.** Test whether the excess for trit counts
growing as the three-quarter power can stay bounded. Look for a
construction that controls the spread of slot probabilities across
many scales and includes all exceptional paths in its width.

**Additional scope, ER36.** Try to pin down the transition within
constant factors for smooth trit counts. Compare the cost of a
small bias that pulls unusually heavy and light slots toward the
center against the obstruction from ER32.

**Additional scope, ER37.** A moving exponential moment may
remove the loss from summing inverse remaining times in each
epoch. Test whether this yields matching forms of the two scale
bounds for arbitrary schedules, allowing different constants
inside the exponential.

**Additional scope, ER39.** Use the true law of the score at
a prefix to bound the coefficient needed to keep excess bounded.
Check whether the smaller of the two inward trit drifts can
already force a one-sided obstruction.

**Results, ER34 and ER36.** The three-quarter power suffices.
For fixed bit tolerance and quarter error on trits, the
[transition scale](../complexity/erasure/envelope.md) is
$\sqrt{t\ln\ln t}$ up to constant factors on regular schedules.
The upper bound allows a free random program and charges peak
width over all its choices. It gives the error guarantee for
each fixed word, time and question. Lower bounds also hold when
retained randomness counts. No running time bound is claimed.

**Construction and failed estimates.** The old product of
registers paid separately at every stage. Freezing every slot
that left the usual range would charge each escape for too
many earlier ticks. [The new construction](../complexity/erasure/bridge.md)
changes the binary error probabilities on those slots. Balancing
the mean change in information cancels the linear cost in error.
A fixed moment estimate still lost a logarithm in summing the
quadratic costs. A moving threshold and slope bound the whole
sum. Only slots reaching a much farther wall are frozen, and
those stay in the register.

**Results, ER37 and ER39.** The excess on any public schedule is
bounded above and below by [sums over geometric scales](../complexity/erasure/envelope.md#a-scale-sum-for-arbitrary-schedules)
up to constants, including different constants in the exponent.
For the lower bound at a specified coefficient, an unconstrained
backwards walk might prepare for fluctuations in the harder
direction. [Comparing the true law with the reverse walk](../complexity/erasure/coefficient.md)
controls how often this can happen. At quarter error the
necessary coefficient is at least 21.640936365. ER38 asks if
every coefficient strictly above the formula in ER39 suffices.
The cost of a charged seed remains a separate issue.

**Verification.** All 30 registered checks passed with
`.venv/bin/python -B research/track.py --check all`. The
[new checks](../complexity/erasure/check_envelope.py) cover
16 exact permutation mixtures, 54 numerical moment comparisons,
31104 schedules including 52 budget splits and a rational
enclosure for the coefficient in ER39. The numerical test uses
the explicit slope-dependent inequality in (6). Its first
version incorrectly treated the implied constant in the final
inequality there as universal. The examples do not prove the
asymptotics. Independent review and a literature priority check
are outstanding.

## 13 December 2026 · A sharp threshold and a second look at computation

**Scope taken, ER38.** Try to attain the necessary coefficient
with a potential adapted to the variance of the bit score. Test
how the trit rank rule acts on the tails separately from the center.

**Independent direction, IS1.** Separate the message selecting
the next batch from later access to the first batch of answers.
Look for sharp worst-case costs with the same number of messages
and different memory available to the final decoder.

**Additional scope, IS2.** The finite solver agrees with a much
simpler formula when the controller receives one bit. Test whether
even a controller that can split parts and freely compress first
answers can improve on asking whole-part questions.

**Additional scope, ER40.** Test the endpoint by moving from
constant geometric spacing to slowly increasing spacing. Keep
the full distribution of the score at the start of each reverse
block in the entropy estimate.

**Independent direction, TM5.** Consider fresh private coins
and binary state on repetitions of an ordered comparison with
arbitrary arguments and a shared answer. Test whether every
gain in reliability forces a geometric sequence of transition
probabilities even with a public position and varying programs.

**ER38 and ER40.** The [sharp coefficient](../complexity/erasure/sharp.md)
for regular trit supply is the square root of twice the tilted
bit variance, divided by the weaker trit drift. A Gaussian
function of distance to the remaining drift budget preserves
the variance coefficient. A separate second-moment estimate
keeps both tails inside the range of the trit rank rule.
[Equality still forces divergence](../complexity/erasure/endpoint.md).
Constant geometric spacing lost the coefficient in the lower
bound. Slowly increasing the spacing and charging the avoidance
cost as a function of the starting score fixes this. ER41 asks
for the order of divergence. The upper bound assumes a free
random program and bounded discrepancy in the trit count.
These arguments do not price a private seed.

**IS1 and IS2.** In deterministic graph search we priced
[feedback separately from recall](../complexity/independent-set-search/feedback.md).
With one feedback bit [the entire tradeoff is exact](../complexity/independent-set-search/one-bit.md).
Counting just the total number of tests over both branches
missed the archive limit. In each branch only as many candidates
as there are saved labels can return the all-zero second code.
The construction uses whole-part tests first. IS3 asks about
delayed instructions.

**TM5.** With fresh private randomness, a two-state machine
[amplifies ordered comparisons](../complexity/complexity-field-test/promise/comparisons.md)
to error one third in order 2^N/N agreeing pairs. N counts
alphabet symbols and each argument is supplied in one step.
Counting only how far apart the states can move misses the
ordered restrictions at every threshold. The two successive
affine transitions force geometric growth from both ends of the
list. TM6 asks what changes with a third state.

**Verification.** All 33 registered checks passed using
`.venv/bin/python -B research/track.py --check all`.
The new checks cover 396 numerical bit and 20 trit comparisons,
516 exact finite tail comparisons, 32 exhaustive feedback
budgets through adaptive depth eight, 285 larger weight
assignments and 12220 exact ordered pairs. These checks exercise
steps in the arguments. The numerical Gaussian check uses a
third-order remainder scaled by the time step and the finite
tail example uses one tenth of the reference tail as the price.
Neither constant is asserted by the asymptotic proofs.
Local links were checked in 38 notes. The new proof drafts have
not had independent review or a literature priority assessment.

## 13 December 2026 · More than two states and the endpoint cost

**Scope taken, TM6 and ER41.** Test whether repeated comparison
still needs superpolynomial time with three states and fresh
private coins. Look for the amount of extra memory required at
the critical trit supply.

**Additional scope, TM7.** Compare the state count needed
for polynomial time with the costs for all fixed widths. Use
Steinberger’s theorem on product inputs for the lower bound,
checking the transition from private coins to its hypotheses.

**Additional scope, TM8.** Generalize from ordered pairs to
arbitrary total repeated functions. Test whether the number of
distinct residuals bounds private amplification even when all
transitions are stochastic.

**Additional scope, ER42.** Compare the upper and lower
bounds on perturbing the critical squared barrier by a multiple
of the next iterated logarithm. Test whether an integral of
the same local cost governs both sides.

**Additional scope, ER43.** Compare the cost integral with the
classical upper-class test for a simple random walk. Identify
the range of supply curves on which the equivalence holds.

**TM6–8, proof drafts.** Recording every entry of a stochastic
matrix separately wastes precision. For a given incoming law
route discrepancies along a maximum spanning tree of destination
states. Matching $w-1$ subtree sums to local tolerances suffices
to replace the effect of an entire prefix. Opposite legal streams
then reduce to distinguishing weakly biased coins. Applying
Steinberger’s product theorem gives $\ln(2r)\ge c_w D^{1/(w-1)^2}$
for deterministic one-word width $D$ and fixed private width $w$.
The streams can differ from word to word within one answer class.
The construction combines weak comparisons with alternating gates.
Four states suffice for $\exp(O(\sqrt N))$ pairs. Polynomial
time needs order $\log\log N$ bits. TM9 asks for the exponent
with three states.

**ER41–43, proof drafts.** Interval charges lose precision
near the threshold. A bounded backwards test charges each bit
once through conditional relative entropy. A Gaussian tail
integral in the other direction bounds the total steering cost.
A single exact correction no longer covers a divergent budget.
Rounding consecutive intervals with one shared offset bounds
the number of dedicated registers on every program. With free
random programs and regular schedules near the threshold,
the order of the excess when divergent is given by the same
integral as the classical fair-walk upper-class test. At the
critical coefficient it is $(\ln\ln n)^{3/2}$. Adding
$\alpha\ln\ln\ln t$ to $\ln\ln t$ under the square root moves
the threshold to $\alpha=3/2$, still divergent at equality.
ER44 asks for the leading constant.

**Reproduction.** `.venv/bin/python -B research/track.py --check all`
passed all 35 registered scripts.
`check_repetition.py` tested 1,662 exact replacements and 30
numerical amplification trees. `check_integral.py` checked
81 reverse moves, 4,803 generator comparisons, 48 numerical
steering cases and 3,125 exact correction schedules. These
checks exercise parts of the proofs. The asymptotic arguments
await independent review.

## 13 December 2026 · Experiments, states and recurrence

**Scope taken.** Pursue TM9 through convex mixtures of legal
inputs. Test ER43 on heterogeneous registers with two different
directions of correction. Independently check KFOL's game
packing for a reduction to noisy reconstruction. Work in fresh,
using the sibling's definitions as a fixed reference.

**ES1–4, proof drafts.** The KFOL sources were read at
`fab08ec` and the report at `addac68`. In the original family
an exact test of a mixed two-point law can detect a conjunction.
Monotonicity alone fails to imply group testing. A public
strict choice by a deciding player removes the low mixed laws
and leaves one fixed fallback plus the selected points. The
single-use recursion then restricts every experiment to an OR
or a constant. A change of measure against all single deletions
yields a strong converse at $d\ln d/D$ for $d$ bits and binary
noise divergence $D$. Sequential point tests attain it. This
settles the logarithmic factor for the unrestricted worst case
in KFOL programme question 5. The same order persists for a
fixed number of copies. ES7 asks about logarithmically many.
The reduction and the analysis live in fresh. No KFOL sources
or audit claims were changed.

**ES5–6 and ES9, proof drafts.** When a game and its point
address arrive separately, width $d+1$ has a detection ceiling
of $1/d$ forever if no false positives are allowed. Giving
one address a small false-positive probability permits linear
time at that width for fixed two-sided error. Conversely the
common mass of two incoming laws encodes a one-word random
access problem. An off-center cube inside the readout simplex
bounds the gain. The centered one-word geometry appears in
the cited random access codes paper. The common-mass argument
also bounds repetition of arbitrary word functions. ES8 asks
how fast one error can vanish while retaining linear time.

**TM10, proof draft.** For comparisons, mix earlier symbols
before applying the transition replacement lemma. Expanding
the growing hull by a unit ball gives a volume charge for each
new point outside its tolerance. This raises the exponent to
$2/(w^2-2)$ at fixed width. TM9 is still open even for three
states, where the exponent is now at least $2/7$.

**ER45–47, proof drafts.** Vector updates use permutations
of a product error law and count time in units of score
variance. At quarter error the drifts for three and five
letters favor different directions. A frequency where either
alone fails suffices for their alternating mixture. An initial
proof needed both cumulative drifts separately regular. For
ER47 the lower test runs twice before retaining contributions
from the weaker side. The upper proof follows active mass over
a window of bounded clock ratio to control the tail even when
one barrier is much larger. This removes the need for limiting
proportions. ER48 asks about irregular supply. The leading
constant question ER44 is separate and still open.

**Reproduction.** `.venv/bin/python -B research/track.py --check all`
passed all 39 registered scripts. New checks cover 2,136 games
with 114,147 laws before filtering, 6,144 likelihood products,
74,951 support tables, 10,752 address transitions, 84 mixture
replacements and 756 vector translations. The drift inequalities
use rational enclosures. The switching run is numerical and
covers 65,808 correction ticks. These are finite checks of written
proof drafts. Independent review and priority checks remain open.

## 13 December 2026 · Which running times survive composition?

**Scope taken.** Study deterministic exact algorithms using unit
questions. Test whether optimal mean costs for all priors and
the standalone worst case determine the cost of adaptive sequences
of calls. Allow the optimizer to interleave probes freely. Track
what information is lost by averaging and the price of recovering
it with higher penalties.

**DT1–5 and DT8.** For binary identification questions the
Kraft prior exposes each reduced depth vector. Enumerating
small Boolean tasks instead exposed a seven-input deadline
hidden by convex averaging. That example concerns input
deadlines. For full returned paths every two-answer problem
reduces to one worst-case count, so we moved to three answers.
The resulting example flips a single masked query. It preserves
all optimized means, a prescribed range of exponential costs
and the worst-case count, yet a loop costs $4(r-1)+D$ versus
$rD$. Here $D=m+2$ and $r=m$ gives the quadratic separation.
Keeping the masked reply equal to one on the slow branch is
important. Otherwise parity one could certify continuation
without the extra branch probe. The complete invariant for
fresh full-return calls is the set of minimal vectors of
output deadlines. The same test distinguishes an unbounded
additive cost over repeated uses.

**DT6–7.** A trit can hide a cheap way to exclude one outcome
from all single-valued worst-case tests. To keep the pointwise
time for full return unchanged even with all ordinary bits
readable, the flag on the ambiguous residue uses a second
word's parity. A single readable mask bit there would let
some inputs terminate early. With the first input closed
before the second opens, penalties on all sets of possible
answers recover the exact partial-tree description.

**DT9 and DT12.** Equal partial-tree descriptions fail under
interleaving. A one-bit preview chooses which address deserves
a short test in a second device. It saves $h-1$ unit queries
while changing no two-phase cost. The requests have at most
four replies and the external input is independent. If the
answer itself fixes all probe replies, simulating each probe
separately is already a complete test. DT10 asks about hidden
inputs in general. DT11 asks for the sharp binary version of
the exponential sensitivity bound. Related decision-tree
composition results are cited in the notes. These written
proofs await independent review and no priority is claimed.

**Checks.** `.venv/bin/python -B research/track.py --check all`
passed all 40 registered scripts. The new script covers 360
global searches allowing speculative probes, 121 Kraft priors,
the seven-input frontier, 16 masked minimax instances, 352
rational moment checks, 48 Boolean projection checks, 2,603
partial deadlines and nine exact weighted interleaving examples.
These are finite tests. DT12 has a direct simulation proof.

## 13 December 2026 · Online replacement and physical limits

**Scope taken, DT10.** Compare deterministic devices against
all finite clients that may interleave probes with independent
external data. Permit any correct certificate of a specified
relation. Test whether the necessary and sufficient condition
is an online simulation with an allowance on every prefix.
Look for a fixed finite experiment that forces a simulator
to commit to its answers. Separately check which physical
assumptions yield effective predictions and what MIP* implies
about resource bounds.

**Findings, DT10 and DT13–15.** The least initial credit in
[online simulation](../complexity/structural-complexity/online.md)
equals the largest extra cost over interleaved clients. One
finite client forces commitment by making a reply the address
of the next word. A stop option enforces the running budget.
[One Boolean output](../complexity/structural-complexity/boolean-test.md)
suffices with a polynomial-length promised auxiliary input.
[Independent replacements add](../complexity/structural-complexity/replacement-cost.md).
The trit and preview examples both attain their maximum possible
gap. All results here use exact deterministic query costs and
free local computation.

**Following the promise question, DT16–18.** Two unrestricted
parity blocks suffice for the trit example. At the third residue
the client computes AND. Each of its two evaluation orders
makes a different contingency affordable. This led to an
[exact conversion from search to a Boolean task](../complexity/structural-complexity/unrestricted.md).
The first completed block identifies a valid solution, since
the wrong block can be made wasted work. This removes the
external promise in general and even gives a fixed test per
source for zero overhead. The cost is length. Naming every
transcript separately may need exponentially many bits. DT16
remains open with the polynomial length requirement. Attempts
to reuse the same blocks at each round have to account for
the possibility of switching to an earlier alternative path.

**Physics side question.** [Sufficient hypotheses](../complexity/physical-computation.md)
for simulating report probabilities, the distinct problem of
reliable physical implementation, and why finite strategies in
MIP* = RE need not have a computable bound on their dimensions.
This is background and a conditional observation, with no
claim of a characterization of the universe.

**Verification.** The new [check](../complexity/structural-complexity/check_online.py)
compares the recursion with explicit credit search on 81 pairs,
checks 81 products, the trit clients for $n=2,\ldots,5$, the
preview for $h=2,\ldots,10$, 2,432 packet flips and 53,248
canonical evaluations. For DT18 the separate-tail construction
passed direct minimax on all 343 nonempty three-name assignments
to three labels. The routine check now uses their 45 symmetry
classes. These are checks of examples and proof ingredients.
The general proofs are drafts, with no claim of priority.

## 13 December 2026 · Short tests and private coins

**DT16 closed.** [Name a row and give a checksum](../complexity/structural-complexity/short-test.md)
instead of naming a transcript. One heavy independent tag per
visited entry fixes the route on every low-cost certificate.
The checksum then forces all fields on that route. This reduces
the intermediate search alphabet to twice the source row count.
Applying DT18 now gives a total Boolean test of polynomial length
in the explicit table and the chosen excess threshold.

**DT19–20.** [Randomized comparison](../complexity/structural-complexity/private-coins.md)
uses worst fixed-input expected probes with private coins and
zero error. The simulation must reproduce one distribution
over source inputs across every caller policy. Two policies
and terminal charges of opposite signs enforce this agreement.
Uniform deferred shares are essential in the weighted reduction,
since the deterministic zero-until-last trick could correlate
the input with the algorithm's coins. [Erasure devices](../complexity/structural-complexity/erasures.md)
can reverse their order over all computations. Neither an error
tolerance nor a bound on every realized run is assumed.

**DT21–23.** [Eight signs and a blank](../complexity/structural-complexity/unattained.md)
give a rational price of $1/8$ which no finite client pays.
The fast algorithm either has slack on continuations or can
mix in a guess with a restart. Conversely a rare demand for
the whole answer makes a cheap, biased first sign valuable.
The [general rate](../complexity/structural-complexity/rate.md)
is inverse in the source budget, sharp for this example.
Independent prices add. DT24 asks whether attainment, separately
from the value, can be decided from the device tables.

**Checks.** [Exhaustive finite checks](../complexity/structural-complexity/check_composition.py)
cover 41,268 patterns for a two-layer certificate, 16 pairs of
fee spaces, 442 stopping cutoffs, 64 adaptive continuation
tables and 405 first-address policies. The [exact rational
optimizer](../complexity/structural-complexity/expected_cost.py)
uses probability flows and optimal stopping. It recovers $1/8$
without inserting the proposed simulator, using the verified
permutation symmetry of the source. The general arguments
are proof drafts. No claim of priority or machine verification.

## 13 December 2026 · Attainment versus approximation

**DT24.** [A finite decision test](../complexity/structural-complexity/attainment.md)
replaces an arbitrary client's costs by two possible terminal
charges. Keeping the observation of the charge matters because
the algorithm can use it to select a verification tree.
Consistency is required at the end with every input still
possible from the probes. On branches absent from the hard
distribution the algorithm may restart. The game uses
unnormalized probabilities so that no division by a zero
probability is needed.

**DT25.** [Successive linear tests](../complexity/structural-complexity/attainment-size.md)
give a single-exponential upper bound on explicit tables.
A common denominator and a cyclic shift suffice to build
the policy list used for a positive witness. The number of
external probes can be bounded by a double exponential.
DT26 asks for lower bounds on the expected cost of attaining
clients, a different measure.

**Checks and scope.** The [decision code](../complexity/structural-complexity/attainment.py)
uses exact rational linear constraints with disjunctions.
It recovers attainment for six erasure pairs and an asymmetric
parity menu, and rejects attainment of the one-eighth price.
A trial implementation with repeated solver calls to locate
forced equalities was much slower on these examples. The code
keeps direct disjunctions. Larger exploratory runs stalled,
so the implementation is intended for small tables. These
are proof drafts without a priority or formal verification
claim.

## 13 December 2026 · Exact attainment can be expensive

**DT26.** [Four groups of sign probes](../complexity/structural-complexity/accessibility.md)
give an attainable price of one eighth with $O(n)$ rows and
questions. The key step is to change the distribution of
simulated source rows so that costly certificates become
cheaper to simulate. This saves a fixed amount when a
certificate-bearing question is chosen, while losing only
$O(1/F_n)$ elsewhere. A second algorithm supplies the first
reply from a fabricated row and restarts if needed. Mixing
these two strategies bounds the gain of every client, even
one with arbitrary external probes. A four-address search
client achieves the matching order over the full precision range.

**DT27.** [First-question rigidity](../complexity/structural-complexity/forced-law.md)
uses perturbations toward each possible error set to force the
column probabilities under every hard distribution. The resulting
certificate probability in a fabricated run pins the minimum
budget to an interval of width $35/8$. The law averages over
the external input and private coins. The result does not
force a particular implementation of the random choice.

**Checks and scope.** [The script](../complexity/structural-complexity/check_accessibility.py)
checks $n=4,5,8,12$. It solves for the column probabilities
and rules out alternatives, checks 10,760 conditional overlaps
and all 3,712 explicit rows, and evaluates both budget bounds.
An initial failing check used the wrong indices for sets
interleaved with their complements. The checker now uses
named sets directly. The proof is a draft. DT28 distinguishes
the question count from the bit length of a dense table.

## 13 December 2026 · Shared work and an independent check of ER9

**DT29–31.** Preserved [the question about intrinsic cost](../complexity/structural-complexity/intrinsic.md)
as a separate test. Start from all search relations on the vector
of signs. At full advantage even a hard external input must admit
a solution ignoring the entire vector. Without external data that
would give a constant solution. The fixed eight-sign example leaves
a more basic question open. Can any number of copies be useful
without external data? An exhaustive search can use covers by
subcubes. Up through four copies the continuation saving rules
out any improvement.

The [review](../complexity/REVIEW.md) also asks about dividing
a budget among independent replacements. [A joint task](../complexity/structural-complexity/shared-budget.md)
lets one certificate waive every discrepancy report. This gives a
linear versus quadratic budget separation on one fixed pair for
constant total deficit. DT26 gives another such separation at
exact attainment as the source varies. At sufficiently many
copies the common fixed part of the bill can be dropped entirely.
The output obligation still couples the copies. If each problem
must be solved separately, the direct sum in DT23 applies.

**ER9 and ER49–50.** Reviewed the backward recurrence, degree
bounds and affine certificate. An independent [forward program](../complexity/erasure/check_five.py)
recovered all ten initial values for each of four caps. The forward
front grew quickly, so I stopped the exploratory longer run. For
five states the original backward program scales better. The two
bounds at depth 100 agree on 17 decimal places. A [proof of strict
nonattainment](../complexity/erasure/five.md) explains why equality
across 52 successive lower-bound updates still gave a false plateau.
An initial checker used the fifth weight to bound the catch-up time.
The proof uses the gap between fourth and fifth, which corrected it.

**Assessment.** For understanding computation I would keep the
promised-stream experiment alongside device comparison. They give
different tests of what a local optimum omits. In the stream, good
summaries on different cuts may be incompatible. In DT29, demanding
separate solutions prevents useful sharing. The two changes go in
opposite directions. Treat a common theory as a question until it
predicts which direction the error goes. For publication the degree
boundary deserves its own review. This pass did not re-audit the
other projects or the Princeton archive.

**Replay.** Run `.venv/bin/python -B research/track.py --check DT30`
and `.venv/bin/python -B research/track.py --check ER49`. These are
local checks. The asymptotic proofs remain drafts.

## 13 December 2026 · The intrinsic comparison has a positive answer

**DT31.** A finite search through covers of subcubes looked like
the natural next step after ruling out four copies. Switched to
[an explicit construction](../complexity/structural-complexity/noisy-address.md)
using a string of noisy signs as an address. A rejection must
present a count tree. Random descent makes malformed data cheap
to handle without any promise on the input. A change of measure
bounds leakage from the records even when the replacement buys
advice adaptively. The optimum ratio tends to $9/8$, with strict
inequality on every nonconstant finite task. Repetition gives
linear growth of the additive advantage with a very small lower
constant. This leaves the smallest witness open.

**DT32–33.** [A single experiment](../complexity/structural-complexity/experiment-ratio.md)
now determines the ratio for all binary sources transitive within
each answer, against an erasure replacement. Coupling the shared
transcript mass gives the upper bound. To synthesize a matching
task, score a guess in proportion to expected work on either sign
and stop the series of experiments at a fixed probe budget. Biased
guide distributions approaching a constant recover the cheaper
conditional cost in the denominator. The optimum at three positions
is genuinely adaptive. Seven is the first reversal against the
two-position replacement.

**Limits.** The construction changes the surrounding task and
uses many copies of the same device for the records. All of them
are charged. This settles a ratio in a model of total search with
free local work. DT34 bounds the general answer by swapping two optimizations,
one over the prior on signs and the other over the hidden row laws.
The minimax proof supplies a single robust test for each fixed prior.
Equality without symmetry remains open. DT35 asks for a Boolean output. DT36 asks about the
number of devices and the best saving per copy. The ratio result
does not settle those questions.

**Replay.** Run `.venv/bin/python -B research/track.py --check DT33`.
The finite checks cover 24,592 small tree cases, binary advice
queries, the explicit budget inequalities, the optimizer through
twelve positions, 44 control devices and 972 score identities.
These checks are local. The asymptotic arguments remain proof drafts.

## 13 December 2026 · Two directions after the intrinsic comparison

**DT37.** A numerical search suggested a seven-row counterexample
to exchanging the two optimizations in DT34. Removing a row left
[a bit and two mutually exclusive indicators](../complexity/structural-complexity/prior-gap.md).
The prior-dependent value is $(\sqrt{137}-11)/2$, the simultaneous
value $(\sqrt{21}-1)/10$. The certificate checks every stopping
partition and marking with polynomial inequalities over the reals.
The exploration used HiGHS in a temporary directory. Only Z3 is
needed to replay the proof. DT41 asks whether correlations actually
increase the operational ratio. Independent hard signs cannot do so.

**DT38.** The [eight-position Boolean problem](../complexity/structural-complexity/boolean-barriers.md)
admits a sharper charge for second probes. All assignments where
one sign forces an answer can be handled by simulating those signs
at their nontriggering values. This rules out a reversal through
ten signs. A uniform Hamming layer forces enough discovery work
to rule it out for symmetric functions of all sizes.

**DT39–40.** The [two-location calculation](../complexity/structural-complexity/defect-search.md)
initially gave a negative result. At eight positions a good
literal costs $49/64$ while searching for a single defect, just
above the replacement's $3/4$. Keeping the word length variable
revealed the crossing at nine. A two-pass policy matches the
lower bound for one uniform defect. Coupling each good literal
to a designated defect controls arbitrary inputs, including many
defects. The extra cost of earlier missed defects fits in the saving
from having fewer good literals. This sharpens the initial
512 by 512 example to five groups of 48 with an exact gap of
$5/324$. This supplies a Boolean reversal without any promise.
The original DT35 remains open for other Boolean functions at
eight positions. Next compare overlapping groups and deeper
formulas with the disjoint two-level calculation.

**Replay.** Run `.venv/bin/python -B research/track.py --check DT`.
The new checks are `check_prior_gap.py` and `check_boolean_barriers.py`.
These local checks supplement the proof drafts. They do not
establish priority.

## 13 December 2026 · Budgets under composition and the cost of committing early

**Research aim.** Continue at least two distinct lines of inquiry.
The objective is an account of computational resources. Connections
to standard open problems are welcome consequences. In this round
one direction concerns the precision of timing descriptions and
the other concerns the right to come back to an earlier choice.

**DT42–44.** The [sharp accounting bound](../complexity/structural-complexity/forgetting.md)
uses a decreasing sequence of subtree costs. Equal standalone
costs at each location allow a triangular loss. Even repeating
one fixed pair allows a quadratic loss. Requiring a downward
class of budgets containing linear cost to tolerate either
loss forces polynomial budgets. The statement is about costs
in the fresh full-path model. For a relative guarantee the
key experiment is a loop that decrements its remaining budget
by the desired deadline of the answer it just received. This
recovers multiplicative differences even on cheap answers.
Interleaving a main tree with one specialist per answer bounds
the range of relevant tradeoffs. DT51 keeps the dependence on
answer count open.

**DT45–46.** With [polynomially many possible answers](../complexity/structural-complexity/exclusion.md),
the operational tests for arbitrary interleaving are surprisingly
simple. Run exclusion tests until the source cannot force any
remaining answer out of consideration within budget. That very
inability supplies a reply policy valid on all remaining answers.
Single-valued clients need only separating Boolean tests.

**DT47–49.** The [board example](../complexity/structural-complexity/commitment.md)
lets the caller use a stable row or submit a plan before learning
the chosen row. Exact agreement on all standalone search tasks
breaks after one intervening lookup. The finite version permits
large requests, so a separate variant charges for writing and
executing programs against supplied private memory. The latter
has a polynomial factor in the address width and a possibly
exponential memory footprint. DT49 permits abandoned paths in
a universal test instead of forcing strict online commitment.
DT50 asks whether the board phenomenon survives for a unique
Boolean output. This construction cannot do it.

**Replay.** Ran `.venv/bin/python -B research/track.py --check DT44`
and `.venv/bin/python -B research/track.py --check DT50`. The new
checks include 100 ordered deadline profiles, 944,784 small
interleaved client comparisons, 6,894 standalone relations up
to inclusion on a two-by-two board, and board games through
size five. These are finite checks of proof drafts.

## 13 December 2026 · Which answers can coexist?

**Independent review.** A fresh-eye agent read across the complexity
program. Its recurring question was whether individually achievable
choices can be made together. In [TM1](../complexity/complexity-field-test/promise/timing.md)
one cheap cut need not describe a streaming schedule. In
[ER1](../complexity/erasure/README.md#counting-copies) residuals may
need multiple physical copies. In the composition work even knowing
all standalone optima leaves open whether a caller can return to
the same private state after a lookup. These are separate mechanisms.
The reviewer found no substantive error in DT42–49 under their
stated assumptions. In particular DT42 needs the closure assumptions
on budgets and DT44 estimates costs without supplying strategies.

**DT50, DT52–54, DT56, DT58.** The reviewer proposed the rectangle
game, an equality gate and a two-output relation. A first gate
construction read a whole label in one step. We bounded its label
count, protected partial reads and then replaced the constant-factor
simulation by a [private path per tree](../complexity/structural-complexity/private-paths.md).
The difficult direction permits guesses at arbitrary nodes, including
ones off the actual path. Preserving the first divergent turn handles
those guesses. The resulting exact binary examples have quadratic
and exponential joint costs relative to the source, respectively.
[DT58](../complexity/structural-complexity/rectangle-transfer.md#dt58--what-if-the-output-is-ambiguous)
distinguishes legal leaf regions from regions forcing an output.
The proofs are deterministic probe bounds. Large requests remain
free. The later coding and exact-cost arguments postdate the review.

**DT51.** Running one specialist per answer in DT44 left a growing
box of offsets. Instead use one tree minimizing the product of
deadlines. Alternating two trees bounds the sum of positive log
improvements, giving the [single-exponential bitmap](../complexity/structural-complexity/forgetting.md#dt51--growing-the-alphabet-and-the-cost-together).
The optimal exponential rate is unknown.

**Replay.** Run `.venv/bin/python -B research/track.py --check DT51`
and `.venv/bin/python -B research/track.py --check DT56`.
The shared rectangle script includes DT58. It checks both branches
of the game, 134 small standalone optima with arbitrary node access,
4,032 path and address pairs, and 34,576 four-color deletions.
The timing script adds 1,989 reference schedule comparisons.
These computations test finite instances of proof drafts.

**Next.** DT55 asks whether the set-selection task can be replaced
by standalone functions. DT57 asks whether exact equality of all
costs and the quadratic gap coexist under short addresses.

## 13 December 2026 · Standalone functions and the size of a question

**DT55.** The missing resource can be an ambiguous group hint.
On a common label all hints are permitted, so a single-valued
function must give the same answer on all of them. Counting the
exceptions against the full group, before any test has depleted
it, proves exact equality of standalone optima. A joint equality
test separates the devices exponentially. The
[construction](../complexity/structural-complexity/functions-only.md)
uses long membership addresses. DT59 shows why making those
addresses short cannot preserve this example.

**DT57.** In a separate direction, exact agreement on all search
costs and the quadratic gap now hold with
[polynomial descriptions](../complexity/structural-complexity/compact-lists.md)
of the private inputs and individual requests. A submitted list
records the order in which a source strategy fixes private strings.
Each row can give a different order. A fixed zero string would
let the caller guess correctly immediately. Delaying the choice
of string pays for every prefix read. After the first positive
data bit a known open gate can implement all subsequent tests
by adding a conjunct. This proof counts binary probes with free
local work, including the work to write each address.

**DT61–62.** With short replacement addresses, a random choice
of marks can meet every large transcript simultaneously. This
forces polynomial replacement for [all equality clients](../complexity/structural-complexity/short-equality.md)
given polynomial transfer on functions alone. For other unique
outputs the same argument works if nonconstant rows can be
recognized cheaply. A simulated leaf can settle many rows at
once. The final computation freezes any consistent helper input
to handle all previously settled rows, even when their outputs
differ.

**Replay.** `.venv/bin/python -B research/track.py --check DT57`
and `.venv/bin/python -B research/track.py --check DT62`.
The new script compares all 4,140 function partitions on eight
labels, tests the delayed choices and continuation rule, verifies
realizability on 12,870 cell sets, and checks finite marking and
settled-row examples. These are finite tests of written arguments.

**Next.** DT60 concerns general unique bits under short addressing.
The first natural counterexamples based on equality or sparse
columns are ruled out. DT63 asks how far the number of probes in
a menu can be reduced while retaining a quadratic loss with exact
standalone search agreement.

## 13 December 2026 · What is a promise doing for a computation?

**DT64–65.** DT60 asks whether short replacement addresses let
standalone functions protect all unique computations. Two sufficient
conditions emerged. With a [short private helper input](../complexity/structural-complexity/helper-size.md)
a majority string may violate its promise but still define a unique
function. Each pair of paths has a common witness. A sampled vector
of answers then settles more than half the remaining helper inputs,
or a single probe makes progress on the list. With an [unrestricted
cube](../complexity/structural-complexity/helper-cube.md) there need
be no size bound. Compare to a frozen helper and flip precisely the
bits necessary to reach an opposite leaf. Repeating this step uses
up the unread positions of any two surviving opposite leaves.

**DT67–68.** The sampled vector has few exceptional entries. Encoding
their indices and values reduces both hypotheses to Boolean standalone
tests. To [combine the proofs](../complexity/structural-complexity/conflict-core.md),
first put a short promised helper inside the device. DT64 supplies
the standalone transfer hypothesis for the larger device, so DT65
can then handle the unrestricted part. It is enough that the short
projection rules out each conflicting pair of paths. For example,
one long parity constraint can be discarded entirely when every
pair of paths reads fewer positions than its length.

**DT66.** Replacing probes by independent parity blocks exactly
dilates every optimal cost. This gives [unbounded loss](../complexity/structural-complexity/menu-size.md)
for some examples within any prescribed unbounded nondecreasing
factor above linear menu size, even with identical standalone
search costs. At linear size one can simply read all probes.
Dilation weakens the quadratic gap. DT63 still asks for quadratic
loss with polynomially many probes.

**Checks.** Replayed `.venv/bin/python -B research/track.py --check DT67`
and `.venv/bin/python -B research/track.py --check DT66`. Ran the
[shared script](../complexity/structural-complexity/check_helpers.py)
again with the DT68 extension. It checks 114 joint relations at
three dilation factors, 1,536 cube runs, sampling and encoding
estimates, and 51,744 promise projections against direct evaluation.
These are finite checks of proof drafts. The expanded register
allows replay via `--check DT68`.

**Next.** DT60 remains open for large promised inputs whose
conflicting paths cannot all be excluded by a short projection.
The tests above give sufficient conditions for transfer. A
failure to meet them does not imply a separation.

## 13 December 2026 · Comparing the complexity projects

The [map](../complexity/README.md) covers fifteen directories.
The [index](../complexity/RESULTS.md) follows the six registered
tracks in both directions. Its links include research motivations.
The [literature comparison](../complexity/LITERATURE.md) gives
the overlap, assumptions and review priorities for each area.

**Changes to the assessment.** The adaptive lower bound in ES2
follows by fixing a sufficiently dense prior in Hintze et al.
[The deduction](../complexity/equilibrium-storage/README.md#what-the-group-testing-thresholds-already-imply)
also gives a sharp nonadaptive comparison. The game reduction
and the repeated-use bound deserve separate review. The older
seven-cycle certificate now points to the exact exponent already
flagged on 8 December. For query composition, the recent product
bounds concern different quantifiers from the replacement problem.
[The fixed-client deduction](../complexity/LITERATURE.md#composition)
uses Suruga's limit only for one binary-probe client with identifiable
helper input, independent copies and every answer required.

**ER51.** [Small reversible registers](../complexity/erasure/small-width.md)
connect the weight bound of Braverman, Rao, Raz and Yehudayoff
to predicting the latest bit. With a free random program the best
guaranteed bias is asymptotic to $(W-1)/n$ when $2\le W=o(\sqrt n)$.
The construction spreads the gain over all positions by randomly
shifting a sequence of adjacent swaps. With two states the bias is
exactly $1/n$. One bit computed offline has bias of order $1/\sqrt n$,
even with no side information. The comparison proves that giving
the offline decoder the later true bits does not improve its optimum.
The transition near $W=\Theta(\sqrt n)$ remains open here.

**Checks.** Replayed ES2 and ER51 through the register. The latter
includes 168,240 weighted layers and every pair of prediction trees
through length three. Also ran the helper, degree and seven-cycle
checks. Verified the index and local navigation, then tested the
offline explorer in a browser at desktop and mobile widths. The
comparison is selective. This pass did not independently audit
every paper or rerun the entire workspace.

## 13 December 2026 · The cost of maintaining a prediction and using a hidden helper

**ER52 and ER54.** Let $b$ be twice the probability of a correct
latest-bit prediction minus one, guaranteed at every fixed prefix
of length at most $n$ by a reversible program with $W$ states
and free randomness. [ER52](../complexity/erasure/threshold.md)
gives $b\sim\sqrt{2\ln(W/\sqrt n)/n}$ when $\ln(W/\sqrt n)$
diverges sublinearly. Its upper bound splits state probabilities
at a cutoff and uses entropy only on the clipped part. A walk on
levels of increasing width attains the leading constant. In a
separate exact calculation $b(n,3)=2/(n+1)$.

[ER54](../complexity/erasure/critical-width.md) tracks how fast
efficient updates can disperse a point mass. For every fixed
$a>0$ the upper limit of $\sqrt n\, b(n,\lfloor a\sqrt n\rfloor)$
is strictly below $a$. ER53 asks for convergence and the exact
curve. The constructions rely on public time and a free random
program. A charged private seed is a different question.

**DT69 and DT70.** [Overwriting selected bits](../complexity/structural-complexity/patches.md)
permits transfer under products of small-description promises
and 2-CNF constraints. [Changing hidden coordinates](../complexity/structural-complexity/graph-helper.md)
handles sparse parity probes even without direct access to the
variables. Buying relative bits using a new graph reference in
each round need not eliminate any leaf. The successful argument
buys a basis for exactly the combinations that leaf paths can
test among frequently used variables. Both results require
polynomial address length on B and uniform polynomial transfer
for standalone Boolean functions. DT60 remains open for arbitrary
promises, including affine helpers without a known sparse
parametrization.

**Checks.** Replayed the DT70 and ER52 dependencies through
the register. Added exact tests for ER54 covering 14,764 threshold
patterns, and for the three-state schedule through 40 ticks.
Rebuilt the [index](../complexity/RESULTS.md). The proof drafts
and finite tests do not establish priority.

## 13 December 2026 · Integer wagers and simultaneous helper paths

**ER55 and ER53.** [Reversible prediction](../complexity/erasure/wagers.md)
has the same attainable time-by-time guarantees as expected
stakes in a fair integer game starting with one coin and capped
at the register width. Sort the two signed copies of each future
value, pair them, then color the edges of the induced cycles to
recover legal permutations. Prefix sums of the sorted coefficients
satisfy the betting recursion. [Scaling the game](../complexity/erasure/scaling.md)
proves convergence at every fixed positive multiple of square-root
width. The exit clocks must be independent of the simulated
wagers, including zero wagers.

**ER56–58.** [Smoothing the dual](../complexity/erasure/scaling-upper.md)
supplies upper approximations that converge to the same limit.
The estimates can require very large games. [Unit-stake starts
and a weighted upper bound](../complexity/erasure/unit-starts.md)
give $6/7\le F(1)<0.976$ and $a-F(a)=\Theta(a^3)$ at zero.
The [interactive plot](../complexity/erasure/critical-curve.html)
shows proven bounds. ER58 asks for practical certification of
two decimal places. All statements keep the random program free.

**DT71.** [Projection rank](../complexity/structural-complexity/affine-helper.md)
removes sparsity for every affine helper and also works for almost
affine codes. Choose the measured set to minimize conditional rank
plus an access charge. This bounds how often new sampled paths
can have positive rank deficit, so one legal word can realize
all sampled survivors. One standalone Boolean test then suffices
per round at the original depth. The arbitrary-promise problem
DT60 remains open. A small mutual information need not ensure
that all joint outcomes are possible.

**Checks.** Replayed both dependency chains with
`.venv/bin/python -B research/track.py --check ER58` and
`.venv/bin/python -B research/track.py --check DT71`.
The new tests include independent permutation enumeration,
exact primal and dual finite-game certificates, walk moments,
7,420 fine-step inequalities, renewal sums and 59,904 projection
fiber checks. The trigonometric inequality also has a floating-point
smoke test. Checked the index, browser navigation and the plot.
These are proof drafts. No independent proof audit or exhaustive
priority search was conducted.

## 13 December 2026 · A terminal cost for reversible memory and incomplete comparisons

**ER59–60.** [Two rational surfaces](../complexity/erasure/curve-certificate.md)
give $0.914018<F(1)<0.915244$. One prices every integer wager.
The other pairs with the spatial curvature of the exact discrete
optimum and handles every allocation of tick prices. A stationary
segment yields [uniform bounds](../complexity/erasure/long-horizon.md)
on the correction in $b(n,W)=(W-1)/(n+\theta W^2)$, even for
arbitrarily large $n\ge W^2$. The [plot](../complexity/erasure/critical-curve.html)
uses these estimates. ER58 remains open because the interval
straddles 0.915.

**ER61.** [A cut in the price schedule](../complexity/erasure/terminal.md)
settles the convergence question. For fixed width the limiting
excess price equals the supremum over schedules affordable from
every capital under $k(W-k)$. Stop a delayed unit walk at the
capital where the suffix most exceeds that budget. What the
prefix then has to give up pays for rescaling the suffix.
The finite error is uniform in width. As $W$ and $n/W^2$ diverge,
$\theta\to\kappa\in[0.092604,0.094328]$, and
$F(a)=a-\kappa a^3+O(a^5)$ at zero. ER62 asks how many final
ticks suffice to attain the supremum.

**DT72.** [Hidden orders and partitions](../complexity/structural-complexity/relational-helper.md)
allow polynomial transfer of unique joint tasks under the DT60
standalone and address assumptions. With incomplete menus,
different experiments may use different hidden relations as long
as available probes on frequent objects agree. The proof also
covers all downward-closed bit promises. General DT60 remains open.

**Checks.** HiGHS supplied candidate surfaces. The independent
rational arithmetic in `check_curve.py` verifies the coefficients
without using a solver. `check_terminal.py` tested 5,904 cuts,
including 246 with interior excess. `check_relational.py` tests
finite joins and downward-closed promises. Rebuilt and validated
the index and register, and tested both offline browser views.
The asymptotic arguments are proof drafts with finite checks.
Independent review and a priority search for the precise results
remain outstanding.

## 13 December 2026 · Waiting for instructions and simulating a hidden choice

[Research priorities](../complexity/FRONTIERS.md) selects two current
questions about the uses of information, with explicit next tests
for each. Exact numbering and the cost of cleanup remain separate
investigations.

**IS4–5.** [One delayed bit](../complexity/independent-set-search/delay.md)
has an exact optimum for every delay and archive size in the
independent-set search model. Partial first tests can win at
32 vertices. At depth 100 a delay of 25 changes the no-archive
cost by zero and the full-archive cost by thirteen. IS3 now
concerns multiple arrival times. The calculator is in the explorer.

**DT73–75.** [Blockwise minimax](../complexity/structural-complexity/hidden-choice.md)
allows exponentially many hidden choices on one partition. A
separate union rule pays for each solver plus one source run
overall. [Signed matchings](../complexity/structural-complexity/matching-barrier.md)
obstruct probe agreement even on relaxations of an explicit
tree. The task still transfers. DT60 is open.

**Checks.** Replayed the DT75 and IS5 dependency chains with
`research/track.py --check`. The new checks include 680 local
profiles, 315 matching transcripts, 186 direct feedback games
and 6,441 comparisons with the one-test approximation. Validated
the register, guide links and browser views. Proof drafts only,
without an independent audit or new literature search.

## 13 December 2026 · When to send the second bit

**IS6–7.** [Staged feedback](../complexity/independent-set-search/stages.md)
prices any fixed number of instruction bits with at most linear
waiting time to bounded additive error. Each prefix retained by
the default branch restricts how tests can be reused. At adaptive
depth 600, with no archive and 600 lost slots summed across
instructions, [101 schedules](../complexity/independent-set-search/stages.html)
have matching finite bounds. The unique best arrival times are
118 and 241. Restricting the first tests to whole parts erases
the difference completely. The asymptotic rounding argument is
not uniform in the number of bits. An exploratory small-gap
expectation failed at higher branch counts. The broader 375-case
check compares feasible bounds and records gaps up to 375 tests.
IS3 now focuses on growing instruction length.

**DT76–77.** [Path-dependent completions](../complexity/structural-complexity/path-tests.md)
handle unions of 2-CNF promises when testing that a record forces
its answer is cheap. This covers changing signed matchings for
fixed binary polynomial degree and for known monotone directions.
The example now uses the matched data. A special zero certificate
on an address lookup shows how the predicate can cost exponentially
more on a particular tree. General DT60 remains open.

**Checks.** The IS7 and DT77 dependency chains passed. The new
programs check both versions of the small games, all 202 matching
schedule bounds, 12,288 path lists, 644 violated-clause searches,
2,047 nonzero polynomials and 16,656 matched-data comparisons.
Both browser views and the index passed. The proof drafts and
finite bounds have not had an independent audit or a priority search.

## 13 December 2026 · Which resources compose?

**DT78 and DT81.** [Simultaneous replacement](../complexity/structural-complexity/many-devices.md)
uses mass on endpoints of pairs of conflicting boxes. A union bound
over the devices visited on a single path replaces iteration over
all devices. Ordinary search gives a cubic ceiling under linear
transfer. Deadlines change the charge to the sum of actual stopping
times and give a sharp quadratic ceiling. The remaining exponent
question is separate from DT60.

**DT79.** [A four-label loop](../complexity/structural-complexity/branch-search.md)
preserves all search optima and still realizes the triangular loss.
A fixed hard cell failed because reading the second probe first
could certify continuation. Let the first completed logical probe
select the cell independently on each device.

**DT80 and DT82.** [Simultaneous capacities](../complexity/structural-complexity/prices.md)
separate the price of finished computations from the price of
revisable choices. The grouping device comes from online scheduling.
The promised random access obstruction uses a Boolean readout,
a table of all future choices and an adversary committing on the
first completed read. See the [literature guide](../complexity/LITERATURE.md#composition)
and [seven-resource synthesis](../complexity/RESOURCES.md).

**Verification.** DT81 and DT82 prerequisite checks passed.
The new scripts checked 114 covering antichains at ten cost settings,
lookahead through T = 5, 3,866 box deletions, a Boolean game with
4,096 inputs and 4,096 size choices for the parity construction.
The explorer opened all 471 embedded files. These are finite checks
of written arguments. The general claims still need independent
review and a broader literature search.

## 13 December 2026 · What memory is for when the answer forgets

**DT83–84 and DT87.** [Guessing curves](../complexity/structural-complexity/entropy-menus.md)
over all priors, budgets and list sizes do not identify a menu.
Exact one-probe Shannon information does so on the raw input.
A first attempt at uniform approximation overlooked interleaved
probability classes. The revised proof groups inputs by affine
maps before using spatial cuts with a bounded exception list.
This proof needs an independent audit, especially the transition
from slot masses to prediction of an enlarged alphabet.

**DT85–86 and DT88–89.** [Choosing banks](../complexity/structural-complexity/bank-games.md)
makes a familiar two-scenario obstruction survive arbitrary
speculation. Full-degree monomials force legally unrestricted
solvers to issue probes in the intended order. The final routing
reply distinguishes paths that would otherwise risk cancellation.
Two replicas give a polynomial description by positive clauses.
Three support repeated quantified choices on a compact graph.
The three-replica NP reduction uses the cubic matching result
cited in the [literature comparison](../complexity/LITERATURE.md#composition).

**DT90–91.** [Memory of consumed banks](../complexity/structural-complexity/bank-memory.md)
links the two directions. At optimal depth, a controller state
covers histories in one Hamming ball. Exact cut cost follows
from covering and the peak rate follows by coding short blocks.
A few speculative probes may change the geometry. Investigate
one extra read first.

**Checks.** DT91 and DT87 chains passed. The scripts test 11,664
list optima, 12,882 balanced integer priors, 207 unrestricted
bank games, 274 polynomial expansions, 4,845 quantified formulas
and 10,240 two-replica predecessor formulas. They also checked
small covering codes and the elementary estimates used in DT87.
The explorer opened all 476 embedded files. Finite replays do
not certify the asymptotic arguments. Priority and independent
review are outstanding.

## 13 December 2026 · Removing the clock and allowing one repeat

**DT91 resolved.** [Two continuations](../complexity/structural-complexity/last-level.md)
from the instant before the last untouched routing level let
us charge a successful early data guess on one input to a
wasted read on another. Reconsulting a history coordinate in
either replay costs a repeat. A binary decoding tree therefore
gives the same leading memory law even with no separate time
limit. The lower bound concerns peak memory. The exact fixed-cut
identity still uses the original time bound.

**DT92–94.** [One repeat](../complexity/structural-complexity/one-repeat.md)
suffices for PSPACE-complete feasibility with two replicas,
whether the extra slot belongs to a designated bank or can be
used anywhere. The terminal batches test exact-one and mixed
triples respectively. Explicit request trees give NP-completeness
and a polynomial algorithm at any fixed leaf count. Next compare
the cost of implementing the controller with its memory and ask
whether the exponent in the tree algorithm must depend on leaf count.

**Checks.** Both DT91 and DT94 dependency chains passed.
The new scripts cover 17,410 paired completions, 1,860 local
charge cases, 70,256 volume inequalities, 992 two-round games
and 23,328 marking comparisons. The index and browser checks
passed with 198 entries and 480 embedded files. General proofs
still require independent scrutiny and priority review.

## 13 December 2026 · Which pasts can share a policy?

**DT95–96.** [A branching continuation](../complexity/structural-complexity/continuations.md)
can expose a necessary choice invisible on every fixed future path.
The positive 2-CNF of DT88 makes pair tests complete at unit capacity.
One repeat allows arbitrarily large minimal incompatible families.
For a movable repeat, histories can spend their repeats differently.
Force a separate repeat before checking physical availability to keep
the circuit construction valid.

**DT97–99.** Existential projection onto the requests offering a
designated bank makes search depend exponentially on leaf count
and capacity, with fixed polynomial exponent. The movable case stays
open. Independently [short block covers](../complexity/structural-complexity/bank-updates.md)
give a polynomial-time construction at the leading memory rate
and constant gate cost at any fixed positive rate allowance.

**Checks.** The new script ran 16,320 pair comparisons, all OR
chain intersections through nine inputs, 23,328 projection comparisons
and 4,438 block predictions. The explorer and index passed. These
are local checks of proof drafts, with no priority claim.

## 13 December 2026 · What has to come back?

**ER63–64.** Hold the entropy deficit at one bit and vary the
number of other states. [A three-tick example](../complexity/erasure/one-clean-bit.md#a-three-tick-experiment)
shows why testing the law of a borrowed register differs from
checking it against its original contents. The symmetric program
can always keep the label uniform. Conversely, append a fixed
suffix to see why returning a label removes its useful width.

**ER65–68.** The random walk correlation bound forces the
majority martingale near equality. Near-optimal bias needs a
label count growing faster than the square root of the horizon.
For exact equality, a binary carry argument settles odd horizons.
At even horizons, tie probabilities absorb rounding errors and
halve the leading random bit cost. The relative loss above the
square root threshold remains open.

**DT99.** The [movable repeat](../complexity/structural-complexity/path-budgets.md)
on an explicit tree now has a fixed-parameter algorithm in its
leaf count. A missed request charges all paths through it. The
combination of multi-budget cuts and forbidden pairs removes
the need to enumerate a time on every path.

**Checks.** Compared with exhaustive search on 1,200 formulas
and 929 trees. Checked 243 symmetric programs, odd denominators
through 201 ticks, 20 small even policies by exact probability
propagation and six rounding envelopes through 200 ticks.
The registry records proof drafts. Priority has not been established.

## 13 December 2026 · Which tests of the past matter?

**ER69–73.** [Approximate return](../complexity/erasure/return-error.md)
has two budgets. Each final label has two slots. Double occupancy
is exactly the deviation from uniformity. A reverse walk bounds
what the ordinary and spare slots can contribute. At error
$1/\sqrt{n\ln n}$ the leading gain ranges continuously from
zero to a doubling as the exponent of the label count goes from
one half to one. [Interactive curve](../complexity/erasure/return-width.html).

**ER74–77.** An independent [local observation model](../complexity/erasure/local-marginals.md)
forces parity constraints when the observer can see all but
one or two physical bits. The second case permits total bias
of order the cube root of the horizon with enough physical bits.
Quadratic Boolean functions enter with three hidden coordinates.

**DT100–103.** [One continuation](../complexity/structural-complexity/path-witnesses.md)
can expose a jointly incompatible family of arbitrary size.
Two past uses per history suffice on a single path. For singleton
pasts the bound depends only on leaf count, by retaining unary
constraints at terminal flow obstructions. The growth rate is open.

**Checks and correction.** An exact replay caught an underestimate
of the loss from shrinking quantile bets. The finite ER71 bound
now keeps the shrinkage factor. The asymptotic proof uses separate
arguments for interior and small fractions. The three new scripts
and their dependency checks passed. The claims are proof drafts.

## 13 December 2026 · A terminal test and a second look

**ER77–80.** [The prediction exponent](../complexity/erasure/integer-vectors.md)
stays at two thirds for every fixed number of missing bits from
two upward, optimizing over physical width. Terminal uniformity
alone gives the upper bound. Separate shared components in
integer Fourier vectors by rounding their average. The key
check is that inner products of the pieces persist even when
the two histories are extended by different prefixes before
the common tail. The mass spent on splitting is bounded.

**ER81–85.** [Families admitting every adjacent swap](../complexity/erasure/exchangeable.md)
have size linear in physical width for fixed hiding. Separately,
a [comparison across one update](../complexity/erasure/two-times.md)
can rule out any response to the input. The boundary is
$2w=3(s+1)$ when $s$ old bits and one new bit are inspected.
[Three-bit example](../complexity/erasure/two-times.html).
The two-thirds threshold has a static correlation-immunity
precedent, tracked in the literature guide.

**DT103–107.** [Exponential witness sizes](../complexity/structural-complexity/threshold-witnesses.md)
settle the singleton-history question. A single challenge path
checks a whole level of a proposed binary tree. For the upper
bound round rare literals in assignments missing just one pin,
then charge new violations against the original ones. The exact
base is open.

**Checks.** All 16 dependency scripts passed. New cases include
12,946 Boolean signs, 256 correlated vectors, 29,904 two-time
observations, 349,504 pairs of truth columns and minimal merge
failures through 32 histories. These are finite checks on proof
drafts, with no priority claim.

## 13 December 2026 · What can another resource buy on the same task?

Ran four comparisons in parallel. Each changes a permission or
budget while fixing the task family. The comparisons use different
models, so their exchange rates should not be multiplied together.

**DT111–113.** [Sharing labels across rows](../complexity/structural-complexity/choice-budget.md)
answers the question left after DT47. The maximum factor for one
replacement is linear in the label count, including with binary
probes. There is also an exact price for giving a caller more
lists to choose from after a lookup. The binary implementation
uses large Hamming weights. DT114 asks about short addresses.

**TM11–15.** [Address lists](../complexity/complexity-field-test/promise/seed-lists.md)
give a full tradeoff over the stated one-sided range. The
[two-sided argument](../complexity/complexity-field-test/promise/seed-fourier.md)
uses first-level Fourier bounds on restrictions and Hellinger
distance along paths. This closes the public seed question for
table lookup at constant width with as many blocks as addresses.
TM16 keeps the seed small and varies width or time. Inner product
remains a separate problem.

**IS8–10.** [Wide feedback](../complexity/independent-set-search/wide.md)
gives conditions under which all recall can be discarded. At
depth and delay 10,000 one early bit is worth 64 tests. IS3 now
asks about widths below the routing guarantee.

**DT108–110.** The budget orders were already established in DT29.
The [new audit](../complexity/structural-complexity/pooled-access.md)
checks just one randomly chosen disagreement after all lookups.
The expected saving cancels the excess cost exactly. DT115 asks
for the least limiting cost per device.

**Checks.** The 18 dependency scripts for DT114, DT115, TM16 and
IS3 passed, including 160 schedule comparisons and 117,649 weighted
seed schedules. The offline explorer opened all 463 bundled files
in a browser and rebuilt byte for byte. These are finite checks
of proof drafts, with no claim of historical priority.

## 13 December 2026 · How much must be available at once?

**DT118–121.** [Request length](../complexity/structural-complexity/compact-rows.md)
is the remaining large parameter in the independent-plan example.
A sparse binary encoding delays the leaf until late while leaving
the last hit undecided. Polynomial graphs let many lookups share
bits. Even after compressing every private input, different
standalone tasks force doubly exponentially many distinct first
plans. Matching optima witnessed within a polynomial clock needs
only polynomial-length requests. DT114 asks about different devices.

**TM17–19.** [Weak evidence](../complexity/complexity-field-test/promise/seed-repetition.md)
can be bounded by grouping whole transitions by their strengths.
A backwards choice of addresses lets us remove the width restriction
everywhere except at the post-address checkpoints. With linear public
seed support and fixed checkpoint width, every fixed polylogarithmic
multiplier on the number of addresses is insufficient. TM16 asks
whether two-sided error can improve the exponential one-sided cost.

**DT115–117.** [Verification by Hamming distance](../complexity/structural-complexity/hamming-tests.md)
settles the minimum slope at one and gives the full limiting advantage
curve. The task family can change with size. Any superlinear external
menu allowance suffices. DT122 asks what happens at a fixed linear
allowance. A bounded total deficit is also unresolved at slope one.

**Checks.** All 17 dependency scripts passed. They include 1,144,066
minimal sets for the coloring argument, 2,106 states in the relaxed
verification solver and all $8^6$ address sequences in a backwards
selection example. Browser tests opened all 469 bundled files. Two
builds gave the same ZIP. These are finite checks of proof drafts.

## 13 December 2026 · How many questions can one run choose from?

**TM20–25.** The [cosine probes](../complexity/complexity-field-test/promise/seed-probes.md)
make the lookup recoverable from any quarter of their exact means.
A hidden vector shared across the stream lets an adversary match
the transcripts of small menus at every horizon. A [second bank](../complexity/complexity-field-test/promise/linear-bank.md)
requires a linear number of available probes for constant advantage.
Both results restrict table access to one sign per block. TM25 asks
for the sharp order for the cosine bank. The general checkpoint
question TM16 remains open.

**DT123–125.** [Certificate entropy](../complexity/structural-complexity/sparse-certificates.md)
rules out a linear menu for the uniform Hamming prediction approach
at unit slope. The optimal expected number of external reads is
asymptotic to $k/\log_2(m/k)$ when the denominator diverges but is
sublinear. DT122 now asks about low-entropy certificates that might
still be costly to find.

**DT126–128.** [Approximation by a fixed library](../complexity/structural-complexity/library-loss.md)
still requires exponentially long addresses for a constant factor
in the independent-plan construction. The adversary protects one
untested member of every nearly completed set. For polynomial
address lengths the defeating family has a polynomial description
chosen after the library, with a degree that can depend on it.
This leaves other architectures in DT114 open.

**Checks.** All 22 dependency scripts passed, including 14,549
conditional counting histories, 8,008 exact minor checks and
174,976 simultaneous shifts. The browser opened all 477 bundled
files and a rebuild reproduced the ZIP byte for byte. These are
finite checks on proof drafts, with no historical priority claim.

## 14 December 2026 · The cost of accumulating weak evidence

**TM25–31.** The [cosine bank](../complexity/complexity-field-test/promise/cosine-menus.md)
admits a common hidden distribution whose signal can be cancelled on
a small menu with small probability of coupling failure. A
[random residue menu](../complexity/complexity-field-test/promise/menu-entropy.md)
and a bounded vote attain order $\min(q,\sqrt r)/N$ advantage.
Projecting away the most common menus also gives a sharp curve
up to constants for the entropy of the initial menu choice.
This settles TM25 under the one-sign restriction. TM16 is open.

**TM33–35.** At $q^2$ blocks, attaining the best order needs order
$q$ states. A [tree of NOR gates](../complexity/complexity-field-test/promise/menu-memory.md)
uses only order $\log q$ states at a larger polynomial horizon.
The proof handles biases of either sign conditional on the menu.
For each fixed width $w\ge2$, the advantage is of order
$\min(q,(\ln(2r))^{w-2})/N$, with constants depending on width.
TM32 now targets the intermediate horizon $q^3$.

**DT129–134.** A [noisy search](../complexity/structural-complexity/noisy-shortlists.md)
has sharp list exponent $7/16$ for uniform true signs under the
unguided search hypothesis. The matching example is easy for the
replacement. A [second argument](../complexity/structural-complexity/posterior-lists.md)
transfers a cheap noisy list to a partial preview under arbitrary
priors. Reuse those purchases in the fallback. At unit slope this
rules out the full replacement price whenever all candidates
together cost only linear work to check and the cheap list succeeds
with probability bounded away from zero. DT122 remains open for
shared probes and informative failures.

**Checks.** All 28 scripts in the combined dependency lists of
DT114, DT122 and TM32 passed. A streaming simulation initially
skipped the transition ending an enclosing gate. After correction
it agreed with batch gates on all inputs of three small trees and
150 longer samples. The browser opened all 487 files in the new
bundle and rebuilding reproduced the archive byte for byte. These
are written proof drafts with finite tests. No priority claim.

## 14 December 2026 · Four costs of choosing when to act

**TM36–38.** [Counter deadlines](../complexity/complexity-field-test/promise/counter-deadline.md)
give a sharp polynomial tradeoff below cubic time for the cosine
sign experiment. Separate slots for different counter states let
the recursive widths add. Sharing slots at the bottom saves a
factor of the bottom width in time. At exactly cubic time we
obtain $O(\sqrt{\log q})$ working bits. TM32 asks whether the
lower bound of order $\log\log q$ is attainable there.

**ER88–91.** [Observation times](../complexity/erasure/observation-times.md)
translate a temporal test into a Fourier condition on products
of masks. Consecutive looks need only constant base size for
fixed read counts. Selectable times need asymptotically
$\lfloor d/2\rfloor\log_2 n$ base bits for $d$ looks. The
converse uses a static base and support for every logical update
in the encoding. ER91 asks about specialized predictors.

**DT135–137.** [Shared verification](../complexity/structural-complexity/shared-verification.md)
transfers probes often used in a successful certificate. Random
sampling can complete one of many disjoint remainders. With a
linear external menu and full limiting price at unit slope, even
adaptive solvers need at least logarithmically many extra replies
at every fixed positive quantile under the hard distribution.
DT122 still allows larger sublinear searches.

**IS11–13.** [Pairing instructions](../complexity/independent-set-search/pairing.md)
gives an exact width threshold for a common proportional delay
strictly below depth. One archived bit attains the full value of
recall near that threshold. At depth 20,604 and width 10,353 the
saving is exactly one test. IS3 asks whether the same archive
suffices farther down.

**Checks.** All 38 scripts in the combined dependency lists of
IS3, IS12, DT122, TM32 and ER91 passed. The four-look example
checks 70 schedules in each of two encodings. The browser opened
496 bundled files. Rebuilding reproduced the archive byte for byte.
These checks support written arguments and do not establish priority.

## 14 December 2026 · General bounds on state updates and observations

[General guide](../complexity/GENERAL.md) collects definitions and
theorems by their quantifiers. Each comparison states which choices
the caller or observer is allowed to make.

**ER91–98.** [Hidden histories](../complexity/erasure/hidden-histories.md)
uses moment rank across all runs to bound the number of responsive
input positions and the number of distinct trajectories. A separate
entropy inequality applies to arbitrary deterministic updates with
independent letters, even with predecessor loss. Combining the two
settles the order question in ER91 for specialized predictors.
[Approximate observations](../complexity/erasure/approximate-observations.md)
give a different leading coefficient at fixed positive error.
ER95 asks about the remaining coefficients and intermediate accuracy.

**TM39–43.** [Event separation](../complexity/complexity-field-test/promise/observation-value.md)
prices every two-state classifier of a common label over fresh
items from any finite measurement table. A bounded ratio between
relative and absolute separation gives a coin comparison at all
memory schedules. [Attainable next-state laws](../complexity/complexity-field-test/promise/measurement-kernels.md)
apply finite statistical comparison to width-constrained substitution.
All small consumers can agree while larger consumers separate.
The quantization loss itself has precedents recorded in the
[literature comparison](../complexity/LITERATURE.md).

**Checks.** All 21 dependency scripts for ER95 and TM43 passed.
The final ER98 extension was checked in the same history script on
960 ternary transitions and priors. The browser opened 503 files and
the archive rebuilt byte for byte. These are finite checks on proof
drafts. No priority claim.

## 14 December 2026 · Classes from reversible updates

**ER99–101.** [Exact regular monitoring](../complexity/erasure/regular-classes.md)
gives a task-level meaning to the exponent of reversible width.
It counts the fewest worst-case mistakes needed when guessing
predecessors of a constant-state implementation. The finite degrees
form a strict hierarchy inside the established class ER.

**ER102–107.** A [second collision test](../complexity/erasure/random-classes.md)
on suffix questions separates bounded and logarithmic space at
individual error. The classical block-group connection and algebraic
inputs are recorded in the [literature guide](../complexity/LITERATURE.md#reversibility-and-noise).
Requiring simultaneous correctness changes the answer. Ordered
examples rule out retaining every exact coefficient. Next determine
which visible changes can be forced together beyond this subclass.

**Replay.** Run `.venv/bin/python -B research/track.py --check ER106`.
The [classifier](../complexity/GENERAL.md#run-the-classifier) and an
independent principal-ideal calculation agree on all 1,054 minimal
binary tasks through three states up to renaming. These finite checks
exercise the arguments and do not establish generality or priority.

## 14 December 2026 · Timing of decisions and reliable progress

**DT138–144.** The [revision model](../complexity/structural-complexity/repricing.md)
lets a controller revise its prices for the next allocation.
Choosing when to revise can beat a timetable. A second separation
comes from seeing the current reference before posting. With unrestricted
revision times [DT143](../complexity/structural-complexity/preview.md)
gives the same leading peak for a per-tick budget and a total budget
larger by one flag per tick. DT144 asks about sharp simultaneous
restrictions. Keep the sequential interface and prefix-free code visible.

**ER108–110.** A sketch that can abstain but only reports states able
to reach the truth gives a [simultaneous bound](../complexity/erasure/progress.md).
Prefix changes and alternation along insertions separate on four states.
One counter also suffices to schedule a fixed number of marked observations.
The simultaneous exponent is still open in general (ER107).

**Replay.** Run `.venv/bin/python -B research/track.py --check ER110`
and `.venv/bin/python -B research/track.py --check DT143`. The checks
cover finite instances and accounting identities. The general bounds
are written proofs awaiting independent review.

## 14 December 2026 · Paying for three limits and counting delays

**DT144–148.** [Joint preview](../complexity/structural-complexity/joint-preview.md)
resolves DT144. Load a bank without spending its own reference. The
same bank can then pay for limited preview and online rounding.
Pooling communication across ticks can save a factor two with scarce
revisions. The formula for pooled communication assumes at least one
bit per tick on average and counts prefix-free signaling.

**ER111–116.** The [delay count](../complexity/erasure/delays.md)
handles observable differences inside a repeated block. The progress
sketch and one color bit attain the bound when individual space and
answer changes are bounded. [Separation within levels](../complexity/erasure/group-layers.md)
settles central idempotents. The annotated version closed all 14
ordinary group gaps in a deterministic sample of 3,000 subset actions
over the symmetric group on three elements. General equality remains
open.

**Replay.** Run `.venv/bin/python -B research/track.py --check DT144`,
then use the same command with `ER114` and `ER115`. These are internal
checks of examples, identities and finite constructions. Independent
review of the proofs is still needed.

## 14 December 2026 · When the error tolerance changes the memory exponent

**ER116 refuted.** [ER117–118](../complexity/erasure/forks.md)
use a disagreement before a common closing letter to rule out a
merger. The classifier recognizes a sufficient pattern. In
[ER119–120](../complexity/erasure/fork-products.md) the delay
height stays one while the simultaneous coefficient grows with
the number of copies and depends on error.

**ER121–123.** [Exactly three quarters](../complexity/erasure/fractional.md)
costs $\Theta(n^{5/2})$ states for two copies. Reversing their order
exposes a forgotten launch. Sampling possible arrival ticks buys just
enough extra success to cover the error in the conflict test.
[ER124](../complexity/erasure/top-jump.md) extends the half logarithm
to the highest interior threshold of every product. The key is to
choose one decodable prefix per tuple of times, then bound failures
by counting them on the full input set.

**DT148–150.** [Fewer total bits than ticks](../complexity/structural-complexity/scarce-preview.md)
gives a square-root law when the average interval length is about
$\log_2 d$. The lower bound uses a possible continuation as a
constraint on the prefix. The upper bound moves several banks
on the same revision.

**Replay.** Use `.venv/bin/python -B research/track.py --check ER120`
and repeat with `ER118`, `ER121` and `DT148`. These are internal finite
checks. The general proofs await independent review.

## 14 December 2026 · Every denominator occurs

**ER125–128.** [At each binomial threshold](../complexity/erasure/all-jumps.md)
the simultaneous coefficient is $r+2-1/(g-r+1)$. The four-copy
case at success $11/16$ gives $11/3$. Predict the next arm by
undoing a hypothetical close. This keeps the labels consistent
across reordered tests. Bounding multiplicity iteratively accounts
for all remaining default choices.

**ER129–130.** [Moving targets](../complexity/erasure/reliability-window.md)
have different laws above and below a threshold. A specification
with a prescribed rate can give an irrational exponent. ER134
leaves irrationality at fixed success open.

**ER131–133.** [Without a known deadline](../complexity/erasure/no-horizon.md)
sampling the first exception pays for errors in early sketches.
The coefficients persist over a binary alphabet. One growing
logarithmic random seed suffices with free program tables.

**Replay.** Run `.venv/bin/python -B research/track.py --check ER133`
and open ER125 in the offline explorer. The scripts check finite
instances and algebraic identities. The proofs need independent review.

## 14 December 2026 · Reusing a program and testing possible futures

**ER135–138.** [Reuse](../complexity/erasure/reuse.md) separates the
number of reports from the number of runs. A weighted path gives a
lower bound for all finite-degree regular tasks. [The ordered class](../complexity/erasure/reuse-paths.md)
attains it uniformly, and the classifier returns the relevant pairs.
XOR on disjoint alphabets multiplies the width orders.

**ER139–140.** [Addition and seed length](../complexity/erasure/seed-algebra.md)
uses the Davenport constant and a block code to compare XOR with
large-prime addition. One random index of length
$\log_2 n+O_g(\log\log(n+2))$ suffices at ER125's thresholds at all
deadlines. A matching leading lower bound applies to the additive
test in the construction.

**ER141–146.** [Replaying the same seed](../complexity/erasure/shared-seed.md)
changes the highest fractional threshold. [Residual observations](../complexity/erasure/continuation-cuts.md)
let a reader ask every continuation question at a cut. For bounded
individual space, comparison with two reuses at every fixed success
above half and below one characterizes stability under amplification.

**Replay.** Run `.venv/bin/python -B research/track.py --check ER145`
and repeat for `ER138` and `ER140`. The checks exercise finite
constructions and identities. Proofs await independent review.

## 14 December 2026 · Predicting several histories together

**ER147–150.** [Refreshing predictions on mistakes](../complexity/erasure/mistake-refresh.md)
settles ER142 and the complete two-run exponent curve. The upper
bound retains sets of correct guesses only at mistakes.

**ER151–154.** [Prediction trees](../complexity/erasure/prediction-trees.md)
give a finite test of ER146 on a recognizable subclass. Two 34-state
DFAs give identical outputs under the prior classifier and different
stability results. Stability fails under intersection and union.

**ER155–157.** [Three runs](../complexity/erasure/three-runs.md)
give a formula for full trees in a common order. For four freely
interleaved copies the cubic threshold is $69/256$. The construction
at this threshold uses an exhaustive lemma over 73,920 cases.

**Replay.** Run `.venv/bin/python -B research/track.py --check ER156`
and repeat for `ER153` and `ER154`. The finite tests include rational
optimization certificates and injectivity checks on small machines.
The general proofs await independent review.

## 14 December 2026 · Changing machines on total functions

**TM44–46.** [Identical partition tables](../complexity/complexity-field-test/total-cuts.md)
can hide linear randomized space. Scheduled erasure changes the feasible
profiles even where peak memory agrees.

**TM47–53.** [Half the symmetrized rank](../complexity/complexity-field-test/three-blocks.md)
governs both communication and memory on a three-block family.
[One extra visit](../complexity/complexity-field-test/extra-visit.md)
can save an exponential factor on another total task.

**TM54–57.** [Direct powers](../complexity/complexity-field-test/group-powers.md)
give a communication lower bound of order square root of the number
of coordinates for three-party products in every nonabelian finite
group. The weighted approximation method itself stops at this scale.
The comparison with Gowers and Viola concerns their 2022 Theorem 7.
Independent review and a full priority search are outstanding.

**Replay.** Run `.venv/bin/python -B research/track.py --check TM56`
and repeat with `TM46`, `TM49`, `TM50` and `TM53`. The checks exercise
finite instances and identities, including noncentral shifts in
the square of the symmetric group on three letters.

## 14 December 2026 · Removing the online constraint

**ER158–163.** [Offline reversible reads](../complexity/erasure/offline-returns.md)
apply the common injective return argument from the Multitubes rooted
section theorem. Intersecting read intervals characterize clean fixed
schedules and a vertex cover determines the exact cost. With terminal
garbage we get a reduction to one-pass copy counts. Adaptive addresses
can change the order of the cost even on a complete interaction graph.

**TM58–60.** [Splitting a factor](../complexity/complexity-field-test/split-factor.md)
uses one pair of test distributions for every accepting leaf even
when the chosen party changes. A cheap protocol must give rise to
three hard local matrices together. On the order-eight example,
restricting one party to affine replies forces a linear lower bound.
The unrestricted linear bound remains open here.

**Replay.** Run `.venv/bin/python -B research/track.py --check ER162`
and repeat for `ER160`, `ER161` and `TM59`. The finite checks exercise
return tests, ranks, adaptive permutations, translated group triples
and disjointness sampling. The general proofs await independent review.

## 14 December 2026 · Moving a choice through expectation

**DT151–155.** [Chance and quantifier order](../complexity/structural-complexity/expectation.md)
compare a channel, a literal message, and an encoder limited to
observing final answers. The information price for binary games is
attained by tilting a hard input law. A message selects among tests
of one program as in ER135. Pooling message bits restores the rate.
For parity, a proof draft gives a linear probe cost per tree at that
rate even though two probes find a failure on average.

**ER163–165.** [Adaptive clean computation](../complexity/erasure/offline-returns.md#er163--when-does-adaptive-addressing-save-reads)
requires at least twice certificate size minus sensitivity on each
input. Pair parity now has an additive gap of one read, with the
leading factor settled even at vanishing error.

**Replay.** Run `.venv/bin/python -B research/track.py --check DT154`
and repeat with `ER164`. The finite cases check the likelihood identity,
adaptive transcript drifts, direction counting and reversible paths.
They do not certify the asymptotic arguments.

## 14 December 2026 · Exact compression and signed expectations

**DT155–158.** [Probe complexity at the optimal rate](../complexity/structural-complexity/rate-probes.md)
uses just constants and their single-edge modifications. An encoder
at the information limit has to preserve a system of equalities on
every local probe history. This rules out polynomial probes at the
exact rate even for those simple algorithms. With fixed positive
excess a random list suffices. The gap at very small excess is open.

**RU17–19.** [Parity-conditioned averages](../complexity/galactic-hints/expectations.md)
give a direct application of the November Fourier preprint and a
separate unconditional path bound via the classical volume argument.

**Replay.** Run `.venv/bin/python -B research/track.py --check DT155`
and repeat with `RU17`. Tests cover finite conditional divergence
charges, cube boundaries, edge switches, block code rates, basis
vectors and path normalization. The asymptotic proofs await
independent review.

## 14 December 2026 · Small message excess and negative values

**DT158–161.** [Rare changes](../complexity/structural-complexity/rare-changes.md)
on independent parallel cube edges convert a rate budget into a bound
on weight differences after adaptive probes. This locates the
exponential scale. The cost at inverse-square message excess remains
between linear and quadratic.

**RU20–23.** [Signed gates](../complexity/galactic-hints/negative-gates.md)
compare unrestricted values with nonnegative signals in exact linear
circuits. One shared negative signal suffices in the first model.
For parity-conditioned averages an entropy argument forces almost
one subtraction per input in the second if one beats the usual
gate count. A conversion from fast Walsh circuits matches this
count and explains the affine subspaces seen near equality.

**Replay.** Run `.venv/bin/python -B research/track.py --check DT158`
and repeat with `RU22`. The finite checks cover sparse switches,
boundary estimates, one-subtraction simulation, support prices
and mask grouping. The proofs have not had independent review.

## 14 December 2026 · What can two computations share?

**ER166–170.** [Two orders](../complexity/erasure/two-orders.md)
give a one-bit task whose relabelings can either share a garbage
bit or need linear space for their XOR. The lower bound allows
adaptive addresses, uniform error, and a small fraction of extra
reads. It uses a counting proof for the orders. An independent
family has an exact additive cost under adaptive interleaving.

**RU24–26.** [Two tables](../complexity/galactic-hints/two-tables.md)
show that sharing intermediate averages can eliminate almost a
full subtraction budget even when the two sets of requested
halves are disjoint. A small-correlation condition forbids this
saving for field cubing. Fast upper bounds assume the Fourier
preprint as in RU22.

**Replay.** Run `.venv/bin/python -B research/track.py --check ER166`
and repeat with `RU24`. The first script includes ER170. It
enumerates the cuts of a 14-variable example and tests backward
decoding. The second checks shared partitions on 512 points and
all affine intersections for cubing on 32 points. The general
proofs await independent review.

## 14 December 2026 · What counts as returning a device?

[The essay](../complexity/what-is-returned.md) asks how a replacement
can preserve a relationship to an untouched system. [ER171–174](../complexity/erasure/one-record.md)
compare two one-bit records of a random strip. Full local response
tables agree in law. Two-site differences recover the grouping.
A fixed data shift costs constant or linear reversible depth
depending on the record. The proof counts variations hidden from
one side of a cut and bounds a signed sum across reflected cuts.
Linear records admit a classification by independent intervals.
Two separately cheap returns on disjoint bits can conflict.

**ER175.** Must a fast exact return for these majority records be
realizable by permuting the auxiliary positions? This tests whether
the parts we see moving have to coincide with the physical wires.

**Replay.** Run `.venv/bin/python -B research/track.py --check ER172`.
This includes local inspections, paired windows, linear routing and
the split records. The general proofs await independent review.

## 14 December 2026 · Which parts can an experiment recover?

[FC · Computational parts](../complexity/foundations/README.md)
compares four approaches. Three parallel investigations addressed
factorization under interventions (FC1–3), replacement in adaptive
contexts (FC4–7), and a skeptical audit of the notebook argument
with a separate test using constrained preparations (FC8–9).
The fourth asked whether moving recognizable bits is necessary for
a fast exact return (ER175).

**Findings.** The smallest simulator can lose, recover and lose a
register split as lamps are added. Even preserving all its states,
actions and factors can miss the cost of detecting a replacement.
With fresh mixtures of reversible controls and invariant full-support
preparation the minimum distinguishing reading count is always even.
A preparation can hide a locally available blank that costs substantial
time to extract.

**Transport and review.** The audit found no substantive flaw in
ER171–174. The window proof now specifies opening a full-ring window
into a line. [ER175](../complexity/foundations/transport.md) is
resolved for exact return in the three-arc family. Two additional
agent reviews checked the proof and identified the same imprecise
comparison of distance conditions. The proof now states the two
needed inequalities directly. External scrutiny and priority checks
remain outstanding.

**A joint test.** [FC10–11](../complexity/foundations/future.md)
combine the definition of predictive state with ER173 and a random
future experiment. On the aligned ring, keeping the answer correct
after every possible single press costs linear depth. A random
opportunity to press gives a quantitative tradeoff. FC12 asks
about the extension to other geometries and nonzero error.

**Beyond labelled buttons.** [FC13](../complexity/foundations/deadlines.md)
takes deadline sets of transformations as input. An additional
agent review checked the common refinement proof and supplied
the square example limiting the converse. The checks count 840
splits on four freely parallel bits and examine both regular
and nonregular actions of a nonabelian group. FC14 asks when a
common period actually leads to ambiguity beyond translations.

**Replay.** Run `.venv/bin/python -B research/track.py --check FC`.
The [offline explorer](../complexity/explorer.zip) includes the
four-switch experiment. This round adds a seventh registered track.

## 14 December 2026 · Which old experiments can test the new theory?

[Connections across subjects](../complexity/foundations/README.md#connections-to-the-rest-of-the-workspace)
give three transfers.

* **FC14–15.** The nonabelian ambiguity question has an exact
  test by homomorphisms into central periods respecting the point
  stabilizers. Under a further condition the count applies to
  two earlier families of groups. FC21 retains robustness as open.
* **FC16–18.** An old reflection identity for pair dials now
  determines which sites suffice to test a configuration, and
  forces a depth lower bound with just one fixed test address.
  One active step also removes a passive time-reversal delay.
* **FC19–20.** The class-walk proof on the surface gauge groups
  gives a sharp horizon under partial controls and rational laws
  with a shared-reference distinction invisible at all solo horizons.

Run `.venv/bin/python -B research/track.py --check FC`. The explorer
now carries the eight outside source notes used in the proofs and
comparisons. The cross-subject proofs await independent review.

## 14 December 2026 · Tests on a common state and damaged tables

**FC21–23.** [Recovery under errors](../complexity/foundations/noisy-registers.md)
settles the known-action part of FC21. The error certificate uses
separate margins for off-diagonal maps and internal cuts. Removing
one move can make the observed table indecomposable. For the paired
switches, sign averages recover the intended planes with linearly
many examples. Fitting their quadratic relations gives polynomial
time with quadratically many clean samples. FC29 and FC31 separate
decoding cost from the problem of inferring the action itself.

**FC24–26.** [Shared controls](../complexity/foundations/coalitions.md)
continue the two-device experiment and BS4. The general bound uses
classical linear equivalence after centering. Adjoint access reduces
the number of labels needed by allowing all word inner products
to be tested. Individual normality suffices by simultaneous polynomial
interpolation across the two versions of a button. Simple positive
spectra alone fail. The checks close ordinary transcript spans for
the examples and every one of 167 four-label access rules.

**FC27–28.** BS9 suggested conditioning on the loss of shared
history. The parity experiment gives exact one-pass distance. Its
elementary averaging estimate loses a factor in the exponent.
A different pair, with two copies of a cycle, makes a successful
history rare even under resets. Counting that event and abandoning
failed attempts early gives the matching exponential rate. FC30
retains a factor of the number of buttons when charging for fresh
starts too.

**FC32.** Counting only presses allows rejection sampling on the
initial reading. This observation changed the open gap for FC30.
With free starts and initial readings, sparse checkpoints reduce
the extra factor to at most an iterated logarithm. The finite
checks use direct forward probabilities for both preparations.

**Replay.** Run `.venv/bin/python -B research/track.py --check FC`.
The checks include 65,024 product comparisons, all 2,520 four-bit
sample laws and direct probability propagation through 64-button
cycle tests. The proofs await independent review.

## 14 December 2026 · Testing continuity and learning from whole examples

**FC30 and FC33.** The [hidden reset construction](../complexity/foundations/hidden-resets.md)
matches the order of the run lower bound even charging preparations
and readings. FC28 had to find a distinguished starting site.
Here every site carries a bit. The tester can always address the
first one. The second problem is recognizing a surviving history.
A repeated pattern of lamp checks suppresses accidental matches,
as shown by summing over arbitrary cuts. Only the views on two
successive edges and the lamp need be represented jointly. FC37
asks if the quadratic state count can be reduced to linear.

**FC34.** The [clean sample threshold](../complexity/foundations/pair-threshold.md)
counts false forbidden pairs. Counting datasets alone loses
a logarithmic term. In a second moment count a shared parity
can be atypically biased, creating many false pairs at once.
Retaining only competitors with ordinary observed frequencies
controls the variance. The resulting window has bounded width.

**FC35–36.** [Noise and statistical queries](../complexity/foundations/pair-noise.md)
test two changes to the observation rule. A shear confined to
one output bit writes a parity secret into the split. A direct
substitution of random covariates would give the wrong law.
A balanced linear map on logarithmic blocks gives an exact lift.
The reduction leaves FC29 open. Separately, testing bounded
statistics on short lists can conceal even clean data. FC38
asks for the sharp size of lists the observer must see together.

**Replay.** Run `.venv/bin/python -B research/track.py --check FC`.
Direct propagation and the sum over cuts agree in the small
cases tested. The checks also cover every ordered four-bit basis
and the local probability bounds in the second moment proof.
These are internal proof drafts and local checks. Independent
review and priority remain outstanding.

## 14 December 2026 · What does the next test need to know?

**FC39–41.** [Feedback in a search](../complexity/foundations/feedback-search.md)
uses a single changed point from a uniform hidden start. One
calibration message is identical on both devices for each
start and can still halve the exponent of the press budget.
For the resulting travel problem we can now derive the quantity
that composes. Independent extensions merge the lists of greedy
basis weights, and one-direction partners recover the whole list.
FC49 asks about shorter messages.

**FC42–43.** [Forgetting by local identifications](../complexity/foundations/local-erasure.md)
has an exact prefix code criterion per output. A full tree of
reverse histories meets the coding bound. Its vertices share
objects, and a four-cycle constrains the number of branches
that can operate together. FC50 asks whether allowing further
losses can beat the deadline.

**FC44–48.** [Recovering the rule from counts](../complexity/foundations/cascades.md)
started with an example where a global reversal preserves every
count while changing extinction. The converse holds. Local
orientations follow from triples, and longer paths of reciprocal
arrows synchronize their choices. We found pairs distinguished
by just four live sets. This makes quartic cost necessary for
fixed queries and a boundary argument makes it sufficient.
Adaptive reconstruction costs linear queries via an approximate
graph followed by exact repairs. FC51 asks to achieve this with
polynomial computation. Separate suppression of rows gives a
second way to recover the full rule, including the reversal.

**Scope and replay.** The three notes credit and restate the
relevant starting results from the companion collection `alien`.
The constructions and lower bounds here concern specific finite
models. Run `.venv/bin/python -B research/track.py --check FC`.
The checks include both devices at all 256 starts, exact path
optimization on 66 spaces, 300 eligible four-cycle tests, all
208,440 labelled rules at size seven and the long path examples
through size fifteen. They support the proofs on finite instances.
Independent review and priority checks remain open.

## 14 December 2026 · Computing the tests and keeping the answer

**FC51 and FC53.** [Efficient counts](../complexity/foundations/efficient-counts.md)
closes the decoding gap for critical observers. Instead of
enumerating possible graphs we score a list of partitions.
On groups whose degrees are fully accounted for, measurements
on the opposite side can be added. Coin weighing decodes many
of them in parallel. FC57 asks whether one can dispense with
the degree data. The [decoder](../complexity/foundations/count_decoder.py)
takes only the permitted oracle, including in the orientation step.

**FC50, FC52 and FC54.** [Erasure rates](../complexity/foundations/erasure-rate.md)
separate the three-contact case. A block with loss lengths
one, two and two gives a faster rate. Discounted sums on connected
components bound all histories, including overlapping histories.
The first-loss count bounds reuse of one apparatus and a line
feeding a ring meets the space and time bound.

**FC55–56.** Replacing the absorbing two-cycle by a fixed point
requires extra time at three contacts. A bound on the number of
names revealed in reverse classifies the possible persistent
displays. The output must coincide at the deadline in every case.
FC58 asks how multiple prescribed outputs interact.

**Checks.** Run `.venv/bin/python -B research/track.py --check FC`.
The decoder checks include all 4,738 legal gap permutations in
one eight-name order, 40 long-path examples and 100 more general
graphs. The erasure checks include direct row quotients, all
four-object tables with rows of size at most three, and relaxed
component inequalities at 51 discounts. Independent proof review
and a comprehensive literature comparison remain outstanding.

## 14 December 2026 · Shared answers and hidden interference

**FC58–59.** [Two outputs](../complexity/foundations/shared-outputs.md)
with two disjoint pairs apiece admit a sharp intersection test.
The bound counts how many names a reverse computation can reach
when at most two rows still mention outside names. The case of
two parallel chains requires following both alternatives together.
A different construction gives a failure first visible on any
prescribed number of requests, allowing one answer a growing
choice of representations. FC62 asks about a fixed two pairs.

**FC61.** A partner legal for every possible hidden answer can
test membership of two names at once. This recovers precisely the
support. A graph of omitted queries characterizes fixed lists.
The compatibility oracle here asks about existence of a joint
implementation. Its calls are a different resource from ticks.

**FC57 and FC60.** [Hidden degrees](../complexity/foundations/hidden-degrees.md)
are handled by testing separate source and target partitions.
A simple two-by-two example masks a conflict when only the target
is split. A short list of colorings exposes a constant fraction
of the conflicts without knowing any individual degree. The
result extends to subadditive measurements. FC63 asks for the
nonadaptive cost of learning pair scores.

**Replay.** Run `.venv/bin/python -B research/track.py --check FC`.
The tests check local row tables and all fixed lists on six
candidate names. The decoder was checked against both rank and
matching oracles on every support between two triples, plus
weighted grouped graphs. Its asymptotic guarantee has large
constants. A switch to direct search cut the calls on the
160-name cycle from 68,943 to 2,468. Independent review remains
open.

## 14 December 2026 · Three tests of a resource description

**FC49 and FC64.** A message can change the adjacency of the
remaining candidates. [Short feedback](../complexity/foundations/message-shape.md)
uses an explicit cycle and duplication of directions to give
the sharp one-bit exponent. A different construction with
triangles separates two systems that agree under every
independent full-feedback comparison. The exact costs use
paths as well as connected components. FC68 asks for the
largest relative saving with two bits withheld.

**FC62.** [Compatibility with two pairs per answer](../complexity/foundations/bounded-obstructions.md)
has a finite test. A long induced path would have to feed
a central cycle through neighbors with very few spare row
entries. Two neighbors with spare entries cannot supply both
entrances. The resulting bound counts an entire graph ball
and is very loose. FC69 asks about minimal obstructions.

**FC65–67.** [Fixed score tests](../complexity/foundations/fixed-scores.md)
first localize disagreements even with unbounded rational
nuisance values. The proof guesses a basis of the equality
constraints instead of counting possible instruments. Short
witnesses give a fixed list for ordinary graph scores.
In general a logarithmic message selects a small second
batch. If the instrument can depend on the sampled list,
private connected sets can conceal an extra edge. FC63
remains open for structured deterministic lists.

**Replay.** `.venv/bin/python -B research/track.py --check FC`
passed 23 local checks and one prerequisite. The new checks
cover 10,416 translation classes per search on nine buttons,
40,368 local row comparisons, all 2,048 intersection patterns
on a chain of thirteen answers, and exact score examples.
These checks test finite steps. The asymptotic proofs still
need independent review. The fixed-list proofs give no practical
decoding time guarantee.

## 14 December 2026 · Three ways to spend a short message

**FC70 and FC68.** [Linear feedback](../complexity/foundations/linear-penalty.md)
can be compared to a single nonlinear cell. Put formal
endpoints and a physical displacement on every move. A greedy
basis splits into a tree and kernel returns. The sharp
additive penalty follows by clearing selected buttons from
the return paths. Four-point cells tile by translation,
and a short-cycle analysis gives the sharp limiting ratio.
FC75 asks about ratios at larger shortfalls.

**FC71.** [Seven answers per test](../complexity/foundations/seven-answers.md)
suffice. The first argument counted a ball in the intersection
graph. Grouping display edges instead makes every branch with
three contacts rigid. The remaining path case uses the
outside-name lemma at both ends. FC69 now asks for a number
between three and seven.

**FC72–74.** [Moving tests](../complexity/foundations/moving-tests.md)
came from trying to combine many increment queries into
one walk. A monochromatic rectangle prevents a fixed short
walk from splitting two pairs together. Two passes let
a reader select a batch of tests. With fewer readings the
controller must concentrate flips on two regions at once.
The lower bound keeps two fictitious edges consistent with
real inputs until both regions receive attention. FC76
asks for intermediate reading budgets. FC63 still counts
arbitrary subset queries with free jumps.

**Replay.** `.venv/bin/python -B research/track.py --check FC`
passed 26 foundations scripts and one prerequisite. The
checks compare travel on 196,358 four-point cells and
3,100 eight-point examples, replay 28 sharp block walks,
enumerate 79 connected simple seven-edge graphs and test
the two measurement protocols on 10,080 ordered cases.
The finite checks do not certify the general proofs.
Independent review remains open.

## 14 December 2026 · Three independent starting questions

Three readers chose their own problems after surveying the
complexity work. The first asked why a machine displaying the
current bit might keep an extra bit. The second asked what
survives a noisy comparison with a borrowed strip. The third
returned to the unresolved state count in the reset experiment.

**ER176–179 and ER183.** [Correlated streams](../complexity/erasure/correlated-streams.md)
admit an exact interval rule for linear inputs and arbitrary
causal machines. One expensive prediction can come free beside
others. [One masked dependence](../complexity/erasure/one-dependency.md)
led to a stable classification of one spare bit. The separate
trajectories charge information loss including cleanup. There
is no identification of those units with thermodynamic work.

**ER180–182 and ER184.** [Compatibility across cuts](../complexity/erasure/compatible-cuts.md)
arose from checking the equality condition of the first identity.
With one extra audit bit the individual minima coexist. With two
the next minimum can be squared. The [fixed tolerance example](../complexity/erasure/spending-loss.md)
combines quantization and a random parity of one index. It
lets the later width fall to two in isolation, and spends most
of the error allowance there. The earlier two-request example
still matters since it tolerates slack. ER186 asks to separate
the two causes. Compare [TM1](../complexity/complexity-field-test/promise/timing.md)
on promised words and a single terminal answer.

**FC37, FC77 and FC80.** [Folding](../complexity/foundations/folding.md)
moves many starts to the same root. A rank bound over many
cuts gives a converse even with early abandonment. Separating
the number of starts from the size of a verification word
gave [matching costs](../complexity/foundations/order-memory.md)
even below the state budget for fastest testing. FC82 concerns
actual communication on unsuccessful attempts.

**FC78–79, FC81 and FC83.** [A noisy reference](../complexity/foundations/noisy-return.md)
led to two ways of restricting access to the output strips.
[Using returned bits as a hash seed](../complexity/foundations/private-addresses.md)
keeps a short data summary from exposing a changed site. A
signed collision estimate works with either adaptive inspections
or a bounded conversation before writing. FC83 handles noise
tending to zero. FC84 asks about correlation tending to zero.

**Replay.** The FC track passed 29 scripts and a prerequisite.
ER184 and ER185 with dependencies exercised all four new
erasure checks. FC83 was replayed after adding the small-noise
test. The checks include 2,211 linear cases against exhaustive
causal optimization, 528 earlier partitions in the square
example, all 65,812 functions of one to four inputs in the
polynomial comparison and all 4,140 partitions of eight indices
in the probability and parity bounds. Four compressed tests
sum exact reset mixtures. The smallest noisy experiment enumerates
all one-bit summaries. These are finite checks of proof drafts.
Independent review of the general bounds is still needed.

## 14 December 2026 · A time cost and a memory cost for composition

Three independent readers chose the exponent of simultaneous
device replacement, calibration of Shannon scores and the cost
of cancellation. In parallel we tested the previous memory
example with the allowance doubled. Two results justify
following up on composition even after this wider search.

**DT81 and DT162.** [One protected transcript per strategy](../complexity/structural-complexity/hidden-bank.md)
gave a nearly cubic cost for one required Boolean output.
The first example has huge addresses. In [the second](../complexity/structural-complexity/omitted-column.md)
one omission per copy suffices. The same missing column
can avoid the fictitious all-miss paths for every possible
row. Queries into partially read copies looked problematic.
One extra exceptional row with its column outside the
entire transcript handles all of them. A code with many
possible initial zero replies then reduces address length
to logarithmic. Relative overhead can vanish uniformly
over search tasks. DT163 asks about exact equality and
DT164 about the remaining logarithms in depth.

**ER186–187.** [Two checkpoints](../complexity/erasure/advance-answers.md)
admit a table of answers and quantized predictions when the
first budget is large. When it is small one can retain the
whole earlier state. For necessity, the first checkpoint
must combine types of histories almost bijectively. Fixing
a Gram matrix and using orthogonal projections forces the
histories to originate in the same array. The later state
can then be decoded many ways. The sharp exponent is $2^s$
for fixed separation $s$, sufficiently long audit and
sufficiently small fixed positive tolerance, even with twice
the individual allowance. ER188 concerns shorter audits.

**DT166–169.** [Tilting the input distribution](../complexity/structural-complexity/tilted-entropy.md)
improved the precision bound for one missing split. Minimax
and a short sample turn it into an approximate randomized
replacement. Two examples cover every prior and every depth.
The sharpness examples need only two calls for exact recovery.
DT165 asks whether substantial computational expense can
remain hidden at this precision.

**RU27–30.** [Counting traffic through gates](../complexity/galactic-hints/path-concentration.md)
gives a bound for every set of requested rows. It forces
concentration for almost all outputs even if some paths
have huge absolute weights. Under bounded average weight,
the path endpoints carry mutual information about one
another. The proof leaves the bounded first-moment question
RU19 open. It is independent of any proposed fast circuit.

**Replay.** The registered checks for DT162, DT165, RU30 and
ER187 passed, including their dependencies, 22 scripts in all.
The new cases include 40,000 omission traces, 5,103 recovery
cases, 1,280 partial-copy completions, 1,355,893 half-slot
assignments, 96 rational circuit comparisons, 30 exact entropy
identities and 318 rigid arrays. A negative control finds a
false recombination when the common Gram matrix is removed.
The original trial of consecutive coefficient rows failed
a rank test. The checker now chooses rows by excluding the
current spans as required in the proof. These finite checks
do not independently verify the general proofs or establish
priority.

## 15 December 2026 · A hierarchy in the number of deadlines

**Composition.** [DT163](../complexity/structural-complexity/exact-depths.md)
settles the exact standalone question. On a short path the
simulator can pretend every flag is a hit. A longer path
repays a private key by inspecting a batch of future guesses.
An early stop with no repayment is the delicate case. The
first weighted flag pays for a lookahead, and an unused
suffix of the depth budget can cover the key. This argument
uses longer probe addresses than DT162. DT175 asks for both
strengthenings together.

[DT170 and DT176](../complexity/structural-complexity/deadline-levels.md)
grew out of asking how many deadlines are needed in the
timing proof of DT78. Rounding suggested the exponent
$2+1/q$. For the converse, a tree of representatives keeps
the source cost small even when private inputs can produce
arbitrary extra hits. A uniform active leaf charges each
delayed table in proportion to the number of leaves below
its node. An additional key on the very deep part of each
tree replaces a truncation argument and gives stretch tending
to one. The lower bound permits unrestricted probe addresses.
DT174 asks about exact preservation for multiple deadlines.
DT177 asks about the remaining log log factor for strictly
quadratic cost.

**Information.** [DT171–173](../complexity/structural-complexity/universal-entropy.md)
give the address cost of universal one-call Shannon menus
and a hidden hard bit through any fixed number of calls.
A random permutation cut at a uniform position handles
diffuse tails better than a fair split. Many cuts need an
exchange argument at the optimum before prescribing heavy
atoms. The precision constant grows with the horizon. DT165
remains open for a single absolute constant at every budget.

**Reversibility.** [ER189–191](../complexity/erasure/explicit-orders.md)
give explicit hard orders via an expander and two paths.
With enough workspace one leftover bit saves a linear number
of reads. Typical orders with sublinear workspace require
nearly two visits on fixed schedules. An adaptive improvement
would have to leave linear entropy visible in a coarse record
of the read addresses. ER169 now asks whether such variation
can actually help.

**Replay.** The dependency checks for DT174, DT177, DT165
and ER169 cover 17 distinct scripts. They include 108,956
deadline sets, 1,196,160 small tournaments, 105,000 chain
probes, 14,745 optimal multi-bin assignments, 16,384
exhaustive cuts and 18,976 exact joint evaluations. These
are finite checks of proof ingredients. The general arguments
are proof drafts and priority has not been established.

The growing-horizon check initially assumed that a cost ratio
doubles at each sampled step. The exact growth factor includes
a squared ratio of logarithms. The corrected check uses integer
cross-products and the lower bound $2(8/9)^2>3/2$ throughout
the sampled range. The proof only needs divergence.

## 15 December 2026 · How much variation in a computation is useful?

**Composition.** [DT177](../complexity/structural-complexity/deadline-threshold.md)
settles the logarithmic number of deadlines needed for a
quadratic guarantee under bounded stretch. A failure skips
a whole interval of candidates proportional to the cost of
that attempt. Charging jumps by the deepest region of a
tree reached lets the proof retain only a short path prefix.
An index into a family of matrices handles the resulting
mixture of dense and sparse requirements. Charging every
possible test along the original path would lose the bound.

[DT181](../complexity/structural-complexity/exact-levels.md)
answers DT174 and DT175. For fixed numbers of deadlines,
the sharp exponent holds with exact agreement and logarithmic
addresses. The proof gives each device its own projection
of the helper label, limits the shapes of the hit sets and
reduces the cost of earlier data after buying a new key.
[DT182](../complexity/structural-complexity/random-omissions.md)
shows why the same deterministic lower bound fails with private
coins. A random omission is cheap to retry. Guessing a useful
key still takes many calls. The result concerns the examples.
DT183 asks for a universal randomized bound. DT184 asks
whether the logarithmic threshold of DT177 survives exact
preservation for growing numbers of deadlines.

**Information.** [DT178–180](../complexity/structural-complexity/anchor-entropy.md)
put one share of the prior on each of several individual names
and reserve a single share for a distribution of other names.
Comparisons with all probes at every depth force bounded
randomized cost for every predicate. With only one added
predicate, scores at two depths suffice for logarithmic cost.
The hard distribution argument applies indistinguishability
to the union of the tests down a path in one step. Paying
separately for each mask would give a weaker bound. The
constant versus logarithmic gap remains DT165.

**Read addresses.** [ER192–195](../complexity/erasure/visit-counts.md)
answer ER169. The adaptive schedule spends extra visits on
the smaller of two complementary sets in each chunk. Parity
corrections are available during the other order's mandatory
reads. A second construction uses masked coefficients and
a reversible schedule whose completion time can vary.
Typical orders require linear variation even in the total
visit counts for any constant saving at sublinear space.
ER196 asks about larger savings and ER197 about exact
reversibility in sublinear space.

**Replay.** The checks for DT183, DT165 and ER196 with their
dependencies passed, 22 distinct scripts. The new cases
include 17,011 interval walks, 34,770 repaired words, 5,512
retry arrays, 240 adaptive key trees, 97,029 leaf allocations,
196,560 tilted-set comparisons, 120 recursive packing trials,
18,976 order and input cases, and 256 reversible transitions
checked on all 2,432 configurations. These are finite tests of
ingredients. The asymptotic arguments are proof drafts and
priority has not been established.

## 15 December 2026 · Holding the error coefficient fixed

**Information.** [DT185–187](../complexity/structural-complexity/protected-samples.md)
resolve DT165. A finite representative sample can stay in
one leaf while nearby probes realize every code needed on
the remaining names. Several names per leaf let the test depth
depend only on the precision coefficient $C$.
[DT188 and DT191](../complexity/structural-complexity/balanced-cells.md)
give order $\log C$ as $C$ grows.
A dense model argument works even in conditioning cells
the simulator cannot recognize. This removes nesting using
two-sided depth-one comparisons. DT192 asks which leading
constant is right. The result gives a randomized simulator
for each requested probe. Error across a long run requires
separate accounting.

**Composition.** [DT183 and DT189](../complexity/structural-complexity/hidden-rows.md)
use nested attempts on hidden rows, with whole inputs fixed
before private coins. Polynomially many stored bits suffice.
The number of available probes remains large. DT190 keeps the
short-address question separate. [DT184](../complexity/structural-complexity/exact-threshold.md)
proves the exact logarithmic threshold in the deterministic
model, charging a cheaper gate to the initial work needed to
open it. Both proofs compare deterministic standalone tests.

**Adaptive reads.** [ER198–200](../complexity/erasure/sparse-cuts.md)
narrow ER196 to four thirds versus three halves of a pass.
Sampling a small group of private addresses and dividing by
the number of possible groups improves the counting estimate.
The count vector on either list alone requires linear entropy
below five thirds with fixed slack. ER197 remains open.

**Replay.** Passed DT190, DT184, DT192 and ER196 with their
dependencies, 28 distinct scripts. The new checks include
6,710 conditional row exposures, 64 adaptive field transcripts,
adaptive coded-block prefixes, 65,814 pattern families,
26,136 special leaf allocations, 4,706 separating mixtures,
7,440 run decompositions and 35,504 weighted rectangles.
These check finite ingredients of proof drafts. No priority
claim or formal verification is intended.

## 15 December 2026 · Discounting, reliability and the requested answer

**Repetition.** [DT193–194](../complexity/structural-complexity/many-answers.md)
use the derivative of the discounted score to give proposed
limits for (3), (5), (6) of Suruga's August 2026 preprint.
The hard-cap success exponent for all answers follows from
a policy chosen for a guessed histogram, tilting the successful
runs and rounding counts down within each group. Independent
review in this session checked the derivative and histogram
arguments. External mathematical scrutiny is still needed.

**Composing individual calls.** [DT195](../complexity/structural-complexity/long-computations.md)
turns parity into a necessary and sufficient test for a bounded
limiting rate without private representations. The worst
rate is a supremum over probes. Restarts are needed to make
the upper bound uniform over arbitrary finite menus. A cube
of raw bits encoding sparse errors shows the limits of the
Shannon comparison even at exponentially high precision.

**Counting.** [DT196–198](../complexity/structural-complexity/count-boundaries.md)
address two-sided OR and majority. A conditional frequency
argument recovers a one-sided policy for OR. Exact resolution
of almost every slot is necessary on a nonvanishing fraction
of runs for adjacent layers far from both endpoints. DT199
asks about fixed positive thresholds above one.

**Other branches.** [DT200–201](../complexity/structural-complexity/shared-vector.md)
close one logarithm in DT164 by committing an entire fresh
block after a round of simultaneous misses. [ER201–203](../complexity/erasure/marked-visits.md)
settle the three-halves bound under recoverable visit
designations. The unrestricted gap and ER197 remain open.

**Replay.** DT194, DT195, DT199, DT164 and ER196 passed with
their dependencies, 30 distinct scripts. New checks include
2,910 discounted cap comparisons, 2,548 rounded histograms,
1,969 planted likelihoods, 754 mode and adjacent-mass tests,
12,285 one-bit OR layers, two-sign transcript checks, hidden
order completion and prefix extension, and 50,557 weighted
rectangles. A first toy test used fewer available indices than
addresses. Restricting the test to the construction's parameter
range leaves an unused index as required. All checks are
finite tests of proof ingredients. No priority claim is made.
