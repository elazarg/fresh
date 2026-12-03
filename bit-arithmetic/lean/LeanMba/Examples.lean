/-
Sanity checks: the theorems of this project applied to concrete instances.
-/
module

public import LeanMba.DistinctValuations
public import LeanMba.WidthGeneric
public import Mathlib.Tactic.ComputeDegree
public import Mathlib.Tactic.IntervalCases

/-!
# Examples

Small concrete uses of the main theorems, to show that their hypotheses can be discharged.
-/

@[expose] public section

namespace MBA

open Finset

/-- If `a &&& b = 0` then `a * b` is even. -/
example (a b : ℕ) (h : a &&& b = 0) : 2 ∣ a * b := by
  have key := two_pow_dvd_prod_fin ![a, b] (by
    intro i j hij
    fin_cases i <;> fin_cases j <;> first
      | exact absurd rfl hij
      | assumption
      | rwa [Nat.and_comm])
  simpa [Fin.prod_univ_two] using key

/-- The numbers whose one-bit positions sum to less than 3 are `0, 1, 2, 3, 4, 5`
(bit sets `∅, {0}, {1}, {0,1}, {2}, {0,2}`). -/
theorem light_four_three {k : ℕ} (hw : ∑ j ∈ oneBits k, j < 3) : k ≤ 5 := by
  have hk : k < 2 ^ 3 := lt_two_pow_of_oneBits fun j hj =>
    lt_of_le_of_lt (single_le_sum (f := fun j => j) (fun _ _ => Nat.zero_le _) hj) hw
  by_contra hcon
  have h6 : 6 ≤ k := by omega
  interval_cases k <;> revert hw <;> decide

/-- A product of four consecutive natural numbers is divisible by `8`, proved with the light
test set: a polynomial of degree `4` is `≡ 0 (mod 2 ^ 3)` everywhere as soon as it is at the
six light points `0, 1, 2, 3, 4, 5`. -/
example (m : ℕ) : (8 : ℤ) ∣ (m : ℤ) * (m + 1) * (m + 2) * (m + 3) := by
  have key := light_test_set_polynomial
    (Polynomial.X * (Polynomial.X + 1) * (Polynomial.X + 2) * (Polynomial.X + 3)) 4 3
    (by compute_degree) ?_ m
  · simpa using key
  · intro k _ hw
    have hk := light_four_three hw
    interval_cases k <;> simp

/-- The polynomial identity behind `x * y = (x &&& y) * (x ||| y) + (x &&& ~y) * (~x &&& y)`:
in the minterms `p = x & y`, `q = x & ~y`, `r = ~x & y` it reads
`(p + q) * (p + r) = p * (p + q + r) + q * r`, which is an identity of polynomials. By
Theorem A (`eq_zero_iff_forall_width`) being a polynomial identity is the *only* way to hold at
every bit width. -/
example (p q r : ℤ) : (p + q) * (p + r) = p * (p + q + r) + q * r := by ring

end MBA
