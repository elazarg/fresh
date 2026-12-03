# A discrete Noether theorem for near-symmetries (finite Markov chains)

Status tags: [proved] = full proof below; [verified, range] = checked by the code in this folder;
[data] = a measured number; [known, ref] = in the literature; [open]; [speculative].
Nothing here has been checked by a human expert. No novelty is claimed: the core of Theorem 1
is discrete averaging / singular perturbation of Markov chains (Simon–Ando, Schweitzer,
Delebecque), written so that the "Noether" shape is visible. See the literature map (section 6).

Fast check (about 1 s): `.venv/bin/python time/near-symmetry/tests/check_fast.py` (from the workspace root).

## 0. Setting and the main message

Finite state space X, stochastic matrix P. P acts on functions by (Pf)(x) = Σ_y P(x,y) f(y) and on
measures (row vectors) by μ ↦ μP. Norm: ‖M‖ = max_x Σ_y |M(x,y)| (operator norm on functions
in sup-norm = operator norm on row vectors in ℓ¹). A finite group G acts on X by permutation
matrices U_g; the asymmetry of P is δ(P) = max_g ‖U_g P U_g⁻¹ − P‖.

Main message, in one paragraph:
* Averaging is free for Markov chains: P̄ = |G|⁻¹ Σ U_g P U_g⁻¹ is stochastic, exactly G-invariant and
  ‖P − P̄‖ ≤ δ (Lemma 0). This is the whole "Ulam stability" step in this setting.
* A symmetry of a Markov chain does **not** produce conserved functions (an irreducible G-invariant
  chain has only constants as P-harmonic functions). It produces two weaker things: autonomy of the
  orbit dynamics (lumpability) and invariance of the symmetry sectors (a Curie principle). Conserved
  charges proper are harmonic functions of P̄, i.e. sector decompositions (closed classes).
* For a conserved charge of P̄ broken by E = P − P̄ of size ε (Theorem 1): there is a dressed
  charge F = f + O(ε) with drift ≤ C ε^k t, where k is the first order at which the *averaged*
  perturbation L_j = ΠQ(RQ)^{j−1} acts on the charge space; this lifetime ε^{-k} is sharp, and in
  particular ε·t is sharp whenever L_1 ≠ 0, which is the generic case for a stochastic leak.
  If every L_j f vanishes, f deforms to an *exactly* conserved charge. So in a fixed finite
  state space the lifetimes are powers ε^{-k}; there is no exp(c/ε) regime in fixed dimension.
  The integer k plays the role that analyticity plays in the continuous theory: it counts how many
  forbidden moves a leak needs (the "barrier height", as in Freidlin–Wentzell / Young's resistance).
* For the symmetry sectors themselves (Theorem 2, abelian G): if the breaking term E has
  G-Fourier support S, then sector χ is populated only at order d(χ) = word length of χ in the
  character group with generators S. Its weight is ≤ (εt)^d e^{εt}/d! for every t, and
  ≤ (εS_mix)^d/(1−εS_mix) uniformly in t when P̄ mixes. The exponent d is attained.
  Exponentially small leakage (in d, hence in the size of the group) comes from selection rules,
  not from ε → 0.

## 1. Lemma 0 (averaging) [proved]

P̄ := |G|⁻¹ Σ_g U_g P U_g⁻¹ is stochastic (a convex combination of stochastic matrices), commutes with
every U_h (reindex the sum), and E := P − P̄ = |G|⁻¹ Σ_g (P − U_g P U_g⁻¹) has ‖E‖ ≤ δ(P) by the
triangle inequality. Also E 1 = 0 (zero row sums).  [verified: 20 random Z_8 instances, check §1]

Consequences of exact invariance of P̄ [known: lumpability, Kemeny–Snell Ch. VI]:
P̄(x, O) = P̄(gx, O) for every orbit O, so the orbit chain P̄_L is well defined and the orbit marginal
Λ(μP̄^t) = Λ(μ)P̄_L^t evolves autonomously; and P̄ preserves each isotypic subspace of measures.

## 2. Theorem 1 (dressed charges for a broken conservation law)

Let P̄ be stochastic, K = ker(I − P̄) its charges (P̄-harmonic functions), Π the spectral projection onto
K (= the Cesàro limit of P̄^t; it is stochastic, ‖Π‖ = 1), R the group inverse of I − P̄
(R(I−P̄) = (I−P̄)R = I − Π, RΠ = ΠR = 0; it exists because eigenvalue 1 of a stochastic matrix is
semisimple). Let P = P̄ + εQ be stochastic with ‖Q‖ = 1 (so ε = ‖P − P̄‖; in the symmetry setting
take P̄ = group average). Put

  ρ = ε‖R‖,  β = ρ/(1−ρ),  L_j = ΠQ(RQ)^{j−1} : K → K,  F_k(f) = Σ_{j=0}^{k−1} ε^j (RQ)^j f.

**Identity.** For f ∈ K: (P − I)F_k(f) = Σ_{j=1}^{k−1} ε^j L_j f + ε^k Q(RQ)^{k−1} f.

*Proof.* Order by order, with f_j = (RQ)^j f: (P̄ − I)f_j = −(I − Π)Q f_{j−1}, so
(P̄ − I)f_j + Q f_{j−1} = ΠQ f_{j−1} = L_j f; summing ε^j times this for j = 1..k−1, plus
(P̄ − I)f_0 = 0 and the leftover ε·Q·ε^{k−1} f_{k−1}, gives the identity. ∎

**Theorem 1.** Suppose ρ < 1 and L_1 = … = L_{k−1} = 0 on K. Then for every charge f ∈ K and t ≥ 0:

 (i) (dressed charge) ‖F_k(f) − f‖ ≤ β‖f‖ and ‖P^t F_k(f) − F_k(f)‖ ≤ λ t ‖f‖, where λ = ε ρ^{k−1}.
     Lifetime ≥ η/(λ‖f‖) ∝ ε^{-k}.
 (ii) (effective dynamics to first nonvanishing order)
     ‖P^t f − f − t ε^k L_k f‖ ≤ [ (λt)²/2 + 3βλt + 2β ] ‖f‖.
 (iii) (sharpness) Let κ = ε^k‖L_k f‖/(λ‖f‖) ∈ [0,1]. If κ > 0, then for every h with ‖h − f‖ ≤ η,
     at the integer t with λt ∈ (κ−λ, κ]:  ‖P^t h − h‖ ≥ (κ²/2 − κλ − 3βκ − 2β)‖f‖ − 2η.
     So no deformation of f of size η ≪ κ² ‖f‖ survives beyond time κ/λ = O(ε^{-k}); for k = 1 and
     L_1 f ≠ 0 the naive bound ‖P^t f − f‖ ≤ εt‖Qf‖ is sharp up to constants.
 (iv) (exact deformation) If L_j f = 0 for all j ≥ 1, then F(f) = Σ_{j≥0} ε^j (RQ)^j f converges,
     PF = F exactly and ‖F − f‖ ≤ β‖f‖: the charge survives as an exactly conserved function.

*Proof.* (i) Norm bound of F_k − f: ‖ε^j(RQ)^j f‖ ≤ ρ^j‖f‖. By the identity, (P−I)F_k = ε^k Q(RQ)^{k−1}f
of norm ≤ ερ^{k−1}‖f‖ = λ‖f‖; telescope P^tF − F = Σ_{s<t} P^s(P−I)F with ‖P^s‖ = 1.
(ii) For any charge a, (i) gives ‖P^s a − a‖ ≤ ‖P^sF_k(a) − F_k(a)‖ + ‖(P^s − I)(F_k(a) − a)‖ ≤ (sλ + 2β)‖a‖.
Apply the identity at order k+1: (P−I)F_{k+1}(f) = ε^k a_k + ε^{k+1}r with a_k = L_k f ∈ K (range of Π),
r = Q(RQ)^k f. Then P^tF_{k+1} − F_{k+1} = ε^k(t a_k + Σ_{s<t}(P^s − I)a_k) + Σ_{s<t}P^s ε^{k+1}r. Using
ε^k‖a_k‖ ≤ ε^k‖R‖^{k−1}‖f‖ = λ‖f‖ (‖Π‖ = ‖Q‖ = 1), the middle sum is ≤ Σ_{s<t}(sλ+2β)λ‖f‖ ≤
((λt)²/2 + 2βλt)‖f‖ and the last ≤ tλρ‖f‖ ≤ tλβ‖f‖. Finally P^t f − f differs from P^tF_{k+1} − F_{k+1}
by (P^t − I)(F_{k+1} − f), of norm ≤ 2β‖f‖.
(iii) From (ii), ‖P^t f − f‖ ≥ tε^k‖L_kf‖ − err = κλt‖f‖ − err with λt > κ − λ and λt ≤ κ; and
‖P^t h − h‖ ≥ ‖P^t f − f‖ − ‖(P^t − I)(h − f)‖ ≥ ‖P^t f − f‖ − 2η.
(iv) F_k → F since ρ < 1, and (P − I)F_k = ε^kQ(RQ)^{k−1}f → 0 by the identity. ∎

[verified: (i) and (ii) at t ∈ {1,3,10,30,100,300} on 30 random chains with three closed classes plus
three transient states (k = 1) and at t ≤ 1000 on ladders h = 1,2,3 (k = 2,3,4); check §2]

Remarks.
* The constants are crude (‖R‖ enters to the power k−1), but the exponent of ε is the point.
  ‖R‖ is controlled by mixing inside the classes and absorption times of transient states
  [known: Meyer 1975; Cho–Meyer 2001].
* [proved, from (iii)+(iv)] Dichotomy in fixed dimension: for a charge f with some L_k f ≠ 0 (and
  L_j = 0 on K for j < k) the optimal lifetime is Θ(ε^{-k}); if all L_j f = 0 the charge is exactly
  conserved. So exp(c/ε)-type prethermal lifetimes cannot occur for P = P̄ + εQ on a fixed finite
  state space in these cases. The remaining case (L_j ≠ 0 on K but L_j f = 0 for the first few j) needs
  the iterated reduction of [Delebecque 1983], not done here [open in this note].
* Why ε·t is generic for Markov leaks [proved]: for a closed class A of P̄ and f = 1_A, positivity of
  P forces Q(x,y) ≥ 0 for x ∈ A, y ∉ A, so (Qf)(x) ≤ 0 on A and π_A(Qf) = 0 only if no state of A
  leaks directly. A direct leak therefore gives L_1 f ≠ 0, hence ε·t is sharp by (iii). Higher k needs
  every leak to go through transient states of P̄ that drain back (the ladder below).

## 3. Examples and data

**Example A (ε·t sharp).** Two lazy 3-cycles A, B; Q = direct leak a₀ ↔ b₀; charge f = 1_A.
k = 1, ‖L_1‖ = 1/3. [data] 1 − |λ₂(ε)| = 6.58e−3, 3.31e−3, 1.66e−3, 8.32e−4 for ε = 0.02 … 0.0025,
fitted exponent 0.994; lifetime (drift > 0.25) T(f) = 103, 207, 415, 831 ≈ 2/ε.

**Example B (ε^{-(h+1)} lifetime: the ladder).** A — c₁ … c_{2h} — B, P̄ drains rungs c₁..c_h into A
and c_{h+1}..c_{2h} into B, Q pushes against the drain. Charge f = absorption probability in A.
Crossing needs h+1 pushes. [verified, h = 1,2,3] L_1 = … = L_h = 0 to 1e−16 and L_{h+1} ≠ 0, so k = h+1;
fitted exponents of 1 − |λ₂(ε)|: 1.93, 2.92, 3.84 (predicted 2, 3, 4) [data, out/orders_and_lifetimes.txt].
Example: h = 2, ε = 0.01: 1 − |λ₂| = 3.26e−7, T(F_3) ≈ 2.1e6 steps. This is the discrete Arrhenius law:
writing ε = e^{−β}, the lifetime is e^{β(h+1)} [known: Freidlin–Wentzell; Olivieri–Scoppola; Young 1993].
The guaranteed bound of (i) is far below the observed lifetime (constants ‖R‖^{k−1}), but has the same
exponent.

## 4. Theorem 2 (selection rules for the symmetry sectors) [proved]

Let G be finite abelian acting on X, P stochastic, P̄ = group average, E = P − P̄, ε = ‖E‖ (≤ δ(P)).
For a character ψ ∈ Ĝ put E_ψ = |G|⁻¹ Σ_h ψ(h)⁻¹ U_h E U_h⁻¹. Then U_g E_ψ U_g⁻¹ = ψ(g)E_ψ, ‖E_ψ‖ ≤ ε,
Σ_ψ E_ψ = E, and E_1 = P̄ − P̄ = 0. Let S = {ψ : E_ψ ≠ 0} (symmetric under inversion since E is real),
V_χ = {μ : μU_g⁻¹ = χ(g)μ ∀g} the sectors, Π_χ μ = |G|⁻¹ Σ_g χ(g)⁻¹ μU_g⁻¹ (ℓ¹-contraction), and d(χ₀, χ) the
word distance in Ĝ with generators S (∞ if unreachable).

**Theorem 2.** For μ₀ ∈ V_{χ₀} and μ_t = μ₀P^t, with d = d(χ₀, χ):
 (a) ‖Π_χ μ_t‖₁ ≤ ‖μ₀‖₁ Σ_{m≥d} C(t,m) ε^m ≤ ‖μ₀‖₁ (εt)^d e^{εt}/d!   (all t; zero if d = ∞ or d > t);
 (b) if P̄ is ergodic, S_mix := Σ_{a≥0} δ_D(P̄^a) < ∞ (δ_D = Dobrushin coefficient
     ½ max_{x,y}‖P̄^a(x,·) − P̄^a(y,·)‖₁), and if εS_mix < 1, then for all t:
     ‖Π_χ μ_t‖₁ ≤ ‖μ₀‖₁ (εS_mix)^d / (1 − εS_mix);
 (c) (orbit dynamics) ‖Λ(μ_t) − Λ(μ₀)P̄_L^t‖₁ ≤ ‖μ₀‖₁ min(εt, εS_mix/(1 − εS_mix)).

*Proof.* The identities for E_ψ are Fourier inversion on G. If μ ∈ V_χ then
μE_ψU_g⁻¹ = μU_g⁻¹(U_gE_ψU_g⁻¹) = χ(g)ψ(g)μE_ψ, so E_ψ maps V_χ to V_{χψ}, and P̄ (commuting with all U_g)
preserves V_χ. Expand P^t = (P̄ + E)^t as a sum of C(t,m) words with m factors E; a word with m < d
factors maps μ₀ into ⊕_{d(χ₀,χ')≤m} V_{χ'}, which Π_χ kills. (a) Each word has norm ≤ ε^m and Π_χ is an
ℓ¹-contraction; Σ_{m≥d}C(t,m)ε^m ≤ Σ_{m≥d}(εt)^m/m! ≤ (εt)^d e^{εt}/d!. (b) Write a word as
P̄^{a₀}EP̄^{a₁}E⋯EP̄^{a_m}. Every vector entering a block P̄^{a_i}, i ≥ 1, is of the form νE, which has
mass zero because E1 = 0, so that block contracts it by δ_D(P̄^{a_i}). Hence the word has norm
≤ ε^m Π_{i≥1} δ_D(P̄^{a_i}); summing over a₁..a_m ≥ 0 freely (a₀ is then determined, or the word
does not occur) gives ≤ (εS_mix)^m; sum over m ≥ d. (c) P̄ is lumpable (§1) and Λ is an ℓ¹-contraction;
μ_t − μ₀P̄^t is the sum of the words with m ≥ 1: bound (b) with d = 1, or telescope
Σ_{s<t} μ_sEP̄^{t−s−1} for εt. ∎

[verified] Lazy walk on Z_N with drift ε cos(2πm₀x/N) (S = {±m₀}), starting from the uniform
(fully symmetric) measure, all Fourier sectors at t ∈ {10,100,1000,4000}, N = 24, m₀ ∈ {1,4}, and
N = 15, m₀ = 2: both bounds hold; with m₀ = 4 the sectors outside 4Z stay empty (≤ 1e−13 round-off)
[out/selection_rules.txt]. Sharpness of the exponent [data]: the stationary sector weights scale as
ε^{1.000}, ε^{2.000}, ε^{3.000}, ε^{4.000}, ε^{4.999} for k = 1..5 (N = 24, m₀ = 1), i.e. exactly ε^{d(k)}.
The constant εS_mix is loose (S_mix = 72 here; the observed ratio between consecutive sectors is
about 0.01 instead of 0.29) because the true rate per step is the sector resolvent
Σ_a ‖P̄^a|_{V_χ}‖, which is smaller on high-frequency sectors.

Reading: sector χ at distance d is a "charge" that is conserved to order ε^d; with G = Z_N and a
smooth (low-frequency) breaking, the high-frequency sectors stay exponentially small in N for all
time. This is the discrete counterpart of "lifetime set by regularity": the regularity is the
Fourier support of the breaking term.

## 5. How the other candidate settings fit

* **Approximate actions on finite sets (setting 4).** For Markov chains the stability step is the trivial
  Lemma 0, because stochastic matrices are convex. For deterministic permutation actions it is not
  trivial: [known] every finite group is stable in permutations (an ε-almost action in normalised
  Hamming distance is O(ε)-close to an action; Glebsky–Rivera 2009, uniform/linear versions in
  Becker–Chapman 2023), and representation-level versions are Gowers–Hatami 2017 and Kazhdan 1982.
  Composed with exact Noether for the nearby action (orbits are invariant), this gives a charge that
  is conserved up to the distance, i.e. the drift is O(ε) per application with no averaging gain.
* **Cellular automata / deterministic rules (setting 2).** For a permutation P̄ the eigenvalues lie on
  the unit circle and R is large (of order the cycle lengths), so Theorem 1 applies with poor constants;
  the averaging gain then depends on the cycle structure. [open] Exponential lifetimes in classical
  driven spin chains are a known phenomenon [known: Mori 2018] but need growing system size.
* **Almost-commuting letters (setting 3, programs/update-orders/).** "ab and ba differ on an ε-fraction of states"
  is small in ℓ¹ under the uniform measure, not in the operator norm used here (on a bad state the
  difference has norm 2), so Theorems 1–2 do not apply directly. [open] Weighted-norm version.

## 6. Literature map

Continuous theory (for the analogy, not used in proofs):
* Averaging with exponentially small error: [known] A. I. Neishtadt, J. Appl. Math. Mech. 48 (1984)
  133–139, https://doi.org/10.1016/0021-8928(84)90078-9 ; Nekhoroshev, Russian Math. Surveys 32 (1977),
  https://doi.org/10.1070/RM1977v032n06ABEH003859 .
* Backward error analysis: Benettin–Giorgilli, J. Stat. Phys. 74 (1994) 1117–1143,
  https://doi.org/10.1007/BF02188219 ; Hairer–Lubich–Wanner, Geometric Numerical Integration (2006),
  https://doi.org/10.1007/3-540-30666-8 .
* Prethermalization: Abanin–De Roeck–Ho–Huveneers, CMP 354 (2017) 809–827,
  https://doi.org/10.1007/s00220-017-2930-x ; Else–Bauer–Nayak, PRX 7 (2017) 011026,
  https://doi.org/10.1103/PhysRevX.7.011026 ; classical: T. Mori, PRB 98 (2018) 104303,
  https://doi.org/10.1103/PhysRevB.98.104303 .
* Approximate symmetries: Baikov–Gazizov–Ibragimov, Math. USSR-Sb. 64 (1989) 427–441,
  https://doi.org/10.1070/SM1989v064n02ABEH003318 .
* Stability of approximate actions: Kazhdan, Israel J. Math. 43 (1982), https://doi.org/10.1007/BF02761236 ;
  Grove–Karcher–Ruh, Invent. Math. 23 (1974), https://doi.org/10.1007/BF01405201 (DOI taken from a citing
  paper, not resolved directly) ; Gowers–Hatami, Sb. Math. 208 (2017), https://doi.org/10.1070/SM8872 ;
  Glebsky–Rivera, Taiwanese J. Math. 13 (2009), https://doi.org/10.11650/twjm/1500405351 ;
  Becker–Lubotzky, JFA 278 (2020), https://doi.org/10.1016/j.jfa.2019.108298 ;
  Becker–Chapman, JEMS 25 (2023), https://doi.org/10.4171/JEMS/1267 .

Discrete theory, which covers Theorem 1 in substance:
* Nearly decomposable chains and aggregation: Simon–Ando, Econometrica 29 (1961),
  https://doi.org/10.2307/1909285 .
* Analytic perturbation of finite chains, group inverse expansions: Schweitzer, J. Appl. Probab. 5 (1968),
  https://doi.org/10.2307/3212261 ; Meyer, SIAM Rev. 17 (1975), https://doi.org/10.1137/1017044 ;
  Delebecque, SIAM J. Appl. Math. 43 (1983), https://doi.org/10.1137/0143023 (the iterated reduction,
  whose successive time scales ε^{-k} are the lifetimes of Theorem 1) ; Avrachenkov–Filar–Howlett,
  Analytic Perturbation Theory and Its Applications (SIAM 2013), https://doi.org/10.1137/1.9781611973143 .
* Perturbation bounds uniform in time via mixing (as in Theorem 2(b),(c)): Mitrophanov, J. Appl. Probab.
  42 (2005), https://doi.org/10.1239/jap/1134587812 ; Cho–Meyer, LAA 335 (2001),
  https://doi.org/10.1016/S0024-3795(01)00320-2 .
* Rare transitions, ε^{depth} time scales (the exponent k as a barrier height): Freidlin–Wentzell,
  Random Perturbations of Dynamical Systems, https://doi.org/10.1007/978-3-642-25847-3 ;
  Olivieri–Scoppola, J. Stat. Phys. 79 (1995), https://doi.org/10.1007/BF02184873 ;
  Trouvé, Ann. IHP 32 (1996), https://www.numdam.org/item/AIHPB_1996__32_3_299_0 ;
  Young, Econometrica 61 (1993), https://doi.org/10.2307/2951778 (resistance trees).
* Lumpability: Kemeny–Snell, Finite Markov Chains, https://link.springer.com/book/9780387901923 .

What is (as far as I can tell) only repackaging here: the "Noether" reading (group average → charges and
sectors → dressed charges with lifetime ε^{-k} → sharpness), the explicit constants in Theorem 1(ii)–(iii),
and the selection-rule form of Theorem 2 with Fourier support of the breaking term. I did not find
Theorem 2 stated in this form, but it is a short Dyson-expansion argument and is very likely folklore
(compare selection rules in time-dependent perturbation theory). No novelty claimed.

## 7. Open questions

* [open] Iterated reduction for charges with L_k f = 0 but L_k ≠ 0 on K (Delebecque) in the same
  explicit-constant form.
* [open] Non-abelian G in Theorem 2: replace characters by irreducibles and S by the irreps occurring in
  E under conjugation; d becomes a distance in the fusion graph. Proof should go through [speculative].
* [open] A weighted-norm version (ℓ¹ under a reference measure) that covers "almost-commuting letters"
  in programs/update-orders/.
* [speculative] A genuine exp(c/ε) discrete regime needs the order k to grow like 1/ε, e.g. state
  spaces of size ~1/ε with a breaking term of bounded Fourier range (Theorem 2(b) then gives
  (εS)^{c/ε}); whether a natural family realises this with S_mix bounded is not checked.

## 8. Files and reproduction (run from anywhere)

* `lib/nearsym.py` — group averaging, Π and R, effective coefficients L_j, dressing F_k, examples
  (`two_class`, `ladder`, `biased_cycle`).
* `experiments/orders_and_lifetimes.py` — Examples A and B, gap exponents and lifetimes (about 80 s)
  → `out/orders_and_lifetimes.txt`.
* `experiments/selection_rules.py [N m0 eps T]` — Theorem 2 tables and ε-exponents (about 1 s)
  → `out/selection_rules.txt`.
* `tests/check_fast.py` — the fast regression check (about 1 s).
