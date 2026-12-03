# Small-test-set ("zero–one") principles as one tool

Question: three results in or near this workspace say "two expressions agree everywhere as soon
as they agree on a small fixed set of inputs" — the 0–1 principle for comparator networks, the
`C(r+d,d)` universal points for polynomial MBA (`../bit-arithmetic/NOTES.md` §4, §4c), and the pair test for
owned choice (`~/workspace/KFOL`, `overleaf/sections/algebra-tests.tex`). Are they one theorem,
can the test set be computed, and what else does the theorem give?

Status tags: **[proved]** proof in this file · **[verified, range]** machine-checked on the stated
range · **[data]** computed, no proof · **[known, ref]** in the literature (§9) · **[open]**.
Nothing here is claimed new; "not found" means the search of §9 did not find it.

## 0. Answers in brief

1. **One statement, three mechanisms.** There is a single statement (Theorem 0, §1): a set of
   inputs `X` is a test set iff evaluation at `X` is injective on the free object, iff every other
   evaluation `ev_a` *factors through* restriction to `X` by a "reconstruction map" `Φ_a`, which is
   then automatically a homomorphism. It is a tautology. What differs between the instances is
   the shape of `Φ_a`, and this is where the content lies:
   * **transport** — `Φ_a` is, per subdirectly irreducible quotient, one coordinate followed by a
     homomorphism (0–1 principle; owned choice without internal renaming). In a
     congruence-distributive variety this is the *only* way: Theorem CD (§2.1) is an exact,
     finite criterion.
   * **join** — `Φ_a` is a union of several coordinates (owned choice with renaming; §2.2).
   * **span** — `Φ_a` is a linear combination of coordinates (MBA; §2.3). Over `Z/2^n` this is
     again the only way (Lemma S).
   So 1 and 3 are HSP-type corollaries, 2 is not, and beyond Theorem 0 the unification is a
   common definition and a common algorithm, not a common proof.
2. **A criterion that runs** (`ta.py`, `run_all.py`, §4): exact minimal test domains at a given
   arity or term size for any finite algebra; exact *uniform* answer (all arities) for
   lattice-based and majority algebras by Theorem CD, and for any algebra by arity `|A|`
   (Lemma I). Results table in §4.
3. **New instances** (§5–§7):
   * *Unsigned saturating arithmetic is Łukasiewicz logic* (Theorem W): an identity in
     `uadd.sat, usub.sat, umin, umax, ~, 0, MAX` holds at every width iff it holds over the reals
     in `[0,1]`, iff it holds at one width `w` with `2^w − 1 > q^n·L/2`; validity at width `w`
     passes to width `w'` exactly when `w' | w`; and inside one width *no* input can be omitted.
   * *Two-bit principle* (Theorem O): identities in `smin, smax, neg, abs` (no constants) hold at
     every width iff they hold on 2-bit integers; with arbitrary constants, at a fixed width, they
     hold iff they hold on `{MIN, MIN+1, 0, MAX}` (three values `{MIN, 0, MAX}` for saturating
     negation). Adding bitwise not destroys this completely.
   * *Intervals* (Theorem V): identities in `min, max, −, |·|, hull` over intervals hold iff they
     hold on the four intervals `[lo,lo], [lo,hi], [0,0], [hi,hi]`.
   * *A 0–1–…–(k−1) trade-off* (Theorem P): the least number of test vectors over a `k`-element
     chain is a chain-cover number; `2^n − 2` for `k = 2`, `2^{n−1} − 1` for `k = 3`,
     `C(n,⌊n/2⌋)` for `k ≥ n`.
4. **Limits** (§8): in a congruence-distributive variety a subdirectly irreducible algebra has no
   proper test domain at all (MV-chains, saturating `+/min/max`, Kleene's 3-element algebra);
   truncated min-plus needs about `m/4` values and `(N; min, +)` has no finite test domain.

Files: `ta.py` (library), `algebras.py` (tables), `run_all.py` → `out/results.txt`,
`saturating_widths.py` → `out/saturating_widths.out`, `order_fragments.py`, `kfol_reconstruction.py`,
`self_injective.py`. Commands in §11.

---

## 1. The one statement

**Setting.** `Ω` is a set of *points*, `M` a set of *expressions*, and each `ω ∈ Ω` gives an
equivalence `≡_ω` on `M` ("the two expressions take the same value at `ω`"). `X ⊆ Ω` is a
**test set** if `⋂_{x∈X} ≡_x = ⋂_{ω∈Ω} ≡_ω`. The cases used below:

* (a) `A` an algebra, `M = T_n` the terms in `n` variables, `Ω = A^n`. Write `Th(a) = ker(ev_a)`,
  `F_n = T_n/⋂_a Th(a) ≅ Clo_n(A) ≤ A^{A^n}` (the free algebra of `V(A)` on `n` generators, as
  the algebra of `n`-ary term functions).
* (b) the same with `M` = terms of size ≤ `s`;
* (c) `Ω = ⨆_m A_m^n` for a family of algebras (all chain lengths, all word sizes at once);
* (d) `M` a module of functions `Ω → R` (polynomials of degree ≤ `d` on carry-free tuples, `R = Z/2^n`).

A set of *values* `D ⊆ A` is an **`n`-test domain** if `D^n` is a test set in case (a), and a
**uniform test domain** if this holds for every `n`.

**Theorem 0 [proved; a tautology].** Put `cl(X) = {a ∈ Ω : ≡_a ⊇ ⋂_{x∈X} ≡_x}`.

1. `cl` is a closure operator on `Ω`, and `X` is a test set iff `cl(X) = Ω`.
2. In case (a): `a ∈ cl(X)` iff there is a map `Φ_a` from `F_n|_X = {f|_X : f ∈ Clo_n(A)} ≤ A^X`
   to `A` with `f(a) = Φ_a(f|_X)` for all `f`; and every such `Φ_a` is a homomorphism onto
   `Sg(a_1..a_n)`. Equivalently: `X` is a test set iff restriction `F_n → A^X` is injective, iff
   `F_n` embeds in `∏_{x∈X} Sg(x)` by evaluation, iff the subalgebra of `A^X` generated by the `n`
   restricted projections is free in `V(A)` on those generators.
3. `X` is a test set iff it meets every *difference set* `Δ(f,g) = {ω : f(ω) ≠ g(ω)}`, `f ≢ g`.
   So minimal test sets are the minimal transversals of the hypergraph of (inclusion-minimal)
   difference sets, and a point lies in every test set iff `{ω}` is a difference set.

*Proof.* (1) is the usual Galois closure. (2) `f|_X = g|_X` means `(f,g) ∈ ⋂_X Th(x)`, so `Φ_a` is
well defined iff `Th(a) ⊇ ⋂_X Th(x)`; it is a homomorphism because both restriction and `ev_a`
are, and its image is `ev_a(F_n) = Sg(a)`. (3) restates the definition. ∎

**Lemma I (arity `|A|` suffices) [proved].** For a finite algebra `A` with `m` elements, `D` is a
uniform test domain iff `D^m` is a test set for `m`-ary identities.

*Proof.* Let `s ≠ t` at `a ∈ A^n`. Let `b` list the distinct values of `a` (`m' ≤ m` of them),
`a_i = b_{π(i)}`, and substitute `x_i ↦ x_{π(i)}`: the `m'`-ary terms `s', t'` differ at `b`.
An `m'`-ary identity is an `m`-ary one with dummy variables, so `s' ≠ t'` at some `d' ∈ D^{m'}`,
and `d_i = d'_{π(i)}` is a point of `D^n` where `s ≠ t`. ∎

So for one finite algebra everything is decidable: compute `Clo_m(A)` and test injectivity of
restrictions. The cost is doubly exponential (`|Clo_m(A)| ≤ |A|^{|A|^m}`), which is why the
structural criteria of §2 matter.

**Remark (variety generation is not enough).** If `D` is a subalgebra, `D` is a uniform test
domain iff `Id(D) = Id(A)` iff `A ∈ HSP(D)` — the classical reading of the 0–1 principle. For a
general subset the condition `V(Sg(D)) = V(A)` is necessary but far from sufficient: in the
owned-choice algebra the singletons generate everything, yet the pairs cannot be omitted. The
right objects are *marked* algebras `(Sg(x); x_1..x_n)`: `Th(a) ⊇ Th(x)` iff `x_i ↦ a_i` extends
to a homomorphism `Sg(x) → Sg(a)`.

## 2. Three mechanisms

### 2.1 Transport, and the exact criterion in congruence-distributive varieties

**Lemma T′ (transport) [proved].** Let `h_j : A → Q_j` be homomorphisms that are jointly
injective, and `D_j ⊆ Q_j` uniform test domains of the `Q_j`. If `D ⊆ A` satisfies
`h_j(D) ⊇ D_j` for all `j`, then `D` is a uniform test domain of `A`. In particular
(**Lemma T**, `D_j = Q_j`): if congruences `θ_j` intersect in equality and `D` meets every class
of every `θ_j`, then `D` is a uniform test domain. Both statements survive adding arbitrary
constants to the signature (in T′, with `D_j` a test domain for `Q_j` with the image constants).

*Proof.* If `s(a) ≠ t(a)`, some `h_j` separates them, so `s ≈ t` fails in `Q_j` at `h_j(a)`,
hence at some `q ∈ D_j^n`; choose `d_i ∈ D` with `h_j(d_i) = q_i`. Then
`h_j(s(d)) = s(q) ≠ t(q) = h_j(t(d))`. Constants are respected by every homomorphism. ∎

**Theorem CD (exact criterion) [proved].** Let `A` be finite with `V(A)` congruence distributive
(for instance: lattice operations or a majority operation among the terms).

* (a) `X ⊆ A^n` is a test set iff for every `a ∈ A^n` and every subdirectly irreducible quotient
  `h : Sg(a) ↠ Q` there are `x ∈ X` and a homomorphism `g : Sg(x) → Q` with `g(x_i) = h(a_i)` for
  all `i`. ("If" holds in every variety.)
* (b) `D ⊆ A` is a uniform test domain iff for every subalgebra `B ≤ A` and every subdirectly
  irreducible quotient `h : B ↠ Q` there is an injective `δ : Q → D` such that `δ(q) ↦ q` extends
  to a homomorphism `Sg_A(δ(Q)) → Q`. (`δ(q)` need not lie in `B`. For `n`-test domains: the same
  with `B = Sg(G)`, `|G| ≤ n`, and `δ` defined on `h(G)`.)
* (c) Hence `|D| ≥ |Q|` for every such `Q`; in particular **a subdirectly irreducible `A` has no
  proper uniform test domain.**

*Proof.* Let `F = Clo_n(A)` (finite) and `θ_a = ker(ev_a : F → A)`, so `F/θ_a ≅ Sg(a)`,
`⋂_a θ_a = 0`, and `X` is a test set iff `⋂_{x∈X} θ_x = 0`.

(a, ⇐) Let `f ≠ g` in `F`, say `f(a) ≠ g(a)`. `Sg(a)` is a subdirect product of subdirectly
irreducibles (Birkhoff), so some SI quotient `h` has `h f(a) ≠ h g(a)`. With `x, g'` as in the
statement, `g'∘ev_x` and `h∘ev_a` are homomorphisms `F → Q` agreeing on the generators, hence
equal; so `g'(f(x)) ≠ g'(g(x))` and `f(x) ≠ g(x)`.

(a, ⇒) Given `a, h`, the congruence `μ = ker(h∘ev_a)` of `F` is meet-irreducible. `Con(F)` is
distributive, and in a distributive lattice a meet-irreducible is meet-prime
(`μ ≥ α∧β ⇒ μ = (μ∨α)∧(μ∨β) ⇒ μ ∈ {μ∨α, μ∨β}`). As `⋂_{x∈X} θ_x = 0 ≤ μ` is a finite meet, some
`θ_x ≤ μ`, and the induced map `Sg(x) ≅ F/θ_x → F/μ ≅ Q` is the required `g`.

(b, ⇒) Enumerate `B` as `a ∈ A^n`, apply (a) to `X = D^n`, and for each `q` pick one `i(q)` with
`h(a_{i(q)}) = q`; `δ(q) = x_{i(q)}` is injective because `g(δ(q)) = q`, and `g` restricts.
(b, ⇐) For `a ∈ A^n` and `h : Sg(a) ↠ Q` put `x_i = δ(h(a_i))` and restrict the homomorphism to
`Sg(x)`; apply (a, ⇐). (c) Take `B = A`, `h = id`: `δ : A → D` is injective. ∎

Only distributivity of `Con(F)` is used; Jónsson's lemma [known, §9] gives the same picture
from the other side (the SI members of `V(A)` are in `HS(A)`).

*What the criterion says in words:* in a congruence-distributive variety a test set must
dominate each "maximal marked subdirectly irreducible" **individually, by a single test point**.
That is the transport mechanism, and nothing else can happen. `ta.cd_criterion` implements
(b); `run_all.py` confirms it against brute force over `Clo_n(A)` for `n ≤ 3` on 28 algebras
**[verified]**.

### 2.2 Join reconstruction (owned choice with renaming)

`A^sym` (nonempty sets of `K ≥ 3` players, owned choices, role permutations, constants) is
subdirectly irreducible (KFOL, appendix on congruences), so no Lemma T argument can produce a
proper test domain. The KFOL proof (status cells; "on a cell a term is `C ∪ ⋃_j ⋃_{π∈P_j} πS_j`")
gives, in the language of Theorem 0:

**Proposition J [proved from KFOL's provenance lemma; verified].** For every term function `f` of
`A^sym` and every valuation `S`,

    f(S_1..S_n) = ⋃ { f(P_1..P_n) : P_i = S_i if |S_i| ≤ 2, else P_i a 2-element subset of S_i }.

So `Φ_S` is the union of the coordinates indexed by the pair-shrinkings of `S`: a join of
*several* test points; no single one dominates.

*Proof.* The shrinkings stay in the status cell of `S` (singletons untouched, ambiguous stays
ambiguous). On the cell both sides are given by the same formula `C ∪ ⋃_j ⋃_{π∈P_j} πS_j`, which
commutes with unions in each ambiguous `S_j`, and every set with ≥ 2 elements is the union of its
2-element subsets. ∎ `kfol_reconstruction.py` checks it on all unary term functions for `K = 3`
(131 with constants, 751 with constants and renaming) and `K = 4` (6575, constants only; with
renaming there are more than 60,000 and the run stops), and on the 1387 binary terms of size ≤ 4
for `K = 3` with renaming: no failure.

**Corollary [proved].** `V(A^sym)` is not congruence distributive: it is subdirectly irreducible
and has the proper uniform test domain `{S : |S| ≤ 2}`, contradicting Theorem CD (c). (Also a
consequence of KFOL's non-finite-basis theorem and Baker's finite basis theorem.)

Without internal renaming the mechanism *is* transport: the `K` "views" are congruences meeting
in equality and Lemma T gives KFOL's `K+2` values (`run_all.py` re-derives this for `K = 3, 4`).

### 2.3 Span (modules; the MBA instance)

**Lemma S [proved; verified by `self_injective.py`].** Let `R = Z/p^k` (or any self-injective
ring), `M` an `R`-module of functions `Ω → R`, `X ⊆ Ω` finite. Restriction
`M → R^X` is injective iff for every `a ∈ Ω` the functional `ev_a|_M` is an `R`-linear
combination of the `ev_x|_M`, `x ∈ X`.

*Proof.* (⇐) clear. (⇒) `Φ_a = ev_a∘res^{-1} : M|_X → R` is `R`-linear on a submodule of `R^X`;
`R` is injective as a module over itself (Baer: a map `(p^j) → R` sends `p^j` to an element
killed by `p^{k−j}`, i.e. to a multiple of `p^j`), so `Φ_a` extends to `R^X → R`, which is a
linear combination of coordinates. ∎

So for a *fixed* width `n` every test set for degree-≤`d` polynomial MBA is automatically a
spanning set — the "stronger linear-algebra statement" that `../bit-arithmetic/tests/test_mbatool.py` checks is
equivalent to the test-set property. Over `Z` or `Z_(2)` the equivalence fails (`M = {(u, u+2v,
u+v)}`, `X` the first two coordinates), and that is exactly the extra requirement in Theorem B′:

**Proposition B [proved; restates Evrard's criterion, known].** A finite `X ⊆ D_r` is a test set
for degree-≤`d` polynomials at *every* width iff it tests integer-valuedness: `P ∈ Q[t]_{≤d}`,
`P(X) ⊆ Z_(2)` ⇒ `P(D_r) ⊆ Z_(2)`. For `|X| = C(r+d,d)` this says `ev_X : Int_d(D_r) → Z_(2)^X`
is an isomorphism (a valuation ordering).

*Proof.* (⇐) If `P ∈ Z[t]` vanishes mod `2^n` on `X` then `P/2^n` is integer valued on `X`, hence
on `D_r`. (⇒) Write `P = P_0/(2^n u)`, `u` odd, `P_0 ∈ Z[t]`; `P_0 ≡ 0 mod 2^n` on `X`, hence on
all `n`-bit carry-free tuples, hence on `D_r` (the value mod `2^n` depends on the point mod
`2^n`, and reduction preserves carry-freeness). ∎

### 2.4 Is it one theorem?

Honestly: one definition, one closure operator, one algorithm — and three unrelated reasons why
`Φ_a` exists.

| | free object | `Φ_a` | exactness | "same set for the whole family" because |
|---|---|---|---|---|
| 0–1 principle | free distributive lattice | a coordinate, then a lattice homomorphism to **2** | Theorem CD | all chains generate one variety |
| owned choice, no renaming | `Clo_n(A)` | a coordinate, then a "view" | Lemma T (sufficient) | — |
| owned choice with renaming | `Clo_n(A^sym)` | union of coordinates | KFOL's proof | — |
| polynomial MBA | degree-≤`d` functions on `D_r` | `Z/2^n`-linear combination | Lemma S | one `Z_(2)`-lattice, reduced mod `2^n` |
| saturating arithmetic (§6) | free MV-algebra | — (no proper test set per width) | Theorem CD | density of `(2^w−1)`-ths in `[0,1]` |

The first and fourth rows are the two extremes of commutator theory (neutral / abelian), and I
know no statement between Theorem 0 and these that covers both. The owned-choice row with
renaming belongs to neither; the Fitch operation, on the evidence of §4, behaves like it.

## 3. The three instances as corollaries

**3.1 Zero–one principle [known, Knuth; Goodstein].** For a chain `C` with `min, max` and any two
elements `u < v`: `{u,v}` is a uniform test domain. *From Theorem CD (b):* a subalgebra `B` of a
chain is a chain, its SI quotients are the cuts `h : B ↠ 2`, and `δ(0) = u, δ(1) = v` extends to
the homomorphism `{u,v} ≅ 2`. `{u}` alone never works (terms are idempotent). For comparator
networks apply it to "output `i` ≤ output `i+1`", i.e. `min(s_i, s_{i+1}) ≈ s_i`. With constants
in the signature (clamps), Lemma T with all cuts gives `D = {bottom, top}` — Goodstein's theorem
that a lattice polynomial function on a bounded distributive lattice is determined on `{0,1}^n`.

**3.2 Owned choice [KFOL].** Without renaming: Lemma T with the `K` views (§2.2). With renaming:
Proposition J. Necessity of every singleton and pair is the hitting-set half of Theorem 0 (3):
KFOL exhibits unary terms whose difference set is one value, and `run_all.py` finds the same:
at arity 1 the essential values are exactly the 6 sets of size ≤ 2 for `K = 3` (131 unary term
functions with constants, 751 with constants and renaming — 131 is the count in the KFOL
report), and for `K = 4` with constants (6575 unary term functions, again KFOL's count) the
minimal 1-test domains are the 4 singletons plus ambiguous sets with empty intersection, e.g. two
disjoint pairs **[verified]**.

**3.3 Polynomial MBA [../bit-arithmetic, ../bit-arithmetic/lean].** Case (d) of §1 with Lemma S (fixed width) and
Proposition B (all widths). Hypothesis needed: the ring is self-injective (bounded degree is
what makes a *finite* test set possible, not what makes the lemma true). Theorem B (light test set) is a different kind of
statement — an explicit spanning set, proved by a Möbius/finite-difference triangularity — and is
not a corollary of anything here.

**3.4 Fitch parsimony (test of the framework only) [verified, K = 3, arity ≤ 3].** `ta.py` on
`S∗T = S∩T` if nonempty else `S∪T`, `K = 3`: `|Clo_3| = 4968`, and the unique minimal 3-test
domain is the six sets of size ≤ 2 (at arity 2 there are only 5 term functions and 21 minimal
domains of size 3, so the pair phenomenon first shows at arity 3). No theory attempted here.

## 4. The criterion that runs

`ta.py` (numpy; functions are rows of an `S × |A|^n` table):

| function | what it decides | exact? |
|---|---|---|
| `free_algebra(A, n)` | `Clo_n(A)` by closure (operations of any arity) | yes (rows compared exactly; hashes only locate candidates) |
| `terms_by_size(A, n, s)` | functions of terms with ≤ `s` leaves (operations of any arity) | yes |
| `minimal_domains(A, F, n)` | essential values and **all** inclusion-minimal test domains for the functions `F` | yes |
| `min_point_test_set(F)` | essential points, a minimum test set of points (hitting set, z3) | yes |
| `transversal_certificate(A, D)` | Lemma T | sufficient |
| `cd_criterion`, `cd_minimal_domains` | Theorem CD (b), all minimal uniform test domains | **exact if `V(A)` is congruence distributive**; sufficient otherwise |
| `uniform_by_arity(A)` | Lemma I | exact, any algebra, feasible for `|A| ≤ 3` |

"Does a bounded-size value set suffice for every `n`?" is therefore decided exactly for every
lattice-based or majority algebra (seconds, up to ~10 elements), exactly for 3-element algebras,
and otherwise bounded from below by arities 1–3 and from above by Lemma T. For identities up to
term size `s`, pass `np.concatenate(terms_by_size(A, n, s))` instead of `free_algebra(A, n)` to
`minimal_domains` or `min_point_test_set` (`run_all.size_report` does this for owned choice:
with terms of size ≤ 2 three singletons suffice, from size 3 on all six sets of size ≤ 2 are
needed).

**Results** (`python run_all.py`, 2.5 min; full output `out/results.txt`). "min" = least size of a
uniform test domain; "bounded?" refers to the family as its parameter grows.

| algebra | elements | min uniform test domain | how | bounded? |
|---|---|---|---|---|
| chain, `min,max` (2, 3, 5 elements) | `m` | 2 — any two elements | CD exact | **yes (2)** [known] |
| Kleene chains `min,max,¬` (3, 4, 6) | `m` | 3 — e.g. `{0, x, top}`; all of it for `m = 3` | CD exact | **yes (3)** |
| Łukasiewicz `Ł_3`, `Ł_4` (`⊕, ¬`) | `m+1` | everything | CD exact | **no** — every chain is simple (§8) |
| saturating `⊕, min, max` on `{0..m}`, `m ≤ 5` | `m+1` | everything (already at arity 2) | CD exact | **no** — subdirectly irreducible (§8) |
| the same with saturating `⊖` (`m = 3`) | 4 | everything | CD exact | no |
| truncated min-plus `{0..m}`, `m ≤ 9` | `m+1` | arity 2: `{0, 1, …, ⌊m/2⌋, m}`; `m = 2`: everything (Lemma I) | brute force | **no** (Prop. M, §8) |
| 2-element majority | 2 | both | CD exact = Lemma I | — |
| median of the 3-chain | 3 | 2 — any two | CD exact = Lemma I | yes |
| 3-element dual discriminator; "majority else first" | 3 | everything (from arity 3) | CD exact = Lemma I | — (simple) |
| owned choice `K = 3`, constants (± renaming) | 7 | the 6 sets of size ≤ 2 | arity 1 + Lemma T / KFOL | grows as `K(K+1)/2` resp. `K+2` [KFOL] |
| owned choice `K = 4`, constants | 15 | 6: singletons + two disjoint pairs | arity 1 + Lemma T | |
| owned choice `K = 3`, no constants, no renaming | 7 | arity ≤ 2: singletons + one pair | brute force | [open beyond arity 2] |
| Fitch `K = 3` | 7 | arity 3: the 6 sets of size ≤ 2 | brute force | [other agent] |
| signed ints, `smin, smax`, saturating `neg` (2, 3, 4 bits) | `2^w` | 3 — `{MIN, 0, MAX}` | CD exact (`w ≤ 3`), Lemma T all `w` | **yes (3)** (§7) |
| signed ints, `smin, smax`, wrapping `neg` (± `abs`) | `2^w` | 4 — `{MIN, MIN+1, 0, MAX}` | CD exact (`w ≤ 3`), Lemma T all `w` | **yes (4)** (§7) |
| the same with every element as a constant (`w = 3`) | 8 | the same 3 resp. 4 values, now unique | CD exact | yes |
| intervals over `{−1,0,1}`, `min, max, −` (± hull, ± all constants) | 6 | 4 — `[−1,−1], [−1,1], [0,0], [1,1]` | CD exact | **yes (4)** (§7) |
| 2-element Boolean algebra | 2 | both; all `2^n` points essential | CD exact | — |

Cross-checks built into the run: free-algebra sizes against known values (free distributive
lattices 1, 4, 18, 166; free Kleene algebras 4, 82; free algebras of `V(Ł_3)`: 12, 3888
`= 2^4·3^5`; Boolean 4, 16, 256); Theorem CD against brute force at every computed arity
(all agree); Lemma I against Theorem CD on the 3-element majority algebras (agree).

Some arity-by-arity facts worth seeing once **[verified]**: Kleene's 3-element algebra needs only
`{0,1}` at arity 1 and all three values from arity 2; the dual discriminator needs two values at
arity 2 and three at arity 3; saturating `⊕,min,max` needs only the value 1 at arity 1 and
everything at arity 2. A test at low arity says nothing about the uniform answer — the reason
for Lemma I and Theorem CD.

## 5. Test sets of points: a 0–1–…–(k−1) trade-off

Theorem CD (a) also answers "how many test *vectors*", not just which values.

**Theorem P [proved; verified n ≤ 4].** Let `C` be a `k`-element chain, `k ≥ 2`, with `min, max`.
`X ⊆ C^n` is a test set for `n`-variable identities iff every nonempty proper `U ⊂ {1..n}` is an
upper cut `{i : x_i ≥ c}` of some `x ∈ X`. Hence the least size of a test set is

    τ(n,k) = least number of chains with ≤ k−1 members covering the nonempty proper subsets of {1..n},

and `τ(n,2) = 2^n − 2`, `τ(n,3) = 2^{n−1} − 1` (`n ≥ 3`), `τ(n,k) = C(n,⌊n/2⌋)` for `k ≥ n ≥ 2`.

*Proof.* In Theorem CD (a) the SI quotients of `Sg(a)` are its cuts, so `(h(a_i))_i` is the
indicator of an upper cut `U` of `a`, nonempty and proper; a homomorphism `g : Sg(x) → 2` with
`g(x_i) = 1 ⇔ i ∈ U` exists iff `U` is an upper cut of `x`. Every nonempty proper `U` occurs
(take `a` = its indicator). A point `x` with `r ≤ k` distinct values has `r − 1` upper cuts,
forming a chain, and every chain `U_1 ⊃ … ⊃ U_r` (`r ≤ k−1`) is the cut set of `x_i = #{j : i ∈ U_j}`.
`k = 2`: singletons. `k ≥ n`: all chains are allowed, and the minimum chain cover equals the
width `C(n,⌊n/2⌋)` (Dilworth, Sperner). `k = 3`: a chain covers at most 2 sets, and there is a
perfect matching by comparable pairs: `U ↔ U ∪ {n}` for `U ∌ n`, `U ∉ {∅, {1}, {1..n−1}}`,
together with `{n} ↔ {1,n}` and `{1} ↔ {1..n−1}`. ∎

`run_all.py` §4: minimum hitting sets computed from `Clo_n` are 2, 6, 3, 14, 7, 6 for
`(k,n) = (2,2), (2,3), (3,3), (2,4), (3,4), (4,4)`, equal to `τ(n,k)` computed independently.

Reading: "0–1–2 testing" halves the number of test vectors, and with `n` values one reaches
`C(n,⌊n/2⌋)` — for *equivalence of two min/max expressions*. For the property "is a sorting
network" the classical numbers are one less on each count that excludes sorted inputs:
`2^n − n − 1` binary vectors, `C(n,⌊n/2⌋) − 1` permutations [known, Chung–Ravikumar]. The same
argument gives, for the other rows of §4: in `Ł_3` and in the Boolean algebra every point is
essential; in Kleene's algebra 8 of the 9 points of `K_3^2` are.

## 6. New instance 1: unsigned saturating arithmetic is Łukasiewicz logic

Signature `Σ_sat`: `add` (`uadd.sat`: `min(MAX, x+y)`), `sub` (`usub.sat`: `max(0, x−y)`), `umin`,
`umax`, `~` (bitwise not `= MAX − x`), constants `0` and `MAX`. On `w`-bit words this is the
algebra `U_w` on `{0..2^w−1}`. Write `Ł(m)` for the same operations on `{0..m}` (cap `m`), so
`U_w = Ł(2^w − 1)`.

**Observation [known in substance; identification with machine arithmetic not found, §9].**
`Ł(m)` is term-equivalent to the `(m+1)`-element MV-chain (Łukasiewicz chain): `x ⊕ y = add`,
`¬x = ~x`, and conversely `sub(x,y) = ~(~x ⊕ y)`, `umin(x,y) = sub(x, sub(x,y))`,
`umax(x,y) = add(sub(x,y), y)`, `0 = sub(x,x)`. So the equational theory of unsigned saturating
arithmetic at width `w` is that of the MV-chain with `2^w` elements, and the whole theory of
MV-algebras applies.

For an identity `s ≈ t` let `n` = number of variables, `L` = total number of variable
occurrences in `s` and `t`, `q` = the larger number of occurrences on one side.
(Saturating multiplication by a constant `c` is a `c`-fold `add`; it counts `c` occurrences.)

**Theorem W.**

1. **(divisibility) [known: Komori 1981, Cor. 2.2].** `Id(Ł(m)) ⊆ Id(Ł(k))` iff `k | m`. Hence an
   identity valid at width `w` is valid at width `w'` whenever `w' | w`, and if `w' ∤ w` some
   identity is valid at width `w` and false at width `w'`.
2. **(rounding) [proved].** If `s ≈ t` fails in `Ł(d)` — or at a real point of `[0,1]^n` with
   common denominator `d` — then it fails in `Ł(m)` for every `m > d·L/2`: round
   `m·x*` to the nearest integers.
3. **(denominators) [proved here with `q^n`; known with a sharper bound, Aguzzoli–Ciabattoni].**
   If `s ≈ t` fails somewhere in `[0,1]` it fails in `Ł(d)` for some `d ≤ q^n`.
4. **(one width decides) [proved].** The following are equivalent: (i) `s ≈ t` holds at every
   width; (ii) it holds at infinitely many widths; (iii) it holds in `[0,1]` with truncated
   real addition (a linear-real-arithmetic query); (iv) it holds at one width `w` with
   `2^w − 1 > q^n·L/2`.
5. **(no test set inside a width) [proved].** For every `m` and `n`, the only test set for
   `n`-variable identities of `Ł(m)` is all of `{0..m}^n`: every input vector is essential.

*Proofs.* (1) If `k | m`, `x ↦ (m/k)x` embeds `Ł(k)` in `Ł(m)`. Conversely MV-algebras are
lattice-based, hence congruence distributive; `Ł(k)` is simple; so by Jónsson's lemma
`Ł(k) ∈ V(Ł(m))` forces `Ł(k) ∈ HS(Ł(m))`; the subalgebras of `Ł(m)` are the `Ł(d)`, `d | m`
(multiples of the least positive element), all simple. And `2^{w'}−1 | 2^w−1` iff `w' | w`.

(2) Work in `[0,1]` (divide by the cap). Each operation is 1-Lipschitz in each argument:
`|add(p,q) − add(p',q')| ≤ |p−p'| + |q−q'|`, the same for `sub`, `min`, `max`, and `~` is an
isometry. By induction a term changes by at most `Σ_i #_i·|y_i − x_i|` between `x` and `y`,
`#_i` the number of occurrences of `x_i`. At the failing point `x* ∈ (1/d)Z^n` both sides lie in
`(1/d)Z` (a subalgebra), so `|s − t|(x*) ≥ 1/d`. The nearest point `y ∈ (1/m)Z^n` has
`|y_i − x*_i| ≤ 1/(2m)`, so `|s−t|(y) ≥ 1/d − L/(2m) > 0`.

(3) Define the *pieces* `Λ(u)` of a term: `Λ(x_i) = {x_i}`, `Λ(~u) = {1 − p}`,
`Λ(add(u,v)) = {p+q} ∪ {1}`, `Λ(sub(u,v)) = {p−q} ∪ {0}`, `Λ(min/max(u,v)) = Λ(u) ∪ Λ(v)`,
`p ∈ Λ(u), q ∈ Λ(v)`: integer affine forms whose linear part has `ℓ¹`-norm ≤ the number of
occurrences in `u`. Let `H` be the hyperplanes `p + q = 1` (for `add`), `p = q` (for `sub`, `min`,
`max`) over all subterms of `s` and `t`, plus the facets of the cube. On each cell of this
arrangement every subterm equals one fixed piece (induction: the sign deciding the case is
constant on the cell), so `s − t` is affine on each closed cell; if it is not identically zero it
is nonzero at a vertex `v` of some cell. `v` is the solution of `n` independent equations from
`H`, an integer system whose rows have `ℓ¹`-norm ≤ `q` (or are unit vectors), so by Cramer and
Hadamard `v ∈ (1/D)Z^n` with `D = |det| ≤ q^n`, and `s ≈ t` fails in `Ł(D)`.

(4) (iii)⇒(i): each `Ł(m)` is a subalgebra of `[0,1]`. (i)⇒(ii) trivial. (ii)⇒(iii) and
(iv)⇒(iii): if (iii) fails then by (3) and (2) the identity fails in `Ł(m)` for all
`m > q^n L/2`. (i)⇒(iv) trivial.

(5) Theorem CD (a): `Sg(a) = Ł(d)` is simple, so the only SI quotient is the identity; a
homomorphism `g : Sg(x) → Sg(a)` with `g(x_i) = a_i` is injective (simple) and onto, hence an
isomorphism between two subalgebras of `Ł(m)` of the same size, i.e. of the same subset; it
preserves the order (`x ≤ y ⇔ sub(x,y) = 0`), so it is the identity and `x = a`. ∎

**What this means for a verifier.**

* *Bit-width-independent proof for free.* An all-width proof of a saturating identity is one
  quantifier-free linear-real-arithmetic query (`x_i ∈ [0,1]`, `add = min(1, x+y)`, …), NP-hard
  in general but independent of the width [Mundici 1987]. No induction on the width is needed.
* *Bounded widths are complete, with an explicit bound.* For two variables and at most 6
  occurrences per side, `q^n L/2 ≤ 216 < 255`: an exhaustive 8-bit check (65,536 inputs) proves
  the identity at every width. For 16 bits: `n = 2, q ≤ 40`; `n = 3, q ≤ 15`; `n = 4, q ≤ 9`.
* *Counterexamples transfer upward by rounding* (2), and *proofs transfer downward by
  divisibility only* (1): a proof at 64 bits covers 32, 16, 8, 4, 2, 1 bits but says nothing
  about 3, 5, 7, 24 or 48 bits; a proof at 8 bits says nothing about 16 bits unless the size
  bound of (4) is met.
* *No clever test vectors exist at a fixed width* (5). The "0–1 principle" for saturating
  arithmetic is false in the strongest possible sense; what replaces it is (4).

**Checks (`saturating_widths.py`, 6 s) [verified].** All pairs of terms with ≤ 11 leaves in one
variable (1691 distinct functions) and ≤ 5 leaves in two variables (1475 functions), caps
`1..10, 12, 15, 31, 63, 127`:

* (1): no identity valid at a cap fails at a divisor of it. Smallest separating examples found:
  valid at cap 3, false at cap 2 (`L = 6`): `0 = sub(add(x,x), max(~x, add(x, sub(x,~x))))`;
  **valid at 3 bits, false at 2 bits** (`L = 13`):
  `sub(x, ~add(x, sub(2x, ~2x))) = sub(x, ~sub(3x, ~3x))` (`2x = add(x,x)` etc.);
  among widths 1..8 it holds exactly at widths 1 and 3.
* (2): no violation of `m ≤ dL/2`; the largest observed `m/(dL/2)` is 0.5 **[data]** — the true
  constant may be `L/4`.
* (4): cap 127 exceeds `q^n L/2` for these sizes, so "equal at cap 127" is "valid at every
  width". Smallest *false* identity that nevertheless holds at all widths `≤ j`
  (one variable, total size = leaves + nots):

      j = 1: size 3   x = add(x,x)
      j = 2: size 6   0 = min(x, ~3x)
      j = 3: size 10  0 = min(x, ~7x)
      j = 4: size 12  0 = min(sub(x, ~2x), ~add(x, sub(2x, ~2x)))
      j = 5: size 21  sub(x, ~8x) = sub(x, ~9x)
      j = 6: none with both sides of size ≤ 11

  In two variables with both sides of size ≤ 5 every false identity already fails at 3 bits.
* An identity valid at widths 1 and 3 and at no other width:
  `~(7·(sub(x, ~2x) + sub(~2x, x))) = 0` — the left side is `max(0, 1 − 7|3x − 1|)`, nonzero
  exactly on `(2/7, 8/21)`, an interval that contains no multiple of `1/7` and a multiple of
  `1/m` for every other `m = 2^w − 1` **[proved; checked for `w ≤ 10`]**. Any identity valid at
  3 bits and false at 2 bits has `L ≥ 7` (rounding, as in (2), from thirds to sevenths)
  **[proved]**; the search above found one with `L = 13`.

**Outside the theorem.** The integer constant `1` (then every element is a constant and widths
are pairwise incomparable); wrapping operations; multiplication of two variables; *signed*
saturation (`sadd.sat` on `[−2^{w−1}, 2^{w−1}−1]` is the MV-chain with one extra constant
`2^{w−1}`, whose relative position `≈ 1/2 + 1/(2m)` changes with the width; the all-width
theory is not that of the limit) **[open]**.

## 7. New instance 2: order fragments of machine integers, and intervals

`S_w` = two's-complement `w`-bit integers `MIN = −2^{w−1}, …, MAX = 2^{w−1}−1` with `smin`, `smax`
and negation. Two negations occur in practice: *wrapping* (`neg(MIN) = MIN`) and *saturating*
(`neg(MIN) = MAX`). `abs(x) = smax(x, neg x)` is a term in either case (and gives the matching
`abs(MIN)`).

**Theorem O.** Let `w ≥ 2`.

1. **[proved; verified `w ≤ 5`]** *Wrapping negation.* For expressions in `smin, smax, neg, abs`,
   signum, the saturating negation as a second operation, **and arbitrary integer constants**:
   an identity holds for all `w`-bit inputs iff it holds on `{MIN, MIN+1, 0, MAX}^n`. Four values
   are necessary.
2. **[proved; verified `w ≤ 5`]** *Saturating negation only* (with `abs`, signum, arbitrary
   constants): `{MIN, 0, MAX}^n` suffices, and three values are necessary.
3. **(two-bit principle) [proved; verified arity ≤ 2, `w ≤ 4`]** For `smin, smax, neg, abs`
   without signum, with no constants or with the constants `MIN, MIN+1, 0, MAX`: an identity
   holds at every width `w ≥ 2` iff it holds for 2-bit integers `{−2,−1,0,1}`. The same for
   saturating negation, and for the complement fragments `umin, umax, ~` and `smin, smax, ~`:
   there the identities are those of Kleene algebras, and a test domain consists of **the two
   ends of the chain in the order that `min`/`max` use, plus any one other element**:
   `{0, x, MAX}` (`0 < x < MAX`, unsigned order) for `umin, umax, ~`, and `{MIN, x, MAX}`
   (`MIN < x < MAX`) for `smin, smax, ~`. (The first version of these notes gave `{0, x, MAX}` for
   both; in the signed order that is wrong — see "Corrections after review".)
4. **[proved]** With *both* `neg` and `~` every value is needed at every width.

*Proof.* (1) For `0 ≤ c ≤ MAX − 1` let `κ_c` have the classes `{MIN}`, `{x : MIN < x < −c}`,
`{−c..c}`, `{x > c}`. These are intervals, so `κ_c` is compatible with `smin, smax`; `neg` fixes
the first and third class and exchanges the other two; saturating negation differs only at
`MIN`, which it sends into the fourth class; signum sends each class into one class (for `c = 0`
the classes are `{MIN}`, the negatives, `{0}`, the positives; for `c ≥ 1` all its values
`−1, 0, 1` lie in the third class). `⋂_c κ_c` is
equality (`κ_0` separates signs, `κ_c` separates `c` from `c+1`). `D = {MIN, MIN+1, 0, MAX}` meets
every class of every `κ_c`. Lemma T. Necessity: the quotient `S_w/κ_c` is a 4-element chain
`MIN < L < M < H` with `neg` fixing `MIN, M` and exchanging `L, H`; a nontrivial congruence of it
containing `(MIN, L)` contains `(MIN, H)`, hence everything, and one containing `(L,M)` or
`(M,H)` contains both; so it has a least nontrivial congruence, is subdirectly irreducible, and
Theorem CD (c) gives `|D| ≥ 4`.

(2) Use `κ'_c` = `κ_c` with `MIN` merged into the second class (now `neg` exchanges the outer
classes), together with `θ` = `{MIN}` against the rest (compatible: `neg` maps everything into
the rest). `⋂ κ'_c ∩ θ` is equality and `{MIN, 0, MAX}` meets every class. Necessity: `S_w/κ'_0`
is Kleene's 3-element algebra, which is simple.

(3) `S_w/κ_c ≅ S_2` for every `c` (the 4-element chain above *is* `S_2`, with `MIN, MIN+1, 0, MAX`
going to `−2, −1, 0, 1`), so `S_2 ∈ H(S_w)` and `S_w` embeds in a power of `S_2`:
`Id(S_w) = Id(S_2)`. Saturating: the quotients are Kleene's algebra and the 2-element algebra
`S_w/θ`, both quotients of `S_2^{sat}`, which embeds in their product.

*Complement fragments.* Number the chain by ranks `0..m` in the order used by `min`/`max`
(`m = 2^w − 1` is odd); in both the unsigned and the signed order `~` is `i ↦ m − i`, a Kleene
chain without fixed point. Every subalgebra is again a Kleene chain. A Kleene chain with `r ≥ 4`
elements is not subdirectly irreducible (merging the two lowest and the two highest elements,
and merging all elements except the two ends, are congruences meeting in equality), so the
subdirectly irreducible quotients are the 2-element chain and Kleene's 3-element chain `K_3`
[Kalman]. Let `D = {e_0, x, e_1}` with `e_0, e_1` the two ends and `x` any other element. For a
quotient onto **2** take `δ(0) = e_0, δ(1) = e_1`. For a quotient onto `K_3` take
`δ = (e_0, x, e_1)`: `Sg(D) = {e_0, x, ~x, e_1}` and the map `e_0 ↦ 0`, `x, ~x ↦ ½`, `e_1 ↦ 1` is
monotone and commutes with `~`, hence a homomorphism. Theorem CD (b). Three values are needed
because `K_3` is a quotient for `w ≥ 2`, and the two-width statement follows as before (all
these chains generate the variety of `K_3`). The ends matter: in the signed order `{0, 1, MAX}`
satisfies `smax(t, ~t) = t` at each of its points, while at `t = −1` the left side is 0
(counterexample due to the reviewer). (Lemma T with the cuts `{x ≤ −c−1}, {−c..c−1}, {x ≥ c}`
does not apply directly, because `x` may fall into an outer class.)
(Signum is excluded here because `κ_0` and `κ_1` give two different expansions of the 4-element
quotient; with signum the same argument gives a *three*-bit principle, and indeed the number of
unary term functions is 12 at 2 bits and 48 at 3 and 4 bits.)

(4) `neg(~x) = x + 1` (wrapping) is a term. A congruence identifying `a < b` identifies the
interval `[a,b]` and all its translates, which overlap: the algebra is simple, and Theorem CD (c)
applies. ∎

`run_all.py`, `order_fragments.py` **[verified]**: the minimal uniform test domains computed by
Theorem CD have 3 values for saturating and 4 for wrapping negation at 2 and 3 bits (unique,
`{MIN,0,MAX}` resp. `{MIN,MIN+1,0,MAX}`, as soon as all constants are in the signature; without
constants there are several, e.g. `{−4,−1,2}`); the congruences of the proof are congruences of
the algebra with `abs`, signum, both negations and the four constants for `w ≤ 5`;
`|Clo_1|, |Clo_2|` are `6, 156` (saturating), `4, 2050` (wrapping), `4, 82` (`umin, umax, ~`) at
each of the widths 2, 3, 4, and `45` resp. `16, 327` with the four constants; with `neg` and `~`
together all values are required at 2 and 3 bits.

*Use.* The folklore "test `INT_MIN`, 0 and the extremes" is, for this fragment, a theorem with an
exact list: a rewrite rule over `smin/smax/neg/abs/clamp-to-constant` is correct at 64 bits iff it
survives `4^n` inputs. The fragment is small (no `+`), and item 4 shows how fragile it is.

**Theorem V (intervals) [proved; homomorphisms verified `k ≤ 3`].** Let `I_k` be the closed intervals with
endpoints in `{−k..k}` under endpoint-wise `min`, `max`, negation `−[a,b] = [−b,−a]`, interval hull,
and `|I| = max(I, −I, [0,0])` (the true interval absolute value), with arbitrary interval
constants. An identity holds on `I_k` iff it holds when every variable ranges over

    [−k,−k],   [−k,k],   [0,0],   [k,k].

Without constants, `Id(I_k) = Id(I_1)` for all `k ≥ 1`, and likewise for intervals over `Z` or
`R`: an identity holds for all real intervals iff it holds on `[−1,−1], [−1,1], [0,0], [1,1]`.

*Proof.* For `0 ≤ c < k` the map `g_c : {−k..k} → {−,0,+}` (`x < −c`, `|x| ≤ c`, `x > c`) is
monotone and commutes with negation, so `[a,b] ↦ [g_c a, g_c b]` is a homomorphism `I_k → I_1`;
these are jointly injective and map the four intervals onto `D_1 = {[−,−],[−,+],[0,0],[+,+]}`.
`D_1` is a uniform test domain of `I_1` even with all six elements as constants — computed
exactly by Theorem CD (`run_all.py`: it is then the unique minimal one). Lemma T′. For `R`: a
failing valuation lives in the finite subalgebra of intervals with endpoints in a finite
symmetric set, which is an `I_k`. ∎ Four values are necessary for every `k`: `I_1` is a subalgebra
of `I_k` and has a 4-element subdirectly irreducible quotient (found by `ta.cd_obligations`), so
Theorem CD (c) applies **[proved, with a computed quotient]**.

## 8. Limits

**L1. Subdirectly irreducible + congruence distributive ⇒ nothing can be omitted [proved,
Theorem CD (c)].** Natural examples, each with every value needed:

* every finite MV-chain `Ł(m)` — unsigned saturating arithmetic with bitwise not — and here even
  every input *vector* is needed (Theorem W.5). The variety of MV-algebras is generated by no
  finite algebra and has infinitely many finite simple members [known, Komori]; this is the
  model case of "no bounded test set because of an infinite family of subdirectly irreducibles".
* `({0..m}; saturating +, min, max)` without any negation: its congruences are interval
  partitions, and one that identifies `i < j` identifies `i + (m − j) < m` with `m`, hence
  `m − 1` with `m`; so there is a least nontrivial congruence. `run_all.py`: all `m+1` values
  are essential already at arity 2 for `m ≤ 5`.
* Kleene's 3-element algebra; signed integers with `neg` and `~` (Theorem O.4); primal algebras.

**L2. Truncated min-plus [proved lower bound; data].** `T_m = ({0..m}; min, +)` with `+` capped at
`m` (`m` = "∞"). **Proposition M.** If `2v ≤ m ≤ 4v − 3`, the terms `f = min(2x, 2v·y)` and
`g = min(2x, 2v·y, x + (v−1)y)` differ at `(v, 1)` and nowhere else; so `v` belongs to every
2-test domain, and a uniform test domain of `T_m` has at least `⌊m/2⌋ − ⌈(m+3)/4⌉ + 1 ≥ m/4 − 1`
elements. *Proof.* `g ≠ f` iff `x + (v−1)y < min(2x, 2vy, m)`, i.e. `(v−1)y < x < (v+1)y` and
`x + (v−1)y < m`. For `y = 1` this is `x = v` (and `2v − 1 < m`); for `y ≥ 2` the left side is at
least `2(v−1)y + 1 ≥ 4v − 3 ≥ m`. ∎ Computed (`m ≤ 9`): the essential values at arity 2 are
exactly `0, 1, …, ⌊m/2⌋, m` **[data]**; whether arity 3 needs more is **[open]** (for `m = 3` it
does not).

**Corollary [proved].** `(N; min, +)` has no finite uniform test domain: if `D ⊆ {0..B}`, `B ≥ 1`, then
`min(Bx, y)` and `min((B+1)x, y)` agree on `D²` and differ at `(1, B+1)`. Its equational theory is
nevertheless decidable, and not finitely based [known, Aceto–Ésik–Ingólfsdóttir]: the test set
must grow with the size of the terms. The same holds for `(N; +, min, max)`.

**L3. Even when the value set is bounded, the number of test vectors is exponential in `n`**
(Theorem P: at least `C(n,⌊n/2⌋)` for chains), and checking identities of any nontrivial lattice
is coNP-hard [known, Bloniarz–Hunt–Rosenkrantz]. A test-set principle shrinks the alphabet, not
the exponent.

## 9. Literature

V = statement read in the source or its abstract; S = from a search snippet or a secondary source;
U = could not be verified (several publishers refused automated access). Searches done
25 November 2026.

* **Zero–one principle.** D. E. Knuth, *The Art of Computer Programming* 3, §5.3.4 (attributed
  there to W. G. Bouricius) [S]. Lecture notes stating the attribution:
  https://ac.informatik.uni-freiburg.de/teaching/ss_16/netalg/LectureNotes/chapter5.pdf [V].
* **Goodstein's theorem.** R. L. Goodstein, Proc. Roy. Soc. Edinburgh A 67 (1965/67) 231–242; as
  stated in Couceiro–Waldhauser, https://arxiv.org/abs/1110.0321, Thm 1, and Couceiro–Marichal,
  https://arxiv.org/abs/0901.4888: a polynomial function over a bounded distributive lattice is
  uniquely determined by its restriction to `{0,1}^n` [V]. (§3.1 with constants.)
* **Test sets for sorting networks.** M. J. Chung, B. Ravikumar, Discrete Math. 81 (1990) 1–9,
  https://www.sciencedirect.com/science/article/pii/0012365X9090173F: smallest test sets
  `2^n − n − 1` (binary) and `C(n,⌊n/2⌋) − 1` (permutations) for sorters, with analogues for
  selectors and mergers [S; the binary figure confirmed in https://arxiv.org/abs/1412.5302, V].
  Theorem P is the equivalence-checking analogue; I did not find it stated.
* **Generalised 0–1 principles.** S. Rajasekaran, S. Sen, Inform. Process. Lett. 94 (2005) 43–47
  (networks sorting *almost all* binary inputs; quantitative transfer to permutations) [S];
  D. Bundala, J. Závodný, "Optimal sorting networks", LATA 2014, https://arxiv.org/abs/1310.6271
  (0–1 principle as Lemma 1, output-set subsumption) [V]; J. Voigtländer, "Much ado about two",
  POPL 2008 — a genuine **0–1–2 principle** for parallel-prefix computation, formalised at
  https://www.isa-afp.org/entries/MuchAdoAboutTwo.html [S]; Even–Levi–Litman, "Optimal conclusive
  sets for comparator networks", https://link.springer.com/chapter/10.1007/978-3-540-72951-8_24
  [S, title]. Metastability-containing sorting (Bund–Lenzen–Medina,
  https://arxiv.org/abs/1801.07549) works over `{0,1,M}` but states no test-set principle [V].
* **Universal algebra.** No named notion of "test set for the identities of an algebra" was
  found [U]; the nearest are "conclusive set" above and the free algebra `F_V(n) ≤ A^{A^n}`.
  B. Jónsson, Math. Scand. 21 (1967) 110–121: in a congruence-distributive variety generated by
  `K`, subdirectly irreducibles lie in `HSP_U(K)`; for finite `A`, in `HS(A)` [V, via
  https://www.math.ucla.edu/~baker/222a/handouts/dd_jonsson/node5.html]. Theorem CD is an
  elementary consequence of the same distributivity; I did not find it stated as a test-set
  criterion and make no claim. Complexity of identity checking: Bloniarz–Hunt–Rosenkrantz, JACM
  31 (1984) 879–904 [S]; Hunt–Rosenkrantz–Bloniarz, SIAM J. Comput. 16 (1987) 129–148,
  https://epubs.siam.org/doi/10.1137/0216011 (coNP-hard for every finite and every distributive
  lattice with ≥ 2 elements) [S]; Burris–Lawrence 1993 for finite rings [S].
* **MV-algebras.** Y. Komori, "Super-Łukasiewicz propositional logics", Nagoya Math. J. 84 (1981)
  119–133, doi 10.1017/S0027763000019577: `L(S_n) ⊆ L(S_m)` iff `m | n` (Cor. 2.2); every proper
  extension is a finite intersection of `L(S_i)`, `L(S_j^ω)` (Thm 4.11), so infinitely many finite
  chains generate everything [V]. S. Aguzzoli, A. Ciabattoni, "Finiteness in infinite-valued
  Łukasiewicz logic", J. Logic Lang. Inform. 9 (2000) 5–29, https://air.unimi.it/handle/2434/40429
  [V, abstract]; S. Aguzzoli, Int. J. Approx. Reason. 43 (2006) 76–89: a non-tautology with `l`
  variable occurrences and `n` variables has a countermodel in an MV-chain of cardinality
  `≤ ⌊(l/n)^n⌋ + 1`, asymptotically tight [V, abstract and zbMATH review]. D. Mundici, Theoret.
  Comput. Sci. 52 (1987) 145–153 (NP-completeness via a bound on denominators) [S]. Textbook:
  Cignoli–D'Ottaviano–Mundici, *Algebraic Foundations of Many-valued Reasoning* (2000) [S].
  My recollection of a single-chain bound `2^{#φ−1}+1` could not be confirmed and is not used;
  Theorem W.3 has its own proof with the weaker bound `q^n`.
* **Saturating arithmetic in verification.** Four differently worded searches found **no**
  identification of saturating machine arithmetic with MV-chains and no small-width theorem for
  it. Related width-independent work: Niemetz et al., CADE 2019,
  https://arxiv.org/abs/1905.10434 (translation to nonlinear integer arithmetic, undecidable in
  general; saturation not treated) [V]; Bhat et al., ITP 2024, https://arxiv.org/abs/2407.03685
  [S]; Bhat–Stefanesco–Hughes–Grosser, OOPSLA 2025, doi 10.1145/3763148 (automata for
  width-independent predicates) [S]. Absence of evidence only.
* **Kleene, De Morgan, MS-algebras.** J. A. Kalman, Trans. AMS 87 (1958) 485–491 [citation V];
  T. S. Blyth, J. C. Varlet, Proc. Roy. Soc. Edinburgh 94A (1983) (nine subdirectly irreducible
  MS-algebras) [V, via Beazer, doi 10.1017/S0017089500005590]. The signed chain with saturating
  negation is not literally an MS-algebra (`neg(MAX) ≠ MIN`); §7 argues directly.
* **Tropical identities.** L. Aceto, Z. Ésik, A. Ingólfsdóttir, Theoret. Comput. Sci. 293 (2003)
  169–188, https://www.brics.dk/RS/99/33/ (max-plus on `N`: not finitely based, decidable) [S];
  TCS 298 (2003) 417–469, https://www.brics.dk/RS/01/21/ [V].
* **Integer-valued polynomials.** M. Bhargava, J. reine angew. Math. 490 (1997) 101–127;
  S. Evrard, J. Algebra 372 (2012) 134–148 [S]; survey https://arxiv.org/abs/2207.08233.
* **Other "test set" theorems, different mechanism.** Ehrenfeucht's conjecture (every language
  has a finite subset on which two morphisms agree iff they agree on the language): Albert–
  Lawrence, Theoret. Comput. Sci. 41 (1985) 121–123; Guba 1986, https://mathnet.ru/eng/mzm5162
  [S] — a Noetherian (Hilbert basis) argument, a fourth mechanism not covered by §2. Hitting
  sets in polynomial identity testing: Shpilka–Yehudayoff, Found. Trends TCS 5 (2010),
  https://nowpublishers.com/article/Details/TCS-039 [S].

## 9b. Corrections after review

An independent review by Codex (26 November 2026) checked the proofs of Theorem 0, Theorem CD,
Theorem P and Theorem W and found three faults, all confirmed and fixed:

1. **Theorem O.3, signed complement fragment — the statement was wrong.** I had written the test
   domain `{0, x, MAX}` for both `umin, umax, ~` and `smin, smax, ~`. In the signed order `0` is
   not an end of the chain: on `{0, 1, 3}` at width 3 the false identity `smax(t, ~t) = t` holds.
   Correct: the two ends of the chain in the order used, plus any other element — `{MIN, x, MAX}`
   for the signed fragment. Statement and proof replaced (the proof now goes through Theorem
   CD (b), following the reviewer's argument). Re-checked with `ta.cd_criterion` at width 3:
   `{0,1,MAX}` and `{0,2,MAX}` fail, `{MIN,x,MAX}` passes for all six `x`. The two-bit principle
   for these fragments is unaffected.
2. **Exactness of the clone computations.** `FuncSet` used to discard a row whenever its 64-bit
   hash was already present, so "exact" results rested on the absence of collisions (and my
   stated collision bound was too optimistic). It now keeps every row, and a row is discarded
   only after an exact comparison with a stored row having the same hash; the class labels in
   `saturating_widths.py` are now computed by exact comparison of tables as well. A test with a
   constant hash function still returns the right clones. All four scripts were re-run and the
   outputs compared line by line with the previous ones: `out/results.txt`, `out/order_fragments.out` and
   `out/kfol_reconstruction.out` are identical; in `out/saturating_widths.out` every count, size and
   verdict is identical and three printed example identities are replaced by other, equally
   small ones (ties are now broken in a different order; the example quoted in §6 is still valid
   and was re-evaluated). **No reported result changed**, and no hash collision occurred in any
   run (each script prints the count: 0).
3. **`terms_by_size` silently skipped operations of arity above three** (and `free_algebra`
   rejected them). Both now apply operations of every arity; the reviewer's example (a
   quaternary operation `1 − a` on `{0,1}`) gives the complement at size 4. No algebra in these
   notes has such an operation, so no result is affected.

Also adopted from the review: Lemma S does not need `M` finitely generated.

## 10. Open

1. A statement strictly between Theorem 0 and {Theorem CD, Lemma S} that covers both, or a
   reason there is none. Commutator theory suggests looking at varieties where every congruence
   is "abelian over neutral"; the owned-choice algebra with renaming is the test case.
2. An exact, cheap uniform criterion outside congruence-distributive varieties (Theorem CD (b) is
   only sufficient there; Lemma I is exact but doubly exponential). Truncated min-plus and the
   owned-choice algebra without constants are the smallest undecided cases in §4.
3. The true constant in Theorem W.2 (data: `L/4`), and Theorem W with Aguzzoli's `(l/n)^n` in
   place of `q^n`.
4. Signed saturating arithmetic: the all-width equational theory.
5. `τ(n,k)` for `3 < k < n` (lower bounds `C(n,⌊n/2⌋)` and `⌈(2^n−2)/(k−1)⌉`).
6. Does the order fragment of §7 extend usefully (comparisons as 0/1 values, selects)? Item 4 of
   Theorem O says any operation that generates a successor ends the story.

## 11. Reproduction

    cd fresh/test-set-principles
    ../../.venv/bin/python run_all.py              # 2.5 min -> out/results.txt (tables of sections 4, 5)
    ../../.venv/bin/python saturating_widths.py    # 6 s  -> out/saturating_widths.out   (section 6)
    ../../.venv/bin/python order_fragments.py      # 10 s -> out/order_fragments.out     (section 7)
    ../../.venv/bin/python kfol_reconstruction.py  # 90 s -> out/kfol_reconstruction.out (Proposition J)
    ../../.venv/bin/python self_injective.py       # 5 s  (Lemma S)

Timings on a loaded 6-core machine. The `.out` files are the saved outputs of these runs.

All computations stay below 1 GB. Nothing outside this folder was modified; `~/workspace/KFOL`
was only read.
