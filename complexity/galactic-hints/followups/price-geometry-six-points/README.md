# Are price geometries exactly the finite subsets of CAT(0) spaces?

Candidate 6 of `complexity/galactic-hints/SURVEY.md`. A *price geometry* on n sites is the wire pseudometric
P_ij = log₂ F(E_ij(2)) of a spectral point F (normalised by F(Δ_r) = r, so 0 ≤ P ≤ 1), up to a positive
factor. The question: is the set of price geometries exactly the set of finite subsets of CAT(0) spaces?
The two halves are "prices ⊆ CAT(0)" and its converse, "CAT(0) ⊆ prices".

Tags: **[proved here]**, **[computed here]** (`check.py`, section number), **[read]** (source and section
given), **[recalled]**, **[conjecture]**. None of the 2026 papers cited has been verified here.

## Statement

1. **What prices are known to satisfy.**
   * *Unconditionally* (that is, without the curvature theorem) only a few things are proved for prices:
     * they form a pseudometric with P ≤ 1;
     * Zhou's bound 4 Σ a_i a_j P_ij ≤ (Σ a)²;
     * P dominates a convex combination of cut metrics;
     * the octonion four-site inequality B3.
   * "Prices ⊆ CAT(0)" is OpenAI's Theorem 4.3 (Curvature), a 2026 claim **[read]**. Every CAT(0)
     inequality holds for prices *only conditionally on that theorem*. This covers the four-point
     inequality, Ptolemy, the Berg–Nikolaev Cauchy–Schwarz inequality, the ⊠-inequalities, Toyoda's
     six-point inequality and Anand's selection inequality.
2. **Triangle + four-point + Ptolemy is strictly weaker than ⊠.**
   * On four points **[computed here §1]**:
     * E1 = {d01 = d12 = 1, d02 = d03 = d13 = d23 = 2} satisfies the triangle, four-point, Ptolemy and
       Cauchy–Schwarz inequalities. Its ⊠ form has minimum −1/16, at (s,t) = (1/2, 1/8).
     * The four-point inequality and Ptolemy are independent of each other.
   * On five points **[computed here §2]**, triangle + four-point + Ptolemy (+ Cauchy–Schwarz) does not
     imply Anand's selection inequality. Two configurations show this, also with five distinct points.
   * Consequence: results resting on the curvature theorem need more than the four-point inequality that
     Anthropic's preprint states. Examples are Anand's γ₅ = 49/12 and `followups/c7-ptolemy`.
3. **Lebedeva's six-point space** **[proved and computed here §3–4]**.
   * The instance used is explicit: Toyoda's configuration with integer coordinates and ε = 1/4.
   * It satisfies every inequality in item 1 except Toyoda's six-point inequality:
     * triangle, four-point, Ptolemy and Cauchy–Schwarz;
     * all 45 ⊠ forms (exactly);
     * Anand's selection inequality on every five-point subset;
     * Zhou's bound, the cut bound and B3, all at one common scale.
   * Toyoda's six-point inequality fails by exactly (8ε + ε²)/16, for every ε > 0.
   * So it is excluded *conditionally on the curvature theorem, and by nothing else now stated*.
   * The six-point inequality is an identity consequence of two things: the CN inequality at four
     inserted sites (one of them on a segment ending at another inserted site), plus one triangle
     inequality. These are exactly the ingredients of OpenAI's proof. ⊠ needs only two inserted sites.
4. **Known price geometries are CAT(0)** **[proved here / recalled]**.
   * Cut pseudometrics and Euclidean sets are Euclidean.
   * Star and tree metrics lie in R-trees.
   * Euclidean + star metrics are tips of hairs glued to Euclidean space.
   * Crossing cuts: the sum of two price metrics is in general not a price. So the price set is not a
     convex cone; the cut cone and the ℓ1 cone are.
   * The identification is special to the Strassen spectrum. LOCC spectral points with α ≥ 1/2 realise
     the crossing square, which is not CAT(0).
5. **The converse, four points** **[proved here + computed here §6]**.
   * Lemma: a four-point metric is Euclidean + star if it has a vertex whose three comparison angles are
     all below π and sum to at least 2π.
   * Every sampled non-Euclidean CAT(0) quadruple has such a vertex.
   * Euclidean + star metrics are prices up to scale. This is conditional on two 2026 results: OpenAI's
     Theorem 1.1 (Euclidean prices) and Vrana–Zuiddam's star-convexity, Theorem 4.12.
   * **[conjecture]** At four points, price geometries = CAT(0) geometries.
6. **The converse, five points: open, and outside every known construction** **[proved here §6]**.
   * B* is K₃,₂ with distances 2√2 inside the triple, 1 inside the pair and 3/2 across.
   * B* is a subset of tripod × R, so it is CAT(0). It satisfies every inequality in item 1.
   * B* violates the pentagonal inequality (6√2 + 1 > 9), so it is not ℓ1.
   * Every known price construction gives ℓ1 metrics.
7. **The smallest decisive test.** By Strassen duality **[recalled]**, the question "do all prices
   satisfy the pentagonal inequality?" is the same as asking whether
   GT(K₃ ⊔ K₂) ≲ GT(K₃,₂) holds.
   * Here GT(K₃,₂) is six EPR pairs x_i–y_±. GT(K₃ ⊔ K₂) is EPR pairs on the triangle x₀x₁x₂ plus
     the pair y₊y₋. The relation ≲ is asymptotic restriction.
   * If the restriction holds, B* is not a price, and the identification fails at five points.
   * If it fails, some spectral point has a non-ℓ1 wire metric, which would be a new kind of spectral
     point.
   * The identification predicts failure, with asymptotic rate at most 9/(1 + 6√2) ≈ 0.949. Known
     spectral points only show rate ≤ 1.

**Conclusion.**
* The identification is well posed.
* Its "⊆" half is one unverified 2026 theorem. Lebedeva's space is decided by that theorem, not by any
  inequality stated on six sites.
* The converse is supported at four points. It is open at five, where the known constructions (all ℓ1)
  cannot reach B*.
* The five-point restriction problem in item 7 is the smallest place where either answer teaches
  something new.

## A. Inequalities known for prices

| inequality | status for prices | source |
|---|---|---|
| pseudometric, P ≤ 1 | proved (unconditional) | entanglement swapping; GHZ → wire (`locc-spectrum-wires` README §B1, §D) |
| Zhou: 4 Σ_{i<j} a_i a_j P_ij ≤ (Σ a_i)², i.e. J − 2P copositive | proved (unconditional), 2026 | Anand, arXiv:2611.36285, Thm 2.2, citing Zhou Lemma 5.1 **[read]** |
| P ≥ Σ_b θ_b δ_b with Σθ = 1 (cut domination) | proved (unconditional) | `locc-spectrum-wires` §D, from Vrana–Christandl 2017 Thm 1 + LP duality |
| B3: 8^(d(X,V)+d(Y,U)) ≤ 8^(d(X,Y)+d(U,V)+m₁) + 8^(d(X,U)+d(Y,V)+m₂) | proved there, not reviewed | `locc-spectrum-wires` §B3 (α = 0) |
| CN: d(z,[x,y]_t)² ≤ (1−t)d(z,x)² + t d(z,y)² − t(1−t)d(x,y)² | conditional | OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* (24 Nov 2026), §4, eq. (cur-cn), inside Thm 4.3 **[read]** |
| four-point: d(x,z)² + d(y,w)² ≤ sum of the four side squares | conditional | same, eq. (cur-quad) **[read]** |
| Ptolemy: d(x,z)d(y,w) ≤ d(x,y)d(z,w) + d(y,z)d(w,x) | conditional | CAT(0) spaces are Ptolemaic (Foertsch–Lytchak–Schroeder) **[recalled]** |
| Cauchy–Schwarz: d(x,z)² + d(y,w)² ≤ d(x,y)² + d(z,w)² + 2d(y,z)d(w,x) | conditional | Berg–Nikolaev quasilinearisation **[recalled]** |
| ⊠: for s,t ∈ [0,1], 0 ≤ (1−s)(1−t)d(x,y)² + s(1−t)d(y,z)² + st d(z,w)² + (1−s)t d(w,x)² − s(1−s)d(x,z)² − t(1−t)d(y,w)² | conditional | Gromov's Cycl₄(0) ⟺ ⊠: Toyoda arXiv:2404.13871 Thm 3.2; ≤ 5 points: ⊠ ⟺ CAT(0)-embeddable, Toyoda 2020 (arXiv:1907.09074) Thm 1.3 **[read]** |
| Toyoda's six-point inequality | conditional | Toyoda arXiv:2411.13877, Thm 1.3 **[read]** (formula in `check.py` §3) |
| selection: L + r_{e+3} ≤ 3S when s_e is a longest side (z₀..z₄ any, repeats allowed) | conditional | Anand, arXiv:2611.36285, Thm 1.1, proved for CAT(0); applied to prices through Thm 2.3 = OpenAI Thm 4.3 **[read]** |
| all ANN inequalities (Toyoda 2404.13871 eq. (1.2) form) | conditional | ANN Prop. 3 / Lemma 27, via Toyoda 2404.13871 Thms 1.1, 1.4 **[read]** |

* *Conditional* means: if OpenAI's Theorem 4.3 holds. That theorem says "Every complete geodesic spectral
  space X is CAT(0). In particular every spectral space embeds with prices in such a space."
* Its proof combines three ingredients:
  * Exact extension, Thm 3.1, which inserts a site at any point of a wire;
  * Geodesic extension, Cor 3.4;
  * the shifted crossing, Thm 4.1, together with norm rigidity, Lemma 4.2.
  These give the squared midpoint inequality, Lemma 4.4 (eq. cur-mid). CN and the four-point inequality
  follow from it.
* Ptolemy, Cauchy–Schwarz and ⊠ hold in every CAT(0) space **[recalled]**. Each of them implies the
  four-point inequality.

The ⊠ form is built from CN **[computed here §1]**. Insert m = [x,z]_s and n = [y,w]_t. Then

    box = d(m,n)² + CN(n on yw, from m) + (1−t)·CN(m on xz, from y) + t·CN(m on xz, from w),

and at s = t = 1/2 the box form is a quarter of the four-point slack.

## B. Four and five points: is triangle + four-point + Ptolemy equivalent to ⊠?

No. All examples are exact, in `check.py` §1–2. The search uses an exact minimiser of the box form over
[0,1]² (corners, edge critical points, interior critical point).

| example | T | four-point | Ptolemy | C–S | ⊠ |
|---|---|---|---|---|---|
| E1: d01 = d12 = 1, d02 = d03 = d13 = d23 = 2 | ✓ | ✓ | ✓ | ✓ | min −1/16 at (1/2, 1/8) |
| E1′: E1 with d13 = 9/5 | ✓ | ✓ | ✓ | ✓ | min −1/225 |
| E2: sides 1,3,3,1, diagonals 4,1 | ✓ | ✓ | ✓ | ✗ | ✗ |
| unit 4-cycle, diagonals 2,1 | ✓ | ✗ | ✓ | ✗ | ✗ |
| Toyoda 2020 Example 1.2: 1,1,1,√3; diagonals √3,√3 | ✓ | ✓ | ✗ | ✗ | ✗ |

* Among random integer 4-point metrics, 103 of 1382 satisfy T + four-point + Ptolemy + C–S but not ⊠.
  ⊠ implied the other three in every sample.
* Why E1 is not CAT(0) **[proved here]**:
  * 1 is the midpoint of 0 and 2, since d01 = d12 = d02/2.
  * CN at that midpoint, seen from 3, needs d(3,1)² ≤ (4 + 4)/2 − 1 = 3. But d(3,1)² = 4.
  * The four-point, Ptolemy and C–S inequalities do not see midpoints; ⊠ does, through its inserted
    sites.
* On five points the target is Anand's selection inequality, with z = (O, A, A′, B, C).
  * F1 = (OA, AB, BC, CO, OB, AC) = (15, 15, 3, 3, 5, 18) satisfies T, four-point and Ptolemy. Its
    selection slack is 3S − L − r = −1.
  * F2 = (480, 448, 64, 32, 88, 505) satisfies all of T, four-point, Ptolemy and C–S. Its selection slack
    is −2.
  * Splitting A′ off as a hair of length 1/10 keeps the flags and gives slacks −7/10 and −17/10, now with
    five distinct points.
* In the other direction, among all 28 818 five-label pseudometrics with entries 0..3:
  * 312 violate the selection inequality;
  * none of the 312 satisfies the four-point inequality, and none satisfies Ptolemy.
  So small violations need large entries.
* Consequence for this workspace: Anand's γ₅ = 49/12 (via his Thm 1.2) and the `c7-ptolemy` bound need
  the full curvature claim. Anthropic's four-point inequality alone does not give them.

## C. Lebedeva's six-point space

Source: Toyoda arXiv:2411.13877.
* §2, Thm 2.4 [Lebedeva] **[read]**:
  * Take six points x0, x1, y0, y1, z0, z1 in R³ such that the open diagonals (x0,x1) and (y0,y1) meet
    in one point.
  * Suppose also that the open segment (z0,z1) meets the convex hull of x0, y0, x1, y1, with its edges
    and diagonals removed, in exactly one point.
  * Set d_ε = Euclidean distance, except d_ε(z0,z1) = |z0 − z1| + ε.
  * Then for ε ∈ (0, C] the space satisfies ⊠ and (4+2)-comparison but does not embed in any CAT(0)
    space.
* Thm 2.5 = Toyoda arXiv:2404.13871 Thm 4.1: for small ε it also satisfies every ANN(n) inequality.
  C is not explicit.

**Instance** **[computed here §3]**:
* Points: x0 = (−4,0,0), x1 = (4,0,0), y0 = (0,−4,0), y1 = (0,4,0), z0 = (1,1,−2), z1 = (1,1,2), so
  |z0z1| = 4.
* The diagonals meet at the origin. The segment z0z1 pierces the square |x| + |y| ≤ 4 at (1,1,0), which
  is on no diagonal and no side.
* These parameters are an equality case of Toyoda's proof (x′ = origin, w = z = (1,1,0)).

| test at ε = 1/4 | result |
|---|---|
| triangle, four-point, Ptolemy, C–S | hold (exact) |
| all 45 ⊠ forms | hold, exact minimum 0. They also hold at ε = 47/100, hence on all of [0, 0.47] (each box minimum is concave in d(z0,z1)²). They fail just above √20 − 4 ≈ 0.4721 |
| Anand's selection inequality, six 5-subsets, 104 instances | holds (arb), least slack 17.69 |
| Zhou + cut domination | the shape fits at every scale c ∈ [1/U, 1/Z], where Z ≤ 9.6569 and U ≥ 14.0079 (Z exact on a 10⁻⁹ rational bracket, U a z3 cut packing re-verified in fractions) |
| B3 at c = 1/U, all 360 ordered quadruples | holds (arb), least slack 6.23 |
| Toyoda six-point inequality at (a,b,c,s,t) = (1/2,1/2,1/2,2/3,3/4) | **fails**: slack −(8ε + ε²)/16 exactly, for every ε > 0 (−33/256 at ε = 1/4) |

* So the space is excluded from prices exactly when the curvature theorem is used.
* Nothing in the unconditional list excludes it: pseudometric, Zhou, cut domination and B3 are all
  checked at one scale.
* The six-point inequality itself shows this instance is non-CAT(0) for every ε > 0 **[proved here]**,
  via §D and CN in CAT(0) spaces **[recalled]**.
* Not checked: (4+2)-comparison, and the ANN inequalities at ε = 1/4 (C is not explicit, so Toyoda's
  Thm 2.5 may or may not cover ε = 1/4).

## D. Where the six-point inequality comes from

Identity **[proved here; sympy, `check.py` §4]**. Insert four sites:
* x_s = [x0,x1]_s;
* x_a = [x0,x1]_a = [x0,x_s]_{a/s};
* z = [z0,z1]_c;
* w = [y1, x_s]_t, a point on a segment ending at an *inserted* site.

Then

    RHS − LHS = ab·d(w,z)²
              + ab·k1 + abt·k2 + ab((1−t)k3 + t(1−s)k4 + ts·k5)       (CN at w, x_s, z, z, z)
              + t(1−t)(s(1−b)·k6 + b·k7)                              (CN at x_a, x_a)
              + st(1−t)·[(1−b)d(y0,x_a)² + b d(y1,x_a)² − b(1−b)d(y0,y1)²],

* Each k_i is a CN slack, so k_i ≥ 0 in a CAT(0) space.
* The last bracket is ≥ 0 by the triangle inequality, since (1−b)u² + bv² − b(1−b)(u+v)² = ((1−b)u − bv)².
* In R³ this reads RHS − LHS = ab|w − z|² + st(1−t)|x_a − y_b|². This checks the transcription of Thm 1.3.

Consequences:
* Any proof that prices satisfy CN *at sites inserted on wires between inserted sites* excludes
  Lebedeva's space.
* OpenAI's Exact extension (Thm 3.1, applied repeatedly) plus eq. (cur-cn) is such a proof.
* ⊠ uses only first-generation insertions (§A). In this sense the six-point inequality is "CN two
  levels deep".

## E. Known price geometries against the CAT(0) criteria

**Constructions** **[read/recalled]**:
* flattening ranks of a single cut (every field): cut pseudometrics;
* Strassen's support functionals and CVZ quantum functionals (over C; edge cases over every field,
  Alman–Li–Pratt arXiv:2604.01386): wire metric θ_i + θ_j, a star, because both marginals of an EPR pair
  are uniform;
* non-crossing upper quantum functionals (Vrana–Zuiddam arXiv:2611.34664 Thm 1.9, over C): laminar
  cut sums, i.e. tree metrics;
* OpenAI Thm 1.1 (every field): the wire metric of the point attached to S ⊂ R^m is ‖u−v‖/W(S), where W
  is the mean width;
* Vrana–Zuiddam Thm 4.12 (graph tensors; over every field, from their Thm 4.1 and Wigderson–Zuiddam
  Thm 12.23): the set of wire-price vectors is star-convex towards every star σ with Σθ = 1, so
  (1−t)P + tσ is again a price;
* grouping sites: pullbacks along maps of sites.

**CAT(0) status** **[proved here, `check.py` §5; gluing recalled]**:
* Euclidean sets: box = |(1−s)x + sz − (1−t)y − tw|², a sum of squares. A cut pseudometric is two
  points on a line.
* Star metrics: box = (a−c)² + (b−e)² + 2(a+c)(b+e) with a = (1−s)θ_x, c = sθ_z, b = (1−t)θ_y,
  e = tθ_w.
* Trees and the tripod are subsets of R-trees. Random rational trees pass every box form and the
  six-point inequality.
* Euclidean + star e + σ: glue a segment of length θ_u to Euclidean space at each point u. The tips
  realise e + σ, and gluing CAT(0) spaces along a point gives a CAT(0) space (Reshetnyak; Bridson–Haefliger
  II.11.1) **[recalled]**.
* So everything that VZ interpolation produces from Euclidean prices and stars is CAT(0), and so are all
  pullbacks and limits.

**Crossing cuts** (task item 3).
* The unit square with the ℓ1 metric is the sum of two crossing 2|2 cut metrics. It fails the four-point
  inequality (min box −1).
* The unit Euclidean square plus μ·(cut 01|23) has four-point slack 4μ(1 − √2) < 0 for every μ > 0.
* What this means for the identification:
  * The set of price metrics on a fixed site set is not closed under addition, even though each cut
    metric is a price. This holds conditionally on Thm 4.3. At α = 0 it also holds unconditionally:
    `locc-spectrum-wires` §B4 excludes the crossing square at every scale.
  * So prices are not a cone of cut-sums. Vrana–Zuiddam's star-convexity cannot be extended from stars
    to arbitrary cuts.
  * A proof of the converse must therefore build CAT(0) shapes by non-additive operations: geodesic
    insertion, products, gluing. A product of spectral points is not spectral, since
    (FG)(A ⊕ B) ≠ FG(A) + FG(B).
  * The identification is also specific to α = 0. Bugár–Vrana's LOCC spectral points with α ≥ 1/2
    realise the crossing square (`locc-spectrum-wires` §B4, **[read]** there), so their wire metrics
    are not CAT(0).
  * Any proof of Thm 4.3 must use something that LOCC spectral points lack. Exact extension, which
    needs F(Δ_r) = r on every face, is the candidate.

## F. The converse

**Four points.**
* 4-point CAT(0) spaces are exactly the 4-point subsets of tripod × R³. This is Lebedeva–Petrunin–Zolotov
  arXiv:2512.03353 §4, Proposition and Corollary "Four-point arrays", after Wald §7 **[read]**.

*Lemma* **[proved here]**.
* Let d be a metric on {v, x, y, z}.
* Suppose the comparison angles at v of the three triangles vxy, vyz, vzx are each < π and sum to at
  least 2π.
* Then d = e + τσ_v. Here τ ≥ 0, σ_v(u,u′) = [u ≠ v] + [u′ ≠ v] (hairs of length τ at x, y, z), and e is
  the metric of four points in the plane.

*Proof.*
* Put d_τ = d − τσ_v for 0 ≤ τ ≤ τ_max = min over pairs of (d(x,y) − |d(v,x) − d(v,y)|)/2.
* In this range every triangle of d_τ satisfies the triangle inequality. The only inequality that can
  break is d(x,y) − 2τ ≥ |d(v,x) − d(v,y)|. Also τ_max ≤ min d(v,·).
* The angles at v vary continuously with τ.
* They stay < π: equality would need d(x,y) = d(v,x) + d(v,y), which the shift does not change.
* At τ_max one of the three angles is 0, so the sum is ≤ 2π there.
* So the sum equals 2π at some τ*.
* Take three rays from the origin with consecutive angles α_xy, α_yz, α_zx (each ≤ π, total 2π). Put x,
  y, z on them at distances d_τ*(v,·). By the law of cosines this realises d_τ*. ∎

Consequences:
* Every e + σ is CAT(0) (§E).
* Conditionally on OpenAI Thm 1.1 and VZ Thm 4.12, every e + σ is a price up to scale:
  c(e + σ) = (1−t)·e/W + t·σ/Σθ, where c = (1−t)/W = t/Σθ.
* **[computed here §6, float]** 800 non-Euclidean CAT(0) quadruples were sampled in `check.py`:
  * 400 with random integer squared distances, with the box filter exact;
  * 400 in tripod × R³.
  Each has such a vertex, and τ* gives a PSD rank-2 Gram matrix.
* Scratch runs, not in `check.py`, cover 3000 more random metrics, plus tripod × R, 5-pod × R, cones of
  angle 3π and 5π, H² and tripod²: no exception.
* Non-generic cases are handled by other decompositions.
  * T_r is the equilateral triangle of side 2 together with the midpoint p4 of p2p3, with d(p1,p4) = r and
    1 < r < √3.
  * It is neither Euclidean nor a tree.
  * It equals E + μ·star(p1), with E planar and μ = (3 − r²)/(4 − 2r) (exact for r = √2, §6).
* **[conjecture]** Every 4-point CAT(0) metric is Euclidean + star. If so, and the 2026 results hold,
  4-point price geometries are exactly the 4-point CAT(0) geometries.

**Five points.**
* *Every known price geometry is ℓ1* **[proved here]**:
  * cut metrics, stars and tree metrics are cut sums;
  * Euclidean metrics are ℓ1 (Crofton) **[recalled]**;
  * ℓ1 is closed under sums, nonnegative scaling, pullbacks and limits, hence under VZ interpolation.
* ℓ1 metrics satisfy the pentagonal inequality: with b = (1,1,1,−1,−1), Σ_{i<j} b_i b_j d_ij ≤ 0. All 15
  cut metrics on five points are checked against all 10 pentagonal inequalities.
* On four points every metric is ℓ1, so five points is the first place where "known" and "CAT(0)" can
  differ.

*B\** **[proved here; exact/arb, `check.py` §6]**:
* Take a book of three half-planes (tripod × R).
* Put x₁, x₂, x₃ on the three pages at distance √2 from the spine, at height 0.
* Put y± on the spine at heights ±1/2.
* Squared distances: 8 (x–x), 1 (y–y), 9/4 (x–y).
* B* is CAT(0), and all its box forms hold, exactly.
* It satisfies Anand's inequality, Zhou's bound and the cut bound at a common scale (Z ≤ 3.7712,
  U ≥ 4.4142), and B3 there.
* It violates the pentagonal inequality: 3·2√2 + 1 − 6·(3/2) = 6√2 − 8 > 0.
* So **B\* is CAT(0) but not ℓ1, hence outside every known construction.**
* Its pentagonal ratio γ(B*) = (x-triangle + y-wire) / (six x–y wires) = (1 + 6√2)/9 ≈ 1.0539.
* Hill-climbing over 5-point CAT(0) metrics (float, scratch) did not beat this:
  * 12 restarts from B*;
  * 25 random starts in k-pod × R², which reached at most 1.031.
  `check.py` confirms B* is a local maximum over 214 CAT(0) perturbations. **[conjecture]** B* is the
  maximiser.

*Decisive test*:
* For integer edge weights c, log₂F(GT(c)) = Σ c_e P_e(F), where GT(c) is the tensor product of EPR pairs.
* Strassen's spectral theorem **[recalled]** gives: an inequality Σ c·P ≤ Σ c′·P holds for all prices iff
  GT(c) ≲ GT(c′).
* So "all prices satisfy the pentagonal inequality" ⟺ GT(K₃ ⊔ K₂) ≲ GT(K₃,₂).
* The asymptotic rate of GT(K₃,₂) → GT(K₃ ⊔ K₂) is 1/γ, where γ = sup over prices of the pentagonal ratio.
  * Known spectral points give only γ ≥ 1 (the cut {x₀} gives ratio 1).
  * The identification gives γ ≥ (1 + 6√2)/9, i.e. rate ≤ 0.949.
* The restriction is tight on many cuts. For {x₀}, {x₀, y₊} and {x₀, x₁, y₊}, the source and target
  flattening ranks agree (4, 8, 8). So no flattening rank or star functional separates the two sides.
* The simplest exact protocols fall short. If x₀ swaps to create y₊y₋, nothing is left for the triangle.
  If y± each project onto an EPR between two x's, the triangle gets two edges and y₊y₋ gets none.

## What `check.py` does

* Run it as `.venv/bin/python -B complexity/galactic-hints/followups/price-geometry-six-points/check.py`. It takes
  15-25 s and about 220 MB, and ends with `ALL PASS`.
* Arithmetic:
  * exact rational unless marked;
  * arb (200-bit balls) where square roots or powers of 8 are compared;
  * float only for the sampling statements of §6.
* §1: the box/CN identity, and the four-point examples of §B with exact box minima. Random comparison.
* §2: Anand's inequality — line equality and random planar sets; F1 and F2 with a repeated and with a
  split point; exhaustive search over entries 0..3.
* §3: Lebedeva at ε = 0, 1/4, 47/100. The ⊠ threshold; selection on all 5-subsets; Z/U window and B3; the
  six-point slack −(8ε + ε²)/16 at three values of ε.
* §4: the inserted-site identity and the Euclidean closed form.
* §5: sum-of-squares forms for Euclidean and star metrics; trees and R³ against ⊠ and the six-point
  inequality; crossing squares.
* §6: T_r (embedding, not Euclidean, not a tree, decomposition) and the Lemma on 800 samples. B*:
  embedding, all criteria, the pentagonal violation, cut metrics and random e + σ pentagonal, Z/U and B3,
  local maximality.

## Limits

* The 2026 claims are unverified, and everything "conditional" depends on them:
  * OpenAI Thm 4.3 (and Thms 1.1, 3.1);
  * Vrana–Zuiddam Thm 4.12;
  * Anand Thms 1.1 and 2.2;
  * the `locc-spectrum-wires` B3.
* The four-point converse is a conjecture. The Lemma is proved, but "every non-Euclidean CAT(0)
  quadruple has a generic excess vertex" is only sampled, in floating point.
* Closure of prices under taking subsets is not settled here. Deleting a site does not keep the
  normalisation F(Δ_r) = r: a unit tensor with trivial legs at the deleted sites has flattening rank 1
  across them. OpenAI's "extends" notion handles this inside spectral spaces. I did not check that every
  subset of a spectral space is again a price geometry.
* Lebedeva at ε = 1/4:
  * ANN inequalities and (4+2)-comparison are not checked;
  * B3 and Zhou are checked at one scale (enough to show non-exclusion).
* B* maximality, and the rate bound 0.949 as the true prediction, are numerical evidence only.
  "Rate ≤ 0.949 if prices = CAT(0)" is exact.
* Tree-metric prices beyond stars are known only over C (VZ Thm 1.9).
* The earlier draft's sqrt-rank / Mat_μ(F₂), grid and three-site items were dropped as unmotivated.

## Searches (December 2026)

Web:
* "product of trees CAT(0) not L1 embeddable pentagonal inequality tree times real line";
* "asymptotic spectrum of tensors wire metric CAT(0) converse which metrics occur spectral points graph
  tensors";
* "asymptotic restriction between graph tensors EPR pairs network K_{2,3} triangle transformation SLOCC
  asymptotic";
* "four-point CAT(0) metric space Euclidean plus star metric decomposition tripod times R^3 Wald".

arXiv API: Lebedeva/Petrunin; Toyoda CAT(0). Abstracts read: 2604.01386, 2611.34664, 2609.17285.

Not found in these searches:
* any treatment of price or wire metrics versus CAT(0) beyond OpenAI and Anand;
* the restriction K₃,₂ → K₃ ⊔ K₂;
* a non-ℓ1 spectral point;
* the Euclidean + star description of four-point CAT(0) spaces.
The Lemma and B* may well be known in metric geometry; I claim no novelty.

## Sources (TeX read; downloads kept outside the workspace)

* OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* (24 Nov 2026), github openai/math:
  * intro Thm 1.1 (Euclidean prices);
  * prices.tex §3: Thm 3.1, Cor 3.4, eq. wire-busemann;
  * curvature.tex §4: Thms 4.1, 4.3; Lemmas 4.2, 4.4; eqs. cur-mid, cur-cn, cur-quad.
* T. Toyoda:
  * arXiv:1907.09074 (five points; Example 1.2, Thm 1.3);
  * arXiv:2404.13871 (ANN inequalities; Thms 1.1, 1.4, 1.5, 3.2, 4.1);
  * arXiv:2411.13877 (six-point inequality; Thms 1.3, 2.4, 2.5, Cor 1.5).
* N. Lebedeva, A. Petrunin, V. Zolotov, *Quadratic metric comparisons*, arXiv:2512.03353, §4.
* A. Anand, arXiv:2611.36285: Thms 1.1, 1.2, 2.2, 2.3, §7.
* P. Vrana, J. Zuiddam, arXiv:2611.34664: Thms 1.9, 4.1, 4.12; Lemma 4.13.
* Workspace: `complexity/galactic-hints/followups/locc-spectrum-wires/README.md` §B, §D.
