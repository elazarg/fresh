# Carry-free polynomial calculus: an exact theory of polynomial MBA identities

Field: the algebra of *mixed Boolean-arithmetic* (MBA) expressions — polynomials over `Z/2^n`
whose atoms are bitwise combinations of the variables, e.g. `(x&y)*(x|y) + (x&~y)*(~x&y)`.
Used in obfuscation, bit-vector reasoning, compiler peepholes. The linear case has a complete
theory (truth-table criterion, Zhou–Main–Gu–Johnson 2007). The polynomial case is handled in the
literature by heuristics/rewriting (MBA-Blast, GAMBA, ProMBA, …) and null polynomials are
understood only for pure arithmetic (Kempner/Singmaster; Gàmez-Montolio et al. 2024).

Status legend: **[proved]** proof given here · **[verified]** exhaustively machine-checked on
small parameters · **[data]** computed, no proof · **[lit?]** I searched and did not find it,
which is weak evidence of novelty, not a claim.

**Machine-checked (Lean 4 + Mathlib, `lean/`, no `sorry`, standard axioms only):** the
distinct-valuations lemma and its `2^{k(k−1)/2}` corollary (§3), Theorem A (§2) and Theorem B
(§4, `MBA.light_test_set_iff`). The theorems start from a polynomial on carry-free tuples; the
translation from expressions to that polynomial (§1), Theorem B′ and Theorem C are not formalised.
`lean/README.md` lists the exact statements.

Everything below is reproducible: `python tests/test_mbatool.py` (0.5 s), `python lib/universal.py` (0.5 s)
and the scripts named inline. Revised 2026-11-25 after Codex's review (see §4c and the end).

---

## 1. The dictionary (what the problem reduces to)

Take `k` variables. At each bit position `j` the `k` bits form a pattern `c ∈ {0,1}^k`; call it the
*colour* of position `j`. So an input is a colouring of the positions by `M = 2^k` colours, and the
*minterm* `m_c` is the number whose 1-bits are the positions of colour `c`.

* The `m_c` are pairwise AND-disjoint and `Σ_c m_c = −1` (all ones).
* Every bitwise expression is the sum of the minterms in its truth table. Hence a polynomial MBA
  expression **is** a polynomial `P(m_c)`; eliminating `m_0 = −1 − Σ_{c≠0} m_c` leaves a polynomial
  in `r = M−1` free variables `t_1..t_r` which range over **all tuples of pairwise disjoint numbers**.

So polynomial MBA = *polynomial functions on the carry-free set*

    D_r = { (t_1,…,t_r) ∈ Z_2^r : t_i & t_j = 0 for i ≠ j }          (Z_2 = 2-adic integers)

`D_2` is the 2-adic Sierpiński gasket (`a&b = 0 ⇔ C(a+b,a)` odd, Kummer). The theory is symmetric
under **all** `M!` permutations of colours, not just the `2^k·|GL_k(F_2)|` affine ones — a
symmetry invisible in the `x,y` syntax (for `k=3`: 40320 vs 1344).

Reduction to a known framework: fixed-width nullity is membership in `2^n·Int(D_r)`, where
`Int(D_r) = {P ∈ Q[t] : P(D_r) ⊆ Z_2}` is a ring of *integer-valued polynomials on a subset*
(Cahen–Chabert; Bhargava for one variable; Evrard for several). That framework is known; this
particular ring, and its use for MBA, I did not find **[lit?]**. For `r = 1` it is the classical
`Int(Z)` localised at 2 (odd denominators are allowed here), with basis `C(x,k)`.

## 2. Width-generic identities are trivial  **[proved]**

**Theorem A.** A polynomial MBA expression with integer coefficients vanishes for every bit
width iff, written in the free minterms, it is the zero polynomial.

*Proof.* Vanishing mod `2^n` for all `n` on natural-number inputs means `P = 0` on
`D_r ∩ N^r`. Fix disjoint `t_1..t_{r−1} < 2^N`; `t_r` may be any multiple of `2^N`, an infinite
set, so `P(t_1..t_{r−1}, ·) ≡ 0`; induct on `r`. ∎

So "expand in minterms, compare coefficients" is a **complete canonical form** for
width-independent polynomial MBA — e.g. `x*y = (x&y)*(x|y) + (x&~y)*(~x&y)` is
`(p+q)(p+r) = p(p+q+r) + qr`. The interesting mathematics is entirely in the fixed-width case.
(MBA-Blast-style normalisation is sound; Theorem A says it is also complete, once the basis is
the full set of minterms. I expect this is folklore.)

## 3. Fixed width: the ring is strictly bigger than binomials

**Lemma (distinct valuations) [proved].** Pairwise disjoint nonzero numbers have distinct 2-adic
valuations. Hence a product of `k` pairwise disjoint numbers is divisible by `2^{k(k−1)/2}`, and
for any elementary symmetric polynomial of *all* the minterms,
`v_2(e_k) = v_(1)+…+v_(k)` exactly (the sum of the `k` smallest valuations).

Consequences, none of which follow from ring axioms + linear MBA identities + classical null
polynomials:

| statement | check |
|---|---|
| `a&b = 0 ⇒ ab` even | – |
| product of any 4 pairwise disjoint bitwise terms `≡ 0 mod 64` — so `(x&y)(x&~y)(~x&y)(~x&~y)` is a null polynomial on ≤6-bit words | **[verified]** |
| any 5 pairwise disjoint bytes multiply to `0 mod 2^8`; any 9 disjoint 32-bit words to `0 mod 2^32`; any 12 disjoint 64-bit words to `0 mod 2^64` (`C(12,2)=66`) | **[proved]** |
| three complete minterms: `e_2/2`, `e_3/8` and `e_3(e_2+2)/64` are integer valued | **[verified]** |

The last one shows the structure is recursive: `u = e_2/2` is odd iff the second-lowest
valuation is 1, `w = e_3/8` is odd iff the lowest three positions are rainbow, and
"`w` odd ⇒ `u` odd" is itself a new disjointness-type relation between *derived* quantities.

**Index data.** Let `Int_d` = polynomials of degree ≤ d in `Int(D_2)`. The 2-adic index of
`Z[C(a,i)C(b,j)]_d` in the degree-`d` graded piece is **[certified: d ≤ 8 by `lib/universal.py`, d ≤ 16 by Codex's independent digit-closure
certificate, see §4c]**:

    d      : 0 1 2 3 4 5  6  7  8  9 10 11 12 13 14 15 16
    extra  : 0 0 1 2 5 7 11 15 21 26 32 40 50 58 67 75 87

(continued to `d = 32`, certified, in `structure/NOTES.md`: 98, 111, 128, 145, 161, 176, 189, 207,
224, 242, 259, 281, 300, 323, 345, 370. No formula found.)

(i.e. beyond the classical `v_2(i!j!)`). Leading-form lattices, with `ℓ_0+ℓ_1+ℓ_2 = 0` the three
minterm directions — an `A_2` arrangement:

    A_2 = ½·Sym²          A_3 = ½·Sym³ + Z·e_3/8          A_4 = ⅛·Sym⁴
    A_5 = ⅛·Sym⁵ + (1/16)·e_3·Sym² + Z·e_2e_3/64

(containments proved from the table above; equality because the indices match the computed
upper bound). I tested two natural generation conjectures and **both fail at degree 5 within the
degree filtration** (`experiments/algtest.py`, `experiments/algtest2.py`): products of valuation-normalised binomials
`C(E,i)` of bitwise expressions `E`, *of total degree ≤ 5*, span only 20 of the 21 dimensions.
The missing element is the `e_2e_3/64` chain relation. This does not exclude that it is a
combination of higher-degree products whose top terms cancel, so "not generated as an algebra"
is not established (correction due to Codex).

**Degree of bit-level functions [data].** Mod 2, `Int(D_2)/2 = ` all locally constant
`F_2`-valued functions. Increase, per degree, of the `F_2`-dimension of the space of functions of
the lowest `N` positions that have a representative of that degree:

    N=1: 1 2
    N=2: 1 2 3 3
    N=3: 1 2 3 4 5 5 4 3
    N=4: 1 2 3 4 5 6 7 8 9 9 8 6 4 3 3 3
    N=5: 1 2 … 16 17 17 15 12 9 6 4 3 3 3 3 3 3 3 3 3

Rows `N ≤ 4` are recomputed on a certified lattice by `experiments/levels_certified.py 15 5`; row `N = 5` is
now certified too (`structure/levels.py`), and row `N = 6` begins `1, 2, …, 30, 29, 27, 26`.

Two regularities I had read off the first rows are **wrong or cannot persist**: row 6 does not
climb to `2^{N−1}+1 = 33`, and the "last `3^{N−3}` entries are 3" pattern, though it holds for
`N = 5`, cannot hold for all `N` (see `structure/NOTES.md` §3–§4).

Every function of `N` positions has degree ≤ `2^N − 1` (carry-free Lucas basis, §5) versus
`2(2^N−1)` naively; and symmetric functions drop much further (the rainbow indicator on 3
positions is `e_3/8`, degree 3 instead of 7). The count per degree is not multiplicative over
positions, so no "digit-by-digit" regular basis exists — unlike `Int(Z_2)`.

## 4. The usable tool: an exact small test set  **[proved, verified]**

Describe an input by its *active set* `J` = positions where not all variables are 0 (any fixed
colour can play the role of background), with weight `wt(J) = Σ_{j∈J} j`.

**Theorem B (light test set).** Let `P` be a polynomial MBA expression of degree `d` (as a
polynomial in the minterms), integer coefficients. Then `P ≡ 0 (mod 2^n)` on all `n`-bit inputs
iff it does so on the *light* inputs: those with `|J| ≤ d` and `wt(J) < n`.

*Proof.* Inputs correspond to partial colourings `κ : J → {1..r}`, ordered by restriction.
Put `g(κ) = Σ_{κ'⊆κ} (−1)^{|κ|−|κ'|} P(κ')`, so `P(κ) = Σ_{κ'⊆κ} g(κ')`. For a monomial,
`t_c(κ)^{e} = Σ_φ 2^{Σ_i φ(i)}` over maps `φ` from `e` slots to positions of colour `c`; grouping
the terms of `Π_c t_c^{e_c}` by the set of positions hit shows `g(κ)` is the sum over the
*surjective* slot assignments onto `J`. So `g(κ) = 0` if `|J| > d`, and every term is divisible by
`2^{wt(J)}`. If `P ≡ 0` on light inputs then `g ≡ 0` on light `κ` (restrictions of light are
light) and `g ≡ 0 mod 2^n` on all others; sum up. ∎

* Size of the test set is polynomial in `n` for fixed `d`: for `n = 64` the number of light
  position sets of size 0..6 is `1, 64, 1024, 7106, 26385, 57918, 78701` (times `r^{|J|}`
  colourings). Exhaustive checking would need `2^{64k}` inputs.
* `test_light_theorem_complete` checks the stronger linear-algebra statement (every point
  evaluation is a `Z/2^n`-combination of light evaluations) for `(r,n,d)` up to `(7,3,2)`,
  `(2,5,3)`, `(1,5,6)`.
* With `r = 1` this is a statement about ordinary polynomials mod `2^n`: test on numbers with at
  most `d` one-bits whose positions sum to `< n`. (The classical test set is `{0..d}`.)
  For one variable and a *fixed* width the true minimum is smaller still (Codex): `0, 1, …, r−1`
  with `r = min(d+1, least j with 2^n | j!)`, by Newton's forward-difference expansion; e.g. four
  points for degree 4 at width 3, against six light inputs.
* The same computation gives an integrality test: `P ∈ Q[t]` with denominators dividing `2^w` is
  integer valued on `D_r` iff `g(κ) ∈ Z` for `|κ| ≤ deg P`, `wt(κ) < w`.

`lib/mbatool.py` implements both decision procedures:

    equivalent("x*y", "(x&y)*(x|y) + (x&~y)*(~x&y)", ["x","y"])        # all widths  -> True
    equivalent("(x&y)*(x&~y)*(~x&y)*(~x&~y)", "0", ["x","y"], n=6)     # 6-bit only -> True

## 4c. A width-independent minimal test set  **[proved; points certified by machine]**

Theorem B's test set grows with `n`. There is one that does not.

**Theorem B′.** For `r` free minterms and degree `d` let `N = C(r+d, d)`. There are `N` disjoint
tuples `P` such that for *every* width `n`, a polynomial of degree ≤ `d` vanishes mod `2^n` on all
`n`-bit inputs iff it vanishes mod `2^n` on `P` (reduced mod `2^n`). No smaller set works for all
widths. Equivalently: the values at `P` mod `2^n` are a complete invariant of the function a
degree-≤`d` polynomial MBA computes on `n`-bit words.

*Prior art (second review by Codex).* The statement itself is a specialisation of Evrard's
theory of valuation orderings in several variables (2012, Corollary 17; see also Prasad,
Rajkumar and Reddy, arXiv:1803.05780, §3): once the domain is fixed, the first `C(r+d,d)`
points of a valuation ordering test integer-valuedness. Exact verification of word-level
polynomials by evaluating a prescribed set of words also has a hardware-verification precedent
(Shekhar et al.), on products of residue domains. So B′ is **not a new theorem**. What I
could not find elsewhere is the choice of domain — keep the minterms and use that they are
carry-free — and the explicit, certified, width-independent point sets and index table that
come out of it. GAMBA §3 names the dependence between bitwise atoms as the obstacle.

*Existence and optimality (Codex's review).* Among `N`-point subsets of `D_r` with nonzero
Vandermonde-type determinant (monomials of degree ≤ d), take one of minimal 2-adic valuation;
by Cramer every other evaluation is a `Z_(2)`-combination of these. With fewer points a nonzero
integer polynomial vanishes on them and Theorem A gives a width where it is not null. This is
the several-variable analogue of Bhargava's `p`-orderings (Evrard).

*Making it explicit and certified (`lib/universal.py`).* Saturate the binomial lattice on the
sample `Light(d, W)` (active set `J` with `|J| ≤ d`, `wt(J) < W`), obtaining a triangular basis
`b_k = (C-monomial_k + lower)/2^{e_k}`. Let `2^{D_k}` be the true denominator of `b_k` in the
binomial basis; it can exceed `2^{e_k}` because `b_k` is assembled from earlier, already divided,
elements (Codex caught that my first stopping rule used `e_k` and was therefore unjustified;
the code now tracks `D_k`, and the points did not change). If `W ≥ max D_k + v_2(d!)`, then for each `k` there is
some `w ≤ W` for which `2^w b_k` has
2-integral coefficients and is null mod `2^w` on the light inputs of width `w`, so by Theorem B
it is null on all inputs: the `b_k` are a basis of `Int_d(D_r)` **exactly**, not just on the
sample. The pivot rows of the saturation are then `N` points on which the basis is unitriangular
mod 2, which is the required property. The whole computation takes well under a second:

    r=3 (two variables):   d=2: 10 points   d=3: 20   d=4: 35   d=5: 56      entries ≤ 9
    r=7 (three variables): d=2: 36 points   d=3: 120                         entries ≤ 4
    r=2, d=3:  (0,0) (1,0) (0,1) (2,0) (1,2) (0,2) (3,0) (2,1) (1,4) (0,3)

So equivalence of two degree-4 two-variable polynomial MBAs at *any* width — 8, 64 or 4096 bits —
is decided by 35 evaluations on inputs below 16. For `r = 1` the points are `0..d`, the classical
test set. `test_universal_points_complete` checks, for small widths, that every point evaluation
is a combination of these. The points are found by computation; the obvious closed form
("write the exponents one above the other", `experiments/minimal_tests.py`) is universal only for `d ≤ 2`:
at `d = 3` the tenth point must put the two colours at positions 0 and 2, not 0 and 1, to see
the rainbow function `e_3/8`.

**Is there a rule for the points?** A dedicated study (`structure/NOTES.md`) found no closed
form and excluded three natural kinds: digit-additive weights **[proved]**, a self-similar
Bhargava-style merge ordering **[certified, exhaustive: dies at degree 5]**, and the grid
"(i, j-th number disjoint from i)" under any ordering **[certified]**. What does exist is a
recursive description: mod 2, `Int_d` is a module over three "prepend a digit" operators,
universality is a rank condition over `F_2`, and a canonical nested (lex-greedy) universal
family is defined by a three-way recursion on subspaces **[proved]** — an algorithm, not a
formula. The ring needs new generators in ever higher degrees, which makes a formula unlikely.

A second, independent certificate is Codex's `structure/mba_digit_certificate.py`:
it checks that the row lattice of the candidate points is closed under appending each binary
digit, which needs no bound on denominators. It confirms the same point sets (three free
minterms to degree 5, seven to degree 3) and the index table for two free minterms to degree 16.

`mbatool.null_mod_universal(p, n)` and `mbatool.fingerprint(p, n, nv, d)` use these points.

## 4b. Permutation criterion (generalised Rivest)  **[proved, verified]**

**Theorem C.** Let `P` be an integer polynomial in the free minterms of `k` variables and fix a
variable `v`. Write `c'` for colour `c` with its `v`-bit flipped, `e_c` for the unit vector of
colour `c` (`e_0 = 0`), `∂_c = ∂/∂t_c` (`∂_0 = 0`). The map `x_v ↦ P` is a bijection of `Z/2^n` for
every value of the other variables and every `n ≥ 2` (equivalently: for `n = 2`) iff

    (i)  P(e_c') − P(e_c)            is odd for every colour c,
    (ii) ((∂_c' − ∂_c) P)(e_c0)      is odd for all colours c0, c.

*Proof.* A polynomial MBA map is a T-function, so it is bijective at every width iff flipping
bit `i` of `x_v` flips bit `i` of the output, for every `i` and every input (Klimov–Shamir).
Flipping bit `i` moves position `i` from colour `c` to `c'`, i.e. `t ↦ t + 2^i(e_c' − e_c)`.
For `i ≥ 1` Taylor gives a change `≡ 2^i (∂_c' − ∂_c)P(t) mod 2^{i+1}`, and the parity of an
integer polynomial at `t` depends only on `t mod 2 = e_c0`, `c0` the colour of position 0.
For `i = 0` the change mod 2 is `P(e_c') − P(e_c)`. ∎

`M/2 + M²/2` parity checks on the coefficients, independent of `n`. For `k = 1` it is exactly
Rivest's criterion (`a_1` odd, `a_2+a_4+…` even, `a_3+a_5+…` even). `experiments/permutation.py` checks it
against brute force on 3000 random two-variable cases for `n = 2,3,4`. This is a corollary of
known T-function theory plus the §1 dictionary, not a new idea — but it is the statement
obfuscation papers work around by restricting to "linear MBA ∘ permutation polynomial".

## 5. Other structure found

* **Carry-free Mahler basis [proved].** The products `Π_c C(t_c, i_c)` with the `i_c` pairwise
  disjoint reduce mod 2 to the indicators "`i_c ⊆ t_c` for all `c`" (Lucas), which are unitriangular
  on `D_r`. So they are an orthonormal basis of `C(D_r, Z_2)`, and *every* function from disjoint
  `n`-bit tuples to `Z/2^n` has a unique expansion in those with `i_c < 2^n`. It is a canonical
  form for all functions, but not finite on polynomials (`ab` has an infinite expansion), so it
  does not replace Theorem B.
* **Dual lattice.** Under the Mahler/Iwasawa pairing `C(a,i)C(b,j) ↔ x^i y^j`, `Int_d(D_2)` is the
  dual of the image in `Z_2[x,y]/(x,y)^{d+1}` of `M = Π_{j≥0} F^j⟨1, x, y⟩`, where `F` is the
  ring map `x ↦ x²+2x`. The self-similarity is `M = ⟨1,x,y⟩·F(M)`; `F` does not respect the
  grading (`F(x)` has the linear term `2x`), which is where the extra powers of 2 come from.
* **How many functions are polynomial MBA [data]** (`experiments/count_functions.py`): `log_2` of the number
  of functions `(Z/2^n)^k → Z/2^n` given by polynomial MBA expressions

      k=1 (classical): 2, 6, 10, 16, 24, 32          (n = 1..6; Kempner's numbers)
      k=2            : 4, 20, 36, 76                 (n = 1..4)   [all functions: n·4^n]
      3 disjoint terms: 3, 12, 21, 39, 66            (n = 1..5)

* **Witt-vector reading.** With `ω³ = 1`, `z = m_0 + ω m_1 + ω² m_2 = Σ_j 2^j ω^{c_j}` identifies
  `D_2` with the elements of `W(F_4) = Z_2[ω]` all of whose Teichmüller digits are nonzero.
  I did not get further with this.

## 7. Beyond the polynomial fragment  **[sound; exact on a known sub-fragment; verified]**

Real obfuscated code nests the two worlds: `((x+y) & z) ^ (x*y)`. Two additions, both in this
directory, neither a new idea on its own.

* **Bitwise-in-disguise arguments** (`mbatool`). An arithmetic subexpression under a bitwise
  operator is accepted when its minterm polynomial is literally that of a truth table. By
  Theorem A this recognises *exactly* the arguments that are bitwise functions at every width.
* **Abstraction + exact elimination** (`lib/nested.py`). Any other arithmetic argument `E` becomes a
  fresh variable `u`; equal arguments (decided by canonical form) share a variable, complements
  are recognised. The result is a polynomial MBA over the enlarged variable set. The one fact
  kept about `u` — "`u`, as a number, equals `E`" — is eliminated exactly: in the coordinates
  `T_c = t_(c,0) + t_(c,1)`, `s_c = t_(c,1)` the relation reads `Σ_c s_c = E(T)` with `E` free of
  the `s_c`, so `s_0` can be substituted whatever the degree of `E`. Sound; incomplete, because
  the bits of `u` are treated as independent of the bits of the variables.
  Since rewritten (`GAP.md`): the normal form now works on the basis "AND of a set of
  atoms", each relation is a substitution, and bitwise arguments are recognised *modulo the
  relations* (every recognised function is re-verified before use). This is what the hardest
  benchmark needed.
* **Carry automata** (`lib/bitserial.py`) — *reduces to a known tool.* Without products of
  variables, every operation (`+`, `−`, constant multiples, constant shifts, bitwise) is
  computed LSB-first by a finite-state machine whose state is the tuple of carries. So equality
  at all widths is reachability in a product automaton: Büchi's automata for `(N, +, bitwise)`.
  Exact and complete on that fragment, with a shortest counterexample (inputs and width) when
  the answer is no. Products are abstracted soundly: each maximal polynomial subexpression is
  put in minterm canonical form and its nonlinear part becomes one free input stream, so equal
  polynomials share a stream however they are written.

`tests/test_bitserial.py`: on 1500 random multiplication-free pairs the automaton proves all 750
true identities and gives a confirmed witness for every false one; on 600 pairs with products
neither method ever returns a wrong "equal".

## 8. Public benchmarks  **[verified]**

`lib/datasets_run.py` (corpora fetched by `tools/fetch_benchmarks.sh`) on the published obfuscation benchmarks (MBA-Blast repository at `ceb12c2`,
GAMBA repository at `96691c0`). Dataset text is parsed, never evaluated. "Proved" means equal
at **every** bit width, not sampled; each proof is additionally cross-checked on random 64-bit
inputs by an independent interpreter, and no check failed.

| file | pairs | proved | how |
|---|---|---|---|
| MBA-Blast `dataset1` | 62 | 62 | minterm form |
| MBA-Blast `dataset2` 8/16/32/64-bit | 4 × 2500 | all | minterm form |
| GAMBA `mba_obf_linear` | 1000 | 1000 | minterm form |
| GAMBA `neureduce` | 10000 | 10000 | minterm form |
| GAMBA `mba_obf_nonlinear` | 1000 | 1000 | 680 minterm + 320 abstraction |
| GAMBA `mba_flatten` | 3000 | 3000 | 2940 + 60 |
| GAMBA `syntia` | 500 | 500 | 382 + 118 |
| GAMBA `loki_tiny` | 25000 | 25000 | 13054 + 11891 + 55 automaton |
| GAMBA `qsynth_ea` | 500 | **500** | 55 + 445 (was 404 before the rewrite of `lib/nested.py`) |

51,062 pairs, **all 51,062 proved**, none refuted; the whole corpus takes about half a minute.
Read this for what it is (points made by Codex, who reproduced the earlier table): the checker
is handed both expressions, so this measures *verifying a proposed answer*, not finding one;
every proof is an all-width proof, so the fixed-width machinery of §4 was never needed; and the
corpus has repeats — 43,305 distinct pairs.

My earlier diagnosis of the 94 pairs that used to be undecided ("a product of variables feeds
a carry") was **wrong**. None of them needs a fact about the bits of a product; they failed
because equal arguments were not recognised as equal modulo the relations `u = E` (`GAP.md` §2).
What is genuinely out of reach is rarer and does not occur in the benchmarks: identities that
need facts about products at unbounded bit positions, such as `(x*x) & ((x&-x)-1) == 0` or
`(x&1)*(x&1) == x&1`. On generated near-misses about 0.2–0.4% stay undecided for this reason.

Soundness after the rewrite: the three test files pass; an independent adversarial test of
mine (random nested expressions and mutants, compared with exhaustive evaluation up to 4 bits
and random inputs up to 64) found no wrong "equal" in 1,500 pairs, with further seeds run
afterwards.

## 9. Where it could be used, and where not  **[measurements + judgment]**

**Speed against a solver** (`tools/z3_compare.py`, z3 5.4.1 default settings, 10 s timeout, first 20
nonlinear pairs of GAMBA `mba_obf_nonlinear`): z3 proves 20/20 at 8 bits (3 s each) and 0/20
at 16, 32 and 64 bits. The fingerprint check and the normal form each take about a millisecond
per pair at every width. One solver, one small sample, no tuning; other solvers may do better.

**What compilers do today** (`gcc 15.2 -O2`, `clang 21.1.8 -O2`, x86-64). Both leave all of
these as computed code: `(x^y) + 2*(x&y) - x - y` (always 0), `x*y - ((x&y)*(x|y) + (x&~y)*(~x&y))`
(always 0), `((x&m)*(x&~m)) & 1` (always 0), `((x&y)*(x&~y)*(~x&y)) & 7` (always 0), and the
byte-only `4*(x&y)*(x&~y)*(~x&y)*(~x&~y)`. Both fold `(x|y) + (x&y) - x - y`.

**Judgment.** As an optimisation pass for clang/gcc this is a poor fit: these patterns come
from obfuscators, not from ordinary source, and upstream compilers add folds for code that
occurs in practice at negligible compile-time cost. The only piece with a plausible upstream
shape is a one-line known-bits fact (a product of two values with no common set bits is even;
more generally `k` pairwise disjoint factors give `k(k−1)/2` trailing zeros), and its benefit
is unmeasured. Better homes, in order:

1. *Checkers of rewrite rules* — translation validators, superoptimisers, e-graph rule
   synthesis — which today send multiplication-heavy equalities to an SMT solver and time out
   at 64 bits. For the polynomial fragment this is an exact decision in microseconds.
2. *De-obfuscation tools* (GAMBA, SiMBA, RUMBA, IDA's gooMBA). They look candidates up by
   their values on test inputs and confirm by sampling or SMT. The universal points make that
   lookup key exact for bounded degree, with no false matches.
3. *SMT bit-vector preprocessing* for goals of this shape.

**A measured upstream use.** On Ruler’s stock 32-bit rewrite-synthesis recipe, an exact
validator for at most two variables and degree at most four reduced median end-to-end time
from 29.39 s to 11.55 s. In all three runs it learned 122 directed rules and had zero
inconclusive queries. Upstream Z3 learned 120 and returned 15 inconclusive verdicts in each
run. A degree-one-only control retained those difficult queries. [Patch, methods and controls](upstream/ruler/README.md)

**Limits that matter for any of these.** The point count is `C(r+d,d)` with `r = 2^k − 1` for `k`
variables: 35 for two variables at degree 4, already 52,360 for five. Constants inside bitwise
operators, right shifts, rotations, division and comparisons are outside the theory.

**Generalisations, untested.** (a) Other bases: digit-wise operations in base `p` with
arithmetic mod `p^n`, same theory with `p`-adic valuations. (b) Masks as variables: `x & m` for
a constant `m` is covered soundly by treating `m` as a variable. (c) Any side condition that
pins down the joint domain of the atoms — ranges, limbs of a multi-word number — fits Evrard's
framework the same way; the hardware papers do the range case.

**Tested extensions.** Restricting the allowed per-bit patterns proves eleven previously
skipped guarded Alive rules. Integer evaluations on the universal points give the exact
first failing width, and splitting on a low input bit extends this diagnostic to 520 more
reconstructed synthesis candidates. A separate Boolean-polynomial argument covers fixed
rotations and gives an optimal orbit count for rotation-equivariant maps. Its application
to the Ascon permutation uses the same-column structure of the nonlinear layer.
[Proofs, benchmarks and executable checks](experiments/fingerprint_extensions/README.md)

The [scaling implementation and workload report](experiments/fingerprint_extensions/IMPLEMENTATION.md)
covers intermediate-word compression, sparse modular polynomials, quadratic digitwise functions
in arbitrary radix, and equivalence of weighted automata. The word checker is integrated into
`tools/rulecheck.py`.

**Cryptography.** Honest summary: narrow. (a) MBA is itself the obfuscation technique used in
white-box and DRM code, so the direct use is analysing or generating such code; the width-specific
identities are a caution for any tool that checks an equality at a reduced width, because
`4*(x&y)*(x&~y)*(~x&y)*(~x&~y)` is zero on bytes and not on 9-bit words. (b) Functional
checking of Boolean↔arithmetic masking and share-conversion gadgets (side-channel
countermeasures, MPC over `Z/2^k`), which are identities of exactly this kind. (c) Theorem C
is an invertibility test for T-function-style mixers. Not covered: ARX ciphers (rotations), and
anything about *security* rather than functional equality.

## 10. From checking to finding: a simplifier  **[measured; heuristic]**

`lib/simplify.py` (details, failures and exact commands in `SIMPLIFY.md`) is given only the tangled
expression and returns a short one. Every output is proved equal to its input at every width by
the checkers of §2/§7 before it is reported; what is heuristic is how short the answer is.

**Correction (Codex's review, 2026-11-26).** As first written this was not true. The simplifier
invented placeholder names (`g0_`, `u0_`) inside the user's namespace and, when the end-to-end
check could not decide, still returned the candidate marked `stepwise`. Codex exhibited
`18446744073709551616*((x+y)&g0_)`, simplified to `18446744073709551616*(x + y)`, which is wrong
at width 65. Both defects are fixed: placeholders are now chosen outside the input's variables
(also in `lib/nested.py`, whose legacy checker had the same hazard), a candidate that is not proved
end to end is never returned, and `MBA` rejects duplicate variable names. `tests/test_hygiene.py` holds
the regressions. None of the benchmark outputs had used the `stepwise` path, so the table below is
unaffected; the claim "a wrong answer is impossible" holds only from this fix on, and only as far
as the checkers themselves are correct.

On the public benchmarks (300 seeded pairs per file; `dataset1` and `qsynth_ea` whole; 2,662
inputs): 2,649 simplified and proved, 13 returned unchanged (`syntia`), none wrong; 2,638 outputs
are no longer than the dataset's own answer and many are shorter — which mostly shows that the
datasets' answers are not shortest forms. 1,097 outputs are certified shortest relative to a
small exact table.

Read with these caveats: the heuristics were tuned on 60-pair samples with the answers visible
(a second seed gives the same picture, but `qsynth_ea` has no held-out part); on `qsynth_ea`
eleven outputs are longer than the dataset's answer; sums of products are not found; nothing is
guaranteed minimal beyond the small table; it takes seconds per hard expression. GAMBA, by its
paper (not run here), is 10–100× faster and matches the dataset's answer more often on that file
(431 identical + 61 equivalent of 500, against 325 here on the comparable criterion).

My own spot check: 80 benchmark inputs, outputs compared with inputs on random 64-bit values —
80 equal; 79 no longer than the dataset's answer.

## 6. Open

1. A closed description (generators, or a regular basis) of `Int(D_r)`. The data say it needs
   infinitely many generators of a recursive "derived disjointness" kind; the growth of the index
   suggests no quasi-polynomial formula (a self-similarity heuristic gives total valuation
   `~ d³/(3(√3−1))` for `D_2`; unverified, and the constant would be irrational).
2. A formula for the level table in §3 (degree spectrum of functions of `N` bit positions).
3. ~~Is the light test set minimal?~~ Answered in §4c: no; the optimum is `C(r+d,d)` points,
   independent of width. Open instead: a closed form for a universal set.
4. ~~Formalise Theorem B in Lean.~~ Done, by finite differences, in `lean/`. Still
   unformalised: the expression-to-polynomial dictionary, B′, C.
5. ~~§7: recognition of bitwise arguments modulo the relations `u = E`.~~ Done (`GAP.md`).
6. Product facts at unbounded bit positions (valuation of `x*x`, factors under a constant mask).

## Corrections log

* `mbatool` accepted `x**(x+0)` as `x**0` (found by Codex). Exponents must now be nonnegative
  integer constants; regression test `test_parser_power`.
* §3: "not generated as an algebra" narrowed to "not generated within the degree filtration".
* §1, §3: `Int(D_1)` is `Int(Z)` localised at 2; the level table counts dimensions.
* Simplifier soundness: placeholder-name collisions and unverified `stepwise` outputs (found by
  Codex, 2026-11-26); see §10. §4c: "every `w ≤ W`" corrected to "some `w ≤ W`".
