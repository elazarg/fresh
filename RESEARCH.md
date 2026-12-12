# Mathematical search notes

## 12 December 2026 · Can topology rank theories in any order?

Three finite gauge theories can have the same number of states on every closed surface, agree on the trace of every motion through genus three, then rank A above B above C at genus four, B above C above A at genus seven and C above A above B at genus ten. Each motion fixes integral homology. The construction realizes any finite table of rankings. Within the family, winning or tying in every column is equivalent to having at least as large a partition function on every closed oriented three-manifold. A pair of groups of order $3^{14}$ first separates in genus four with a gap of $4368\cdot 3^{66}$ fixed states. [Proof, precise scope and checks](geometry-physics/gauge-orders/NOTES.md)

An independent AI review checked all 387,420,489 terms of the genus-four example by symmetry. A follow-up gives a single motion whose consecutive powers realize any prescribed finite sequence of rankings. Another shows that the fusion rules recover the group within the family. [Cyclic covers](geometry-physics/gauge-orders/covers.md) · [Particle fusion](geometry-physics/gauge-orders/fusion.md)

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
