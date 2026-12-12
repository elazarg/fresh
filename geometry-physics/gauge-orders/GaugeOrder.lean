import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Group.Hom.Defs

/-!
The algebraic comparison in NOTES.md. The topological realization and
the Pfaffian bound are separate, on paper. Sign convention: negate the
second unknown of the upper triangular block to get D y = N x.
-/
namespace GaugeOrder
noncomputable section
open scoped Classical

section Kernel
variable {V : Type*} [AddCommGroup V] (D N : V →+ V)

abbrev K := {x : V // D x = 0}
abbrev Liftable := {x : K D // ∃ y, D y = N x.val}
abbrev J := {w : V × V // D w.1 = 0 ∧ D w.2 = N w.1}

def sectionOf (x : Liftable D N) : V := Classical.choose x.property

theorem section_spec (x : Liftable D N) : D (sectionOf D N x) = N x.val.val :=
  Classical.choose_spec x.property

def base (w : J D N) : Liftable D N :=
  ⟨⟨w.val.1, w.property.1⟩, w.val.2, w.property.2⟩

/-- Each nonempty fiber is a translate of K. -/
def fibers : J D N ≃ Liftable D N × K D where
  toFun w := (base D N w, ⟨w.val.2 - sectionOf D N (base D N w), by
    rw [map_sub, section_spec, w.property.2]
    exact sub_self _⟩)
  invFun z := ⟨(z.1.val.val, z.2.val + sectionOf D N z.1), z.1.val.property, by
    change D (z.2.val + _) = _
    rw [map_add, z.2.property, zero_add, section_spec]⟩
  left_inv w := Subtype.ext (Prod.ext rfl (sub_add_cancel _ _))
  right_inv z := Prod.ext rfl (Subtype.ext (add_sub_cancel_right _ _))

variable [Fintype V]

theorem size : Fintype.card (J D N) =
    Fintype.card (Liftable D N) * Fintype.card (K D) :=
  (Fintype.card_congr (fibers D N)).trans (Fintype.card_prod _ _)

theorem dominated : Fintype.card (J D N) ≤ Fintype.card (K D) ^ 2 := by
  rw [size, sq]
  exact Nat.mul_le_mul_right _ (Fintype.card_subtype_le _)

theorem strict_iff : Fintype.card (J D N) < Fintype.card (K D) ^ 2 ↔
    ∃ x : K D, ¬ ∃ y, D y = N x.val := by
  rw [size, sq]
  constructor
  · intro h
    by_contra! h'
    let e : K D ≃ Liftable D N :=
      ⟨fun x => ⟨x, h' x⟩, Subtype.val, fun _ => rfl, fun _ => rfl⟩
    rw [← Fintype.card_congr e] at h
    exact (lt_irrefl _ h)
  · rintro ⟨x, hx⟩
    have : Nonempty (K D) := ⟨⟨0, map_zero D⟩⟩
    exact Nat.mul_lt_mul_of_pos_right (Fintype.card_subtype_lt hx) Fintype.card_pos
end Kernel

/-- One replacement changes the profile in just one place. -/
theorem switch (i k : ℕ) (hi : 0 < i) :
    min k i + min k i = min k (i-1) + min k (i+1) + (if i = k then 1 else 0) := by
  split <;> omega

/-- B switches available per column, x i of them in the split position. -/
def profile (cols : Finset ℕ) (B : ℕ) (x : ℕ → ℕ) (k : ℕ) : ℕ :=
  ∑ i ∈ cols, ((B - x i) * (min k (i-1) + min k (i+1)) + x i * (min k i + min k i))

theorem programmable (cols : Finset ℕ) (B : ℕ) (x : ℕ → ℕ)
    (h : ∀ i ∈ cols, 0 < i ∧ x i ≤ B) (k : ℕ) :
    profile cols B x k =
      (∑ i ∈ cols, B * (min k (i-1) + min k (i+1))) + if k ∈ cols then x k else 0 := by
  unfold profile
  rw [← Finset.sum_ite_eq' cols k x, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  rw [switch i k (h i hi).1, Nat.mul_add (x i), ← Nat.add_assoc,
      ← Nat.add_mul, Nat.sub_add_cancel (h i hi).2]
  by_cases e : i = k <;> simp [e]

/- The comparison after Smith reduction. Each row is a contraction pencil.
Repeated positive valuations are represented by repeated entries of orders r. -/
section Sum
variable {R : Type*} [Fintype R] (p : ℕ) (fixed : R → ℕ) (orders : R → List ℕ)

def mass (H : ℕ → ℕ) : ℕ :=
  ∑ r, p ^ (fixed r + ((orders r).map H).sum)

theorem monotone_mass (hp : 1 < p) {H L : ℕ → ℕ}
    (le : ∀ r, ∀ k ∈ orders r, H k ≤ L k) :
    mass p fixed orders H ≤ mass p fixed orders L := by
  apply Finset.sum_le_sum
  intro r _
  apply Nat.pow_le_pow_right (by omega)
  apply Nat.add_le_add_left
  have h := le r
  generalize orders r = l at *
  induction l with
  | nil => exact le_rfl
  | cons a l ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (h a (by simp)) (ih fun k hk => h k (by simp [hk]))

theorem detects (hp : 1 < p) (k : ℕ)
    (off : ∀ r, orders r = [] ∨ orders r = [k,k]) (hit : ∃ r, orders r = [k,k])
    (H L : ℕ → ℕ) :
    mass p fixed orders H ≤ mass p fixed orders L ↔ H k ≤ L k := by
  constructor
  · intro h
    by_contra! h'
    apply (not_lt_of_ge h)
    apply Finset.sum_lt_sum
    · intro r _
      apply Nat.pow_le_pow_right (by omega)
      rcases off r with e | e
      · simp [e]
      · simp [e]
        omega
    · obtain ⟨r, hr⟩ := hit
      refine ⟨r, Finset.mem_univ _, Nat.pow_lt_pow_right hp ?_⟩
      simp [hr]
      omega
  · intro h
    apply monotone_mass p fixed orders hp
    intro r i hi
    rcases off r with e | e <;> simp [e] at hi
    exact hi.symm ▸ h
end Sum
end
end GaugeOrder
