# Which distances between sites do the known LOCC monotones allow?

Follow-up to `complexity/galactic-hints/SURVEY.md`, shortlist candidate 7. Written 3 December 2026.
Check: `.venv/bin/python -B complexity/galactic-hints/followups/locc-spectrum-wires/check.py` (about 10 s, 200 MB, ends with `ALL PASS`).

Tags: **[proved here]**, **[computed here]** (check.py, section number given), **[read]** (source and
statement number), **[recalled]**, **[open]**. Theorem numbers are those of the arXiv sources, obtained by
counting environments in the TeX; journal numbering differs (Bugár and Vrana cite the Jensen–Vrana
characterisation as "Theorem 3"). The 2026 preprints (arXiv:2604.18283 and the ones read in `NOTES.md`) are
unverified and are marked where used.

## Statement

**Setting.** Sites 1..k. A *wire* is a maximally entangled pair of dimension q between two sites, a *label*
is a GHZ state of dimension q on a set S of sites; both normalised. An LOCC spectral point f (Jensen and
Vrana) is monotone under local operations with communication, multiplicative, additive, and scales as
f(√p ψ) = p^α f(ψ) with one exponent α ∈ [0,1]. At α = 0 these are Strassen's spectral points of tensors.
Write f(wire between u and v) = q^d(u,v) and f(label on S) = q^ℓ(S); d and ℓ do not depend on q.

Two kinds of functional must be kept apart. *Spectral points* (monotone, multiplicative and additive) are
the prices; rates are ratios of their logarithms. *One-sided* functionals are monotone but only super- or
sub-additive. The brief says "monotone"; both kinds are listed, and the answers differ.

1. **One closed form.** On any state whose marginals are all proportional to projections (every network of
   wires and labels is one), every functional in the cited papers that is proved to be a spectral point,
   or to agree with one on such states, equals

       f(ψ) = ‖ψ‖^(2α) · ∏_b rank_b(ψ)^((1−α) θ(b)),      θ a probability vector on bipartitions b of the sites.

   So d(u,v) = (1−α) Σ_b θ(b) [b separates u,v] and ℓ(S) = (1−α) Σ_b θ(b) [b splits S]: a cut metric of
   total weight 1−α. The parameter α only rescales. The families differ in which θ are proved:
   θ on single-site cuts (stars) and single cuts for α ∈ [0,1]; θ on a non-crossing family (tree metrics)
   for α ∈ [0,1); every θ, crossing cuts included, for α ∈ [1/2,1). No other shape of metric occurs.
   The one-sided functionals have the same form: the geometric mean ∏_b f_{α,b}^θ(b) of cut functionals
   (monotone, multiplicative, superadditive) for every θ and every α ∈ [0,1].
2. **Four-point inequality.** It holds for all the tree metrics and fails for crossing families. The square
   with two crossing cuts of equal weight (sides (1−α)/2, diagonals 1−α) is a value of the one-sided
   geometric mean at every α. As the wire metric of a **spectral point** it **does** occur for every
   α ∈ [1/2,1) (read: Bugár–Vrana, existence only); it does **not** occur at α = 0, and a square of that shape
   at any scale does not occur for α < 1/10 (proved here from the octonion crossing identity, which gives a
   four-site inequality for every α). Between 1/10 and 1/2: open.
3. **Label on three sites.** For every one of these functionals ℓ(S) is exactly half the perimeter of the
   triangle, because a cut that splits three sites separates exactly two of the three pairs. For general S,
   ℓ(S) is the half-perimeter of the bounding box of S in the ℓ1 picture with one coordinate per cut.
4. **Consequence.** These functionals see nothing beyond cuts. For three sites they all have
   perimeter = 2·label, so they give "two GHZ states per triangle of pairs" in both directions at every
   error exponent, which is the true answer only for triangle → GHZ at large exponent. The questions they
   cannot decide are stated in section D as questions about one number, the ratio perimeter/label.

Importance: a clean negative for the candidate, plus one structural fact that I did not find stated: the
nonpositive-curvature constraint on prices is a small-α phenomenon, absent for α ≥ 1/2 (given Bugár–Vrana
Cor 5.5).

## A. Closed forms

Conventions. Logs base 2. An unnormalised wire has exponent α + d(u,v) (the norm). The normalised GHZ state
on **all** k sites is (1/√q)(1 + ... + 1) in the semiring, so f = q^(1−α) for every spectral point:
ℓ([k]) = 1−α is forced **[proved here]**; ℓ(S) for S ≠ [k] is not forced.

| family | parameters | status | value on a wire, d(u,v) |
|---|---|---|---|
| cut functionals f_{α,S}(ψ) = Tr (Tr_{S^c} ψψ*)^α | one bipartition, α ∈ [0,1] | spectral points **[read]**: JV Thm 4.1 for two parties, then grouping; BV Ex. 4.10 and Ex. 5.2 | (1−α)[S separates u,v] |
| support / quantum functionals | θ on sites, α = 0 | spectral points **[read]**: CVZ Thm 3.30, Cor 3.31 (Strassen's support functionals on the tensors where upper = lower) | θ_u + θ_v |
| Vrana's F^{α,θ} | θ on sites, α ∈ [0,1] | spectral points **[read]**: Vrana 2020 Thm 1.1 | (1−α)(θ_u + θ_v) |
| the same after grouping sites into blocks | θ on blocks of a partition | spectral points (composition with grouping) **[proved here]** | (1−α)(θ_B(u) + θ_B(v)) if the blocks differ, else 0 |
| upper / lower quantum functionals | θ on a non-crossing family, α = 0 | upper resp. lower functional, upper ≥ lower **[read]**: CVZ Thm 3.5, 3.19, 3.24; equal on flat states, so some spectral point takes these values there (Zuiddam thesis Cor 2.18 via BV Rem 3.8). Stated as Prop 4.3 with Table 1 in 2604.18283 (2026, unverified) | Σ_b θ(b)[b separates]: tree metric |
| geometric means of cut observables | θ on a non-crossing family, α ∈ (0,1) | spectral point with these values on flat states exists **[proved here]** on top of BV Thm 4.5, Prop 5.1, Prop 5.4, Rem 3.8 (argument below) | (1−α) × tree metric |
| geometric means of cut observables | any θ on bipartitions, α ∈ [1/2,1) | F^{α,G} is additive and multiplicative on flat states **[read]**: BV Cor 5.5; extends to a spectral point: BV Rem 3.8 | (1−α) Σ_b θ(b)[b separates] |
| same | crossing θ, α ∈ (0,1/2) | one-sided (monotone, sub-multiplicative, subadditive) **[read]**: BV Thm 4.5. On a single wire it equals q^((1−α)d_θ); on a normalised flat state it lies between ∏_b rank_b^(αθ(b)) and ∏_b rank_b^((1−α)θ(b)) **[proved here]** from Prop 5.1 and the proof of Prop 5.3 | not known to be a price |
| geometric mean of cut functionals ∏_b f_{α,b}^θ(b) | any θ, α ∈ [0,1] | one-sided (monotone, multiplicative, superadditive) **[read]**: BV Prop 3.3(5), Ex. 5.2 | (1−α) Σ_b θ(b)[b separates], but not a price in general (section B4) |
| crossing θ at α = 0 | | no functional: "open problem" in BV §1.2 **[read]**; the ordered variant is not normalised (2604.18283 Claim D.3, 2026, unverified) | excluded for the square, section B |

Derivations **[proved here]**.

* *Cut functionals.* A cut splits a component (wire or label) or not; the marginal of the network on S is
  flat of rank q^(number of split components). Hence Tr ρ_S^α = q^((1−α)·#split). **[computed here, §1]**
  for 17 networks on 3 and 4 sites, q = 2 and 3, all cuts.
* *Vrana's functionals.* E^{α,θ}(ψ) = sup_λ [(1−α) Σ_j θ_j H(λ_j) − α I_ψ(λ)] (Def 4.1). H(λ_j) ≤ log rank_j,
  I_ψ ≥ 0 for unit ψ, and I_ψ = 0 at the marginal spectra (Prop 3.4(iii)), which are uniform. So
  E = (1−α) Σ_j θ_j log rank_j. For a wire the joint distribution of the Young diagrams is explicit:
  P(λ,μ) = [λ = μ] dim S_λ(C^q) dim[λ] / q^n **[computed here, §3]** by brute force for q^n ≤ 81, and the
  finite-n value increases to (θ_u+θ_v) log q (n up to 2048).
* *Non-crossing θ, α ∈ (0,1).* The observables A^(b)_n = Σ_λ 2^(nH(λ/n)) P^S_λ ⊗ P^{S^c}_λ of nested or
  disjoint cuts commute (the P^S_λ are central in the group algebra of S_n acting on the sites of S), so
  the geometric mean is the product ∏_b (A^(b))^θ(b) and ⟨ψ^n| ∏_b (A^(b))^(sθ(b)) |ψ^n⟩, s = (1−α)/α, is an
  expectation over a joint distribution of diagrams (λ_b). Each marginal concentrates at the spectrum of
  ρ_b (Keyl–Werner, **[recalled]**), hence so does the joint law, and E^{α,A}(φ) ≥ Σ_b θ(b) H(ρ_b(φ)) for
  every unit φ. This is the hypothesis needed in the last display of the proof of BV Prop 5.4 with α' = 1,
  so the lower functional of that proposition lies below the upper functional of Thm 4.5 for every
  α ∈ (0,1). On flat states both equal the closed form (lower: take φ = ψ; upper: Prop 5.1). BV Rem 3.8
  then gives a spectral point. Confidence: good, not checked by anyone else.
* *Crossing θ, α ≥ 1/2.* Read, not re-proved. The mechanism is visible numerically **[computed here, §5]**:
  for the cuts 01|23 and 03|12 on four qubit sites the two observables on Sym³(C^16) do not commute
  (commutator norm 1218; with a nested cut: 10^-13); for ψ = the two diagonal wires the Kubo–Ando mean obeys
  the exact sandwich lower ≤ E_3 ≤ upper of Prop 5.3 and Prop 5.1 at n = 3 (α = 0.5: 0.432 ≤ 0.863 ≤ 0.879),
  and from the exact distribution across one cut the two bounds tend to log rank for α ≥ 1/2 (n = 120,
  α = 0.75: 1.908 and 1.935, limit 2) but the lower one tends to (log rank)·α/(1−α) for α < 1/2. That is
  why the method stops at 1/2.
* *Values on networks of three and four sites.* k = 3: every bipartition is a single-site cut, so all
  families coincide: d(u,v) = (1−α)(θ_u+θ_v), any metric of perimeter 2(1−α); triangle of wires: 2(1−α);
  GHZ: 1−α. k = 4, with site weights θ_i and pair-cut weights c_{12|34}, c_{13|24}, c_{14|23} summing to 1:
  d(1,2) = (1−α)(θ_1+θ_2+c_{13|24}+c_{14|23}) and so on; 4-cycle 1-2-3-4: (1−α)(2+2c_{13|24});
  complete graph: (1−α)(3+Σc); label on {1,2,3}: (1−α)(1−θ_4); label on all four: 1−α. The seven cut
  metrics of four sites are affinely independent, so for α ≥ 1/2 the realised metrics fill a 6-simplex:
  an open set of four-point metrics.

## B. Triangle inequality, four-point inequality, the crossing square

B1. *Triangle inequality.* Cut metrics satisfy it; more generally every LOCC spectral point does, because
entanglement swapping is deterministic **[proved here]**.

B2. *Four-point inequality* (two squared "diagonals" at most the four other squares, for each of the three
ways to choose the diagonals) **[proved here; computed §6]**. A tree metric on four points has pendant
lengths a_1..a_4 and one inner edge c separating {1,2} from {3,4}. Diagonals 12, 34:
Σ(a_i+a_j+c)² − (a_1+a_2)² − (a_3+a_4)² ≥ (a_1−a_2)² + (a_3−a_4)² + 2(a_1+a_2)(a_3+a_4) ≥ 0. Diagonals 13, 24:
d13² + d24² − d14² − d23² = 2(a_1−a_2)(a_3−a_4) ≤ (a_1+a_2)² + (a_3+a_4)² = d12² + d34². So all stars and
trees pass. For pair-cut weights only, with diagonals separated by c_i and c_j, it reads
(c_i+c_j)² ≤ (c_i+c_k)² + (c_j+c_k)²: three equal cuts pass, the crossing square (c_k = 0, c_i = c_j = 1/2;
sides 1/2, diagonals 1) fails, 2 > 1. Of 2000 random θ on the seven cuts, 458 fail.

B3. *An inequality for every LOCC spectral point* **[proved here; identity and conversions computed §7]**.
For 3-bit blocks, 2[x=v][y=u] = [x⊕y⊕u⊕v=0](σ(x,y)σ(v,u) + σ(x,u)σ(v,y)) with σ the octonion sign table
(eq. (12) of Anthropic's ETH paper; already in `tests/test_crossing_identity.py`). Read it as tensors on
four sites X, Y, U, V: 2C = T1 + T2, where C is two wires of dimension 8 (X–V and Y–U), and
T1 = Σ_s (signed wire X–Y)_s ⊗ (signed wire U–V)_s with s = x⊕y. Three conversions:

* W1 := wire(X,Y) ⊗ wire(U,V) ⊗ wire(X,U) → T1 **deterministically**: X and U hold the label s, fold it into
  their index with the signs, and measure it in the Fourier basis; the outcome is a sign (−1)^(κ·s) that X
  and Y undo locally because s = x⊕y. The label may equally sit between Y or X and U or V.
* W2 → T2 in the same way, the label between one of X, U and one of Y, V.
* T1 ⊕ T2 → C with probability 1/8 (each site measures which summand it holds in the ± basis; 8 of 16
  outcomes give C/2), that is T1 ⊕ T2 ≥ √2·C in the LOCC order.

With additivity on T1 ⊕ T2 this gives 2^α f(C) ≤ f(W1) + f(W2), and in distances of normalised wires

    8^(d(X,V)+d(Y,U)) ≤ 4^α [ 8^(d(X,Y)+d(U,V)+m1) + 8^(d(X,U)+d(Y,V)+m2) ],
    m1 = min(d(X,U), d(X,V), d(Y,U), d(Y,V)),   m2 = min(d(X,Y), d(X,V), d(U,Y), d(U,V)).

At α = 0 a square with sides 1/2 therefore has diagonals at most 11/12 (ℓ1: 1; Euclidean: 0.707). The
four-point inequality that `NOTES.md` reads in the VP ≠ VNP preprint would give 0.707; that is stronger and
unverified, the bound here is self-contained. The same identity for 2- and 4-dimensional blocks (complex
numbers, quaternions) holds but gives N^D ≤ (N/2)^α(...), which never excludes the square: only the
8-dimensional one does. The binor identity gives 2^a ≤ 2^b + 2^c for the three matching sums at α = 0, met
with equality by the square.

B4. *The crossing square.* Sides t, diagonals 2t.

* α ∈ [1/2,1): t = (1−α)/2 is realised **[read]** (BV Cor 5.5, Rem 3.8). Consistent with B3: 1500 random
  cut metrics at α ≥ 1/2 satisfy it **[computed §7]**.
* B3 gives t ≤ (1+2α)/3. At the scale of the known points, t = (1−α)/2, this fails exactly for α < 1/7.
* A lower bound on t: project the 4-cycle of wires of dimension N onto index tuples (a, a+s, a+2s, a+3s),
  s in a set S without solutions of s1+s2+s3 = 3s4; each site filters its own pair of indices, the survivors
  form a matching, and the result is a GHZ state on all four sites of dimension N|S| with probability |S|/N³
  **[computed §8 for N = 5, 7, 11]**. With |S| = N^(1−o(1)) (Behrend's construction, **[recalled]**) and
  ℓ([4]) = 1−α: 4t ≥ 2 − 4α. At α = 0 this is the case "cycle" of Vrana–Christandl 2017, Thm 1 **[read]**.
* Together: a square of this shape needs 1/2 − α ≤ t ≤ (1+2α)/3, impossible for **α < 1/10**
  **[proved here]**. At α = 0: t ≥ 1/2 and t ≤ 1/3.
* More at α = 0: pair-cut weights c_1 ≥ c_2 ≥ c_3 of total 1 are excluded when 8^(3c_3−c_1) + 8^(3c_3−c_2) < 1,
  a neighbourhood of the square (for c_1 = c_2: c_3 < 1/21).
* Why additivity is needed: g = ∏_b f_{α,b}^θ(b) is, for every θ and α, LOCC-monotone, multiplicative and
  superadditive (BV Prop 3.3(5), Ex. 5.2 **[read]**; criterion **[computed §2]** on random states), and it
  takes the square's values on wires. So no argument that uses only conversions and tensor products can
  exclude the square; B3 uses the direct sum.

## C. A label on three sites

ℓ(S) = (1−α) Σ_b θ(b)[b splits S]. A cut that splits {u,v,w} isolates one of them and so separates exactly
two of the three pairs: perimeter = 2ℓ **[proved here; computed §6]** for 800 random θ, k = 3..6. For any S,
[b splits S] is the extent of S in the coordinate of b, so ℓ(S) is the half-perimeter of the bounding box in
the ℓ1 embedding by cuts: the "coincidence of form" of SURVEY 4.5 is exact for these functionals, and
trivially so. For k = 3 the label value is forced, so every known three-site price has perimeter 2(1−α).

## D. What every LOCC price must satisfy, and the triangle ⇄ GHZ question

For every f with exponent α **[proved here]** unless tagged:

* d is a pseudometric, d ≤ 1−α (GHZ → wire is deterministic), every spanning tree has weight ≥ 1−α (a tree
  of wires → GHZ is deterministic).
* α = 0: d dominates a convex combination of cut metrics, d ≥ Σ_b θ(b) δ_b pointwise. (Vrana–Christandl
  Thm 1 with weights gives ⟨w,d⟩ ≥ mincut(w) for all w ≥ 0; then linear-programming duality.)
* Three sites, P := perimeter: max(3/2·(1−α), 2 − 3α) ≤ P ≤ 3(1−α), and 2 ≤ P ≤ ω at α = 0 (asymptotic rank
  of matrix multiplication, **[recalled]**). The bound 2 − 3α
  is the projection of the triangle onto triples (a, a+s, a+2s), s in a set without three-term progressions:
  GHZ of dimension N|S| with probability |S|/N² **[computed §8]**, Behrend **[recalled]**. (N odd, or coprime
  to 6 for the 4-cycle; a wire can be shrunk to such a dimension deterministically.)
* The four-site inequality B3.

Let ρ_f = P/(1−α) = perimeter/label for three sites. All known functionals have ρ_f = 2; the constraints
allow 3/2 ≤ ρ_f ≤ 3. With the Jensen–Vrana rate formula E*(r,ψ,φ) = inf_f (r α(f) + log f(ψ)) / log f(φ)
(success probability 2^(−rn+o(n))) **[read]** (JV introduction, and the equation after Prop 3.6):

* *Triangle → GHZ.* Known functionals give E* ≤ 2 for every r, nothing more. The projection gives E* = 2
  for r ≥ log q **[proved here]**, in line with rate 2 under SLOCC (Strassen 1987; Vrana–Christandl 2017).
  For small r: 3/2 + r/(2 log q) ≤ E* ≤ 2. The combing bound of Vrana–Christandl 2019, Thm 1, evaluates to
  3/2 on the triangle **[computed §9]**, the same as teleportation. As r → 0 the formula tends to inf_f ρ_f.
  So "is it 2?" is the question whether some LOCC price has perimeter below twice the label. **[open]**;
  the 2017 paper states the same question for cycles.
* *GHZ → triangle.* Known functionals give at most 1/2 triangle per GHZ state. Under SLOCC the rate is 1/ω
  (Strassen, **[recalled]**); deterministically 1/3; with vanishing error exactly 1/3, since the regularised
  relative entropy of entanglement is 1 for GHZ and 3 for the triangle (Plenio–Vedral bound
  E_R(ψ_ABC) ≥ E_R(ρ_AB) + S(ρ_AB); **[recalled]**, re-derived, not checked against the paper). As r → 0
  the formula tends to 1/sup_f ρ_f. A certificate of anything below 1/2 needs ρ_f > 2: at α = 0 that is
  an explicit spectral point with perimeter above 2, which is what the 2026 claims about ω are about.

So the proved functionals from before 2026 sit on the line ρ = 2 and say nothing about either direction
beyond it. In the language of `NOTES.md` they are flat in the trivial ℓ1 sense.

## What check.py does

About 94 000 assertions, numpy only. §1 cut functionals from state vectors (q = 2, 3, three and four sites);
§2 Jensen–Vrana criterion on random states; §3 Schur–Weyl projectors from the definition (eigenprojectors
of the sum of transpositions) and the finite-n functional; §4 entropies along random SLOCC orbits; §5 the
Bugár–Vrana observables on Sym³(C^16), their commutators, the Kubo–Ando mean in the 5-dimensional cyclic
subspace of ψ^{⊗3} (invariance checked; the full 816-dimensional computation gave the same four digits
during development), the two bounds for n up to 120; §6 metric identities; §7 the crossing identity, the
three LOCC conversions branch by branch with their probabilities, the resulting chain
2^α f(C) ≤ f(T1)+f(T2) ≤ f(W1)+f(W2) evaluated on the tensors for the seven cut functionals, thresholds 1/7,
1/10, 1/3;
§8 the projections of the triangle and the 4-cycle; §9 arithmetic.

## Limits

* The Bugár–Vrana points with crossing cuts exist by an extension theorem. Their values off the flat
  states are unknown and they need not be unique. I read the proofs of Prop 5.1, 5.3, 5.4 and Cor 5.5 and
  checked the finite-n inequalities numerically at n = 3; I did not re-derive the axioms O1–O5 for
  geometric means (Prop 4.8).
* The non-crossing case for α < 1/2 and inequality B3 are my arguments, not reviewed.
* For α ∈ [1/10, 1/2) I do not know whether the crossing square is a price. The numerics reachable here
  (n = 3) cannot decide whether F^{α,G} is multiplicative there.
* Behrend-type sets are used for exponents; the script only checks the combinatorics for N ≤ 13.
* The statements about 2604.18283 and about the autumn preprints are from reading, not verification.
  Nothing here tests the claims ω ≤ 9/4 or the existence of Euclidean prices.
* Not done: an explicit list of all four-point cut metrics excluded at α = 0 beyond pure pair cuts; the
  upper boundary of the three-site band near α = 0 (every bilinear algorithm with its success probability
  gives a point); k ≥ 5 numerically (the formulas are general).

## Searches (3 December 2026)

Nothing found that evaluates LOCC spectral points on wires as a metric, states B3, or settles the triangle
rate; that is all "not found" means here.

1. `asymptotic spectrum of LOCC transformations EPR pairs graph tensor metric distance between parties cut metric "four-point" OR "nonpositive curvature"`
2. `GHZ distillation rate from triangle (ring) of EPR pairs LOCC vanishing error rate 2 or 3/2 open problem Vrana Christandl Salek Winter`
3. `Bugár Vrana "operator geometric means" Rényi entanglement entropies arbitrary bipartitions crossing bipartitions graph tensors spectral point existence follow-up`
4. `"asymptotic spectrum" tensors "tree metric" OR "cut metric" OR "ℓ1 metric" EPR pairs parties quantum functionals laminar bipartitions graph tensors distance`
5. `matrix multiplication exponent LOCC success probability error exponent GHZ to EPR triangle "strong converse" OR "converse error exponent" asymptotic spectrum Vrana Jensen omega trade-off`

Abstract pages opened: arXiv:2308.01134, arXiv:2507.13778. Titles seen, not read: arXiv:2309.11429,
2409.01130, 2509.22152, 0805.2977, 1310.3244.

## Sources (TeX read from arXiv)

* JV: Jensen, Vrana, "The asymptotic spectrum of LOCC transformations", arXiv:1807.05130.
* Vrana, "A family of multipartite entanglement measures", arXiv:2008.11108.
* BV: Bugár, Vrana, "Interpolating between Rényi entanglement entropies for arbitrary bipartitions via
  operator geometric means", arXiv:2208.14438.
* CVZ: Christandl, Vrana, Zuiddam, "Universal points in the asymptotic spectrum of tensors",
  arXiv:1709.07851 (theorem numbers as cited in 2604.18283).
* Vrana, Christandl, "Entanglement distillation from Greenberger–Horne–Zeilinger shares", arXiv:1603.03964
  (2017); "Distillation of Greenberger–Horne–Zeilinger states by combinatorial methods", arXiv:1805.09096 (2019).
* Botero, Christandl, Fraser, Leigh, Nieuwboer, "On quantum functionals for higher-order tensors",
  arXiv:2604.18283 (2026 preprint, unverified).
