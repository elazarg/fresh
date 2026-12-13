# Where else the hints apply, and what a recursion does to a saving (1 December 2026)

Follow-up to `NOTES.md`. Two questions from the owner: where else can the same ideas be applied or
generalised, and what happens when the recursion step slightly widens the saving ("the crack")
instead of keeping it at a fixed ratio.

A later, systematic pass over the first question is in [`SURVEY.md`](SURVEY.md) (3 December).
It splits the method into parts, gives rules for where it cannot help, and replaces the list in
section 4 by a catalogue ordered by what plays the role of the wire.

Tags: **read** = read in the source (abstract or the passage quoted); **checked** = computed in
`experiments/crack.py`; **recalled** = from memory, not looked up again; **reading** = my
interpretation. No proof was verified.

## 1. What is portable

Four statements from `NOTES.md` do not depend on tensors:

* **P1. Moving data intact is not an invariant.** Every refuted conjecture assumed that some
  object (a wire, a record, a message, an address field) has to be carried whole. The savings
  combine objects, carry the combinations, and cancel.
* **P2. "No finite win" is equivalent to "an exact price exists".** So a conjecture of the form
  "the obvious method is optimal at every size" can be attacked by looking for one small instance
  where the obvious cost is not additive.
* **P3. Prices are distances of nonpositive curvature.** An exponent becomes a question about a
  few points in such a space.
* **P4. A product of ℓ commuting local steps is a polynomial of degree about √ℓ in their sum,
  except on a small set that can be repaired exactly.**

## 2. Where the transfer has already happened (read)

| field | what was assumed to cost its face value | the finite win | how it grows | source |
|---|---|---|---|---|
| Network coding | In an undirected network, forwarding messages along paths (fractional routing) is as good as letting nodes combine them (Li and Li, 2004). | A 182-vertex network with 157 sessions: coding reaches rate 1, routing at most 147/157. A second, independent one built from a reversible XOR circuit whose spare register carries a message of its own. | A 2017 tensor-product theorem turns any strict gap into a gap of (log n)^ε. "Whether coding ever helps … comes down to one finite instance." | Braverman–He, arXiv:2610.10108; Zhang–Li–Li, arXiv:2610.09367 |
| External-memory sorting | Records are moved as indivisible objects (Aggarwal and Vitter, 1988). | The same coding network, used to interchange address fields on encoded streams. | Block transfers N/B · log N / ((log(M/B))^(1−ε) (log M)^ε). The paper's own circuit gives ε = 1.5·10⁻⁵ (the part its authors verified in Lean); substituting OpenAI's later interchange routine gives every ε < ½ (Appendix E, Corollary E.1). | Li–Li–Liu, arXiv:2610.20079 |
| Other networks of wires | The asymptotic rank of the five-cycle tensor was only known between n⁴ and n^(25/6). | A sharp inequality for five points in a space of nonpositive curvature: L + r ≤ 3S. | Exponent exactly 49/12. Also the rate at which five parties turn shared three-way states into a ring of pairs. | Anand, arXiv:2611.36285 |
| The same, as optimisation | — | log(asymptotic rank) lies between MaxCut(W) and a conic program over matrices obeying the triangle inequality. On the triangle the program's value is 9/4 and the cut is 2. | — | Zhou, arXiv:2610.34273 |

Three remarks.

* The network-coding refutation and the multiplication algorithm are one construction seen from
  two sides. Li–Li–Liu: "The counterexample builds on the finite-network construction underlying
  OpenAI's integer-multiplication algorithm." The routing bound in that paper gives each edge a
  length equal to a rank of a difference of matrices, which is "ranks become distances" again.
* Conditional lower bounds that rested on the routing conjecture have lost their hypothesis:
  n log n for multiplication circuits (Afshani, Freksen, Kamma, Larsen 2019), the external-memory
  sorting bound (Farhadi, Hajiaghayi, Larsen, Shi 2019), and one for sorting circuits (per a
  search summary; not read).
* Zhou's sandwich makes ω = 9/4 against the trivial 2 literally the gap between a maximum cut and
  a relaxation over metrics. That is the same shape as the gap between routing and cuts in
  network flow. (reading)

## 3. Where the duality was already a theorem

These predate this autumn. They say that P2 is a general fact about amortised cost, and that the
room for galactic algorithms is the gap between amortised and one-shot cost.

* Graphs: the Shannon capacity is characterised by all monotone, additive, multiplicative graph
  parameters (Zuiddam 2019; cited in Anthropic's VP ≠ VNP paper).
* Boolean circuits: amortised circuit size (cost per copy of many copies) is characterised by
  "formal complexity measures"; cost with a borrowed and restored helper lies between amortised
  and ordinary cost (Robere and Zuiddam 2021; abstract read).
* Any preordered semiring of polynomial growth: x^n ≤ y^n for large n, or a·x ≤ a·y for some
  helper a, is decided by monotone homomorphisms (Fritz 2020–22; abstracts read). Applied there to
  random walks and to representations of SU(n).
* Communication: information cost equals amortised communication (Braverman and Rao). Thermo-
  dynamics: transformations with a catalyst are governed by a family of free energies, not one
  (Brandão and others 2015). (both recalled)

## 4. Candidates not yet carried out, as far as my searches show

1. **Sorting circuits, oblivious sorting, offline oblivious RAM.** The conditional lower bounds are
   gone and I found no algorithm yet. The online oblivious-RAM bound Ω(log n) (Larsen and Nielsen
   2018, recalled) is unconditional and does not assume blocks are moved intact; in the language
   of the notes that is a case where a true price exists. Comparing the two would show what
   separates a real price from an assumed one. *Update:* a restricted case is argued in
   `followups/oblivious-sorting/` (section 7).
2. **Other transforms that are tensor powers of a 2 × 2 matrix:** subset sums and their inverse
   (used in subset convolution), Reed–Muller and polar encoding, the Hadamard step in fast random
   projections. OpenAI's September paper claims a logarithmic exponent below 1 for every such
   matrix that is not a scaled permutation; the exact value ½ is proved only for Fourier
   transforms. **Checked** at ℓ = 8: the "predict and repair" decomposition holds with the same
   ranks for a random diagonalisable matrix and for the subset-sum transform. For subset sums the
   reason is elementary: keeping only pairs of sets that differ by at most d elements leaves an
   error that links only very small sets to very large ones, so its rank is the binomial tail.
   Whether the √ℓ-stage circuit follows needs the rest of the Fourier paper's construction.
   *Update:* it does not need it. `followups/zeta-transfer/` reduces the subset-sum transform to
   three Hadamard transforms by a fixed 2 × 2 identity, and back with two (section 7). That
   covers odd characteristic only, so not Reed–Muller or polar encoding over GF(2).
3. **"Treewidth is the right parameter."** For constraint satisfaction, inference in graphical
   models, and contracting tensor networks to simulate quantum circuits, the cost of the standard
   method is set by the widest cut of one elimination order. Anthropic's paper notes an
   unconditional barrier for any method that contracts one network along one tree, at about 4/9
   of brute force, and that its algorithm escapes by expanding into a signed sum and contracting
   different terms in different orders. Dias and Lima (arXiv:2611.00517) prove a treewidth barrier
   for one form of OpenAI's scheme. So width along one order is an "intact transport" quantity.
   A width that counts both directions of a crossing together is the obvious thing to define.
4. **Remaining fine-grained hypotheses** (Orthogonal Vectors; CNF-SAT with unbounded clause width).
   Orthogonal Vectors is not touched by the new algorithms. Wide clauses are touched only a
   little: Anthropic's bound has an absolute constant in k, so it stays subexponential for
   clause width up to o((log n)^(1/4)/√log log n) (`followups/growing-parameters/`), and no
   further. The test P2 suggests: is there a small instance on
   which the quadratic count fails to be additive over independent copies?
5. **Practical cousins.** These already use the same moves at ordinary sizes, which shows the
   moves are not inherently galactic:
   * Coded shuffling in MapReduce: Coded TeraSort reports 1.97× to 3.39× over TeraSort (read).
   * Rank and support together: hierarchical and "butterfly" matrix formats compress oscillatory
     kernels that are neither sparse nor low rank (recalled).
   * P4 is the lemma behind Chebyshev and conjugate-gradient acceleration. **Checked:** x^s is
     exactly the average of Chebyshev polynomials T_|D| over a sum D of s random signs; cutting at
     |D| ≤ d leaves an error equal to P(|D| > d), the same number as the fraction of the cube on
     which the degree-d parity predictor fails. Conjugate gradients with a few outlying
     eigenvalues removed first is "predict on the bulk, repair the exceptions".
6. **Cryptography** already works with finite hypotheses (bits of security at fixed parameters).
   The lattice paper's own summary, that asymptotic families grow more slowly than believed while
   the standardised parameter sets are untouched, is a statement in that style.

## 5. Approaches

* **Search for the finite win.** Name the object assumed to move intact; write the conjectured
  cost; look for a small instance where it is not additive, by computer. Both network-coding
  counterexamples were found this way (Braverman and He credit GPT-6 with the coding design).
  Then amplify by a product construction.
* **Few-point geometry and conic programs** (Zhou, Anand): bound an exponent by optimising over
  distance matrices that satisfy the triangle inequality, a positivity condition, and inequalities
  true in nonpositive curvature. This is computable for small graphs.
* **The abstract theorem** (Fritz): wherever problems can be compared, added and multiplied,
  amortised comparison is decided by monotone functionals. Robere and Zuiddam did this for
  Boolean circuits. Fine-grained reductions between problems form such a preorder. (reading)
* **Describe by scale, not by class.** Report the saving as a function of size, with the size at
  which it starts (as Dias–Lima and Szeider do), since section 6 shows the class is decided by
  the recursion.

## 6. When the step widens the crack

Write the cost as (obvious cost)^e and s = −log e for the saving after ℓ levels.

**Constant gain per level (read, checked).** One level multiplies e by ρ and raises the size to
the power a. Then e = (log N)^(−α), α = log(1/ρ)/log a. Anthropic's ETH paper, §2.7, walks through
three settings: α ≈ 0.03 (ρ = 11/12, a = 16), α ≈ 0.125 (same ρ, a = 2), α = ½ (ρ = 1/√2, a = 2).
"What matters then is how fast e falls as K grows."

**Gain multiplied by g per level (checked; the classification is mine).** With κ = log g / log a:

| g | saving | what it is |
|---|---|---|
| g < 1 | bounded | a barrier: later levels add less and less. Higher tensor powers of the Coppersmith–Winograd tensor behaved this way, and Alman and Vassilevska Williams (2018) proved a limit above 2 for that family. |
| g = 1 | (log N)^(−α) | the galactic results of this autumn |
| 1 < g < a | exp(−(log N)^κ), 0 < κ < 1 | faster than any power of log N, slower than any power of N. Indistinguishable from g = 1 until log₂ N ≈ 2^27 for g = 1.05, and 2^128 for g = 1.01. |
| g = a | N^(−c) | a new exponent |
| g > a | beyond any power of N | runs into the trivial bound |

So a slightly widening crack is a second, later crossover, at a size doubly exponential in
1/(g − 1). For SAT it would give 2^(n / 2^((log n)^κ)), which is still consistent with the weak
hypothesis that OpenAI's multiplication lower bound assumes (no 2^(n^(1−δ))). Breaking that
hypothesis needs g = a: the gain must double each time the size is squared.

If the factor varies from level to level and approaches a from below, either outcome is
possible. `followups/growing-parameters/` proves the exact criterion: a new exponent appears
if and only if the shortfalls 1 − g_j/a have a finite sum. With g_j = a·j/(j+1) the saving is
only N^(−Θ(1/log log N)); with g_j = a·(1 − 1/(j+1)²) it is a fixed power of N. (I checked the
proof; it is short.)

**A saving that reproduces itself at every scale is a contradiction (read).** This is how the
lower bounds are proved.

* Anthropic, VP ≠ VNP §2.4: a small circuit would give "an accelerator at the scale v";
  running it on the pieces of a cut computation "turns τ steps into fewer than τ/v⁸", and rounds
  of this give an accelerator at every larger scale. A program applied to itself then has a
  value V with V = 1 + V.
* OpenAI, ω ≥ 9/4: a smaller exponent would compress any small network by a power of log, "so we
  can apply the construction again"; a fixed number of rounds takes the cost of testing lists
  below a proved floor.

Reading: the exact exponents (9/4, ½) are where the crack stops being able to feed itself.

**Growth by a factor 1 + c/m at step m gives a power m^c (checked).** The 9/4 upper bound is this
case. In Lemma 5.1 of the 2 October paper the step from a − 1 to a multiplies the quantity H by
at least 1 + 1/(3(a − 1)), and the product is a^(1/3)/Γ(4/3) to four digits at a = 4096. The
4/3 = 1 + 1/3 in "P(a,a) ≥ a^(4/3)" is that coefficient. Steps of 1 + c/m^1.5 converge to a
constant; steps of 1 + c/(m ln m) give a power of log. I also checked that using 5, 7, … 15
alternating sectors in place of 3 gives the same coefficient: more sectors do not widen it.

**The limit is not attained.** Coppersmith and Winograd (1982): from any matrix multiplication
algorithm one can build a better one, so ω "is a limit point" (search summary). Anthropic's
Theorem 2 has the same form: "The algorithm depends on δ." A problem of this kind has no best
algorithm, only a sequence whose thresholds grow. Blum's speed-up theorem (1967, recalled) shows
such problems exist in every reasonable measure.

**Where there is no floor, widening is harmless (recalled, analogy).** In fault-tolerant
computation one level of encoding takes error p to about c·p², which is g = 2 with only a
constant-factor size increase per level; below the threshold p < 1/c the error falls doubly
exponentially, above it the crack closes.

## Limits

* Sections 4 and 5 are proposals. "Not yet carried out" means my searches found nothing, not that
  nothing exists.
* The network-coding gap is at most logarithmic (it is bounded by the gap between flows and
  cuts), so P1 buys powers of log there and nothing more.
* P1 is not "every lower bound that assumes intact transport must fail". Coding rates still obey
  cut bounds, and where cuts already decide the routing rate (trees, for example) coding gains
  nothing. A recent tight bound for sorting among processors that treats items as indivisible
  (Dong, Wang, Yi, arXiv:2610.39922) says nothing either way about coded methods. Both points
  are from `followups/oblivious-sorting/`.
* Items tagged recalled were not looked up.
* The classification by g is arithmetic on a recurrence. Nothing here shows that any real
  problem has g > 1.

## 7. Follow-ups received on 1 December

Four notes by other agents arrived in this folder, each taking up one item above. They are in
`followups/`, one folder per note. Each says it is conditional on the cited preprints and makes
no claim of priority. What I did with each:

| folder | what it claims | what I checked |
|---|---|---|
| `zeta-transfer/` | Over any field of characteristic other than 2, the subset-sum transform, its inverse, and the tensor powers of every invertible 2 × 2 matrix that is not a scaled permutation have logarithmic exponent exactly ½, given OpenAI's Fourier theorem. Union and intersection convolution likewise. Subset convolution in O(2^m m^(3/2+ε)) operations, against the classical m². | Every finite identity, by a checker I wrote (`verify.py`; the note's own script did not arrive): the seven-factor identity Z = D·H·D·H·D·H·D, the converse H = Z·diag(1,−2)·Zᵀ, the versions over F₉ and F₂₅, tensor powers up to N = 256, the convolution identities up to m = 5. The reduction is correct as far as I can see. The Fourier theorem it rests on is not checked. |
| `c7-ptolemy/` | [The exact exponent 6.05 is known](../LITERATURE.md#tensor-prices). The local certificate gives the weaker upper bound 49/8 − 2⁻¹⁷. The extra ingredient is Ptolemy's inequality, which holds in nonpositive curvature and which the previous optimum violates. Also: adding pentagon inequalities alone cannot improve the bound for cycles of length 7 or more. | Ran its script: exact certificate passes, and the certificate file it writes is byte-identical to the one received. Re-derived the analytic steps by hand (slack sum 2T − 4A, row-sum bound √(2δ), the Ptolemy margin 19/512). Confirmed in Anand's paper that the three external statements it uses are stated there as it says. It comes with an audit by a further agent, which reports no objection. |
| `oblivious-sorting/` | (a) The published external-memory sorting exponent is now any ε < ½. (b) A deduction: when N ≤ M^c, sorting whose sequence of disk accesses does not depend on the data, in N/B · (1 + (log M / log(M/B))^(1/2+δ)) block transfers. (c) Why the same argument fails for small memory. | (a) Confirmed in the paper (Corollary E.1) and corrected in section 2 above. (b) The arithmetic of the recursion is right (sizes 8z^(3/4), constant depth, volume factor 80 per level). I did not check its reading of the two source constructions, on which the "does not depend on the data" claim rests. No script. |
| `growing-parameters/` | (a) Anthropic's SAT bound covers slowly growing clause width. (b) The criterion in section 6 for varying gains. | Ran its script (passes). Checked both proofs. |

None of these is verified beyond what the last column says.

## Reproduce

    .venv/bin/python complexity/galactic-hints/experiments/crack.py
    .venv/bin/python complexity/galactic-hints/followups/zeta-transfer/verify.py
    .venv/bin/python complexity/galactic-hints/followups/c7-ptolemy/verify_graph_results.py
    .venv/bin/python complexity/galactic-hints/followups/growing-parameters/check.py

## Sources

* Braverman, He, "The Multiple Unicast Conjecture is False", arXiv:2610.10108
* Zhang, Li, Li, "Network Coding Can Beat Routing in Undirected Multiple-Unicast Networks", arXiv:2610.09367
* Li, Li, Liu, "Undirected Multiple-Unicast Network Coding and Faster External-Memory Integer Sorting", arXiv:2610.20079
* Zhou, "Asymptotic Rank of Weighted Graph Tensors via Completely Positive Bounds", arXiv:2610.34273
* Anand, "The Asymptotic Rank of the Five-Cycle Tensor", arXiv:2611.36285
* Dias, Lima, "Limits and Constants of OpenAI's Claimed ETH Refutation", arXiv:2611.00517
* Alman, Vassilevska Williams, "Limits on All Known (and Some Unknown) Approaches to Matrix Multiplication", arXiv:1810.08671
* Robere, Zuiddam, "Amortized Circuit Complexity, Formal Complexity Measures, and Catalytic Algorithms", ECCC TR21-035
* Fritz, "Abstract Vergleichsstellensätze for preordered semifields and semirings" I, II, arXiv:2003.13835, 2112.05949
* Li, Supittayapornpong, Maddah-Ali, Avestimehr, "Coded TeraSort", arXiv:1702.04850
* Sachdeva, Vishnoi, "Faster Algorithms via Approximation Theory", Found. Trends TCS 9(2), 2014
* The papers listed in `NOTES.md`
