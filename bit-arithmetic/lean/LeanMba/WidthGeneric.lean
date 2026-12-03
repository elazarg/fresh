/-
L3 (Theorem A): width-generic polynomial identities on carry-free tuples are trivial.
-/
module

public import LeanMba.CarryFree
public import Mathlib.Algebra.MvPolynomial.Funext
public import Mathlib.Data.Nat.Pairing
public import Mathlib.Basic.Countable.Defs

/-!
# Width-generic identities are trivial (target L3, Theorem A)

* `MBA.eq_zero_of_eval_carryFree`: an integer polynomial vanishing at every carry-free tuple
  of natural numbers is the zero polynomial.
* `MBA.eq_zero_iff_forall_width`: an integer polynomial is `≡ 0 (mod 2 ^ n)` on the carry-free
  `n`-bit tuples for every width `n` iff it is the zero polynomial.

The proof is not the induction on the number of variables of the informal notes: the
carry-free set contains the product of the infinite sets `{2 ^ (pair (f i) m) | m : ℕ}`, where
`f` numbers the variables, and a polynomial vanishing on a product of infinite sets is zero
(`MvPolynomial.funext_set`).
-/

@[expose] public section

namespace MBA

open Finset MvPolynomial

variable {ι : Type*}

theorem oneBits_two_pow (k : ℕ) : oneBits (2 ^ k) = {k} := by
  simp [oneBits]

/-- **Theorem A.** An integer polynomial that vanishes at every carry-free tuple of natural
numbers is the zero polynomial. -/
theorem eq_zero_of_eval_carryFree [Countable ι] (P : MvPolynomial ι ℤ)
    (h : ∀ x : ι → ℕ, CarryFree x → eval (fun i => (x i : ℤ)) P = 0) : P = 0 := by
  obtain ⟨f, hf⟩ := exists_injective_nat ι
  let S : ι → Set ℤ := fun i => Set.range fun m : ℕ => (2 : ℤ) ^ Nat.pair (f i) m
  have hS : ∀ i, (S i).Infinite := by
    intro i
    apply Set.infinite_range_of_injective
    intro m m' hmm
    have hinj := pow_right_injective₀ (a := (2 : ℤ)) (by norm_num) (by norm_num) hmm
    exact (Nat.pair_eq_pair.mp hinj).2
  apply funext_set S hS
  intro x hx
  rw [map_zero]
  have hx' : ∀ i, ∃ m : ℕ, (2 : ℤ) ^ Nat.pair (f i) m = x i := fun i => hx i (Set.mem_univ i)
  choose m hm using hx'
  have hxe : x = fun i => ((2 ^ Nat.pair (f i) (m i) : ℕ) : ℤ) := by
    ext i
    rw [← hm i]
    push_cast
    rfl
  rw [hxe]
  apply h
  intro i j hij
  rw [and_eq_zero_iff_disjoint_oneBits, oneBits_two_pow, oneBits_two_pow, disjoint_singleton]
  intro hp
  exact hij (hf (Nat.pair_eq_pair.mp hp).1)

/-- **Theorem A, as stated for bit widths.** An integer polynomial in finitely many variables
is `≡ 0 (mod 2 ^ n)` on the carry-free `n`-bit tuples for *every* width `n` iff it is the zero
polynomial. -/
theorem eq_zero_iff_forall_width [Finite ι] (P : MvPolynomial ι ℤ) :
    P = 0 ↔ ∀ n : ℕ, ∀ x : ι → ℕ, CarryFree x → (∀ i, x i < 2 ^ n) →
      (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P := by
  constructor
  · rintro rfl n x _ _
    simp
  · intro h
    have := Fintype.ofFinite ι
    apply eq_zero_of_eval_carryFree
    intro x hx
    set v := eval (fun i => (x i : ℤ)) P with hv
    let N := ∑ i, x i
    have hN : ∀ i, x i < 2 ^ (N + v.natAbs) := by
      intro i
      calc x i < 2 ^ x i := Nat.lt_two_pow_self
        _ ≤ 2 ^ (N + v.natAbs) := Nat.pow_le_pow_right (by norm_num)
            ((single_le_sum (f := x) (fun _ _ => Nat.zero_le _) (mem_univ i)).trans
              (Nat.le_add_right _ _))
    have hdvd := h (N + v.natAbs) x hx hN
    apply Int.eq_zero_of_abs_lt_dvd hdvd
    have h1 : v.natAbs < 2 ^ (N + v.natAbs) :=
      lt_of_lt_of_le Nat.lt_two_pow_self (Nat.pow_le_pow_right (by norm_num) (Nat.le_add_left _ _))
    rw [Int.abs_eq_natAbs]
    exact_mod_cast h1

end MBA
