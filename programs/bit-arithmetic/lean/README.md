# programs/bit-arithmetic/lean

A Lean 4 / Mathlib formalisation of the core results of `../NOTES.md` about polynomial
mixed Boolean-arithmetic (MBA) identities: sections 2 (Theorem A), 3 (the distinct-valuations
lemma) and 4 (Theorem B, the light test set).

* Toolchain `leanprover/lean4:v4.37.1`, Mathlib `v4.37.1`
  (rev `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, the same pins as `~/workspace/kraft`).
* Build: `lake build` (about 20 s from scratch; Mathlib itself is not rebuilt).
* No `sorry`, no new axioms. `#print axioms` on every main theorem gives only
  `propext, Classical.choice, Quot.sound`.

| file | content |
|---|---|
| `LeanMba/DistinctValuations.lean` | L1: distinct 2-adic valuations and the product corollaries |
| `LeanMba/LightTestSet.lean` | L2: Theorem B for points given by (bit positions, colouring); the whole proof |
| `LeanMba/CarryFree.lean` | L2 restated for tuples of pairwise AND-disjoint naturals; the one-variable case |
| `LeanMba/WidthGeneric.lean` | L3: Theorem A |
| `LeanMba/Examples.lean` | concrete uses of the theorems (sanity checks) |

Everything lives in the namespace `MBA`.

## What the statements are about

The informal notes reduce a polynomial MBA expression in `k` word variables to an integer
polynomial `P` in `r = 2^k - 1` "free minterms" `t_1, …, t_r`, whose values range over all
tuples of **pairwise AND-disjoint** numbers (NOTES section 1). That reduction (bitwise
expression to minterm polynomial) is *not* formalised. The Lean theorems start after it: they
are statements about a polynomial `P : MvPolynomial ι ℤ` evaluated at tuples `x : ι → ℕ` with

```lean
def CarryFree (x : ι → ℕ) : Prop := ∀ i j, i ≠ j → x i &&& x j = 0
```

Take `ι := Fin r` for the notes' setting; the theorems hold for any index type with the
stated instances.

## L1. Distinct valuations (NOTES section 3, the Lemma) — fully proved

```lean
theorem padicValNat_two_ne_of_and_eq_zero {x y : ℕ} (hx : x ≠ 0) (hy : y ≠ 0)
    (h : x &&& y = 0) : padicValNat 2 x ≠ padicValNat 2 y

theorem two_pow_dvd_prod_of_pairwise_and_eq_zero {ι : Type*} (s : Finset ι) (f : ι → ℕ)
    (h : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → f i &&& f j = 0) :
    2 ^ (s.card * (s.card - 1) / 2) ∣ ∏ i ∈ s, f i

theorem two_pow_dvd_prod_fin {k : ℕ} (f : Fin k → ℕ)
    (h : ∀ i j, i ≠ j → f i &&& f j = 0) : 2 ^ (k * (k - 1) / 2) ∣ ∏ i, f i

theorem dvd_prod_five (f : Fin 5 → ℕ) (h : ∀ i j, i ≠ j → f i &&& f j = 0) :
    256 ∣ ∏ i, f i

theorem mul_five_mod_256 (a b c d e : ℕ)
    (hab : a &&& b = 0) (hac : a &&& c = 0) (had : a &&& d = 0) (hae : a &&& e = 0)
    (hbc : b &&& c = 0) (hbd : b &&& d = 0) (hbe : b &&& e = 0)
    (hcd : c &&& d = 0) (hce : c &&& e = 0) (hde : d &&& e = 0) :
    a * b * c * d * e % 256 = 0
```

Correspondence. The first is "pairwise disjoint nonzero numbers have distinct 2-adic
valuations". The second is "a product of `k` pairwise disjoint numbers is divisible by
`2^{k(k-1)/2}`"; no nonzero hypothesis is needed (a zero factor makes it trivial). Also proved,
same shape as `dvd_prod_five`: `dvd_prod_four` (`64 ∣`, the "four minterms vanish on 6-bit
words" row of the table), `dvd_prod_nine` (`2 ^ 32 ∣`), `dvd_prod_twelve` (`2 ^ 64 ∣`).

In this Mathlib the `padicValNat` lemma names are being migrated to `multiplicity`
(`Nat.padicValNat_def : padicValNat p n = multiplicity p n`), so the same statement is also
given as `multiplicity_two_ne_of_and_eq_zero`.

Not done from that Lemma: the exact formula `v_2(e_k) = v_(1) + … + v_(k)` for elementary
symmetric polynomials.

## L2. Theorem B, the light test set (NOTES section 4) — fully proved

### Readable form (`LeanMba/CarryFree.lean`)

Definitions used:

```lean
def oneBits (u : ℕ) : Finset ℕ := u.bitIndices.toFinset
-- with  mem_oneBits : j ∈ oneBits u ↔ u.testBit j = true

def activeBits (x : ι → ℕ) : Finset ℕ := univ.biUnion fun i => oneBits (x i)
-- with  mem_activeBits : j ∈ activeBits x ↔ ∃ i, (x i).testBit j = true

def IsLight (d n : ℕ) (x : ι → ℕ) : Prop :=
  (activeBits x).card ≤ d ∧ ∑ j ∈ activeBits x, j < n
```

Statements (`[Fintype ι] [DecidableEq ι]`):

```lean
theorem light_test_set_nat (P : MvPolynomial ι ℤ) (d n : ℕ) (hP : P.totalDegree ≤ d)
    (h : ∀ x : ι → ℕ, CarryFree x → IsLight d n x → (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P)
    (x : ι → ℕ) (hx : CarryFree x) : (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P

theorem light_test_set_iff (P : MvPolynomial ι ℤ) (d n : ℕ) (hP : P.totalDegree ≤ d) :
    (∀ x : ι → ℕ, CarryFree x → (∀ i, x i < 2 ^ n) →
        (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P) ↔
    (∀ x : ι → ℕ, CarryFree x → IsLight d n x → (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P)

theorem IsLight.lt_two_pow {d n : ℕ} {x : ι → ℕ} (hx : IsLight d n x) (i : ι) :
    x i < 2 ^ n
```

Correspondence. `activeBits x` is the notes' active set `J` (positions where some free minterm
has a one-bit), `∑ j ∈ activeBits x, j` is its weight `wt(J)`, bit positions counted from 0.
`light_test_set_iff` is Theorem B word for word: `P ≡ 0 (mod 2^n)` on all `n`-bit inputs iff on
the light inputs (`|J| ≤ d`, `wt(J) < n`). `light_test_set_nat` is the nontrivial direction and
is slightly stronger than the notes: from the light inputs it concludes divisibility at carry-free
tuples of naturals of *any* size, not only `n`-bit ones. `IsLight.lt_two_pow` is the remark that
light inputs are `n`-bit inputs, which gives the easy direction. Only `P.totalDegree ≤ d` is
assumed, not degree exactly `d`.

### One variable (`r = 1`)

```lean
theorem light_test_set_polynomial (p : Polynomial ℤ) (d n : ℕ) (hp : p.natDegree ≤ d)
    (h : ∀ m : ℕ, (oneBits m).card ≤ d → ∑ j ∈ oneBits m, j < n → (2 : ℤ) ^ n ∣ p.eval (m : ℤ))
    (m : ℕ) : (2 : ℤ) ^ n ∣ p.eval (m : ℤ)
```

An integer polynomial of degree `≤ d` is `0 mod 2^n` on all naturals as soon as it is on the
naturals with at most `d` one-bits whose positions sum to less than `n`. Derived from
`light_test_set_nat` with `ι := Unit`. `Examples.lean` uses it to prove
`8 ∣ m (m+1) (m+2) (m+3)` from the six light points `0..5` (`d = 4`, `n = 3`).

### Core form and proof (`LeanMba/LightTestSet.lean`)

The proof is carried out for points given by a finite set `J` of bit positions and a colouring
`c : ℕ → ι` of positions by variables (`[DecidableEq ι]`, no finiteness needed):

```lean
def point (J : Finset ℕ) (c : ℕ → ι) : ι → ℤ := fun i => ∑ j ∈ J with c j = i, 2 ^ j

theorem light_test_set (P : MvPolynomial ι ℤ) (d n : ℕ) (hP : P.totalDegree ≤ d)
    (h : ∀ (J : Finset ℕ) (c : ℕ → ι), J.card ≤ d → ∑ j ∈ J, j < n →
      (2 : ℤ) ^ n ∣ eval (point J c) P)
    (J : Finset ℕ) (c : ℕ → ι) : (2 : ℤ) ^ n ∣ eval (point J c) P

theorem light_test_set_of_coloring (P : MvPolynomial ι ℤ) (d n : ℕ) (hP : P.totalDegree ≤ d)
    (c : ℕ → ι)
    (h : ∀ J : Finset ℕ, J.card ≤ d → ∑ j ∈ J, j < n → (2 : ℤ) ^ n ∣ eval (point J c) P)
    (J : Finset ℕ) : (2 : ℤ) ^ n ∣ eval (point J c) P
```

The second is sharper: the colouring is fixed, so to test one input you only need its own
light sub-inputs (those obtained by clearing bits). The translation to carry-free tuples is
`exists_coloring` (every carry-free tuple is `natPoint (activeBits x) c` for some `c`) together
with `carryFree_natPoint` and `activeBits_natPoint` (every such point is carry-free with active
set `J`).

Proof route (finite differences, not the notes' count of surjective slot assignments):

```lean
def altSum (F : (ι → ℤ) → ℤ) (c : ℕ → ι) (J : Finset ℕ) (x : ι → ℤ) : ℤ :=
  ∑ K ∈ J.powerset, (-1) ^ (J.card + K.card) * F (x + point K c)

theorem altSum_insert (F : (ι → ℤ) → ℤ) (c : ℕ → ι) {J : Finset ℕ} {j : ℕ} (hj : j ∉ J)
    (x : ι → ℤ) :
    altSum F c (insert j J) x =
      altSum F c J (x + Pi.single (c j) (2 ^ j)) - altSum F c J x

theorem exists_diffQuot (P : MvPolynomial ι ℤ) (i : ι) (a : ℤ) (d : ℕ)
    (hP : P.totalDegree ≤ d + 1) :
    ∃ Q : MvPolynomial ι ℤ, Q.totalDegree ≤ d ∧
      ∀ x : ι → ℤ, eval (x + Pi.single i a) P = eval x P + a * eval x Q

theorem altSum_eval (c : ℕ → ι) (J : Finset ℕ) :
    ∀ (d : ℕ) (P : MvPolynomial ι ℤ) (x : ι → ℤ), P.totalDegree ≤ d →
      (2 : ℤ) ^ (∑ j ∈ J, j) ∣ altSum (fun y => eval y P) c J x ∧
      (d < J.card → altSum (fun y => eval y P) c J x = 0)
```

`altSum (eval · P) c J 0` is the notes' `g(κ)`. `altSum_eval` is the two facts the notes use:
`g(κ) = 0` when `|J| > d`, and `2^{wt(J)} ∣ g(κ)`. The final step is a strong induction on `J`:
`P(point J c)` equals `g(J)` minus a signed sum of `P` at proper sub-points, so the Möbius
inversion formula `P(κ) = Σ g(κ')` is not needed.

## L3. Theorem A, width-generic identities are trivial (NOTES section 2) — fully proved

```lean
theorem eq_zero_of_eval_carryFree [Countable ι] (P : MvPolynomial ι ℤ)
    (h : ∀ x : ι → ℕ, CarryFree x → eval (fun i => (x i : ℤ)) P = 0) : P = 0

theorem eq_zero_iff_forall_width [Finite ι] (P : MvPolynomial ι ℤ) :
    P = 0 ↔ ∀ n : ℕ, ∀ x : ι → ℕ, CarryFree x → (∀ i, x i < 2 ^ n) →
      (2 : ℤ) ^ n ∣ eval (fun i => (x i : ℤ)) P
```

Correspondence. The second is Theorem A as stated ("vanishes for every bit width iff it is the
zero polynomial in the free minterms"); the first is the step "vanishing on `D_r ∩ ℕ^r` forces
`P = 0`". The proof differs from the notes: instead of induction on the number of variables it
observes that the carry-free set contains a product of infinite sets (variable `i` ranges over
`2 ^ Nat.pair (f i) m`, `m : ℕ`, with `f` an injective numbering of the variables) and applies
Mathlib's `MvPolynomial.funext_set`.

## Not done

* The dictionary of NOTES section 1: turning an MBA expression over word variables into a
  polynomial in the free minterms (including the elimination `m_0 = -1 - Σ m_c`). All theorems
  here are about the resulting polynomial on carry-free tuples.
* The exact valuation of elementary symmetric polynomials (second half of the Lemma in
  section 3) and the integrality remarks (`e_2/2`, `e_3/8`, …).
* The integrality-test variant of Theorem B (rational `P` with 2-power denominators).
* Theorem B′ (width-independent test set), Theorem C (permutation criterion), section 5.

## Remarks on the informal proofs

Nothing in sections 2, 3 (Lemma) and 4 (Theorem B) turned out to be false. Points where the
formal statement is more precise than the text:

* Theorem B holds with "degree `≤ d`"; the conclusion holds at all carry-free naturals, not
  just `n`-bit ones; and the hypothesis is only needed along one colouring at a time
  (`light_test_set_of_coloring`).
* "Light inputs are `n`-bit inputs" is used silently in the "iff"; it is `IsLight.lt_two_pow`.
* The degenerate cases are fine: with no variables or `n = 0` the statement is trivial, and the
  product corollary of L1 needs no nonzero hypothesis.
* The light set is not minimal. For one variable, `d = 4`, `n = 3` it is `{0, …, 5}` (bit sets
  `∅, {0}, {1}, {0,1}, {2}, {0,2}`), one point more than the classical `{0, …, d}`; here the
  bound `|J| ≤ d` plays no role and only `wt(J) < n` cuts.
