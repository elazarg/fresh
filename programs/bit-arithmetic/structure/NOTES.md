# Structure behind the universal test points of the carry-free calculus

Working notes for `programs/bit-arithmetic/structure/`. Context: `../NOTES.md` §1, §3, §4, §4c, §6.
Everything here is for `r = 2` free minterms (one pair `a & b = 0`) unless said otherwise;
`core.py` itself works for any `r`.

Tags: **[proved]** argument written here · **[certified]** exact machine computation whose
correctness rests on a stated certificate · **[data]** computed up to a stated bound, no proof ·
**[failed]** attempt that did not work · **[lit]** known theorem, cited.

All commands are run from this directory with `PY=/home/ubuntu/workspace/fresh/.venv/bin/python`.
Results of the expensive basis computations are cached in `cache/` (delete to recompute;
`core.py 2 32 --nocache` takes about a minute).

**Short version.**

* No closed form was found, and three natural kinds are excluded: digit-additive weights
  (**[proved]**, §2.2), a Bhargava-style self-similar merge (**[certified]** exhaustive search,
  §2.3), and the grid "(i, j-th number disjoint from i)" under any ordering of its lines
  (**[certified]**, §2.4).
* What exists instead is a *recursive* description: the mod-2 reduction `V_d` of `Int_d(D_2)` is a
  finite-dimensional module over three "prepend a digit" operators, universality is an `F_2` rank
  condition on it, and a canonical nested universal family (lex-greedy) is defined by a three-way
  recursion on subspaces (**[proved]**, §1–§2.1). It needs the transfer matrices, i.e. it is an
  algorithm, not a formula.
* The data suggest why a formula is unlikely: as a binomial ring, and within the degree
  filtration, `Int(D_2)` needs new generators in degrees `1,1,2,3,5,9,11,14,17,17,18,19,19,20,…`
  with no sign of stopping (**[certified]**, §6). The way the digit operators lower the degree
  follows a simple pattern for `d ≤ 13` and first deviates at `d = 14`, one of those degrees
  (§5, F2/F3); other regularities (F1, F4, F5) persist to `d = 32` and are unproved.
* New certified numbers: index sequence to `d = 32`, level-table row `N = 5`, and the start of
  row `N = 6`. Row 6 refutes "the row climbs to `2^{N-1}+1`"; the "`3^{N-3}` threes" pattern is
  confirmed for `N = 5` but cannot hold for all `N` (§3, §4).

---

## 1. Framework

Notation. A point of `D = D_2` is a colour string `c_0 c_1 c_2 …` (`c_j ∈ {0,1,2}`, least
significant position first, colour 1 = bit of `a`, colour 2 = bit of `b`, colour 0 = neither);
natural-number points are the strings ending in `000…`. `c.q` denotes the point `e_c + 2q`
(prepend the digit `c`). `N_d = C(d+2,2)`. `Int_d` = polynomials of degree ≤ d that are
2-integral on `D`; `V_d = Int_d / 2·Int_d`, a space of locally constant functions `D → F_2` of
dimension `N_d`; `V_0 ⊂ V_1 ⊂ …`. Scripts print strings in this notation (`e` = the zero point).

**1.1 `F_2` criterion [proved].** A set `P ⊂ D` with `|P| = N_d` is universal for degree `d` iff
no nonzero element of `V_d` vanishes on `P`.
*Proof.* Evaluation at `P` is a map of free `Z_(2)`-modules of rank `N_d`, `Int_d → Z_(2)^P`;
it is an isomorphism iff it is one mod 2 (Nakayama), and it is an isomorphism iff the evaluations
at `P` are a basis of the dual lattice. ∎
Consequences used below: universality is a matroid statement (points ↦ vectors in the dual of
`V_d`), nested universal families exist (a set independent on `V_{d-1}` stays independent on
`V_d`), and "valuation ordering refining the degree" = sequence whose first `N_d` terms are
universal for every `d` (this is Evrard's notion **[lit]**: S. Evrard, *Bhargava's factorials in
several variables*, J. Algebra 372 (2012); the one-variable case is Bhargava's `p`-ordering).

**1.2 Transfer operators [proved].** For a colour `c` let `(T_c f)(t) = f(e_c + 2t)`. Since
`e_c + 2D ⊂ D`, `T_c` maps `Int_d` to `Int_d` and `2·Int_d` to itself, so it acts on `V_d`:
`(T_c φ)(q) = φ(c.q)`. Fix a basis `b_0,…,b_{N-1}` of `Int_d` adapted to the degree filtration
and put `sig(q) = (b_k(q) mod 2)_k`. Then

    sig(c.q) = M_c · sig(q)      (M_c = matrix of T_c on V_d, over F_2)

so `sig(c_0 c_1 … c_{n-1}) = M_{c_0} M_{c_1} ⋯ M_{c_{n-1}} sig(0)`. Hence `V_d` is a space of
functions on words that is finite-dimensional and stable under the three left-quotient operators:
every `φ ∈ V_d` is computed by an `F_2`-linear automaton with `N_d` states reading the digits
(a recognisable series in Schützenberger's sense). The triple `(M_0, M_1, M_2)` with the vector
`sig(0)` and the flag of coordinate subspaces `V_0 ⊂ V_1 ⊂ …` is a complete finite encoding of
everything mod 2: universality of any point set, the level table, the canonical sets of §2.1.
`core.Basis(2, d)` computes it; the matrices are block triangular for the degree filtration
(`T_c V_k ⊂ V_k`).

`D = ⊔_c c.D` gives `φ ↦ (T_0 φ, T_1 φ, T_2 φ)`, an injection `V_d → V_d^3`. All the structure
is in the image of this map and in how `T_c` moves the degree; see §5.

**1.3 Symmetric form of the dual lattice [proved, restatement].** Put the origin at the centre
`m = -1/3·(1,1,1)` of the minterm triangle (`1/3` is a 2-adic unit, so this changes nothing
2-locally): `m = o + n`, `n_0+n_1+n_2 = 0`. The digit maps become `n ↦ λ_c + 2n` with
`λ_c = ε_c - (1,1,1)/3` the three weights of the standard representation of `sl_3`
(`λ_0+λ_1+λ_2 = 0`), and `D = { Σ_j 2^j λ_{c_j} }`. In the dual space
`Q[ξ_0,ξ_1,ξ_2]/(ξ_0+ξ_1+ξ_2, degree > d)` (pairing: evaluation at `n` ↔ `exp(n·ξ)`), the dual
lattice `L_d` of `Int_d` is **the smallest `Z_(2)`-lattice containing 1 and stable under the three
operators `Φ_c = exp(ξ_c) ∘ 2^{deg}`** (`2^{deg}` multiplies the degree-`k` part by `2^k`).
`S_3` permutes the `Φ_c`. This is the digit-closure certificate read as a definition.

**1.4 How the basis is certified [certified].** `core.py` saturates the binomial lattice on a
sample of points (column method of `../lib/universal.py`, in multi-limb `uint64` arithmetic with the
loss of precision tracked), obtaining `b_k` unitriangular mod 2 on pivot points `P`. It then
insists that the sample contain `0`, `P` and all children `c.p` (`p ∈ P`), re-saturating on
`P ∪ children` until this holds. Then every `b_k` is integral at `0` and at all children of `P`,
so the span of the evaluations at `P` contains `ev_0` and is closed under the digit maps, hence
equals `L_d`: the `b_k` are a basis of `Int_d` exactly. This is the argument of Codex's
`mba_digit_certificate.py`; `check_codex.py d` re-runs that exact (python-flint) script on the
pivot sets and compares the index:

    $PY check_codex.py 16 lex     # 6 s:  degrees 0..16 pass, increments agree; lex-greedy sets 0..12 pass
    $PY check_codex.py 24         # 1 min: degrees 0..24 pass, increments agree
    $PY check_codex.py 32         # 9 min: degrees 0..32 pass, increments agree

---

## 2. Universal point sets

### 2.1 A canonical recursive family: lex-greedy sets [proved; certified to d = 16]

For a subspace `U ⊂ V_d` define

    G(0) = ∅,   G(<1>) = {0},
    G(U) = 0.G(T_0 U)  ∪  1.G(T_1 (U ∩ ker T_0))  ∪  2.G(T_2 (U ∩ ker T_0 ∩ ker T_1)).

**Proposition.** (i) The recursion terminates and `|G(U)| = dim U`. (ii) No nonzero element of
`U` vanishes on `G(U)`; in particular `G(V_d)` is universal for degree `d`. (iii) `U ⊂ U'` implies
`G(U) ⊂ G(U')`, so `G(V_0) ⊂ G(V_1) ⊂ …` is a valuation ordering refining the degree, with
exactly `d+1` points of "degree" `d`. (iv) `G(V_d)` is the greedy basis of the evaluation matroid
for the lexicographic order on colour strings (lowest digit most significant, `0 < 1 < 2`).

*Proof.* Every `φ ∈ V_d` depends on finitely many digits (a polynomial with denominators `2^w`
is constant mod 2 on residue classes mod `2^{w+1}`); call the least such number the level of `φ`.
`T_c` lowers a positive level by at least one, and level 0 means constant, so the recursion
reaches `<1>` or `0` after finitely many steps. A function with `T_0φ = T_1φ = T_2φ = 0` is zero,
so `dim U = dim T_0U + dim T_1(U∩ker T_0) + dim T_2(U∩ker T_0∩ker T_1)`, which gives (i) by
induction on the level. (ii): if `φ ∈ U` vanishes on `G(U)` then `T_0φ` vanishes on `G(T_0U)`, so
`T_0φ = 0` by induction; then `φ ∈ U∩ker T_0` and `T_1φ` vanishes on the second piece, so
`T_1φ = 0`; then `T_2φ = 0`; so `φ = 0`. (iii): each of the three subspaces is monotone in `U`.
(iv): the points lex-smaller than `c.q` are the classes `c' < c` together with `c.{q' < q}`, and
the evaluations on a class `c'` span the dual of `U/(U ∩ ker T_{c'})`. ∎

    $PY lexgreedy.py 16          # 3 s; prints the d+1 new points per degree, asserts universality and nesting
    $PY lexgreedy.py 8 021       # the other colour order that starts with 0

    0: e            1: 1 2            2: 01 02 12            3: 012 11 21 22
    4: 001 002 102 112 201            5: 0012 021 101 121 202 212
    6: 0102 011 022 1012 122 2012 211         7: 0112 0201 1002 111 1201 2001 221 222

The construction is the same for any `r` (colour order `0 < 1 < … < r`). For `r = 3` (two
program variables) `$PY lexgreedy.py 4 0123` gives nested sets of sizes 1, 4, 10, 20, 35, e.g.
degree 2: `01 02 03 12 13 23`, degree 3: `012 013 023 11 123 21 22 31 32 33`; they pass Codex's
exact certificate for `d ≤ 4` **[certified]**.

This is a recursive description in the sense asked for, but it is an algorithm on subspaces: I
found no rule that predicts the degree of `c.q` from data attached to `q` alone. The first piece
is governed by the space `T_0 V_d`, whose degree profile (§5, F3) is regular for `d ≤ 13` and
irregular afterwards, and the subspaces met deeper in the recursion do not stay in any family I
could parametrise (§5, "failed").

Greedy sets for three other orders (base-3 value of the string, value of `a|b`, popcount first)
are printed by `greedy.py 16 4 base3|mask|light`. On strings over `{0,1}` or over `{0,2}` the
degree is the number itself, as it must be; on mixed strings I see no pattern. **[data]**

### 2.2 No digit-additive weight [proved]

**Proposition.** There is no family of weights `w_j : {0,1,2} → Z_{≥0}` (one per position) such
that `W_d = {p : Σ_j w_j(c_j(p)) ≤ d}` has `N_d` elements for `d ≤ 3` and is universal for `d = 1`.
(For `r = 1` the weights `w_j(1) = 2^j` give `{0..d}`. The same proof works for every `r ≥ 2`.)

*Proof.* `|W_0| = 1` forces exactly one colour of weight 0 at each position; let `p°` be that
point. A point of weight 1 differs from `p°` in one position, by a colour of weight 1. `W_1` is
universal for `d = 1` iff its three points have three different lowest digits (`V_1` = functions
of `c_0`), so both weight-1 points differ from `p°` at position 0: `w_0` takes the values
`0,1,1`, and no other position has a colour of weight 1. A point of weight 2 then has exactly one
digit of weight 2, at a position `≥ 1`; there must be `N_2 - N_1 = 3` of them. But then there are
at least `2·3 = 6` points of weight 3 (weight 1 at position 0, weight 2 elsewhere), and
`N_3 - N_2 = 4`. ∎

(Without the universality requirement the counting alone can be satisfied:
`Π_k (1 + q^{3^k} + q^{2·3^k})^2 = 1/(1-q)^2`, two interleaved base-3 systems. That family is not
universal at `d = 1`.)

### 2.3 No self-similar (merge) ordering [certified, exhaustive]; twisted ones exist to degree 8

In one variable Bhargava's lemma says a `p`-ordering of a union of residue classes is a merge of
`p`-orderings of the classes; for `Z_2 = 2Z_2 ⊔ (1+2Z_2)` the sequence `0,1,2,…` is the merge of
two scaled copies of itself. The analogue here: a valuation ordering `p_0 = 0, p_1, p_2, …` is
**self-similar** if for each colour `c` the subsequence of points with lowest digit `c` is
`c.p_0, c.p_1, c.p_2, …`. Such a sequence is determined by its class word `w(n) = c_0(p_n)`:
`p_n = w(n).p_k`, `k = #{m < n : w(m) = w(n)}`.

**Theorem [certified by exhaustive search].** No self-similar valuation ordering of `D_2`
exists: no class word makes the prefixes of length `N_1,…,N_5` all universal. (Prefixes up to
`N_4 = 15` can be achieved. Starting at `p_0 = 0` is no restriction: the first point satisfies
`p_0 = c.p_0`, so it is a constant string, and the three constant strings are conjugate under
`S_3`, which preserves the notion.)

    $PY selfsim.py 8 012         # 10 s: "result False, nodes 773558, deepest complete degree 4"

The search is depth-first over class words, pruned only by the `F_2` independence of each new
point on `V_d` (a necessary condition), so `False` means the whole tree was exhausted.

*Twists.* Allow a colour permutation `t_c ∈ S_3` per class: the class-`c` subsequence is
`c.t_c(p_0), c.t_c(p_1), …` (72 types with `t_0(0) = 0`; types moving colour 0 need 2-adic
points such as `111… = (-1,0)`). `selfsim2.py` is the exhaustive point-level search for these,
`selfsim3.py` a much smaller non-exhaustive search (it fixes the order inside each degree block).

* type `(id, id, (12))` (class 2 is the mirror image `a ↔ b` of the sequence): an explicit
  ordering through degree 8, natural-number points, every prefix certified by the `F_2` criterion
  and by Codex's exact certificate **[certified]**:

      $PY selfsim_show.py 8       # class word 021210221021000221111210000022211100222111100

  The restricted search cannot extend it to degree 9, and the exhaustive point-level search
  did not settle the type either (`$PY selfsim2.py 10 12000000 012,012,021`, 11 min: node limit
  reached, deepest branch seen in that order only degree 6). Whether *some* ordering of this
  type goes on for ever is **open**.
* type `(id, (02), (12))` reaches degree 10 in the restricted search (2-adic points) **[data]**:
  `$PY selfsim3.py 10 rclass 012,210,021 3000`.
* the other natural-number types (`t_c ∈ {id,(12)}`) stop at degree ≤ 6 in the restricted
  search, which proves nothing **[data]**.

The numbers of points per class in these examples are irregular (e.g. `(3,1,1), (0,4,2),
(5,1,1)` in consecutive degrees), so even where a twisted merge exists it is not yet a rule.

### 2.4 Grids on parallel lines

A *triangular grid* is a set of `N_d` points on `d+1` parallel lines carrying `d+1, d, …, 1`
of them; over `Q` such a set is always unisolvent for degree `d` (the classical configuration),
and it is the extreme case: no line can carry more. For `Z_2^2` the grid `{(i,j) : i+j ≤ d}` is
universal. The natural analogue here is `{(i, β_i(j)) : i+j ≤ d}` with `β_i(j)` the `j`-th
natural number disjoint from `i` (it reproduces the degree-3 set of `../NOTES.md` §4c).

* **[certified]** That grid is universal for `d ≤ 3` and fails from `d = 4` on (rank deficits
  `1,1,2,4,5,6,10,…`): `$PY candidates.py 16`.
* **[certified, exhaustive]** Reordering the lines does not help: there is no sequence of lines
  `a_0, a_1, …` such that `{(a_i, β_{a_i}(j)) : i+j ≤ d}` is universal for all `d ≤ 4`
  (`V_4` only sees residues mod 8 and `a_i < 32` covers every residue pattern four times):
  `$PY linegrid2.py 8 32` → `d=3: 2048 line sequences, d=4: 0`.
* **[certified]** Triangular grids as such are *not* excluded: for `d ≤ 5` there are universal
  sets lying on lines `a = const` with `d+1,…,1` points (by Rado's theorem this is a finite rank
  computation on residue lines; `grids.py`). For `d = 4` the lines carrying 5,4,3 points must be
  `a ≡ 0`, `a ≡ 2 or 4`, `a ≡ 1 (mod 8)` — the line `a = 1` gets fewer points than `a = 2`,
  which is why `a_i = i` fails. `$PY grids.py 4 3` (seconds), `$PY grids.py 5 4` (≈4 min per
  direction). `d = 6` was not finished.
* **[failed / inconclusive]** `nestedgrid.py` searches for a nested grid with free `b`-values; it
  ran out of its node budget at degree 3→4 and decides nothing.

### 2.5 Other closed forms tried [failed]

`$PY candidates.py 16` prints the `F_2` rank deficit `N_d - rank` for `d = 1..16`:

    grid_pdep     0 0 0 1 1 2 4 5 6 10 10 15 20 21 25 28     (i, j-th number disjoint from i)
    concat        0 0 1 2 4 7 11 14 19 26 32 40 49 57 67 78  (j shifted past the top bit of i)
    base3_prefix  0 1 1 4 2 4 5 11 7 7 10 15 19 24 30 24     (first N_d strings in base-3 order)
    interleave    1 2 5 8 12 17 23 30 39 47 55 67 79 92 108 124   (i on even, j on odd positions)

### 2.6 A closed form that is not minimal [data + a weak proved bound]

"All disjoint pairs below `2^n`" (`3^n` points) spans the dual of `V_d` exactly when the
restriction table of §4 is full up to `d`: **[certified]** for `n = 1,…,6` this holds iff
`d ≤ 1, 2, 4, 8, 16, 29`. So `n = ⌈log_2 d⌉ + 1` digits suffice for `d ≤ 16` but not in general
(`d = 30` needs 7 digits; lower bound `3^n ≥ N_d`). **[proved, weak]** `n = 1 + (largest exponent
of 2 in a denominator of an element of Int_d, monomial basis)` always suffices: if `f ∈ Int_d` is
even at all points with digits below that `n`, the integrality test of Theorem B applied to `f/2`
only uses such points, so `f/2 ∈ Int_d`.

---

## 3. Index sequence

Extra index per degree (beyond `v_2(i! j!)`), `d = 0..32` **[certified]**
(`$PY core.py 2 32 --nocache`, 1 min; Codex's exact certificate passes on the same point sets
and gives the same increments for every `d ≤ 32`, `$PY check_codex.py 32`):

    0 0 1 2 5 7 11 15 21 26 32 40 50 58 67 75 87 | 98 111 128 145 161 176 189 207 |
    224 242 259 281 300 323 345 370

(the first 17 are the known values). No formula or recursion found **[failed]**. Second
differences are irregular; the largest single exponent `e_k` in degree `d` is about `d/2`
(16 at `d = 32`). OEIS could not be queried from here (the site returned HTTP 403), so the
sequence was not looked up.

Growth **[data]**: `extra(d)/d^2 = 0.340, 0.359, 0.361` at `d = 16, 24, 32`. The self-similarity
heuristic of `../NOTES.md` §6 (total valuation `~ d^3/(3(√3-1))`) predicts the limit
`(√3-1)/2 = 0.366`; the data are compatible with it and exclude nothing. Why no exact recursion
of that kind exists: for a set `⊔ c.Q_c` the Vandermonde determinant is a block matrix
`[V(Q_c)·diag(2^{|β|})·U_c]_c` with `U_c` unipotent, and its valuation is not the sum over the
blocks (in one variable it is, because the determinant is a product of differences).

A one-variable shadow where the 3 is honest **[proved via lit]**: `(a,b) ↦ z = a + ωb` embeds `D`
into `O = Z_2[ω]` (`ω^2+ω+1 = 0`) as `E = {Σ 2^j τ_j : τ_j ∈ {0,1,ω}}`, three of the four residue
classes at every level. By Bhargava's merge lemma (M. Bhargava, *The factorial function and
generalizations*, Amer. Math. Monthly 2000) the 2-sequence of `E` is `Σ_{i≥1} ⌊n/3^i⌋ = v_3(n!)`
and "count in base 3" is a 2-ordering. This concerns polynomials in `z` alone and is weaker than
the binomial bound for `(a,b)`-degree, so it explains no entry of the table. (Related one-variable
work on digit-restricted sets: Fares–Petite, *The valuative capacity of subshifts of finite
type*, J. Number Theory 158 (2016); cited from its title only, I did not read it.)

---

## 4. Level table

`h_N(d)` = number of new functions of the first `N` digits in degree `d`. Computed exactly from
the transfer matrices (`Lev_0 = <1>`, `Lev_N = {φ : T_cφ ∈ Lev_{N-1} ∀c}`; no sampling, so the
caveat of `../experiments/levels_certified.py` does not apply):

    $PY levels.py 16 4       # rows N <= 4, 1 s
    $PY levels.py 32 6       # rows N <= 5 complete, row 6 up to degree 32, 20 s

**[certified]**

    N=5: 1 2 … 16 17 17 15 12 9 6 4 3 3 3 3 3 3 3 3 3          (sum 243; confirms the uncertified row)
    N=6: 1 2 … 29 30 29 27 26 …                                 (degrees 0..32 only)

Consequences for the regularities noted in `../NOTES.md` §3:

* "the row climbs to `2^{N-1}+1`" is **false** at `N = 6`: the row peaks at 30 (degree 29) and
  the entries in degrees 30, 31, 32 are 29, 27, 26, not 31, 32, 33. Equivalently `V_d` consists of
  functions of `1,2,3,3,4,4,4,4,5,…,5` digits for `d = 1..16`, of 6 digits for `17 ≤ d ≤ 29`, and
  needs at least 7 digits for `d = 30`.
* the tail of `3^{N-3}` threes holds for `N = 3,4,5` (now certified) but cannot hold for all
  `N`: 243 threes do not fit into a row of 256 entries that starts `1,2,3,…`. Row 6 is known only
  to degree 32, so where it breaks is open.
* **[failed]** my explanation of the threes — that the top graded pieces are spanned by the three
  "pure" functions `C(m_c, d) mod 2` — is wrong: they are dependent modulo lower degree in every
  such degree (`$PY tail3.py 32 5`). Already for `N = 2` the sum of the three monochromatic
  indicators is `[c_0 = c_1]`, of degree 2.

**Restriction table [certified].** `g_N(d)` = rank of `V_d` on the `3^N` points below `2^N`,
i.e. how many points of a valuation ordering can be taken below `2^N`. Always `h_N ≤ g_N`
cumulatively. The two tables **coincide for `N ≤ 5`** and differ at `N = 6`: `g_6 = …,30,29,28,27`
against `h_6 = …,30,29,27,26` in degrees 29..32 (same commands). So for `N ≤ 5`, truncating the
digits beyond `N` maps `V_d` into `V_d`; for `N = 6`, `d = 31` it does not.

---

## 5. How the digit operators move the degree

All from `$PY facts.py 32` (40 s; `facts.py 16` 2 s), exact `F_2` algebra on the certified
matrices. `c` is any colour; the statements are `S_3`-symmetric.

**F1 [data, d ≤ 32].** `dim T_c(V_d)` (= the largest number of points of one class in a universal
set = dimension of the degree-≤d functions restricted to a class) is the nearest integer to
`(d+2)^2/6` (halves rounded down):

    1 1 3 4 6 8 11 13 17 20 24 28 33 37 43 48 54 60 67 73 81 88 96 104 113 121 131 140 150 160 171 181 193

Equivalently `Σ_d (dim T_cV_d - dim T_cV_{d-1}) q^d = (1+q^2)/((1-q^2)(1-q^3))`. Since
`3·dim T_c(V_d) - N_d ≈ (d+2)/2`, the three restrictions of a degree-`d` function satisfy about
`d/2` linear gluing conditions. Unexplained.
**[failed]** The generating function suggests that `T_0(V_d)` is spanned by
`C(n_c,i)·C(n_1n_2/2, j)`, `2i+3j ≤ d` (`n` = coordinates inside the class). False from `d = 5`
(`$PY classrestr.py 16`: span 7 of 8): e.g. `(n_1+n_2)·w ≡ w`.

**F2 [data, d ≤ 32].** Let `κ(d)` be the least `k` with `T_c(V_d) ⊂ V_k` (in one variable
`κ(d) = ⌊d/2⌋`). Here

    κ = 0 0 1 2 2 3 4 4 5 6 6 7 8 8 | 10 10 11 12 12 14 14 15 15 15 16 18 18 19 20 20 22 22 23

which is `⌊2d/3⌋` for `d ≤ 13` and larger (by 1 or 2) for `d = 14, 16, 17, 19–22, 25–32`.
The 2/3 has a proved source: `e_3/8` has degree 3 and on the class `m = ε_0 + 2n` equals
`(1+2n_0)·n_1n_2/2 ≡ n_1n_2/2`, of degree 2 **[proved]**.

**F3 [data].** Degree profile of `T_c(V_d)` (number of its elements of each degree): it contains
all of `V_{⌊d/2⌋}`, followed by a tail decreasing in steps of 3 (`d = 2m`: `m+1-3i` in degree
`m+i`; `d = 2m+1`: `m+3-3i`). Exactly this for all `d ≤ 13` and for `d = 15, 18, 23, 24`; in the
other degrees up to 32 the tail is longer and thinner, e.g. `d = 14`: `…,8,5,1,1` instead of
`…,8,5,2`. The exceptional degrees are those of F2.

**F4 [data, d ≤ 32].** Functions of degree ≤ d supported on one class are `χ_c · V_{d-1}`
(`χ_c = [c_0 = c]`, of degree 1): `T_2(V_d ∩ ker T_0 ∩ ker T_1) = T_2(V_{d-1})`. (`⊇` is clear.)
So in the recursion of §2.1 the third piece is a copy of the first piece one degree lower, up to
the colour symmetry.

**[failed]** A recursion for §2.1 would need the family of subspaces produced from `V_d` by the
operations `U ↦ T_c U`, `U ↦ U ∩ ker T_c` to be describable by a few integers. Already the first
step leaves the family `{T_c V_k}`: `T_0 T_0 V_d = T_0 V_k` for some `k` only for
`d ≤ 9` and `d = 12, 13` (not for `d = 10, 11, 14, 15, 16`), and `T_1 T_0 V_d` is of the form
`T_1 V_k` only for `d ≤ 2` and `d = 4, 5`. `$PY closure.py 16`.

**F5 [data, d ≤ 32].** Shifting doubles the degree at most: if `φ ∈ V_k` then
`φ∘shift ∈ V_{2k}` (`shift` drops the lowest digit), and `2k` is the least such bound for the
space `V_k`. I could not prove this; the mod-2 reduction of the dual statement is easy (Frobenius
on `F_2[x,y]`), the 2-adic statement is not.

**F6 [proved identity + data].** Individual functions can do better than doubling. With
`u = e_2/2`, `w = e_3/8`, `s = e_3(e_2+2)/64` (the three elements of `../NOTES.md` §3) and
`ρ` = rainbow indicator of three consecutive digits:

    u ≡ [c_0 ≠ c_1],     w ≡ ρ(c_0,c_1,c_2),     s ≡ ρ(c_0,c_1,c_2) + ρ(c_1,c_2,c_3)   (mod 2)

(`$PY rainbow.py`: exact check on all 19683 nine-digit points; the first two are in the old
notes.) So `ρ∘shift ≡ s - w` has degree 5, not 6, and the element `e_3(e_2+2)/64` *is* the
shifted rainbow. **[data]** `ρ∘shift^j` has degree `3, 5, 9, 17` for `j = 0..3`, i.e. `2^{j+1}+1`.

---

## 6. Generators: `Int(D_2)` as a binomial ring

`Int(D)` is a binomial ring: `f` integer valued ⇒ `C(f,n)` integer valued. 2-locally this is
closure under `δ(f) = f(f-1)/2` (**[lit]** J. Elliott, *Binomial rings, integer-valued
polynomials, and λ-rings*, JPAA 2006), and `δ(f) mod 2` is the second binary digit of the value
of `f`. The binomial ring generated by `a, b` alone is `Z_(2)[C(a,i)C(b,j)]`. Question 3 becomes:
which seeds are needed besides `a, b`?

**Definition.** `𝒢_d` = span of all products `δ^{k_1}(f_1)⋯δ^{k_m}(f_m)` with `f_i ∈ Int_{e_i}`,
`Σ 2^{k_i} e_i ≤ d`, every factor of filtered degree `2^{k_i}e_i < d`. Put
`σ(d) = dim Int_d / (𝒢_d + 2·Int_d)`: the number of new generators needed in degree `d`,
*inside the degree filtration*.
**[proved]** `σ(d)` does not depend on choices: if seeds have been chosen in degrees `< d` so
that monomials in their `δ`-iterates span `Int_k` for `k < d`, then those monomials of filtered
degree ≤ d span `𝒢_d`, because `δ(x+y) = δx+δy+xy`, `δ(xy) = xδy + yδx + 2δxδy` and
`δ(cx) = c^2δx + δ(c)x` rewrite `δ` of a combination of monomials as a combination of monomials
without raising the filtered degree. Squares are not needed mod 2 (`g^2 = g + 2δg`). So `σ(d)` is
an `F_2` rank, computed by `gens.py` with exact values of the basis on a certified sample.

**[certified]** `σ(d)`, `d = 1..32` (`$PY gens.py 32`, 30 s; `gens.py 16` 1 s):

    2 1 1 0 1 0 0 0 1 0 1 0 0 1 0 0 | 2 1 2 1 2 1 1 2 | 1 1 1 4 3 3 1 1

* degrees 1,2,3,5: `a, b`; `ab/2`; `e_3/8`; `e_3(e_2+2)/64` — the elements already in the notes
  (σ(4) = 0, σ(5) = 1 reproduces the "20 of 21" of `../experiments/algtest.py`).
* **the family `2^k + 1`** (degrees 2, 3, 5, 9, 17; leading monomial `a·b^{2^k}`, exponent
  `k+1`): these are the shifts of the rainbow, `ρ∘shift^{k-1}` (and `u` for `k = 0`).
  **[certified]** for `k ≤ 4`: `gens.py` prints, at degree `2^k+1`, that `ρ∘shift^{k-1}` lies in
  `V_{2^k+1}` and outside the span generated by the seeds of lower degree (lines "probe"); in
  degrees 3, 5, 9 it is the only new seed, in degree 17 one of two. This is the one recursive
  family I can name; that it continues for all `k` is a conjecture.
* degrees 11, 14 and then every degree from 17 on need further seeds, 28 in all up to degree 32,
  with no visible rule. F2/F3 first fail at 14, a seed degree, but the exceptional degrees of
  F2/F3 and the seed degrees are not the same sets (16 is irregular and has no seed; 18, 23, 24
  have seeds and are regular), so this is a coincidence in time, not an explanation.

So: there is a recursive family (iterated shifts of `e_3/8`), but `δ` plus that family does not
generate, and the number of extra seeds grows. A `δ`-structure alone is not the right closure.
A natural next closure — `δ` together with a degree-doubling lift of `shift` (F5) — is not
defined on polynomials (the lift is only determined mod 2), so I could not test it the same way.

Caveat (Codex's, unchanged): all of this is generation *within the degree filtration*. `σ(d) > 0`
does not show that the binomial ring generated in lower degrees misses elements of `Int_d`; they
might be reachable through higher-degree products with cancelling top terms.
`S_3`-closure of the seeds was not tested (it needs polynomial coefficients, `gens.py` only
carries values).

---

## 7. What is open, and where I would look next

1. Does a twisted self-similar ordering (§2.3) exist to all degrees? A positive answer with a
   regular class word would be the closed form. The untwisted case is dead.
2. F1 (`dim T_c V_d` = nearest integer to `(d+2)^2/6`) and F4 are clean, hold to `d = 32`
   through all the irregular degrees, and have no proof. F5 (shift doubles degree) likewise.
3. The seeds of §6 beyond the rainbow family: is there a second operation (besides `δ`) under
   which finitely many seeds suffice?
4. Level-table row 6 beyond degree 32 needs `Int_63` (2080 basis elements); with the present
   code that is roughly an hour and 4+ limbs. Not attempted.

## 8. Files

| file | purpose |
|---|---|
| `core.py` | certified basis, pivots, transfer matrices `M_c`, `sig` of any point; `core.py r d [--nocache]` |
| `f2.py` | `F_2` subspace routines |
| `check_codex.py` | re-verification with Codex's exact certificate |
| `lexgreedy.py` | canonical nested universal sets (§2.1) |
| `greedy.py` | greedy degrees for other point orders (§2.1) |
| `candidates.py` | closed-form candidates and their rank deficits (§2.4, §2.5) |
| `selfsim.py`, `selfsim2.py`, `selfsim3.py`, `selfsim_show.py` | self-similar orderings (§2.3) |
| `grids.py`, `linegrid2.py`, `nestedgrid.py` | grids on parallel lines (§2.4) |
| `levels.py`, `tail3.py` | level and restriction tables (§4) |
| `facts.py`, `rainbow.py`, `classrestr.py`, `closure.py` | F1–F6 and the failed attempts (§5) |
| `gens.py` | binomial-ring seeds (§6) |
