# Hints in the galactic proofs (30 November 2026)

Question from the owner: several "galactic" algorithms appeared in the last three months, most from
OpenAI and Anthropic models, and several refute long-standing conjectures. Is there a reason such
algorithms exist, and do the proofs hint that "polynomial", "n log n", "2^(cn)" are the wrong
things to ask about?

Follow-up (other fields, and what a recursion does to a saving): [`TRANSFER.md`](TRANSFER.md).
Systematic survey of where else the method could be used (3 December): [`SURVEY.md`](SURVEY.md). What the eight follow-ups found: section 7 there.

This file records what the proofs themselves say. Tags: **read** = I read that part of the paper;
**checked** = recomputed here; **reading** = my interpretation. I verified none of the proofs. Several
have Lean formalisations by their authors; I did not build them.

## Short answer

Three things recur, and the first two occur independently in papers from both labs.

1. **The proofs do not count operations. They price wires.** A computation is drawn as a network
   of wires between sites. Work done at one site is free. A *price* gives every wire a cost per
   bit, and that cost behaves like a distance between its two ends. Circuit size enters only as
   "a rank, times a distance".
2. **An algorithm that beats the obvious one is the same thing as the obvious cost failing to be
   a price.** The proofs say this outright: an inequality that holds for every price turns, by
   duality, into an identity between networks. The duality is a compactness argument, so the
   identity comes with no size attached. That is where the galactic constants come from.
3. **One small identity does most of the work on the algorithm side:** two wires that cross can be
   replaced by a signed sum of cheaper pieces. Anthropic's SAT algorithm is this identity plus
   recursion; the same identity is what gives the prices their geometry in the lower-bound papers.

So the hint is not "replace polynomial by another growth class". It is a change of what is
measured (wires, not steps), and of what is classified (the geometry of the consistent prices:
*flat* or *contracting*, the two cases Anthropic's VP ≠ VNP proof splits into).

## What was read

| result | source, date | where the saving comes from | why the crossover is far | read |
|---|---|---|---|---|
| #k-SAT in 2^O(n log log n/√log n); ETH false | OpenAI, 25 Oct | The count is the value at 0 of a low-degree curve of matrices; at ℓ ≈ log n/log log n other points the matrix is "small blocks + low rank". The curve exists because parity of ℓ bits equals a polynomial of degree √(ℓ log ℓ) in their sum except on a tiny part of the cube. | The saving is the ratio degree/ℓ, a central-limit effect in ℓ ≈ log n. | intro; O'Donnell's 20-page exposition in full |
| #k-SAT in 2^O(km/√log m); ETH false | Anthropic (Claude), 26 Oct | "Crossing" identity (below): a pair of crossing equality tests becomes a signed sum of two terms, each cheap in one direction. Different terms are contracted in different orders; recursion. | In the simplified version each level saves a factor 11/12 and raises the number of nodes to the 16th power. Paper, for the full bound: no gain unless n > 10^10000 (m = 5n). | overview, appendices G, H |
| ω ≤ 9/4 | OpenAI, 2 Oct | Never builds an algorithm. Proves λ(T_d) ≤ d^(9/4) for *every* multiplicative, additive, monotone functional λ, then invokes existence of a "detecting" functional (separation, compactness, a fixed-point theorem). | "Its proof does not specify a competitive finite matrix size." | whole paper except appendix |
| ω = 9/4 over every field | OpenAI, 24 Nov | Lower bound. A smaller exponent would compress every small network by a power of log per copy, contradicting a lower bound for testing distinctness in several lists at once. | not an algorithm | intro, §2 |
| Fourier transform: N (log N)^(1/2+o(1)) linear gates, and that is optimal | OpenAI, 24 Nov | Upper: "predict a product and repair it exactly" (the parity polynomial again). Lower: a price that reads rank and support of a matrix at once. | same central-limit effect | intro, §2 statements |
| Integer multiplication in n (log n)^(1/2+o(1)) on a multitape machine | OpenAI, 24 Nov (23 Sep: exponent 1 − 2^-182) | Interchanging two address fields, and a butterfly layer, each done by a fixed finite linear network that uses s < W·m smaller calls where the obvious count is W·m. | "The constants and thresholds in the construction are extremely large." | intros of both |
| 3SUM in n^1.9992, APSP in n^2.9995 | Claude, with Alman and Vassilevska Williams, arXiv 2610.06783, 5 Oct | Only a sparse set of "wanted" entries of a thin matrix product is computed, by pruning Coppersmith's algorithm built on Schönhage's ten-multiplication identity. | exponent gain 0.0008; constants not examined | intro |
| VP ≠ VNP | Claude (m^(c (log m)^(1/3))); OpenAI 23–24 Nov | Lower bounds from the same prices; see hints 1, 4, 6. | not an algorithm | Claude overview §2.1–2.2; OpenAI abstracts |
| Quasi-polynomial quantum algorithms for integral and module lattices | Anthropic (Claude), dated November 2026 (the owner's link of 30 Nov) | Hidden-subgroup step on "class states"; certificates built from integral forms on Weyl modules (pieces of tensor powers); an approximation found on a tensor power, then roots taken. | Sampler is run on lattices of rank > n^(52k²): 2^10400 for ML-KEM-512. | overview pp. 3–13 |
| Subset Sum in 2^(0.49n) | OpenAI, 4 Oct | answer = (estimate of a modular checksum) − (complete list of false positives) | not examined | overview |
| Strongly polynomial LP | OpenAI, 24 Nov | Changes of unit of each coordinate used as queries; short stand-ins for logarithms of subdeterminants. | not examined; may not be galactic | first 4 pages |
| L = RL = BPL; deterministic factoring over F_p; quasi-polynomial mean-payoff games; almost-linear matching; and others | OpenAI, Sep–Oct | — | — | abstracts only |

The OpenAI repository holds 730 manuscripts; its README says about 42% of headline results are
formalised and calls the rest "raw research data". Three manuscripts were withdrawn on 7 October.

## The hints

### 1. Wires are priced; local work is free (read)

A *spectral point* (Strassen) is a function on tensors that multiplies under tensor product, adds
under direct sum, and cannot increase under a linear map applied at one site. Its logarithm is
called a *price* in these papers.

* Anthropic, VP ≠ VNP, §2.2: for every spectral point φ there is a pseudometric d_φ on the sites
  with φ(wire of dimension q between u and v) = q^(d_φ(u,v)). "Ranks become distances": a circuit
  with L gates writes its polynomial as pieces of rank ≤ L across a split, so log φ ≤ (wires to
  two hubs) + log L · (distance between the hubs).
* OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors", Theorem 1.1: prices exist in
  which a bit shared by two sites costs exactly their Euclidean distance, and a bit shared by a
  set S of sites costs the mean width of the convex hull of S (half the perimeter for a triangle).

Both lines measure the same thing. Neither counts steps except through that one rank bound.

### 2. Crossing wires force nonpositive curvature; then "flat or contracting" (read)

* Anthropic, VP ≠ VNP: "The inequality (2.3), applied to two crossing wires, shows that these
  metrics always have nonpositive curvature" (squared diagonals of a quadrilateral ≤ squared sides,
  equality for Euclidean rectangles). Theorem 2.2: over every field either Euclidean metrics are
  prices (*flat*) or for some μ every price falls short of a Euclidean rectangle by a fixed
  factor (*contracting*). The paper proves its bound in both cases and says it does not know
  which holds.
* OpenAI, Euclidean paper, Theorem 1.2: flats of every finite dimension exist, over every field.
  Proved by contradiction: a largest flat would let networks be compressed, and a universal
  computation that compresses itself is contradictory.

The dichotomy the proofs use is this one, not polynomial versus exponential.

### 3. Exponents are ratios of lengths (read)

* ω: the three indices of matrix multiplication are three wires of a triangle; a rank
  decomposition supplies them from one label shared by all three corners. So
  (perimeter) · log n ≤ (cost per bit of a three-way label) · log r. "Prices coming from Euclidean
  flats give ratio two. A different geometry is needed to reach 9/4": a tripod with unit arms,
  perimeter 6, three-way rate 8/3, ratio 9/4.
* Fourier: with row labels on the left side and column labels on the right side of an L × W
  rectangle, every N × N matrix has price at most (L + √(L² + W²)) log N; a character table
  attains it; a permutation matrix costs (L + W) log N. At W = 1 the gap is about ½ L² log N,
  visible already at L ≈ 1/√log N. The exponent ½ is this square root.

Because prices multiply under tensor product, any family with T_n ⊗ T_m = T_nm has price exactly
n^c. "Polynomial" is then automatic; the content is c, and c is a ratio of two lengths. (reading)

### 4. An inequality for all prices is an algorithm (read)

* Anthropic, VP ≠ VNP §2.2: "inequalities between lengths that hold for all spectral points turn,
  by a duality, into identities between tensors."
* OpenAI, ω ≤ 9/4: the whole proof is of this form (see table).
* OpenAI, "Finite tensor savings and exact Fourier circuits" (25 Sep), §1.3(ii): "A finite win
  must exist. Suppose that none exists … Separation and compactness turn the impossibility of
  such simultaneous savings into one price function p … with exact tensor and direct-sum laws."
  Costing one reflection R in two ways gives dw − O(w) ≤ p(R) ≤ ¾ dw + O(w), impossible for
  large d. So some finite computation beats the FFT pattern, at an unspecified size.

Reading: "the obvious algorithm is optimal at every size" says that the obvious count is an exact
invariant, additive and multiplicative. An obvious count is tied to one presentation of the
problem (a basis, an order of the tensor factors, a choice of what n is). ETH, the n log n
conjecture and the 3SUM and APSP hypotheses were each of this form. If the count is not invariant
under the symmetries of the problem, duality produces a win, and produces it without a size.

### 5. The crossing identity is the algorithm (read; identity checked)

Anthropic's ETH paper, eq. (12): for 3-bit blocks x, y, u, v,

    2 [x = v][y = u] = [x⊕y⊕u⊕v = 0] · ( σ(x,y) σ(v,u) + σ(x,u) σ(v,y) ),

with σ the sign table of octonion multiplication (the eight-square identity, Degen 1818).
`tests/test_crossing_identity.py` confirms it at all 4096 settings, and that the crossing has rank
64 in both arrangements (12 bits in the two directions together) while each term on the right has
rank 8 in one arrangement and 64 in the other (9 bits together).

Appendix H of that paper: looking for such a decomposition *is* Hurwitz's problem on sums of
squares, and the crossing is the non-commutative polynomial Σ x_i y_j x_i y_j. The authors say
they know no earlier work "that counts the bits of a single term in both directions together".

The same object appears elsewhere under other names: "exchange the two labels" (Fourier lower
bound), "interchange two address fields" by XOR combinations rather than by moving data (integer
multiplication), matrix transposition, routing tagged records (ω lower bound). What all the
refuted conjectures took to cost its face value is a transposition. (reading)

### 6. Predict on the bulk, repair the exceptions exactly (read)

* OpenAI ETH / O'Donnell §5: the polynomial equals parity except on a fraction ℓ^-100 of the
  cube; the difference is a matrix of low rank, "computed exactly, not discarded".
* Fourier upper bound: "Predicting a product and repairing it exactly."
* Subset Sum: modular checksum minus an explicit list of aliases.
* Integer multiplication: "followed by a deterministic correction of the explicitly identified
  exceptional addresses."
* 3SUM/APSP: a dense bilinear identity, run only where a sparse wanted set needs it.

Each old conjecture said one of two obvious methods is optimal: enumerate (cost = support) or do
dense algebra (cost = rank). The new results use both at once. The Fourier lower bound is
explicit about this: "Rank and the number of nonzero entries each describe one way a matrix can
be easy to compute. Neither by itself explains the Fourier bound."

### 7. Lower bounds are made of algorithms (read)

ω ≥ 9/4 because a faster product would compress networks. Flats exist because otherwise a
universal computation could compress itself ("has a precedent in the use of faster algorithms to
prove circuit lower bounds"). Claude's contracting case: "accelerators at all larger scales;
diagonal argument: there are none." The multiplication lower bound assumes a weak form of ETH.
The ETH algorithms give a circuit lower bound for E^NP. Upper and lower bounds are one system
of inequalities read in two directions.

## Why the crossover is galactic (checked: `experiments/amplification.py`)

A finite identity saves a fixed factor ρ per level of recursion. What that becomes as a function
of size depends only on how much bigger an instance must be to hold one more level:

| one more level needs | levels available at size N | saving | example |
|---|---|---|---|
| size × b | log_b N | N^-c: a new exponent | Strassen (ρ = 7/8, b = 2) |
| size^a | log_a log N | (log N)^-c | Anthropic ETH (ρ = 11/12, a = 16, c = 0.031) |
| 2^size | log* N | a constant factor per level, c^(log* N) | the 2^O(log* n) factor in Fürer's multiplication (there a loss per level) |

For the ETH recursion (K_ℓ = 9 K_(ℓ−1)^16 nodes, exponent e_ℓ): e_1 = 1.026 (worse than brute
force), e_2 = 0.94 at 10^479 nodes, e_6 = 0.66 at a number of nodes with 3·10^7 digits.

For the parity predictor: the least degree d with exception fraction ℓ^-100 is d = ℓ (no saving)
up to ℓ ≈ 1000, d/ℓ = 0.61 at ℓ = 4096, 0.18 at ℓ = 65536, following √(200 ln ℓ / ℓ). In the
algorithm ℓ ≈ log n / log log n.

So whether an identity shows up as a polynomial, a logarithmic or a log* improvement is a property
of the recursion that hosts it, not of the identity. This is the concrete sense in which the
classes are arbitrary. (reading)

## What does not fit, and limits

* **Algebraic only.** Every result above computes an exact sum of products with cancellation. SAT
  is solved by counting, with negative weights. Claude's VP ≠ VNP paper states that a Boolean
  circuit does not pass the two steps that look inside the circuit. Nothing here is a statement
  about P versus NP.
* **Which operations are free is a choice.** Ben Recht's objection to the Fourier results: they
  use exact arithmetic with unbounded coefficients, and Morgenstern's ½ N log N bound for bounded
  coefficients still stands. In the language above, bounded coefficients admit a potential (the
  determinant, which one addition can at most double) that unbounded ones do not. The measure changed the answer, which supports
  "arbitrary" and cuts against any claim that prices are canonical.
* **The lattice paper is galactic for a plainer reason:** a dimension blow-up n^(52k²) from
  working inside tensor powers. It shares "go to a tensor power, then take roots" and a
  bootstrap over a family of shapes, not the price geometry.
* LP, L = RL, factoring, matching: read too little to say. LP does bear on the question in another
  way: its theorem says input bit length was the wrong size parameter, and its companion says
  the simplex graph's diameter (superpolynomial) was the wrong obstacle.
* Stefan Szeider's note (Zenodo 23981772) draws the opposite moral from the same events: keep the
  step count, but state hardness hypotheses at explicit finite sizes.

## Reproduce

    .venv/bin/python complexity/galactic-hints/tests/test_crossing_identity.py
    .venv/bin/python complexity/galactic-hints/experiments/amplification.py

## Sources

* OpenAI repository: https://github.com/openai/math (`preprints/`, `history.md`). Folders read:
  The-Exponential-Time-Hypothesis-is-False-October-25-2026; Matrix-Multiplication-Nine-Fourths-October-2-2026;
  The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026;
  Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026;
  The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026;
  The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026;
  Integer-multiplication-below-n-log-n-September-23-2026;
  Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026;
  Subset-Sum-in-Time-2-power-0-49n-October-4-2026; Strongly-polynomial-linear-programming-November-24-2026.
* Anthropic repository: https://github.com/anthropics/formal-math (`eth/paper.pdf`, `vp-vnp/paper.pdf`,
  `lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf`, `3sum-apsp/`).
* Alman, Vassilevska Williams, arXiv:2610.06783.
* O'Donnell's exposition: https://www.cs.cmu.edu/~odonnell/some_eth_false_exposition.pdf
* Fortnow: https://blog.computationalcomplexity.org/2026/10/the-exponential-time-refutation.html
* Impagliazzo, Paturi, Williams: https://ethdiscussion.blog/
* Recht: https://www.argmin.net/p/faster-fourier-transforms
* Szeider: https://zenodo.org/records/23981772
