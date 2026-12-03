# Where else pricing wires could be used: a survey (3 December 2026)

Question from the owner: the method of the galactic proofs, in which a computation is drawn as
wires between sites and each wire is charged a distance for every bit it carries, should be
useful for other problems, possibly unrelated to the ones it has been applied to. Survey the
possibilities systematically.

This follows [`NOTES.md`](NOTES.md) (what the method is) and [`TRANSFER.md`](TRANSFER.md) (a
first list of transfers, and what a recursion does to a saving). It does three things: splits
the method into five parts and says what each part needs from a new setting; gives four rules
that say quickly where the new parts cannot help; and goes through the kinds of problem by what
plays the role of the wire.

Tags: **read** = read in the source this session or in the earlier notes; **searched** = the
statement was confirmed by a search summary, the paper itself not opened; **recalled** = from
memory; **computed** = `experiments/survey_probes.py`; **derived** = a short argument given here;
**reading** = my interpretation. No proof from the preprints was verified.

## Summary

* **Two of the five parts are old.** Charging a wire by bits times distance, and treating the
  distance as a free variable to optimise, is already the standard theory in at least six fields
  under other names (table in section 3). What is specific to this autumn is the other three
  parts used together: a bound for every price becomes an algorithm, the prices have a geometry,
  and a crossing of two wires costs less than its face value.
* **Four rules exclude most places quickly** (section 2). The new parts can only help where there
  are at least three sites with a cycle among them, where signed sums can be added up exactly at
  the cost of their number of terms, where the old bound was a property of a class of methods
  and not a count of outcomes, and where cuts leave room.
* **What survives** is a shortlist of eight (section 6). The ones I would try first: the
  external-memory bounds that rest on the same assumption as the sorting bound that fell; a width
  for sums of products that counts both directions; a price theory for memory held over time,
  where the crossing identity has existed since 1986 but nothing else has; and a link to an open
  problem of Gromov on finite sets of points in spaces of nonpositive curvature.
* **Computed here.** On a k × k grid of sites the transposition can be routed at exactly the rate
  of a cut bound (k = 2 to 6 exactly, 7 to 9 in floating point), so combining messages gains
  nothing there. Cutting the wires of a quantum circuit by sampling costs face value in the
  exponent for every shape of network. Arithmetic without subtraction admits no cheaper crossing.

## 1. The method in five parts

| part | statement | what a new setting must supply |
|---|---|---|
| **A. Accounting** | Work inside a site is free. A wire is charged (bits) × (distance between its ends). | Sites, and a reason the cost of a method is at least something that multiplies across a cut: a rank, a number of states, an entropy. |
| **B. The price is a variable** | Every admissible distance gives a bound; the best bound is an optimisation over distances. | Relaying. If a site can forward what it receives, the distance obeys the triangle inequality, and nothing else is assumed. |
| **C. Duality** | A bound that holds for every price is attained, for many copies taken together. | Instances can be put side by side and offered as alternatives, and cost should then add. With linear resources this is linear programming and gives the method explicitly. With ranks it is Strassen's theorem, by compactness, and gives no size. |
| **D. Geometry** | Only some distances occur (nonpositive curvature), and a label shared by several sites has its own cost (the mean width of their hull). Exponents become extremal problems about a few points. | A second inequality on prices, independent of the triangle inequality. In the tensor case it comes from part E. |
| **E. The swap** | Two crossing wires equal a signed sum of terms, each cheaper when its cost is counted in both directions together. The two directions are the two orders of a product of operators (Anthropic's ETH paper, Appendix H). | Exact subtraction, and a way to add the terms up at a cost equal to their number. |

Parts A to C need no algebra. Part E needs it, and part D inherits it.

## 2. Four rules that exclude

**R1. Two sites have one price.** With two sites every price is a function of the rank across the
one cut, so nothing is hidden. The same holds when the sites form a tree, because every message
has one route. (derived) An example where the face value is a theorem: exchanging two quantum
systems between two parties costs exactly two shared pairs (Collins, Linden, Popescu 2001;
recalled). Every gain this autumn involves at least three sites joined in a cycle; the matrix
multiplication exponent is the statement about the triangle.

**R2. No exact cancellation, no cheaper swap.** Three versions.

* *Arithmetic without subtraction.* Let c·[x = v][y = u] = Σ A_i with all A_i entrywise
  nonnegative, x, y, u, v ranging over N values. Each A_i vanishes off the support of the
  crossing, so in both directions it is a partial permutation matrix, of the same rank s_i in
  both, and Σ s_i ≥ N². With T terms the largest has s_i ≥ N²/T. Counted as in the ETH paper
  (the logarithms of the two ranks, plus the bits that name the term in each direction: one each
  for two terms, log T each for T terms) it takes at least 2 log T + 2 log(N²/T) = 4 log N bits,
  the face value. (derived) This covers nonnegative reals, the
  Boolean OR/AND semiring and (min, +). It agrees with the known exact lower bounds for monotone
  computation of matrix products and permanents (Kerr 1970, Pratt 1975, Jerrum and Snir 1982;
  recalled).
* *Signed sums that are sampled.* If the terms are sampled instead of added up, the number of
  samples grows as the square of γ, the sum of the absolute values of the coefficients. For the
  wires of a quantum circuit γ is known: 2^(n+1) − 1 for n parallel one-bit wires, when the two
  sides may exchange classical messages (Brenner, Piveteau, Sutter 2023; searched). For a
  network of wires of dimension q between several fragments, the squared overlap of the network
  state with any product state is at most q^−(number of wires), because contracting tensors of
  unit norm gives at most 1 (Cauchy–Schwarz, one vertex at a time). By the usual bound of γ
  through this overlap, γ ≥ 2 q^(wires) − 1, against (2q − 1)^(wires) for cutting one by one.
  (derived; the overlap computed for the triangle and K4.) The exponent is the face value for
  every shape; only a constant per wire is open. Nothing like ω < 3 can appear.
* *Data that cannot be combined.* Outputs of a random oracle, or keys seen only through
  comparisons. In the random-oracle model the cumulative memory of a computation equals its
  pebbling cost (Alwen and Serbinenko 2015; recalled).

**R3. A bound that counts outcomes is a true price.** log n! comparisons to sort, log n! switches
in a network that must realise every permutation, the logarithmic bounds for oblivious memory and
for partial sums in the cell-probe model. These measure the information in the answer or in the
transcript and do not assume how the data moves. The bounds that fell assumed that records, wires
or address fields travel whole.

*Refinement (3 December, from the first follow-up, `followups/external-memory-transforms/`).* A
count of outcomes is divided by the outcomes of one step, and the rule protects a bound only if
that divisor is a property of the machine too. Aggarwal and Vitter's bounds for permuting and
for permutation networks in external memory count N! outcomes but allow C(M, B) outcomes per
block transfer, which is the assumption that records move whole. With blocks that may hold any
B·w bits the same count gives one pass. So R3 does not protect those bounds; it protects log N!
switches and one pass over the data. In the notation of `../complexity-generators/NOTES.md`
(section 7): a bound is a rate "what is asked / what a step supplies", and it is as safe as the
second generator.

**R4. Cuts cap the gain.** A coded scheme still obeys every cut bound, so where the obvious
method is within a factor f of the cuts, f is all there is. For flows on undirected networks f is
at most logarithmic (Linial, London, Rabinovich 1995; recalled). For the transposition on small
grids and hypercubes f is exactly 1 (computed, section 5).

## 3. What each field already has

"std" means the part is standard there under another name; "new" means carried over this autumn.

| kind of wire | A | B | C | D | E |
|---|---|---|---|---|---|
| Links, routed messages | std | std: Iri; Onaga and Kakusho 1971 | std: linear programming | std: all metrics; cuts alone suffice exactly when ℓ₁ distances do | not applicable |
| Links, coded messages | std | std: entropy bounds | partly: products amplify a finite gap | **open**: which distances? | new (October) |
| Shared entanglement, tensors | std | std: spectral points | std: Strassen | new | new |
| Shared classical keys | std | std: partition bounds | std | std: polyhedral, tree packings | not needed when all parties want the key: bounds attained |
| Shared summation indices | std: treewidth | **open** | — | **open** | new (the ETH algorithm) |
| Memory held over time | std: pebbling | **open** | partly: Robere and Zuiddam | **open** | std since Barrington 1986 |
| Physical wires, fixed distances | std: Thompson 1979 | std: spreading metrics | — | fixed by the hardware | no for the transposition on small grids (R4, computed) |
| Dependencies in a restricted model | std: Nisan; monotone bounds | std: formal complexity measures | std: Robere and Zuiddam | blocked | no without subtraction (R2) |
| Statistical dependence | std: transport cost | std: Kantorovich | std: Rényi divergences | — | — |

The model case is the first row. A set of flows can be routed in a network if and only if, for
every distance d on the nodes, Σ capacity × length ≥ Σ demand × distance (searched; the "Japanese
theorem"). That is parts A, B and C with nothing left over, and when the flows can be routed the
linear program returns the routing. The tensor theory is the same statement with ranks in place of flows. Two things
change: the duality stops being constructive, and not every distance is a price.

A second anchor from before this autumn (which functionals are proved to be prices: searched;
their values on wires: derived): in the proved theory of tensors the known prices, restricted to
wires, are star-shaped. Each site u has a length θ_u and a wire between u
and v costs θ_u + θ_v (Strassen's support functionals; the quantum functionals of Christandl,
Vrana and Zuiddam). Candidates for more general ones are indexed by families of cuts that must
be *non-crossing*. Star and cut prices give only ω ≥ 2. The claims of this autumn are about
prices beyond those.

## 4. Catalogue, by what the wire is

### 4.1 Links that carry messages

| setting | what is known | verdict |
|---|---|---|
| Routing many flows | The model case above. | Nothing to add. |
| Coding on undirected networks | Refuted as a face value in October (`TRANSFER.md`). The gap is at most logarithmic (R4). | Open: the set of distances that are prices for coding. It contains the cut metrics and is smaller than all metrics. On grids there is no room for the transposition; see section 5 for the smallest instance with room. |
| Broadcast with side information (index coding) | A finite gap between two kinds of code is amplified to a polynomial one by a product of instances (Blasiak, Kleinberg, Lubetzky 2011; recalled). | Precedent for "one finite instance, then a product". |
| Repairing a failed disk in coded storage | The cut bound is not attained when the lost data must be restored exactly; shown by a computer search over entropy inequalities (Tian 2014; recalled). | Precedent for finding the finite instance by computer. |
| Computing a function of inputs spread over a network of given shape | Lower bounds that depend on the shape, obtained by embedding the network's distances into ℓ₁; for some functions the cost is n times the shortest tree joining the terminals (Chattopadhyay, Radhakrishnan, Rudra 2014; searched). | **Candidate.** The embedding step loses a factor. Part B applied directly, with the price as the variable, is the natural replacement. |
| Words moved between processors in loop nests | The exponents of a Hölder–Brascamp–Lieb inequality solve a linear program, and its dual gives the optimal blocking of the loops (Christ, Demmel, Knight, Scanlon, Yelick 2013; searched). | Part C in constructive form, in practical use. |

### 4.2 Shared keys, randomness, entanglement

| setting | what is known | verdict |
|---|---|---|
| Two parties | One price. | Excluded (R1). |
| Many parties, pure states, local operations that may fail | This is the tensor theory. | Home ground. |
| Many parties, classical secret keys from pairwise keys | The rate is a packing of trees that join the parties, exact when two or all parties want the key (Nitinawarat and others 2010; searched). | Same picture, different arithmetic. A triangle with one pairwise bit on each side yields 3/2 shared bits here, and in the tensor setting a triangle yields 2 (Strassen; recalled). The price cone is polyhedral, and when all parties want the key every bound is attained by an explicit scheme. |
| Many parties, local operations and communication, with success probabilities | A spectrum theorem exists (Jensen and Vrana 2019; recalled). | **Candidate** for part D: which distances between sites do its prices allow? I found nothing on this. |
| Cutting wires of a quantum circuit | See R2. | Excluded for the exponent. |
| States whose entropies are minimal cuts (random tensor networks, holographic states) | Entropy of a region equals a maximal flow of "bit threads" (Freedman and Headrick 2016; recalled). Inequalities for such entropies are proved by exhibiting a combinatorial map. | Cut prices only. A generic network is flat in the trivial sense; the interesting prices need structured tensors. |

### 4.3 Shared summation indices

| setting | what is known | verdict |
|---|---|---|
| Counting solutions of constraint problems | The ETH algorithm. | Home ground. |
| Width of one elimination order (treewidth and relatives) | The cost of the standard method for constraint problems, inference in graphical models and contraction of tensor networks. A barrier is known for any method that contracts along one tree (`TRANSFER.md`, item 3). | **Candidate.** No width is yet defined that counts a crossing in both directions. The recursion of the ETH paper is stated for complete graphs with equal edges; what it gives on a sparse network is not worked out. |
| Database joins | The price is an entropy function on sets of attributes. A proof of an entropy inequality is turned, step by step, into a query plan (Abo Khamis, Ngo, Suciu 2017; recalled). A later width adds matrix multiplication as extra terms (Abo Khamis, Hu, Suciu 2025; searched). | Part C in constructive form. **Candidate, modest:** one program over entropy prices and tensor prices together. It would re-derive the known width; a gain is not clear. |
| Counting matchings in graphs drawn with crossings | A crossing gadget that does not exist is written as a combination of a few that do, and every term is solved the same way (Galluccio and Loebl 1999; Curticapean and Xia 2015; cited in the ETH paper). | Precedent for part E without the choice of direction. |
| Knot polynomials | The single-bit crossing identity [x = v][y = u] = [x = u][y = v] − [x ≠ y](−1)^x [u ≠ v](−1)^u is Penrose's binor identity, the skein relation of the Kauffman bracket at its classical value. (reading; identity computed, also modulo 2) | Precedent. The ETH paper notes this identity already leaves a gain when counted by ranks. Unlike the eight-square identity it has no factor 2, so it holds in every characteristic. |
| Detecting a small pattern in a graph | The exponents found this autumn for cycle tensors are rates of conversion between resources shared by many parties. | **Not a candidate as stated.** They are not running times: a product of five matrices is computed by four products of two. |
| Approximate inference with nonnegative weights | — | Excluded (R2). |

### 4.4 Memory held over time

A value computed at time s and used at time t is a wire from s to t. The bits crossing a time
cut are the memory in use, and Σ bits × duration is the cumulative memory.

| setting | what is known | verdict |
|---|---|---|
| Bounded memory | The face value was a conjecture: programs of constant width cannot compute majority in polynomial length. Barrington refuted it with commutators, that is, with the two orders of a product (searched). Later: three registers suffice for formulas (Ben-Or and Cleve 1992), a full disk can be borrowed and restored (Buhrman and others 2014), tree evaluation in space log n · log log n (Cook and Mertz 2024), time t in space √(t log t) (Williams 2025). (recalled) | Part E was found here forty years ago, by the same mechanism: a relation between the two orders of a product. Barrington uses a commutator of two 5-cycles; Ben-Or and Cleve use [e₁₃(g), e₃₂(h)] = e₁₂(gh) for elementary matrices (their four register steps, checked by hand); the ETH paper uses L_x L_v + L_v L_x = −2 [x = v]. Parts B and D have no counterpart: there is no theory of prices for memory over time. **Candidate.** |
| Why R1 fails here | In space, a tree of sites forces every route. In time, nothing forces a value to be carried across a cut, because the input can be read again. The pebbling count was a property of a class of methods. (reading) | The nested case, which is trivial in space, is the open one in time: is tree evaluation in logarithmic space? |
| Data structures | Bits that must pass from the updates in one interval to the queries in the next, charged once at each node of a balanced tree over time (Pătraşcu and Demaine 2004; recalled). | One fixed tree-shaped price, and a true one (R3). Optimising the price appears to change constants only. (reading) |
| External memory | The sorting bound fell (`TRANSFER.md`). The paper that proved it (Aggarwal and Vitter 1988) proves bounds for the Fourier transform, permutation networks and matrix transposition under the same assumptions. (recalled) | **Candidate, adjacent.** The interchange routine and the new Fourier circuit are the two ingredients. |

### 4.5 Physical wires, distances given

| setting | what is known | verdict |
|---|---|---|
| Chip area and time | Area × time² is at least the square of the information that must cross a bisection (Thompson 1979; recalled). | A true price (R3). |
| Energy as bits × distance on a grid of processors | Sorting n keys costs about n^(3/2) (the "spatial computer" model; recalled). | Excluded for the transposition, where cuts decide (computed). For other permutations small gaps between routing and cuts occur (section 5). Otherwise open only for tasks that compute. |
| Arranging a graph on a line or grid | Lower bounds by distances that must spread the nodes apart (Even, Naor, Rao, Schieber 2000; recalled). | Part B is the standard method. |
| Moving qubits on hardware | Exchanging neighbours step by step, against teleporting through measured ancillas, which moves a state without carrying it (recalled). | A practical relative of "data need not move whole". |
| Error-correcting codes laid out in the plane | How many long connections a good code needs, and how long (Bravyi, Poulin, Terhal 2010; Baspin and Krishna 2022; recalled). | Parts A and B, already used. |
| Wire length of a net with several pins | Chip placement estimates it by half the perimeter of the bounding box. In a flat price geometry a label shared by three sites costs half the perimeter of their triangle. | A coincidence of form, noted in case it is more. |

### 4.6 Dependencies inside a restricted model

| setting | what is known | verdict |
|---|---|---|
| Boolean circuits | Prices exist and characterise cost per copy (Robere and Zuiddam 2021). Many copies of a hard function cost little more than one (Uhlig 1974; recalled). | Part C is a theorem. The VP ≠ VNP paper says two of its steps do not pass to Boolean circuits. |
| Monotone and tropical circuits | Face values are exact. | Excluded (R2). |
| Branching programs for polynomials in non-commuting variables | Width equals the rank of a matrix of coefficients, exactly (Nisan 1991; recalled). The crossing is the polynomial Σ x_i y_j x_i y_j there (Hrubeš, Wigderson, Yehudayoff 2011). | Part A is the whole answer for one fixed order. The crossing identity is what a second order adds. |
| Neural networks | A convolutional arithmetic network can represent only functions whose rank across a split of the inputs is bounded by the wires through the split (Cohen and Shashua 2017; Levine and others 2018). Transformers: a layer delivers a bounded number of bits to each output position, whatever the split of the other positions (Sanford, Hsu, Telgarsky 2023, Theorem 7; Peng, Narayanan, Papadimitriou 2024, Theorem 1; corrected 3 December from "between two halves of the input", see `followups/architecture-cuts/`). | Part A only, one cut at a time. **Candidate** for part B: a bound from all cuts at once, weighted. |

### 4.7 Statistical dependence, and markets

| setting | what is known | verdict |
|---|---|---|
| Moving mass | Cost is mass × distance; the dual variables are prices at the sites that differ by at most the distance (Kantorovich). | Parts A to C, the oldest instance. |
| Comparing experiments from many samples | Decided by a one-parameter family of divergences (Mu, Pomatto, Strack, Tamuz 2021; recalled). | Part C. |
| Sending rates in a shared network | Each link posts a price; senders react; the system converges to the optimum (Kelly, Maulloo, Tan 1998; recalled). | Part C running as a distributed algorithm at ordinary sizes. |
| Programs that turn one string into another | The length of the shortest such program, in both directions, is a distance (Bennett and others 1998; recalled). | A price from relaying alone. |

### 4.8 Geometry itself

Which finite metric spaces occur as the distances of a price? The preprints prove the
four-point inequality (squared diagonals at most squared sides), and a follow-up here used
Ptolemy's inequality. Independently, Gromov asked which finite metric spaces embed in a space of
nonpositive curvature. That is settled up to five points (Toyoda 2020) and open from six, where
further inequalities are known to be needed (searched). The five-cycle result of November rests
on a five-point inequality. If price geometries and finite subsets of such spaces coincide, every
tensor identity is a proof of a metric inequality and conversely. **Candidate.** A first test is
whether a known six-point space that satisfies all four-point inequalities but does not embed is
excluded as a price by some tensor argument.

## 5. Computed for this survey

`experiments/survey_probes.py` (3 seconds, exact rational arithmetic where it says so).

1. **Transposition on a grid.** Sites (i, j), unit links, site (i, j) sends to (j, i) at a common
   rate. The best routing rate and the best cut bound are equal: 1, 2/3, 1/2, 3/8, 4/13 for
   k = 2, …, 6 (exact), and 5/19, 5/22, 1/5 for k = 7, 8, 9 (floating point, with a solver
   outside the pinned environment). The optimal cut is a block of sites above the diagonal, not
   the diagonal itself from k = 5 on. Same on the hypercube when the two halves of the address
   are exchanged: rate 1, the cut across one coordinate (dimension 2 and 4 exact, 6 in floating
   point). Since coded schemes obey cut bounds, the transposition has its face value on these
   networks.
2. **Where there is room.** Of 300 random permutations of the 4 × 4 grid, one has routing rate
   11/24, below every cut bound (the least is 1/2); of 300 on the 3 × 3 grid, none. The sampling
   used the outside solver; the instance is in the script and is checked there exactly. On it a
   coded scheme is not ruled out by cuts. Whether one gains is not known to me; the October
   counterexample has 182 vertices.
3. **Wire cutting.** The largest contraction of unit-norm tensors on the triangle (wire
   dimensions 2, 3, 4) and on K4 (2, 3) is 1 to six digits, as the argument in R2 says.
4. **The single-bit identity** at all 16 settings, over the integers and modulo 2, with ranks
   (4, 1) and (1, 4) for its two terms against (4, 4) for the crossing.

## 6. Shortlist

Ordered by how soon a first test would say something.

| | candidate | parts | first test |
|---|---|---|---|
| 1 | External-memory Fourier transform, permutation networks, matrix transposition | E | Read whether the interchange routine of Li, Li and Liu applies to a fixed permutation, then run the recursion on the new Fourier circuit. |
| 2 | A width for sums of products that counts both directions | A, E | Apply one level of the ETH paper's grid step to a square lattice with 3-bit edges and count the bits left. |
| 3 | The smallest physical network on which coding gains | B, D | The 4 × 4 instance of section 5: is the coded rate 11/24, 1/2, or between? An upper bound from entropy inequalities below 1/2 would already say the room is not real. |
| 4 | Function computation over a network of given shape | B, C | Redo one bound of Chattopadhyay, Radhakrishnan and Rudra with the price as the variable and see whether the lost factor returns. |
| 5 | Prices for memory over time | B, D | Write Ben-Or and Cleve's register step in the form "a product in two orders through a small space" and see whether the ETH paper's count applies to it. |
| 6 | Price geometries and Gromov's problem | D | The six-point test of section 4.8. |
| 7 | The spectrum of local operations with probabilities | D | Evaluate the known prices of Jensen and Vrana on wires between three and four sites. |
| 8 | Neural architectures | B | For one architecture, compare the single-cut bound with the best weighted combination of cuts. |

Not worth pursuing, with the reason: wire cutting (R2), transposition on grids and hypercubes
(R4, computed), anything monotone or tropical (R2), anything with two parties (R1), pattern
detection through cycle tensors (wrong quantity), optimising the price in data-structure bounds
(constants only).
Added after the follow-ups (section 7): function computation over a network, prices for memory
over time, the spectrum of local operations with communication, and neural architectures.

## 7. What the follow-ups found (3 December)

Each candidate was taken up by a separate agent, with one folder under `followups/`, a README
whose claims are tagged, and a `check.py` that ends with ALL PASS (each was rerun here). Four
of them were started by one agent, stopped at a usage limit, and finished by a second agent
that also refereed the first one's work; two corrections came from that refereeing. No 2026
preprint was verified in any of them. Every conclusion that leans on one is conditional, and each
README says on which.

| | candidate | outcome | folder |
|---|---|---|---|
| 1 | External-memory transforms | **The old bounds fall, if the preprints hold.** With records that may be coded, Aggarwal and Vitter's bounds for transposition, bit reversal, permuting, the FFT graph and permutation networks all fall when memory holds few blocks. Any linear map of the address bits costs four passes plus one interchange of width equal to one rank. Their permuting problem is integer sorting with keys 1..N, so the coded sort applies as stated. A conditional lower bound (from the tape preprint and weak ETH) makes the exponent ½ two-sided for transposing a bit matrix. Rule R3 was refined after this (section 2). | `external-memory-transforms/` |
| 2 | A width counting both directions | **No gain on lattices; a gain on expanders, conditionally.** One level of the ETH paper's grid-and-merge step has an exact formula on any network. On the k × k lattice every pairing leaves some term of width at least k, which is within one of the carving width, and the paper's algorithm as written costs at least 2^((k+1)λ) at every level. On bounded-degree expanders (its own sparse 3-CNF case) the gain appears, conditional on the paper, after at least 25 levels. The reason: the method prices total bits, so it wins only where cuts carry a constant fraction of them; the gain needs expansion, not density. The width it suggests, the least over pairings of the largest carving width of a term, lies between 11/12 of the carving width and the carving width (K4: 23/6 against 4). | `two-direction-width/` |
| 3 | The smallest network where coding gains | **No room on the test instance.** The coded rate of the 4 × 4 instance is exactly 11/24. The routing dual is unique and collapses the grid onto K₂,₃, and every distance pulled back from a complete multipartite graph is a price for coding (a mild extension of 2006 and 2020 arguments). The same holds for every gap met among about 1000 further permutations of that grid. The least number of points carrying a distance that is not a price for coding is between 7 and 182. | `coding-price-set/` |
| 4 | Function computation over a network | **Negative.** The redo with the price as the variable already exists (Chattopadhyay and Rudra). For XOR, cut bounds are exact at every price iff the terminals have no triangle minor. The logarithmic loss is a limit of cut bounds (expanders), not of the ℓ1 embedding. Smallest gaps: the triangle at unit prices, 3 against 4. | `function-computation-prices/` |
| 5 | Prices for memory over time | **Negative.** A time cut is not a cut, because the input can be read again. The additive prices that exist (Robere and Zuiddam) are all O(n). The Ben-Or–Cleve step is the crossing identity's exchange relation used the other way round, and saves no bits. What is paid instead is clock: about log b bits per level to hold b bits across a level of recursion. Exhaustive search: registers first beat reversible pebbling in degree 3, and over F₂ a third register first saves steps at four variables. | `memory-over-time/` |
| 6 | Price geometries and Gromov's problem | **Lebedeva's six-point space is the wrong test.** It passes every inequality proved for prices except one, which holds only if the (unverified) curvature theorem does. Triangle + four-point + Ptolemy is strictly weaker than the CAT(0) criterion already on four points, so results that rest on the curvature theorem need more than the four-point inequality. Every known price geometry is CAT(0). A five-point CAT(0) space on K₃,₂ is not ℓ1, while every known price construction is. | `price-geometry-six-points/` |
| 7 | The spectrum of local operations with communication | **Negative.** On networks of pairs and multi-party labels every proved functional is a cut metric of total weight 1 − α, and a three-party label costs exactly half the perimeter. The crossing square is a value for α ≥ ½ (existence only) and is excluded for α < 1/10, by an inequality derived from the octonion identity. So nonpositive curvature of prices holds only at the small-α end. | `locc-spectrum-wires/` |
| 8 | Neural architectures | **Drop it.** A weighted combination of cut bounds follows from the single cuts. Trees need nothing more, and one attention layer is a star. Side results: on a ring of four with bond 2 the crossing is not even approximately representable, although every cut allows it, and the reason is a single cut of the antisymmetrised square of the network. The survey's sentence on transformers was corrected (section 4.6). | `architecture-cuts/` |

**One graph, reached four times.** Candidates 3, 4, 6 and 8 end, independently, at the complete
bipartite graph K₂,₃. A graph has ℓ1 shortest-path distances for every choice of link lengths
exactly when it has no K₂,₃ minor (recalled in candidate 3). For multicommodity flow the cut
condition suffices exactly when there is no terminal K₂,₃ minor (read in candidate 4). The
coding gap on the 4 × 4 grid is a K₂,₃ in disguise (candidate 3). And the first place where a
price that is not a sum of cuts could matter is K₂,₃ with the four non-adjacent pairs as demands
(candidates 6 and 8, separately). On that instance cuts allow rate 1 and routing gives 3/4. For
network coding the rate is 3/4 (known). **For tensors it is open:** can the six pairs of a
network of maximally entangled pairs on the edges of K₂,₃ be converted asymptotically into
pairs on the four non-adjacent pairs at a rate above 3/4? If the rate is below 1, some spectral
point has a wire metric that is not ℓ1, the first one known. If it is 1, restriction beats
entropy bounds on the smallest instance where routing and cuts differ, and the five-point space
B* of candidate 6 is not a price geometry, so "price geometries = CAT(0)" fails at five points.
If prices really are the CAT(0) geometries, the rate is at most 9/(1 + 6√2) ≈ 0.949. This is
the smallest place where either answer would be new. (reading, combining the four READMEs)

**What changed in the survey.** R3 was refined (section 2) and the transformer row of 4.6 was
corrected. Candidates 4, 5, 7 and 8 move to the list of what is not worth pursuing, each with its
reason above. Candidate 2 is closed for lattices and open only between the paper's two kinds of
pieces on them. Candidate 1 is done, conditionally. Candidates 3 and 6 merge into the K₂,₃
question.

## Limits

* This is a map, not a literature review. Items tagged recalled or searched were not read.
  "Open" and "I found nothing" mean my searches found nothing.
* Everything that depends on the preprints of this autumn is as unverified as they are.
* The verdicts in sections 4 and 6 are judgements. The rules of section 2 are arguments, but
  R2 for sampling and for nonnegative arithmetic are only as general as stated there.
* The grid result is a computation for k ≤ 9, not a theorem for all k.
* The lower bound for wire cutting is three lines and may well be in the circuit-knitting
  literature; I did not look for it.

## Reproduce

    .venv/bin/python complexity/galactic-hints/experiments/survey_probes.py

## Sources

Read or searched this session:

* Anthropic, "A 2^o(n) time algorithm for 3-SAT" (`eth/paper.pdf` in the repository cited in `NOTES.md`), §2.4–2.5, Appendices G and H
* Christandl, Vrana, Zuiddam, "Universal points in the asymptotic spectrum of tensors", arXiv:1709.07851; "On quantum functionals for higher-order tensors", arXiv:2604.18283
* Iri, "On an extension of the maximum-flow minimum-cut theorem to multicommodity flows", J. Oper. Res. Soc. Japan 13 (1971); Onaga, Kakusho, "On feasibility conditions of multicommodity flows in networks" (1971)
* Chattopadhyay, Radhakrishnan, Rudra, "Topology matters in communication", ECCC TR14-074; Chattopadhyay, Rudra, arXiv:1504.06602
* Brenner, Piveteau, Sutter, "Optimal wire cutting with classical communication", arXiv:2302.03366
* Nitinawarat, Ye, Barg, Narayan, Reznik, "Secret key generation for a pairwise independent network model", arXiv:1007.3518
* Christ, Demmel, Knight, Scanlon, Yelick, "Communication lower bounds and optimal algorithms for programs that reference arrays", arXiv:1308.0068
* Abo Khamis, Hu, Suciu, "Fast matrix multiplication meets the submodular width", arXiv:2412.06189
* Harvey, Kleinberg, Lehman, "Comparing network coding with multicommodity flow for the k-pairs communication problem", MIT-CSAIL-TR-2004-078 (that cut bounds limit coding on undirected networks)
* Toyoda, "An intrinsic characterization of five points in a CAT(0) space", arXiv:1907.09074; "Inequalities on six points in a CAT(0) space", arXiv:2411.13877
* Barrington, "Bounded-width polynomial-size branching programs recognize exactly those languages in NC¹" (1986/1989)

Recalled, not looked up:

* Collins, Linden, Popescu (2001); Linial, London, Rabinovich (1995); Blasiak, Kleinberg, Lubetzky (2011); Tian (2014); Jensen, Vrana (2019); Freedman, Headrick (2016); Abo Khamis, Ngo, Suciu (2017); Ben-Or, Cleve (1992); Buhrman, Cleve, Koucký, Loff, Speelman (2014); Cook, Mertz (2024); Williams (2025); Pătraşcu, Demaine (2004); Aggarwal, Vitter (1988); Alwen, Serbinenko (2015); Thompson (1979); Even, Naor, Rao, Schieber (2000); Bravyi, Poulin, Terhal (2010); Baspin, Krishna (2022); Uhlig (1974); Kerr (1970); Pratt (1975); Jerrum, Snir (1982); Nisan (1991); Cohen, Shashua (2017); Levine, Yakira, Cohen, Shashua (2018); Sanford, Hsu, Telgarsky (2023); Peng, Narayanan, Papadimitriou (2024); Mu, Pomatto, Strack, Tamuz (2021); Kelly, Maulloo, Tan (1998); Bennett, Gács, Li, Vitányi, Zurek (1998); the "spatial computer" model of Gianinazzi and others (2022)
* The papers listed in `NOTES.md` and `TRANSFER.md`
