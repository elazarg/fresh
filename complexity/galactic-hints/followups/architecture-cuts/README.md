# Expressivity bounds from all cuts at once

Candidate 8 of [`../../SURVEY.md`](../../SURVEY.md) (section 4.6, shortlist row 8). 3 December 2026.

The object: a network of tensors of fixed shape. A graph G, a bond dimension r_e on every edge, a
tensor at every vertex with one leg per incident edge and possibly one physical leg. TNS(G, r) is
the set of tensors obtained by contracting the bonds. A path gives tensor trains and recurrent
arithmetic circuits, a tree gives hierarchical Tucker and the convolutional arithmetic circuit
without overlaps, a cycle gives tensor rings. R_S(T) is the rank of T flattened across a
bipartition S of the physical legs. Logarithms are to base 2.

Tags: **proved** = argument in this file; **computed** = `check.py`, exact integer arithmetic
unless marked float; **read** = source opened this session, place given; **searched** = abstract
or search summary only; **recalled** = from memory, not looked up; **reading** = interpretation,
not a mathematical claim; **open**.

## Statement

1. **Single cut.** R_S(T) ≤ the least product of r_e over edge sets separating S from its
   complement. (proved, standard; for the convolutional circuit this is Claim 1 of Levine,
   Yakira, Cohen, Shashua.) A generic choice of tensors attains, for all S at once, whatever each
   S attains alone (proved, one line). That is the minimal cut when all r_e are powers of one
   integer (read: Cui et al., Theorem 3.8) and can be less otherwise (computed: their example,
   7 against 8).

2. **A weighted combination of cuts is not a new bound.** Each single-cut condition is linear
   in the log r_e, so any nonnegative combination follows from the single ones. The combination
   has one use: it is the dual certificate for total width. If d = Σ λ_S δ_S is a weighted sum of
   cut metrics, then Σ_e d(e) log r_e ≥ Σ_S λ_S log R_S(T). (proved) The same holds for every
   functional of Strassen's theory that is known: restricted to wires each is a weighted sum of
   cuts, and its condition is implied by the single cuts. (proved, from definitions read in
   Christandl, Vrana, Zuiddam and in Christandl, Lysikov, Steffan, Werner, Witteveen.)

3. **Trees: nothing to add.** T lies in TNS(tree, r) exactly when its rank across each edge of
   the tree is at most r_e (read: Ye and Lim, Theorem 8.8 and Corollary 8.9). The cut bounds for
   all other bipartitions then follow. (proved; float check on a path of five.)

4. **Cycles at fixed width: the cuts are far from sufficient, and what is missing is not a
   combination of cuts.**
   * Ring of four, bond 2, one qubit per site. All seven single-cut bounds are vacuous. The
     closure of the set is a hypersurface of degree 6 in the 16-dimensional space (read:
     Bernardi, De Lazzari, Gesmundo, Theorem 5.3, proved there by computer algebra; here the
     dimension 15 and the vanishing of the sextic are recomputed).
   * New here, as far as my searches go: a five-line proof of that equation; the observation that
     the **crossing** δ(i₁ = i₃) δ(i₂ = i₄) of two qubit wires has the value 2 on it, so a ring
     of four with bond 2 cannot represent the crossing even approximately (proved); and the
     list of rank profiles: of the 26 profiles of seven cut ranks that occur among 4-qubit
     tensors, the ring attains 25, and the missing one is the crossing's (computed, with the
     general list taken from all 0/1 tensors). The crossing is exact with bonds (4, 2, 1, 2),
     which have the same total log-width as (2, 2, 2, 2), and with bonds (3, 3, 3, 3).
     (computed, explicit.)
   * The condition behind the equation is a **single cut applied to the antisymmetrised square
     of the network**. Two copies of a network, symmetrised or antisymmetrised at each site,
     split into a sum over sign patterns on the edges; a bond of dimension r becomes a bond of
     dimension r(r+1)/2 or r(r−1)/2. For the ring of four this bounds a rank by
     C(r₁₂,2)C(r₄₁,2) + C(r₂₃,2)C(r₃₄,2), which is 2 for bond 2, where the cuts of the doubled
     network allow the full rank 3. (theorem in section 4; proved; computed for bonds 2 and 3
     and on a ring of six.)
   * By-product: the same equations settle five dimensions that the source left between two
     consecutive integers: for local dimensions (n₁, 2, n₃, 2) and bond 2 the dimension is 20,
     24, 24, 28, 32 for (n₁, n₃) = (2,3), (2,4), (3,3), (3,4), (4,4). (proved, with exact rank
     computations.)
   * For generic targets the main extra condition is the parameter count, which on long rings
     asks for twice the log-width that the cuts ask for. (proved from a bound read in the same
     source.)

5. **Many copies.** For T^{⊗N} and bonds r^N the question is exactly Strassen's: T is
   asymptotically representable with log-widths x if and only if every spectral functional
   allows it (read: Christandl et al., Theorems 16 and 18). Write B(T) for the set of such x and
   P(T) for the polyhedron cut out by the single cuts; B(T) ⊆ P(T).
   * B = P is proved for trees; for targets of GHZ type on any graph (read: Vrana and
     Christandl, Theorem 1); for targets made of pairs wherever fractional routing meets the cut
     condition, which includes every network on four sites (proved from classical routing); and,
     on the ring of four, for generic targets and for the crossing, where the four vertices of P
     are the four ways of deleting an edge (proved, computed). So what fails at fixed width in
     item 4 disappears for powers.
   * On the triangle, for targets with three equal ranks d, B = P follows from the asymptotic
     rank conjecture, and together with ω = 2 it is equivalent to it. Any proof that all such
     targets reach a point below the time-shared trees (2/3, 2/3, 2/3) log d improves Strassen's
     general bound d^{2ω/3} on asymptotic rank. (proved, from theorems read or recalled.)
   * No known functional gives a condition outside P (item 2). A condition outside P needs a
     price that is not a sum of cuts. For targets made of pairs the first instance is K₂,₃ with
     the four non-adjacent pairs: every cut allows rate 1, routing gives exactly 3/4, and the
     certificate for 3/4 is a metric that is not ℓ₁. (computed) Whether tensor conversions do
     better than 3/4 there is open; I found nothing on it.

6. **Transformers.** The bounds of Sanford, Hsu, Telgarsky and of Peng, Narayanan,
   Papadimitriou limit the bits one output position receives from the other side of a split, by
   heads × dimension × precision, whatever the split. One layer is a star with a capacity at
   each site, which is a tree, so item 3 applies. (reading)

7. **Conclusion, in two sentences.** "All cuts at once", read as weighted combinations of cut
   bounds or as prices that are sums of cuts, gives nothing beyond the single cuts: it is
   implied by them, exact on trees, and attained in every asymptotic case that can be decided
   today, while the general asymptotic question is Strassen's spectrum problem and on the
   triangle has the strength of the asymptotic rank conjecture. What a cyclic architecture of
   fixed width cannot do beyond its cuts is real but of another kind: a parameter count (up to a
   factor 2 in log-width for generic targets) and sign-sector conditions such as the one that
   keeps a ring of bond 2 away from the crossing, and in the cases decided here both disappear
   when copies are taken together.

## Argument

### 1. The single cut, and what the cited papers state

*Proof of the bound.* Let X be a set of vertices containing the physical vertices of S and no
other physical vertex. Contract the tensors inside X and those outside X separately. T is the
sum over the index values on the edges leaving X of (a tensor on S) ⊗ (a tensor on the rest),
so R_S(T) ≤ ∏_{e ∈ δ(X)} r_e. ∎

*All cuts at once, for the maximum.* For each S the parameter values at which R_S is largest
form a nonempty Zariski-open subset of an irreducible parameter space. Finitely many of them
intersect. So the largest values of all R_S occur together. ∎ If every site has physical
dimension at least the product of its bond dimensions, the network's own bond state has
R_S = ∏_{e ∈ δ(S)} r_e for every S. (proved)

*Computed.* `check.py` A: rank ≤ minimal cut on every bipartition of a path, a binary tree with
internal vertices, a ring of four with bonds 2, 3, 2, 2, and a 2 × 3 grid with internal
vertices. The example of Cui et al. (three inputs of dimension 2, outputs 3 and 3, two inner
bonds 2) has minimal cut 8 and rank 7 at five random integer points.

*Statements, quoted from the papers (all read this session).*

* Cohen, Shashua, "Inductive bias of deep convolutional networks through pooling geometry",
  arXiv:1605.06743, §5. Claim 1: "for any partition (I, J) of [N], it holds that
  sep(h_y; I, J) = rank⟦A^y⟧_{I,J}". Theorem 1: "Let (I, J) be a partition of [N], and
  ⟦A^y⟧_{I,J} be the matricization w.r.t. (I, J) of a coefficient tensor A^y (eq. 2) realized by
  the deep network (fig. 1(a) with size-4 pooling windows). For every l ∈ {0…L−1} and
  k ∈ [N/4^l], define I_{l,k} and J_{l,k} as in eq. 6. Then, the maximal rank that ⟦A^y⟧_{I,J}
  can take (when network weights vary) is: No smaller than min{r_0, M}^S, where
  S := |{k ∈ [N/4] : I_{1,k} ≠ ∅ ∧ J_{1,k} ≠ ∅}|. No greater than
  min{M^{min{|I|,|J|}}, r_{L−1} ∏_{t=1}^{4} c_{L−1,t}}, where c_{0,k} := 1 for k ∈ [N], and
  c_{l,k} := min{M^{min{|I_{l,k}|,|J_{l,k}|}}, r_{l−1} ∏_{t=1}^{4} c_{l−1,4(k−1)+t}} for
  l ∈ [L−1], k ∈ [N/4^l]." The upper bound is a recursion over the pooling tree, not yet stated
  as a cut.
* Levine, Yakira, Cohen, Shashua, "Deep learning and quantum entanglement", arXiv:1704.01552,
  §7. Claim 1: "Then, the rank of the matricization ⟦A^y⟧_{A,B} is no greater than: min_C W_C,
  where C is a cut w.r.t (V^A, V^B) and W_C is the multiplicative weight defined by eq. 15."
  Theorem 2, with φ^p the network whose bond dimensions are rounded down to powers of p: "Then,
  the rank of the matricization ⟦A^y⟧_{A,B} is at least: max_p min_C W_C^p almost always, i.e.
  for all configurations of the ConvAC network weights but a set of Lebesgue measure zero."
* Sanford, Hsu, Telgarsky, "Representational strengths and limitations of transformers",
  arXiv:2306.02896, Theorem 7: "There is universal constant c > 0 such that for sufficiently
  large N, and any M ≥ N + 1, if mpH ≤ cN / log log N, then there is no f ∈ T^{1,H}_{1,m,1,p}
  satisfying f(X) = Match3(X) for all X ∈ [M]^N." The proof (Appendix C.2) is a two-party
  protocol in which O(mpH log log N) bits pass between the holders of the two halves of the
  input to compute one output position; set disjointness then gives the bound.
* Peng, Narayanan, Papadimitriou, "On limitations of the transformer architecture",
  arXiv:2402.08164, Theorem 1: "Consider a function composition problem with input domain size
  |A| = |B| = |C| = n, and an H-headed transformer layer L with embedding dimension d and
  computation precision p, and assume that H(d + 1)p < n log n. Then L cannot solve correctly
  the function composition problem. In particular, if R = n log n − H(d + 1)p > 0, then the
  probability, over all possible functions and queries, that L answers the query incorrectly is
  at least R / (3n log n)." The proof uses three parties, two of whom speak only to the third.
* Cui, Freedman, Sattath, Stong, Minton, "Quantum max-flow/min-cut", arXiv:1508.04644,
  Theorem 3.8: "If there exists an integer d > 0, such that the capacity function c at each
  edge is a power of d, then QMF(G, c) = QMC(G, c)." Example 3.15: "QMC(G₁, c₁) = 8 and
  QMF(G₁, c₁) ≤ 7".
* Hastings, "The asymptotics of quantum max-flow min-cut", arXiv:1603.03717, abstract: "the
  ratio of the quantum max-flow to the quantum min-cut converges to 1 as the dimension N of the
  degrees of freedom on the edges of the network tends to infinity." This is for the version
  with identical tensors, the conjecture of Calegari, Freedman, Walker (2010), which I did not
  open.

The survey's wording for transformers, "a layer passes a bounded number of bits between two
halves of the input", should read "to one output position".

### 2. Why weighted cuts add nothing

P(T) = {x ≥ 0 : Σ_{e ∈ δ(X)} x_e ≥ log R_X(T) for all X}, with x_e = log r_e. A nonnegative
combination of valid inequalities is valid. Written with d = Σ_X λ_X δ_X it reads
Σ_e d(e) x_e ≥ Σ_X λ_X log R_X(T): bits × distance on the left, and on the right the cost of
the target under the price d. This is the lower bound on the total width of any network that
represents T, and for the crossing on the ring of four the pair cuts {1,2} and {1,4} together
give total log-width ≥ 4 where each cut alone gives 2. It is a consequence of the single cuts
and not a further condition on r.

*Known functionals.* A spectral functional φ (monotone under restriction, multiplicative,
additive, φ(GHZ_r) = r) gives the condition log φ(T) ≤ Σ_e x_e d_φ(e) with
d_φ(u, v) = log φ(EPR₂ between u and v). d_φ is a metric with values in [0, 1] because pairs
can be relayed and a pair is a restriction of GHZ₂. (proved) The known functionals are the
flattening ranks and the quantum functionals F_θ, θ a probability vector on the parties
(read: Christandl et al., §5.4, "in fact encompassing all known examples"; definitions in
Christandl, Vrana, Zuiddam, arXiv:1709.07851, §1 and §3), also applied after grouping parties.
For a flattening rank, d_φ is the cut metric. For F_θ, log F_θ(T) is the largest value of
Σ_i θ_i H(ρ_i) over the marginals of degenerations of T, so it is at most Σ_i θ_i log R_i(T),
and on a pair it is (θ_u + θ_v) log r. The condition
Σ_i θ_i H(ρ_i) ≤ Σ_i θ_i Σ_{e ∋ i} x_e follows from the single-site cuts. ∎ These functionals
separate tensors from each other. They do not separate a tensor from a network further than the
cuts do.

### 3. Trees

Ye and Lim, "Tensor network ranks", arXiv:1801.02662, Theorem 8.8: for a tree G "the G-rank
of T is given by rank_G(T) = (r₁, …, r_c), r_p = rank(♭_{i_p j_p}(T))", the ranks of the
flattenings across the edges; Corollary 8.9: the set is the variety cut out by the minors of
those flattenings. They add: "when G contains a cycle, G-rank cannot be computed as matrix
ranks of flattening maps and tns(G; r₁, …, r_c; n₁, …, n_d) is not Zariski closed in general."
For trees with internal vertices the same statement is the theorem on the hierarchical format
(Hackbusch and Kühn 2009, Grasedyck 2010; recalled).

Consequence (proved): if the edge ranks of T are at most r_e then T ∈ TNS(tree, r), and then
item 1 gives every other cut bound. Among all cut conditions only those of the tree's own edges
carry information. A convolutional arithmetic circuit has shared weights and fixed pooling
tensors, so it is a subset of the tree format; the extra restrictions are not cut conditions.
(reading)

*Computed (float).* `check.py` B: a ring state on five sites is rebuilt as a train whose bonds
are its four edge ranks (2, 4, 4, 2), to relative error 10⁻¹⁵.

### 4. The ring of four

Sites 1, 2, 3, 4 in cyclic order, T(i, j, k, l) = Tr(A_i B_j C_k D_l). Bipartitions: four single
sites (cut bound r·r), the pairs 12|34 and 14|23 (two edges each) and 13|24 (all four edges).

**Theorem (sign sectors of the square; proved).** Let T ∈ TNS(G, r) with vertex tensors A_v.
Let W be a set of physical vertices and let Q_W project V_v ⊗ V_v onto Λ²V_v for v ∈ W and onto
S²V_v for the other physical vertices. Then

    Q_W (T ⊗ T) = Σ_J T_J ,

the sum over the edge sets J that meet each v ∈ W in an odd number of edges and every other
vertex in an even number (the W-joins), where T_J is a tensor network state on G with bond
dimension C(r_e, 2) on the edges of J and C(r_e + 1, 2) on the others. Hence, for every
bipartition S, R_S(Q_W(T ⊗ T)) ≤ Σ_J (minimal cut for S with those bond dimensions).

*Proof.* T ⊗ T is the contraction of the tensors A_v ⊗ A_v over doubled bonds E_e ⊗ E_e. Split
each doubled bond as S²E_e ⊕ Λ²E_e; the contraction pairs symmetric with symmetric and
antisymmetric with antisymmetric. This writes T ⊗ T as a sum over sign patterns s on the
edges. At a vertex v, exchanging the two copies on all legs at once fixes A_v ⊗ A_v. The
component of A_v ⊗ A_v with signs s_e on its bonds and sign σ on its physical leg is fixed by
the exchange and is also multiplied by σ ∏_{e ∋ v} s_e, so it vanishes unless that product is
+1. With σ = −1 on W and +1 elsewhere, the surviving patterns are the W-joins. ∎
(`check.py` E1 checks the vanishing for all 16 sign patterns at a vertex with three bonds.)

**Corollary (ring of four; proved).** Let M(x, t) be the matrix with entries
Σ_{i,k} T(i, j, k, l) x_i t_k, rows j, columns l. Each 2 × 2 minor of M(x, t) is a form of
degree 2 in x and degree 2 in t. Its coefficient matrix, rows indexed by the monomials
x_i x_{i'} and columns by t_k t_{k'}, has rank at most

    C(r₁₂, 2) C(r₄₁, 2) + C(r₂₃, 2) C(r₃₄, 2).

*Proof.* The minor is Q_W(T ⊗ T) with W = {2, 4}, contracted with fixed 2-vectors at sites 2
and 4 and evaluated with both copies of x equal and both copies of t equal. The W-joins of the
four-cycle are its two arcs between 2 and 4. On the arc through site 1 the two bonds at site 1
are antisymmetric, so that term has rank at most C(r₁₂, 2) C(r₄₁, 2) across site 1; the other
arc gives the second summand across site 3. ∎ A direct proof for bond 2 and qubits:
M(x, t) = Bᵀ (A(x)ᵀ ⊗ C(t)) D′ for two 4 × 2 matrices B, D′ built from the site tensors, and
Λ²(G ⊗ K) = S²G ⊗ det K ⊕ det G ⊗ S²K, so by Cauchy–Binet
det M(x, t) = u(x) det C(t) + det A(x) w(t) with quadratic forms u, w.

For bond 2 the bound is 2. With one qubit per site the coefficient matrix is 3 × 3 and its
determinant is the invariant I₆ of degree 6 that Bernardi, De Lazzari and Gesmundo
(arXiv:2101.03148, Theorem 5.3: "TNS^{C₄}_{m,n} is a hypersurface of degree 6") show to vanish
on the ring by a Macaulay2 computation after normalisation. Their theorem also gives that the
closure of the ring set is exactly {I₆ = 0}.

**The crossing.** For T = δ(i = k) δ(j = l) the matrix M(x, t) is (x·t) times the identity,
det M = (x₀t₀ + x₁t₁)², and the coefficient matrix is diag(1, 2, 1), so I₆ = 2. (proved;
`check.py` D1.) I₆ is continuous and vanishes on the ring set, so the crossing is not a limit of
ring states with bond 2. Every tensor with rank profile (2, 2, 2, 2 | 4, 4, 1) is the crossing
up to invertible maps on the four sites (rank 1 across 13|24 makes it X(i, k) Y(j, l), and rank
4 across 12|34 makes X and Y invertible), so no tensor with this profile is such a limit.
(proved) A local optimiser from three starts stops at squared distance 1.0003 from the
crossing, whose squared norm is 4; the crossing with one of its four terms removed has I₆ = 0
at squared distance 1. (computed, float; a local search, not a certified minimum.)

In the terms of the survey: the non-crossing pairings 12|34 and 14|23 are ring states with two
bonds of dimension 1. The crossing is not, and the reason is a sum over two signed sectors,
each with a cheap cut. (reading)

**Which cut ranks occur together.** Profile = (R₁, R₂, R₃, R₄ | R₁₂, R₁₄, R₁₃), where R₁₂ is
the rank across 12|34, R₁₄ across 14|23 and R₁₃ across 13|24. (computed, `check.py` D2, D3.)

| | nonzero profiles | triples (R₁₂, R₁₄, R₁₃) |
|---|---|---|
| allowed by the seven single-cut bounds of the ring (bond 2) | all | all 64 with entries 1…4 |
| occurring among all 65 535 nonzero 0/1 tensors of four qubits | 26 | 19 |
| attained by the ring with bond 2 (one exact witness each) | 25 | 18 |
| missing | (2, 2, 2, 2 \| 4, 4, 1) | (4, 4, 1) |

Most of the restriction has nothing to do with the network. In all 19 triples the two largest
entries are equal; for the value 4 this follows from the identity
det(12|34) − det(13|24) + det(14|23) = 0 for 4-qubit tensors (computed symbolically; in Luque
and Thibon 2003 as L + M + N = 0, recalled). In exploration, 800 000 random tensors with
entries −1, 0, 1 gave no further profile; this is not in the script. With physical dimension 4
the bond state attains the full triple (4, 4, 16).

**Other bonds for the crossing.** In log-widths (x₁₂, x₂₃, x₃₄, x₄₁) the cut polyhedron of the
crossing has exactly four vertices, (2, 1, 0, 1) and its rotations, with total 4, and
(1, 1, 1, 1) is their mean. (computed, exact.) The vertices are exact representations: bonds
(4, 2, 1, 2), one pair relayed through site 2 and the other through site 1. The mean is not:
bonds (2, 2, 2, 2) fail. Bonds (3, 3, 3, 3) work, by splitting the crossing as two terms, one
with bonds (2, 1, 1, 2) and one with (1, 2, 2, 1). (computed, explicit matrices in D4.) So
the least uniform bond for one copy is 3, against the cut bound 2, and two copies fit in bonds
(4, 4, 4, 4).

**Dimensions (by-product).** For bond 2 and local dimensions (n₁, 2, n₃, 2), the closure of
TNS lies in {rank of the form ≤ 2} by the corollary. At a point p of TNS where the form has
rank 2, the differentials of the 3 × 3 minors span the functionals Ṫ ↦ ℓᵀ dΦ_p(Ṫ) ρ with ℓ, ρ
in the left and right kernels, so dim TNS ≤ (ambient dimension) − (rank of that map). The
Jacobian of the parametrisation gives a lower bound. Both ranks are computed exactly at integer
points (`check.py` F):

| (n₁, 2, n₃, 2) | (2,2,2,2) | (2,2,3,2) | (2,2,4,2) | (3,2,3,2) | (3,2,4,2) | (4,2,4,2) |
|---|---|---|---|---|---|---|
| dimension | 15 | 20 | 24 | 24 | 28 | 32 |
| ambient | 16 | 24 | 32 | 36 | 48 | 64 |
| bounds in Table 2 of the source | 15 (proved) | 20…21 | 24…25 | 24…25 | 28…29 | 32…33 |

(proved: the corollary by hand, the ranks by exact computation.) These are the starred rows of
Table 2 of Bernardi, De Lazzari, Gesmundo, the exceptional cases of their Conjecture 5.4 for
the square; I did not find them settled in the thesis of De Lazzari (2022) or in Bernardi and
Gesmundo, arXiv:2602.15114 (2026), which treats the triangle.

**Generic targets and the parameter count.** On a ring of n sites with local dimension d and
bond r the set has dimension at most n(d − 1)r² + 1 (read: same source, Corollary 1.2). To
contain a dense set of tensors it needs n(d − 1)r² + 1 ≥ dⁿ, so
log r ≥ (n/2) log d − (1/2) log(n(d − 1)). The cuts ask for log r ≥ ⌊n/2⌋ (log d)/2, and a path
inside the ring achieves log r = ⌊n/2⌋ log d. For generic single-copy targets a ring therefore
saves at most the factor √(n(d − 1)) in r over a path, and the cut bound is too optimistic by a
factor 2 in log r. (proved from the bound read)

**The triangle.** With bond 2 the three single-cut bounds allow every tensor of local dimension
up to 4, and the set has dimension 25 of 27 for local dimension 3 and 37 of 64 for local
dimension 4. (computed, exact Jacobian ranks; these equal the bound of the same Corollary 1.2.)
A named target: GHZ₄ on three parties has all three ranks 4 and is neither a restriction nor a
degeneration of the triangle with bond 2, because the border subrank of the 2 × 2 matrix
multiplication tensor is ⌈3·4/4⌉ = 3 (read: Kopparty, Moshkovitz, Zuiddam, arXiv:2002.09472,
§1 and §6); asymptotically it is attained (next section). Every T ∈ (C^d)^{⊗3} lies in the
triangle with one edge deleted and bonds (d, d), so T^{⊗3} lies in the triangle with bonds
(d², d², d²). (proved)

### 5. Many copies

*Definitions.* Let every vertex be physical and G(r) = ⊗_e EPR_{r_e} the bond state, so that
TNS(G, r) is the set of restrictions of G(r). Say x ∈ B(T) if for every ε > 0 and all large N,
T^{⊗N} is a restriction of G(⌈2^{N(x_e + ε)}⌉). B(T) is closed, upward closed and convex
(products of networks multiply bond dimensions), and B(T) ⊆ P(T) because ranks multiply.
(proved) By Strassen's theorem (read: Christandl et al., arXiv:2307.07394, Theorem 16: "We
have an asymptotic restriction |ϕ⟩ ≳ |ψ⟩ if and only if f(|ϕ⟩) ≥ f(|ψ⟩) for all f ∈ X(k)",
and Theorem 18 for networks), B(T) = {x : log φ(T) ≤ Σ_e x_e d_φ(e) for all φ} (for rational
x directly, in general by closure). This is parts A, B and C of the survey with nothing added,
and it is in the literature in this form.

*Where B = P is proved.*

* Trees, already for one copy (section 3).
* T = GHZ_R on all parties, any G. Vrana and Christandl, arXiv:1603.03964, Theorem 1: "Let the
  state corresponding to the hypergraph H be GHZ_H. Then ω(GHZ_H, GHZ) = 1/λ(H)", with λ the
  edge connectivity, and the remark in their §3 that different numbers of levels are handled
  the same way. So G(r) yields GHZ at the rate of its minimal cut, and P(GHZ_R) says every cut
  is at least log R. For the triangle this is Strassen's ω(MaMu, GHZ) = 1/2 (their equation
  (3)). On the ring of four, P(GHZ₂) has the vertex (1/2, 1/2, 1/2, 1/2) of total 2, below the
  total 3 of every path, so this case is not obtained by deleting edges. (computed)
* T a product of pairs, EPR of dimension D_uv between u and v. Then P(T) is the cut condition
  of a multicommodity flow with capacities x and demands log D. A fractional flow is an
  asymptotic conversion: split each bond as a product over the paths through it and relay each
  pair along its paths. So B contains the set
  of x admitting a flow, and equals P whenever the cut condition suffices for fractional flows:
  two pairs (Hu 1963), or at most four terminals (Papernov 1976; both recalled). For the
  crossing on the ring of four the flow is explicit: each diagonal pair half through each
  side. (computed)
* On the ring of four, any T with single ranks d and R₁₂ = R₁₄ = d², which includes generic
  tensors of local dimension d and the crossing of two d-level wires. P(T) has the four
  vertices (2, 1, 0, 1) log d and rotations. Each is the path with one edge deleted and bonds
  equal to its edge ranks (d, d², d), exact for one copy by section 3. Convexity gives the
  rest; four copies fit in uniform bonds d⁴. (proved; vertices computed.) The sextic of
  section 4 is the one-copy failure at the centre of this polyhedron.

*The triangle.* Let MaMu(r) be the triangle with all bonds r, the r × r matrix multiplication
tensor, and R̃ the asymptotic rank. Three statements:

* (ARC) R̃(T) ≤ d for every T ∈ (C^d)^{⊗3}. This is the asymptotic rank conjecture in the form
  given in the abstract of Christandl, Hoeberechts, Nieuwboer, Vrana, Zuiddam, arXiv:2411.15789
  (searched): "asymptotic tensor rank equals the largest dimension". Strassen stated it for
  tight tensors. (recalled)
* (CUT) every T ∈ (C^d)^{⊗3} is asymptotically a restriction of MaMu(√d). For T with three
  ranks d this is the symmetric vertex of P(T), and it gives B(T) = P(T), since the other
  vertices are trees.
* ω = 2.

ARC implies CUT: T ≲ GHZ_d by ARC, and GHZ_d ≲ MaMu(√d) by Strassen's theorem that the
asymptotic subrank of MaMu(r) is r² (read as equation (3) of Vrana and Christandl). ARC
implies ω = 2, since MaMu(d) has local dimension d². CUT implies R̃(T)² ≤ R̃(MaMu(d)) = d^ω.
So ARC ⟺ (CUT and ω = 2). (proved from the cited theorems; surely folklore.) Unconditionally
T^{⊗3} lies in the triangle with bonds d², the point (2/3, 2/3, 2/3) log d, which is Strassen's
bound R̃(T) ≤ d^{2ω/3} (searched: stated as Strassen's in arXiv:2404.06427 and arXiv:2411.15789;
Alman and Li, arXiv:2605.21738, report a bound below it, abstract only). A proof that every T
reaches (c, c, c) log d with c < 2/3 gives R̃(T) ≤ d^{cω}. So on the smallest cycle the
sufficiency of the cuts for balanced targets cannot be refuted without refuting ARC and cannot
be proved without a new general bound on asymptotic rank. For targets with unequal ranks I
have no reduction in either direction.

*Where a condition outside P could come from.* By the duality above, x ∈ P(T) ∖ B(T) needs a
functional φ violated at x. If d_φ is a nonnegative combination of cut metrics with weights
λ_X and log φ(T) ≤ Σ_X λ_X log R_X(T), it is not violated. Every known φ is of this kind
(section 2). For pair targets log φ(T) = Σ_{uv} d_φ(u, v) log D_uv, so a violated φ must have a
metric outside the cut cone, and every metric on at most four points is in the cut cone
(recalled). So this needs five sites. The standard instance: G = K₂,₃ with unit
log-bonds, pairs on the four non-adjacent pairs of sites at a common rate f. Every cut allows
f = 1; routing gives exactly 3/4; the certificate for 3/4 is the path metric of K₂,₃, which
violates the pentagonal inequality. (computed, `check.py` H.) For classical network coding the
rate there is also 3/4 (Jain, Vazirani, Yeung, Yuval 2006; Harvey, Kleinberg, Lehman; recalled).
For tensors under restriction: if the rate is below 1 there is a spectral functional whose
metric on wires is not ℓ₁, which would be the first one; if it is 1, restriction beats entropy
bounds on the smallest instance where routing and cuts differ. (open; I found nothing.) The
survey says the preprints of this autumn claim prices beyond the star-shaped ones; I did not
examine them, and this instance is where they would be tested.

### 6. Transformers

In both theorems the resource is what one output position can receive: in Theorem 7 of Sanford
et al. the protocol sends O(mpH log log N) bits whatever the split of the other positions, and
in Theorem 1 of Peng et al. the count is H(d + 1)p. In the accounting of the survey a layer is
a hub that sees all positions and returns at most about Hmp bits to each. That is a star, so
the bounds for all splits follow from the per-position bounds, and combinations of splits give
nothing (section 3). The open problems the papers name are about several layers (Conjecture 19
of Sanford et al. for Match3), which is depth and not the shape of a cut. (reading)

## Limits

* The sextic hypersurface for the ring of four is known (Bernardi, De Lazzari, Gesmundo). What I
  claim as not found elsewhere is the short proof, the sign-sector theorem as a general cut
  bound, the remark that the crossing lies off the hypersurface, the profile table, and the five
  dimensions. "Not found" refers to the searches listed below; the algebraic-geometry
  literature on tensor network varieties is active and I read five sources from it.
* The sign-sector theorem is stated for two copies. The analogous statement for k copies and
  other symmetry types (via the Cauchy decomposition of Λᵏ of a product) is not worked out.
* The list of 26 profiles for general 4-qubit tensors comes from all 0/1 tensors (and, in
  exploration, random tensors with entries −1, 0, 1). It is a list of profiles that occur, not
  a proof that no other occurs. The ring's 25 are exact witnesses, and the missing one is
  proved impossible.
* The distance 1.0003 is a local optimisation in floating point.
* Section 5 proves B = P only in the listed families. For general targets on the ring of four,
  for unbalanced targets on the triangle, and for K₂,₃ the question is open here.
* Statements tagged recalled were not looked up: Hu, Papernov, Hackbusch–Kühn, Grasedyck,
  Luque–Thibon's identity (recomputed), Jain et al., Strassen's formulation of his conjecture.
  Calegari, Freedman, Walker was not opened. Alman and Li and the 2024 paper on asymptotic rank
  were seen as abstracts only. "The moment polytope of matrix multiplication is not maximal"
  (van den Berg et al., arXiv:2503.22633) was seen cited and not read; it would be another
  single-copy obstruction that is not a cut.
* Overlapping convolutional networks and recurrent networks as tensor networks with loops
  (Sharir and Shashua 2018; Levine, Sharir, Cohen, Shashua 2019; recalled) were not read. The
  conclusions for them are those of sections 4 and 5 applied to the model above.
* Nothing here depends on the preprints of this autumn.

## Searches

Run on 3 December 2026 (web search, then the arXiv PDFs named above, read as text; the arXiv
abstract pages of 2605.21738 and 2411.15789 were fetched):

* Vrana Christandl GHZ shares minimum cut hypergraph asymptotic subrank
* tensor network states multicommodity flow several bipartitions rank bounds min-cut tensor
  ring representability flattening ranks not sufficient
* Strassen asymptotic rank conjecture 2ω/3 best known general upper bound
* tensor network variety square C4 bond dimension 2 four qubits degree 6 invariant two Bell
  pairs crossing swap not in closure
* asymptotic conversion entanglement structures EPR pairs network multi-pair multicommodity
  SLOCC cut bound sufficient asymptotic spectrum graph tensors
* "Bit threads and holographic monogamy" multicommodity flow multiflow random tensor network
  (found: multicommodity flows are used for holographic entropies, where entropies are minimal
  cuts by construction; not about representability)
* equations for tensor network varieties cycle Young flattening / exterior power / Koszul /
  tensor ring
* four parties square network one Bell pair per edge two crossing Bell pairs SLOCC impossible
* tensor network two copies antisymmetrised symmetric square T-join / parity sectors / exterior
  square bond space

PDFs read in part: arXiv 1605.06743, 1704.01552, 2306.02896, 2402.08164, 1508.04644,
1603.03717, 1603.03964, 1709.07851, 1801.02662, 2101.03148, 2602.15114, 2002.09472, 2307.07394,
1210.2812 (Critch and Morton, the translation-invariant case), and the thesis of C. De Lazzari
(Trento, 2022), section 3.6.2.

## Reproduce

    .venv/bin/python -B complexity/galactic-hints/followups/architecture-cuts/check.py

About 3 seconds; ends with `ALL PASS`. Sections A to H of its output correspond to: single cuts
(A), trees (B), the cut polyhedron (C), the ring of four (D1–D5), sign sectors (E1–E3),
dimensions (F), the triangle (G), K₂,₃ (H).
