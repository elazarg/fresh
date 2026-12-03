/-
Carry-free tuples of natural numbers, and Theorem B stated for them.
-/
module

public import LeanMba.LightTestSet
public import Mathlib.Combinatorics.Colex
public import Mathlib.Data.Nat.Bitwise
public import Mathlib.Algebra.Polynomial.Eval.Degree

/-!
# Theorem B for tuples of natural numbers

`LeanMba.LightTestSet` states the light test set theorem for the points `MBA.point J c`.
This file translates it into a statement about tuples `x : ι → ℕ` of pairwise AND-disjoint
natural numbers (`MBA.CarryFree x`), which needs no colourings:

* `MBA.oneBits u`: the set of positions of the one-bits of `u`;
* `MBA.activeBits x`: the positions where some coordinate of `x` has a one-bit;
* `MBA.IsLight d n x`: at most `d` active positions, and they sum to less than `n`;
* `MBA.light_test_set_nat`: Theorem B;
* `MBA.light_test_set_iff`: Theorem B as an equivalence with "all `n`-bit inputs";
* `MBA.light_test_set_polynomial`: the one-variable case, for `Polynomial ℤ`.
-/

@[expose] public section

namespace MBA

open Finset MvPolynomial

/-- The set of positions of the one-bits of `u`. -/
def oneBits (u : ℕ) : Finset ℕ := u.bitIndices.toFinset

@[simp] theorem mem_oneBits {u j : ℕ} : j ∈ oneBits u ↔ u.testBit j = true := by
  simp [oneBits]

/-- A natural number is the sum of `2 ^ j` over its one-bits. -/
theorem sum_oneBits (u : ℕ) : ∑ j ∈ oneBits u, 2 ^ j = u :=
  sum_toFinset_bitIndices_two_pow u

/-- The one-bits of `∑ j ∈ S, 2 ^ j` are exactly `S`. -/
theorem oneBits_sum (S : Finset ℕ) : oneBits (∑ j ∈ S, 2 ^ j) = S :=
  toFinset_bitIndices_sum_two_pow S

/-- `x &&& y = 0` iff `x` and `y` have no one-bit in common. -/
theorem and_eq_zero_iff_disjoint_oneBits {x y : ℕ} :
    x &&& y = 0 ↔ Disjoint (oneBits x) (oneBits y) := by
  rw [Finset.disjoint_left]
  constructor
  · intro h j hx hy
    rw [mem_oneBits] at hx hy
    have hb : (x &&& y).testBit j = true := by rw [Nat.testBit_and, hx, hy]; rfl
    rw [h, Nat.zero_testBit] at hb
    exact Bool.false_ne_true hb
  · intro h
    apply Nat.eq_of_testBit_eq
    intro j
    rw [Nat.testBit_and, Nat.zero_testBit]
    by_contra hne
    have hboth : x.testBit j = true ∧ y.testBit j = true := by simpa using hne
    exact h (mem_oneBits.2 hboth.1) (mem_oneBits.2 hboth.2)

/-- A number all of whose one-bits are at positions `< n` is `< 2 ^ n`. -/
theorem lt_two_pow_of_oneBits {u n : ℕ} (h : ∀ j ∈ oneBits u, j < n) : u < 2 ^ n := by
  apply Nat.lt_pow_two_of_testBit
  intro j hj
  by_contra hne
  have hb : u.testBit j = true := by simpa using hne
  exact absurd (h j (mem_oneBits.2 hb)) (by omega)

variable {ι : Type*}

/-- A tuple of natural numbers is *carry-free* if its coordinates are pairwise AND-disjoint. -/
def CarryFree (x : ι → ℕ) : Prop := ∀ i j, i ≠ j → x i &&& x j = 0

section natPoint

variable [DecidableEq ι]

/-- The tuple of natural numbers with active positions `J` coloured by `c`. -/
def natPoint (J : Finset ℕ) (c : ℕ → ι) : ι → ℕ := fun i => ∑ j ∈ J with c j = i, 2 ^ j

theorem point_eq_natPoint (J : Finset ℕ) (c : ℕ → ι) :
    point J c = fun i => (natPoint J c i : ℤ) := by
  ext i
  simp [point, natPoint]

theorem oneBits_natPoint (J : Finset ℕ) (c : ℕ → ι) (i : ι) :
    oneBits (natPoint J c i) = {j ∈ J | c j = i} :=
  oneBits_sum _

theorem carryFree_natPoint (J : Finset ℕ) (c : ℕ → ι) : CarryFree (natPoint J c) := by
  intro i k hik
  rw [and_eq_zero_iff_disjoint_oneBits, oneBits_natPoint, oneBits_natPoint, Finset.disjoint_left]
  intro j hj hk
  exact hik ((mem_filter.mp hj).2.symm.trans (mem_filter.mp hk).2)

end natPoint

section Fintype

variable [Fintype ι]

/-- The active positions of a tuple: those where some coordinate has a one-bit. -/
def activeBits (x : ι → ℕ) : Finset ℕ := univ.biUnion fun i => oneBits (x i)

@[simp] theorem mem_activeBits {x : ι → ℕ} {j : ℕ} :
    j ∈ activeBits x ↔ ∃ i, (x i).testBit j = true := by
  simp [activeBits]

/-- A tuple is *light* (for degree `d` and width `n`) if it has at most `d` active positions
and their sum is less than `n`. -/
def IsLight (d n : ℕ) (x : ι → ℕ) : Prop :=
  (activeBits x).card ≤ d ∧ ∑ j ∈ activeBits x, j < n

/-- Light tuples are `n`-bit tuples. -/
theorem IsLight.lt_two_pow {d n : ℕ} {x : ι → ℕ} (hx : IsLight d n x) (i : ι) :
    x i < 2 ^ n := by
  apply lt_two_pow_of_oneBits
  intro j hj
  have hmem : j ∈ activeBits x := mem_biUnion.2 ⟨i, mem_univ i, hj⟩
  exact lt_of_le_of_lt (single_le_sum (f := fun j => j) (fun _ _ => Nat.zero_le _) hmem) hx.2

variable [DecidableEq ι]

theorem activeBits_natPoint (J : Finset ℕ) (c : ℕ → ι) : activeBits (natPoint J c) = J := by
  ext j
  simp [activeBits, oneBits_natPoint]

/-- Every carry-free tuple is a `natPoint`: colour each active position by the coordinate that
has a one-bit there. -/
theorem exists_coloring [Nonempty ι] {x : ι → ℕ} (hx : CarryFree x) :
    ∃ c : ℕ → ι, natPoint (activeBits x) c = x := by
  classical
  let c : ℕ → ι := fun j =>
    if h : ∃ i, j ∈ oneBits (x i) then h.choose else Classical.arbitrary ι
  refine ⟨c, funext fun i => ?_⟩
  have hfilter : {j ∈ activeBits x | c j = i} = oneBits (x i) := by
    ext j
    simp only [mem_filter, activeBits, mem_biUnion, mem_univ, true_and]
    constructor
    · rintro ⟨hex, hc⟩
      have hcj : c j = hex.choose := by simp only [c, hex, ↓reduceDIte]
      rw [← hc, hcj]
      exact hex.choose_spec
    · intro hj
      have hex : ∃ i, j ∈ oneBits (x i) := ⟨i, hj⟩
      refine ⟨hex, ?_⟩
      have hcj : c j = hex.choose := by simp only [c, hex, ↓reduceDIte]
      by_contra hne
      have hd := hx (c j) i hne
      rw [and_eq_zero_iff_disjoint_oneBits, Finset.disjoint_left] at hd
      exact hd (hcj ▸ hex.choose_spec) hj
  rw [natPoint, hfilter, sum_oneBits]

/-- **Theorem B (light test set), for tuples of natural numbers.** Let `P` be an integer
polynomial of total degree `≤ d` in the variables `ι`.  If `2 ^ n` divides `P x` for every
light carry-free tuple `x` of natural numbers, then `2 ^ n` divides `P x` for every carry-free
tuple `x` of natural numbers. -/
theorem light_test_set_nat (P : MvPolynomial ι ℤ) (d n : ℕ) (hP : P.totalDegree ≤ d)
    (h : ∀ x : ι → ℕ, CarryFree x → IsLight d n x → (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P)
    (x : ι → ℕ) (hx : CarryFree x) : (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P := by
  rcases isEmpty_or_nonempty ι with hι | hι
  · rcases Nat.eq_zero_or_pos n with rfl | hn
    · simp
    · exact h x hx ⟨by simp [activeBits], by simpa [activeBits] using hn⟩
  · obtain ⟨c, hc⟩ := exists_coloring hx
    have key := light_test_set_of_coloring P d n hP c (fun J hJ hw => by
      rw [point_eq_natPoint]
      exact h _ (carryFree_natPoint J c)
        ⟨by rwa [activeBits_natPoint], by rwa [activeBits_natPoint]⟩) (activeBits x)
    rwa [point_eq_natPoint, hc] at key

/-- **Theorem B as an equivalence.** For an integer polynomial `P` of total degree `≤ d`:
`P ≡ 0 (mod 2 ^ n)` on all carry-free `n`-bit inputs iff `P ≡ 0 (mod 2 ^ n)` on the light
carry-free inputs. -/
theorem light_test_set_iff (P : MvPolynomial ι ℤ) (d n : ℕ) (hP : P.totalDegree ≤ d) :
    (∀ x : ι → ℕ, CarryFree x → (∀ i, x i < 2 ^ n) →
        (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P) ↔
    (∀ x : ι → ℕ, CarryFree x → IsLight d n x → (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P) :=
  ⟨fun h x hx hl => h x hx hl.lt_two_pow,
    fun h x hx _ => light_test_set_nat P d n hP h x hx⟩

end Fintype

/-- **Theorem B in one variable.** Let `p` be an integer polynomial of degree `≤ d`.  If
`2 ^ n` divides `p m` for every natural number `m` with at most `d` one-bits whose positions
sum to less than `n`, then `2 ^ n` divides `p m` for every natural number `m`. -/
theorem light_test_set_polynomial (p : Polynomial ℤ) (d n : ℕ) (hp : p.natDegree ≤ d)
    (h : ∀ m : ℕ, (oneBits m).card ≤ d → ∑ j ∈ oneBits m, j < n → (2 : ℤ) ^ n ∣ p.eval (m : ℤ))
    (m : ℕ) : (2 : ℤ) ^ n ∣ p.eval (m : ℤ) := by
  let P : MvPolynomial Unit ℤ := ∑ k ∈ range (p.natDegree + 1), C (p.coeff k) * X () ^ k
  have hPe : ∀ x : Unit → ℤ, eval x P = p.eval (x ()) := by
    intro x
    simp [P, Polynomial.eval_eq_sum_range]
  have hPd : P.totalDegree ≤ d := by
    apply totalDegree_finsetSum_le
    intro k hk
    have hk' := mem_range.mp hk
    calc (C (p.coeff k) * X () ^ k : MvPolynomial Unit ℤ).totalDegree
        ≤ (C (p.coeff k) : MvPolynomial Unit ℤ).totalDegree
          + (X () ^ k : MvPolynomial Unit ℤ).totalDegree := totalDegree_mul _ _
      _ = k := by rw [totalDegree_C, totalDegree_X_pow, zero_add]
      _ ≤ d := by omega
  have hab : ∀ x : Unit → ℕ, activeBits x = oneBits (x ()) := by
    intro x
    simp [activeBits]
  have key := light_test_set_nat P d n hPd (fun x _ hl => by
    rw [hPe]
    have hl' := hl
    rw [IsLight, hab] at hl'
    exact h (x ()) hl'.1 hl'.2) (fun _ => m) (fun i j hij => absurd (Subsingleton.elim i j) hij)
  rwa [hPe] at key

end MBA
