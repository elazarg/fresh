/-
L1: pairwise AND-disjoint nonzero naturals have distinct 2-adic valuations.
-/
module

public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.Data.Nat.Bitwise
public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Data.Fin.VecNotation
public import Mathlib.Tactic.FinCases
public import Mathlib.Algebra.BigOperators.Fin

/-!
# Distinct valuations (target L1)

* `MBA.padicValNat_two_ne_of_and_eq_zero`: two nonzero natural numbers with no common one-bit
  have different 2-adic valuations.
* `MBA.two_pow_dvd_prod_of_pairwise_and_eq_zero`: the product of `k` pairwise AND-disjoint
  naturals is divisible by `2 ^ (k * (k - 1) / 2)`.
* `MBA.dvd_prod_five`: five pairwise disjoint naturals multiply to `0 mod 256`.
-/

@[expose] public section

namespace MBA

open Finset

/-- A nonzero natural number has a one-bit at the position given by its 2-adic valuation. -/
theorem testBit_padicValNat_two {z : ℕ} (hz : z ≠ 0) : z.testBit (padicValNat 2 z) = true := by
  rw [Nat.padicValNat_def]
  obtain ⟨q, hq⟩ := pow_multiplicity_dvd 2 z
  have hodd : ¬ 2 ∣ q := by
    intro h2
    apply pow_succ_multiplicity_not_dvd (p := 2) hz
    rw [pow_succ]
    conv_rhs => rw [hq]
    exact Nat.mul_dvd_mul_left _ h2
  generalize multiplicity 2 z = v at hq
  rw [Nat.testBit_eq_decide_div_mod_eq, decide_eq_true_eq, hq,
    Nat.mul_div_cancel_left _ (by positivity)]
  omega

/-- **Distinct valuations (L1).** Two nonzero natural numbers whose bitwise AND is zero have
different 2-adic valuations. -/
theorem padicValNat_two_ne_of_and_eq_zero {x y : ℕ} (hx : x ≠ 0) (hy : y ≠ 0)
    (h : x &&& y = 0) : padicValNat 2 x ≠ padicValNat 2 y := by
  intro hv
  have h1 := testBit_padicValNat_two hx
  have h2 := testBit_padicValNat_two hy
  have h3 : (x &&& y).testBit (padicValNat 2 x) = true := by
    rw [Nat.testBit_and, h1, hv, h2]; rfl
  rw [h, Nat.zero_testBit] at h3
  exact Bool.false_ne_true h3

/-- The same statement for `multiplicity 2`, which is what `padicValNat 2` unfolds to
(`Nat.padicValNat_def`). -/
theorem multiplicity_two_ne_of_and_eq_zero {x y : ℕ} (hx : x ≠ 0) (hy : y ≠ 0)
    (h : x &&& y = 0) : multiplicity 2 x ≠ multiplicity 2 y := by
  simpa only [Nat.padicValNat_def] using padicValNat_two_ne_of_and_eq_zero hx hy h

/-- A set of `k` distinct natural numbers has sum at least `0 + 1 + ⋯ + (k - 1)`. -/
theorem sum_range_card_le_sum (T : Finset ℕ) : ∑ i ∈ range T.card, i ≤ ∑ t ∈ T, t := by
  induction T using Finset.induction_on_max with
  | empty => simp
  | insert a s ha ih =>
    have hnot : a ∉ s := fun h => lt_irrefl _ (ha a h)
    have hcard : s.card ≤ a := by
      have : s ⊆ range a := fun x hx => mem_range.mpr (ha x hx)
      simpa using card_le_card this
    rw [card_insert_of_notMem hnot, sum_range_succ, sum_insert hnot]
    omega

/-- **Corollary of L1.** If the naturals `f i`, `i ∈ s`, are pairwise AND-disjoint, then their
product is divisible by `2 ^ (k * (k - 1) / 2)`, where `k` is the number of factors. -/
theorem two_pow_dvd_prod_of_pairwise_and_eq_zero {ι : Type*} (s : Finset ι) (f : ι → ℕ)
    (h : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → f i &&& f j = 0) :
    2 ^ (s.card * (s.card - 1) / 2) ∣ ∏ i ∈ s, f i := by
  classical
  by_cases h0 : ∃ i ∈ s, f i = 0
  · obtain ⟨i, hi, hfi⟩ := h0
    rw [prod_eq_zero hi hfi]
    exact dvd_zero _
  · push Not at h0
    have hinj : Set.InjOn (fun i => padicValNat 2 (f i)) s := by
      intro i hi j hj hij
      by_contra hne
      exact padicValNat_two_ne_of_and_eq_zero (h0 i hi) (h0 j hj) (h i hi j hj hne) hij
    have hsum : s.card * (s.card - 1) / 2 ≤ ∑ i ∈ s, padicValNat 2 (f i) := by
      rw [← sum_range_id, ← card_image_of_injOn hinj]
      have h1 := sum_image (f := fun t : ℕ => t) hinj
      have h2 := sum_range_card_le_sum (s.image fun i => padicValNat 2 (f i))
      rw [h1] at h2
      exact h2
    calc 2 ^ (s.card * (s.card - 1) / 2) ∣ 2 ^ ∑ i ∈ s, padicValNat 2 (f i) :=
          pow_dvd_pow 2 hsum
      _ = ∏ i ∈ s, 2 ^ padicValNat 2 (f i) := (prod_pow_eq_pow_sum s _ _).symm
      _ ∣ ∏ i ∈ s, f i := prod_dvd_prod_of_dvd _ _ fun i _ => by
        rw [Nat.padicValNat_def]; exact pow_multiplicity_dvd 2 (f i)

/-- The same statement for a family indexed by `Fin k`. -/
theorem two_pow_dvd_prod_fin {k : ℕ} (f : Fin k → ℕ)
    (h : ∀ i j, i ≠ j → f i &&& f j = 0) : 2 ^ (k * (k - 1) / 2) ∣ ∏ i, f i := by
  simpa using two_pow_dvd_prod_of_pairwise_and_eq_zero univ f fun i _ j _ hij => h i j hij

/-- Any five pairwise AND-disjoint natural numbers multiply to `0 mod 256`
(so five pairwise disjoint bytes multiply to the zero byte). -/
theorem dvd_prod_five (f : Fin 5 → ℕ) (h : ∀ i j, i ≠ j → f i &&& f j = 0) :
    256 ∣ ∏ i, f i :=
  Nat.dvd_trans (by norm_num) (two_pow_dvd_prod_fin f h)

/-- The same, written out for five named numbers. -/
theorem mul_five_mod_256 (a b c d e : ℕ)
    (hab : a &&& b = 0) (hac : a &&& c = 0) (had : a &&& d = 0) (hae : a &&& e = 0)
    (hbc : b &&& c = 0) (hbd : b &&& d = 0) (hbe : b &&& e = 0)
    (hcd : c &&& d = 0) (hce : c &&& e = 0) (hde : d &&& e = 0) :
    a * b * c * d * e % 256 = 0 := by
  have key := dvd_prod_five ![a, b, c, d, e] (by
    intro i j hij
    fin_cases i <;> fin_cases j <;> first
      | exact absurd rfl hij
      | assumption
      | rwa [Nat.and_comm])
  have hprod : ∏ i, ![a, b, c, d, e] i = a * b * c * d * e := by
    simp [Fin.prod_univ_five]
  rw [hprod] at key
  exact Nat.mod_eq_zero_of_dvd key

/-- Four pairwise disjoint naturals multiply to `0 mod 64`: so the product of the four minterms
`(x&y)(x&~y)(~x&y)(~x&~y)` vanishes on words of at most 6 bits. -/
theorem dvd_prod_four (f : Fin 4 → ℕ) (h : ∀ i j, i ≠ j → f i &&& f j = 0) :
    64 ∣ ∏ i, f i :=
  Nat.dvd_trans (by norm_num) (two_pow_dvd_prod_fin f h)

/-- Nine pairwise disjoint naturals multiply to `0 mod 2^32`. -/
theorem dvd_prod_nine (f : Fin 9 → ℕ) (h : ∀ i j, i ≠ j → f i &&& f j = 0) :
    2 ^ 32 ∣ ∏ i, f i :=
  Nat.dvd_trans (pow_dvd_pow 2 (by norm_num)) (two_pow_dvd_prod_fin f h)

/-- Twelve pairwise disjoint naturals multiply to `0 mod 2^64`. -/
theorem dvd_prod_twelve (f : Fin 12 → ℕ) (h : ∀ i j, i ≠ j → f i &&& f j = 0) :
    2 ^ 64 ∣ ∏ i, f i :=
  Nat.dvd_trans (pow_dvd_pow 2 (by norm_num)) (two_pow_dvd_prod_fin f h)

end MBA
