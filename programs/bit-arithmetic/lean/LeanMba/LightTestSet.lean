/-
L2 (Theorem B): the light test set for polynomials on carry-free points.
-/
module

public import Mathlib.Algebra.MvPolynomial.Degrees
public import Mathlib.Algebra.Ring.GeomSum
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.Abel
public import Mathlib.Tactic.LinearCombination

/-!
# The light test set (target L2, Theorem B)

A *carry-free point* is described by a finite set `J` of bit positions and a colouring
`c : ℕ → ι` of the positions by the variables: coordinate `i` of `MBA.point J c` is the number
whose one-bits are the positions `j ∈ J` with `c j = i`.  Different coordinates never share a
one-bit, and every tuple of pairwise AND-disjoint natural numbers arises this way (see
`LeanMba.Disjoint`).

Main result `MBA.light_test_set`: an integer polynomial of total degree `≤ d` is divisible by
`2 ^ n` at every carry-free point as soon as it is at the *light* ones, those with
`J.card ≤ d` and `∑ j ∈ J, j < n`.

The proof is by finite differences.  `MBA.altSum F c J x` is the alternating sum of `F` over
the subsets of `J`, which is the iterated finite difference of `F` with steps
`2 ^ j` in direction `c j`, `j ∈ J` (`MBA.altSum_insert`).  Each difference of a polynomial
with step `a` in a coordinate direction is `a` times a polynomial of smaller degree
(`MBA.exists_diffQuot`), so the alternating sum is divisible by `2 ^ ∑ j ∈ J, j` and vanishes
when `J.card` exceeds the degree (`MBA.altSum_eval`).
-/

@[expose] public section

namespace MBA

open Finset MvPolynomial

variable {ι : Type*}

section point

variable [DecidableEq ι]

/-- The carry-free point with active bit positions `J` coloured by `c`: coordinate `i` is
`∑ 2 ^ j` over the positions `j ∈ J` of colour `i`. -/
def point (J : Finset ℕ) (c : ℕ → ι) : ι → ℤ := fun i => ∑ j ∈ J with c j = i, 2 ^ j

@[simp] theorem point_empty (c : ℕ → ι) : point ∅ c = 0 := by
  ext i; simp [point]

theorem point_insert {J : Finset ℕ} {j : ℕ} (hj : j ∉ J) (c : ℕ → ι) :
    point (insert j J) c = point J c + Pi.single (c j) (2 ^ j) := by
  ext i
  simp only [point, Pi.add_apply, filter_insert]
  by_cases h : c j = i
  · subst h
    simp only [↓reduceIte, Pi.single_eq_same]
    rw [sum_insert (by simp [hj]), add_comm]
  · simp only [h, ↓reduceIte]
    rw [Pi.single_eq_of_ne (Ne.symm h), add_zero]

end point

section diffQuot

variable [DecidableEq ι]

/-- The difference quotient of the monomial `k * X ^ s` for a step `a` in direction `i`. -/
noncomputable def diffQuot (s : ι →₀ ℕ) (k : ℤ) (i : ι) (a : ℤ) : MvPolynomial ι ℤ :=
  monomial (s.erase i) k * ∑ m ∈ range (s i), (X i + C a) ^ m * X i ^ (s i - 1 - m)

theorem eval_add_single_monomial (s : ι →₀ ℕ) (k : ℤ) (i : ι) (a : ℤ) (x : ι → ℤ) :
    eval (x + Pi.single i a) (monomial s k) =
      eval x (monomial s k) + a * eval x (diffQuot s k i a) := by
  have hs : monomial s k = monomial (s.erase i) k * X i ^ s i := by
    rw [← monomial_add_single, Finsupp.erase_add_single]
  have he : eval (x + Pi.single i a) (monomial (s.erase i) k) =
      eval x (monomial (s.erase i) k) := by
    rw [eval_monomial, eval_monomial]
    congr 1
    apply Finsupp.prod_congr
    intro l hl
    have hli : l ≠ i := by
      rintro rfl
      simp at hl
    simp [Pi.single_eq_of_ne hli]
  have hg := geom_sum₂_mul (x i + a) (x i) (s i)
  rw [add_sub_cancel_left] at hg
  conv_lhs => rw [hs]
  conv_rhs => rw [hs]
  simp only [diffQuot, map_mul, map_pow, map_sum, map_add, eval_X, eval_C, he, Pi.add_apply,
    Pi.single_eq_same]
  linear_combination (-eval x (monomial (s.erase i) k)) * hg

omit [DecidableEq ι] in
theorem totalDegree_diffQuot_le (s : ι →₀ ℕ) (k : ℤ) (i : ι) (a : ℤ) (d : ℕ)
    (hs : (s.sum fun _ e => e) ≤ d + 1) : (diffQuot s k i a).totalDegree ≤ d := by
  unfold diffQuot
  rcases Nat.eq_zero_or_pos (s i) with h0 | hpos
  · simp [h0]
  have hsplit : s i + (s.erase i).sum (fun _ e => e) = s.sum fun _ e => e :=
    Finsupp.add_sum_erase' s i (fun _ e => e) (fun _ => rfl)
  have h1 : (monomial (s.erase i) k).totalDegree ≤ (s.erase i).sum fun _ e => e :=
    totalDegree_monomial_le _ _
  have h2 : (∑ m ∈ range (s i), (X i + C a : MvPolynomial ι ℤ) ^ m * X i ^ (s i - 1 - m)).totalDegree
      ≤ s i - 1 := by
    apply totalDegree_finsetSum_le
    intro m hm
    have hm' : m < s i := mem_range.mp hm
    have hX : (X i + C a : MvPolynomial ι ℤ).totalDegree ≤ 1 := by
      exact (totalDegree_add _ _).trans
        (max_le (totalDegree_X i).le ((totalDegree_C a).le.trans zero_le_one))
    calc ((X i + C a : MvPolynomial ι ℤ) ^ m * X i ^ (s i - 1 - m)).totalDegree
        ≤ ((X i + C a : MvPolynomial ι ℤ) ^ m).totalDegree
            + (X i ^ (s i - 1 - m) : MvPolynomial ι ℤ).totalDegree := totalDegree_mul _ _
      _ ≤ m * 1 + (s i - 1 - m) := by
          gcongr
          · exact (totalDegree_pow _ _).trans (Nat.mul_le_mul_left _ hX)
          · rw [totalDegree_X_pow]
      _ = s i - 1 := by omega
  refine (totalDegree_mul _ _).trans ?_
  omega

/-- **Difference quotient.** For an integer polynomial `P` of total degree `≤ d + 1`, the
difference `P(x + a • eᵢ) - P(x)` is `a` times a polynomial of total degree `≤ d`. -/
theorem exists_diffQuot (P : MvPolynomial ι ℤ) (i : ι) (a : ℤ) (d : ℕ)
    (hP : P.totalDegree ≤ d + 1) :
    ∃ Q : MvPolynomial ι ℤ, Q.totalDegree ≤ d ∧
      ∀ x : ι → ℤ, eval (x + Pi.single i a) P = eval x P + a * eval x Q := by
  refine ⟨∑ s ∈ P.support, diffQuot s (P.coeff s) i a, ?_, fun x => ?_⟩
  · apply totalDegree_finsetSum_le
    intro s hs
    exact totalDegree_diffQuot_le _ _ _ _ _ ((le_totalDegree hs).trans hP)
  · have e1 : ∀ y : ι → ℤ, eval y P = ∑ s ∈ P.support, eval y (monomial s (P.coeff s)) := by
      intro y
      conv_lhs => rw [← P.support_sum_monomial_coeff]
      rw [map_sum]
    rw [e1, e1, map_sum, mul_sum, ← sum_add_distrib]
    exact sum_congr rfl fun s _ => eval_add_single_monomial s _ i a x

end diffQuot

section altSum

variable [DecidableEq ι]

/-- The alternating sum of `F` over the sub-points of `(J, c)`, based at `x`:
`∑_{K ⊆ J} (-1) ^ (|J| + |K|) * F (x + point K c)`.  It is the iterated finite difference of
`F` at `x` with steps `2 ^ j` in direction `c j`, for `j ∈ J`. -/
def altSum (F : (ι → ℤ) → ℤ) (c : ℕ → ι) (J : Finset ℕ) (x : ι → ℤ) : ℤ :=
  ∑ K ∈ J.powerset, (-1) ^ (J.card + K.card) * F (x + point K c)

@[simp] theorem altSum_empty (F : (ι → ℤ) → ℤ) (c : ℕ → ι) (x : ι → ℤ) :
    altSum F c ∅ x = F x := by
  simp [altSum]

/-- The alternating sum over `insert j J` is a finite difference of the one over `J`. -/
theorem altSum_insert (F : (ι → ℤ) → ℤ) (c : ℕ → ι) {J : Finset ℕ} {j : ℕ} (hj : j ∉ J)
    (x : ι → ℤ) :
    altSum F c (insert j J) x =
      altSum F c J (x + Pi.single (c j) (2 ^ j)) - altSum F c J x := by
  unfold altSum
  rw [sum_powerset_insert hj, card_insert_of_notMem hj, add_comm, sub_eq_add_neg,
    ← sum_neg_distrib]
  congr 1
  · refine sum_congr rfl fun K hK => ?_
    have hjK : j ∉ K := fun h => hj (mem_powerset.mp hK h)
    rw [card_insert_of_notMem hjK, point_insert hjK]
    have hsign : (-1 : ℤ) ^ (J.card + 1 + (K.card + 1)) = (-1) ^ (J.card + K.card) := by
      ring
    have hpt : x + (point K c + Pi.single (c j) (2 ^ j)) =
        x + Pi.single (c j) (2 ^ j) + point K c := by abel
    rw [hsign, hpt]
  · refine sum_congr rfl fun K _ => ?_
    ring

/-- **Divisibility and vanishing of alternating sums.** For a polynomial `P` of total degree
`≤ d`, the alternating sum over the sub-points of `(J, c)` is divisible by `2 ^ ∑ j ∈ J, j`,
and it is zero if `J` has more than `d` elements. -/
theorem altSum_eval (c : ℕ → ι) (J : Finset ℕ) :
    ∀ (d : ℕ) (P : MvPolynomial ι ℤ) (x : ι → ℤ), P.totalDegree ≤ d →
      (2 : ℤ) ^ (∑ j ∈ J, j) ∣ altSum (fun y => eval y P) c J x ∧
      (d < J.card → altSum (fun y => eval y P) c J x = 0) := by
  induction J using Finset.induction_on with
  | empty => intro d P x _; simp
  | insert j J hj ih =>
    intro d P x hP
    rw [altSum_insert _ _ hj, sum_insert hj, card_insert_of_notMem hj]
    cases d with
    | zero =>
      have hC : P = C (P.coeff 0) :=
        totalDegree_eq_zero_iff_eq_C.mp (Nat.le_zero.mp hP)
      have hconst : altSum (fun y => eval y P) c J (x + Pi.single (c j) (2 ^ j)) =
          altSum (fun y => eval y P) c J x := by
        rw [hC]; simp [altSum]
      rw [hconst, sub_self]
      exact ⟨dvd_zero _, fun _ => rfl⟩
    | succ d =>
      obtain ⟨Q, hQ, hQe⟩ := exists_diffQuot P (c j) (2 ^ j) d hP
      have key : altSum (fun y => eval y P) c J (x + Pi.single (c j) (2 ^ j)) -
          altSum (fun y => eval y P) c J x = 2 ^ j * altSum (fun y => eval y Q) c J x := by
        unfold altSum
        rw [← sum_sub_distrib, mul_sum]
        refine sum_congr rfl fun K _ => ?_
        have hpt : x + Pi.single (c j) (2 ^ j) + point K c =
            x + point K c + Pi.single (c j) (2 ^ j) := by abel
        dsimp only
        rw [hpt, hQe (x + point K c)]
        ring
      rw [key]
      obtain ⟨h1, h2⟩ := ih d Q x hQ
      refine ⟨?_, fun h => ?_⟩
      · rw [pow_add]; exact mul_dvd_mul_left _ h1
      · rw [h2 (by omega), mul_zero]

end altSum

variable [DecidableEq ι]

/-- **Theorem B (light test set), single colouring.** Let `P` be an integer polynomial of total
degree `≤ d` and fix a colouring `c` of the bit positions.  If `2 ^ n` divides the value of `P`
at the carry-free points `point J c` that are *light* (`J.card ≤ d` and `∑ j ∈ J, j < n`), then
`2 ^ n` divides the value of `P` at `point J c` for every finite set `J` of positions. -/
theorem light_test_set_of_coloring (P : MvPolynomial ι ℤ) (d n : ℕ) (hP : P.totalDegree ≤ d)
    (c : ℕ → ι)
    (h : ∀ J : Finset ℕ, J.card ≤ d → ∑ j ∈ J, j < n → (2 : ℤ) ^ n ∣ eval (point J c) P)
    (J : Finset ℕ) : (2 : ℤ) ^ n ∣ eval (point J c) P := by
  induction J using Finset.strongInduction with
  | H J ih =>
    by_cases hl : J.card ≤ d ∧ ∑ j ∈ J, j < n
    · exact h J hl.1 hl.2
    · have hg : (2 : ℤ) ^ n ∣ altSum (fun y => eval y P) c J 0 := by
        obtain ⟨h1, h2⟩ := altSum_eval c J d P 0 hP
        by_cases hc : J.card ≤ d
        · have hn : n ≤ ∑ j ∈ J, j := by
            by_contra hcon
            exact hl ⟨hc, by omega⟩
          exact dvd_trans (pow_dvd_pow 2 hn) h1
        · rw [h2 (by omega)]
          exact dvd_zero _
      unfold altSum at hg
      rw [← add_sum_erase _ _ (mem_powerset_self J)] at hg
      have hrest : (2 : ℤ) ^ n ∣ ∑ K ∈ J.powerset.erase J,
          (-1) ^ (J.card + K.card) * eval (0 + point K c) P := by
        refine dvd_sum fun K hK => ?_
        have hK' : K ⊂ J := by
          rw [mem_erase, mem_powerset] at hK
          exact ssubset_of_subset_of_ne hK.2 hK.1
        rw [zero_add]
        exact Dvd.dvd.mul_left (ih K hK') _
      have hJ := (dvd_add_left hrest).mp hg
      rw [zero_add, ← two_mul, pow_mul] at hJ
      simpa using hJ

/-- **Theorem B (light test set).** Let `P` be an integer polynomial of total degree `≤ d` in
the variables `ι`.  If `2 ^ n` divides the value of `P` at every *light* carry-free point (at
most `d` active bit positions, whose sum is `< n`), then `2 ^ n` divides the value of `P` at
every carry-free point. -/
theorem light_test_set (P : MvPolynomial ι ℤ) (d n : ℕ) (hP : P.totalDegree ≤ d)
    (h : ∀ (J : Finset ℕ) (c : ℕ → ι), J.card ≤ d → ∑ j ∈ J, j < n →
      (2 : ℤ) ^ n ∣ eval (point J c) P)
    (J : Finset ℕ) (c : ℕ → ι) : (2 : ℤ) ^ n ∣ eval (point J c) P :=
  light_test_set_of_coloring P d n hP c (fun J hJ hw => h J c hJ hw) J

end MBA
