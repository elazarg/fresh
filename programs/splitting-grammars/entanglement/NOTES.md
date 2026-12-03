# Is entanglement "the non-context-free rule"? A sceptical check

Owner's sentence: *"maybe quantum entanglement can be described as the non-context-free rule in a
grammar, where classical is context-free — certainly there is known work about that."*

Status tags: **[known, ref]** in the literature, with the source I looked at · **[proved here]**
short proof in this file · **[computed, range]** by the scripts in this folder ·
**[open]** / **[not found]** (my searches found nothing; weak evidence only) · **[speculative]**.
Nothing here is a physics claim beyond what a cited source or a computation supports. Nothing is
claimed new: the proofs are a few lines each and the computations are small.

Reproduce (from this folder): `../../../.venv/bin/python langstates.py` (85 s, < 300 MB; saved in
`out/langstates.out`, sections A–H) and `../../../.venv/bin/python merge_entropy.py 24 400000` (2 min,
< 1 GB; saved in `out/merge_entropy.out`).

---

## 0. Verdict in brief

There is a great deal of known work connecting grammars and entanglement, but **none of it says
"classical = context-free, entangled = not"**, and as a statement about quantum states that
sentence is false in every direction I could test. The established dictionary runs along a
different axis:

* *How much* entanglement a superposition of words has across a cut = how much a left-to-right
  recogniser must remember at that cut (rank of the Hankel block, a Myhill–Nerode count).
  Regular ⇒ bounded. Beyond regular there is no monotone relation to the Chomsky hierarchy:
  context-free languages give the *largest* values, several non-context-free ones give the
  smallest (§3).
* *Context-free versus not* is about **how the correlations are laid out along the line**
  (nested / planar versus crossing), and that is not an entanglement property at all: it changes
  under a permutation of the sites, which entanglement theory regards as a relabelling of the
  parties. `ww^R` and `ww` are the same state up to such a permutation (§4).
* *Classical versus quantum* is about off-diagonal coherence. A grammar only fixes the support
  (the set of words), which the superposition and the classical mixture share. Everything
  grammar-theoretic is identical for the two (§5).

What survives of the sentence, precisely:

1. **Planar versus crossing wiring** (true for pairings, false for languages in general, §4).
2. **"To a classical simulator, entanglement looks like a context-sensitive rule"**: a
   hidden-variable account of Bell correlations must let the outcome on one branch depend on the
   setting on the other (contextual value assignment, or communication between branches).
   That is Bell's theorem read in grammar words; the two halves are theorems, the reading is an
   analogy (§6).
3. **Interference, not entanglement, takes a context-free grammar beyond context-free**: with
   signed amplitudes on productions, cancellation produces non-context-free supports
   (Moore–Crutchfield 2000; GF(2)-grammars). This is the closest *literal* known result (§6).

---

## 1. Set-up and three lemmas

For a language `L ⊆ Σ*` and a length `n` with `L_n = L ∩ Σ^n ≠ ∅`:

    |L_n⟩ = |L_n|^{-1/2} Σ_{w∈L_n} |w⟩            (pure state on n sites; "language state")
    ρ_cl  = |L_n|^{-1}  Σ_{w∈L_n} |w⟩⟨w|           (classical mixture = uniform distribution on L_n)

For a set of positions `A`, let `M_A[a,b] = [the word with letters a on A and b off A is in L_n]`.
For a prefix `A = {1..k}` this is the block of the Hankel matrix of `L` with rows `Σ^k` and
columns `Σ^{n-k}`; in general it is the communication matrix of `L_n` for the partition `(A, A^c)`.

**Lemma H (Schmidt rank = Hankel rank).** The Schmidt rank of `|L_n⟩` across `A` is `rank M_A`. It
is at most the number of distinct non-zero rows of `M_A`, which for a prefix cut is the number of
Myhill–Nerode classes of length-`k` prefixes relative to length-`(n−k)` suffixes (= width of the
minimal layered DFA / OBDD of `L_n` at level `k`). The probability matrix of `ρ_cl` across the same
cut is `M_A/|L_n|`: same matrix, same rank. **[proved here: the amplitude matrix is `M_A/√|L_n|`;
known in substance — [Crosswhite–Bacon 2008](https://arxiv.org/abs/0708.1221),
[Florido-Llinàs et al. 2026](https://arxiv.org/abs/2407.17641)]**

**Lemma R (rectangles).** If the support of `M_A` is a disjoint union of rectangles
`A_c × B_c` (each row class meets one column class), then the Schmidt coefficients are
`λ_c = |A_c||B_c|/|L_n|` and

    S(A) = I_cl(A : A^c) = H(λ).

(For any pure state the quantum mutual information across a cut is `2S(A)`, so in the rectangle
case the superposition carries exactly twice the correlation of the mixture.)

*Proof.* `M_A = Σ_c 1_{A_c} 1_{B_c}^T` with pairwise orthogonal factors is already a singular value
decomposition. Classically the class `c` is a function of the `A`-part and of the `A^c`-part and
the two parts are independent given `c`, so `I = H(c)`. ∎ **[proved here]** The hypothesis holds
whenever "prefix determines a state, and the state determines the set of allowed suffixes
disjointly": Dyck languages, palindromes, copy, counter languages, every group word problem.
**[computed: `S = I_cl` to 1e-14 at every prefix cut for the 13 such languages of table A; they
differ for `no-11` (0.414 vs 0.156 bits), NONCOPY, NONPAL]**

**Lemma I (`I_cl ≤ S` always).** For every language, every `n`, every `A`:
`I_cl(A : A^c) ≤ S(A)`. *Proof.* Measuring `A^c` in the word basis leaves `A` in pure states that
average to the reduced state `ρ_A`; Holevo's bound gives `I ≤ S(ρ_A) − 0`. ∎
**[known, [Holevo's theorem](https://en.wikipedia.org/wiki/Holevo%27s_theorem)]**
**[computed: `min(S − I_cl) ≥ −5e-15` over all 2^n bipartitions of the 16 languages of table B]**

---

## 2. Dictionary

Each row: **[C]** = confirmed from the cited source's abstract or text as returned by a search
or a page fetch (I did not read the papers in full; "second-hand" = only a secondary source
states it), **[NF]** = searched, not found.

| # | formal-language side | tensor-network / physics side | status |
|---|---|---|---|
| 1 | regular language, finite automaton with `d` states | matrix product state with bond dimension `d`; `|L_n⟩` has Schmidt rank ≤ `d` at every cut; GHZ, W, Dicke states are language states | [C] [Crosswhite–Bacon, PRA 78, 012356](https://arxiv.org/abs/0708.1221) (MPS/MPO = weighted finite automata); [Florido-Llinàs, Alhambra, Pérez-García, Cirac, Quantum 10, 2089](https://arxiv.org/abs/2407.17641) ("regular language states"); [Bradley–Stoudenmire–Terilla](https://arxiv.org/abs/1910.07425) (even parity as an MPS) |
| 2 | minimal weighted automaton size = rank of the Hankel matrix (Carlyle–Paz 1971, Fliess 1974) | Schmidt rank of `Σ_{uv∈L} |u⟩⊗|v⟩` over `Σ* × Σ*` | [C] for the automata theorem ([statement and attribution](https://arxiv.org/abs/2206.00172), [exposition](https://games-automata-play.github.io/blog/fliess_theorem)); the Schmidt-rank reading is Lemma H |
| 3 | rational transducer | matrix product operator | [C] Crosswhite–Bacon, as row 1 |
| 4 | Nerode-style characterisation of regularity by two parties who each see one side of a split | bounded communication ⇔ bounded rank of the cut | [C] [Yaghoubi, Bojańczyk, Lopez, Stefański 2026, "Regularity as seen by Alice and Bob"](https://arxiv.org/abs/2607.13782); link to Schmidt rank: Lemma H |
| 5 | hidden Markov model vs weighted automaton vs "Born machine" | non-negative tensor network vs real one vs squared modulus of one; unbounded separations between them | [C] [Glasser, Sweke, Pancotti, Eisert, Cirac, NeurIPS 2019](https://arxiv.org/abs/1907.03741) |
| 6 | (probabilistic) context-free grammar = regular tree grammar on derivation trees | tree tensor network whose tensors are the rules; MERGE as coarse-graining | [C] [Gallego–Orús, "Language design as information renormalization"](https://arxiv.org/abs/1708.01525); [Pestun–Vlassopoulos, "Tensor network language model"](https://arxiv.org/abs/1710.10248); [DeGiuli, "Random language model", PRL 122, 128301](https://arxiv.org/abs/1809.01201) |
| 7 | recognisable tree series ⇔ finite rank of the tree Hankel matrix (contexts × trees) (Bozapalidis–Louscou-Bozapalidou 1983) | bond dimension across a cut of the *derivation tree*, not of the string | [C, second-hand] [exposition](https://games-automata-play.github.io/blog/hankel_matrix) |
| 8 | Markov/regular sources vs context-free sources | mutual information between two symbols decays exponentially vs can decay as a power law | [C] [Lin–Tegmark, Entropy 19, 299](https://arxiv.org/abs/1606.06737) |
| 9 | Motzkin and Dyck languages (context-free), one bracket colour or several | frustration-free ground states (unique for the Motzkin and Fredkin chains) that are uniform superpositions of the language: half-chain entropy `~ ½ log n` (one colour), `~ √n` (≥ 2 colours, a power-law violation of the area law) | [C] [Bravyi, Caha, Movassagh, Nagaj, Shor, PRL 109, 207202](https://arxiv.org/abs/1203.5801); [Movassagh–Shor, PNAS 113 (2016)](https://arxiv.org/abs/1408.1657); [Salberger–Korepin, Fredkin chain](https://arxiv.org/abs/1605.03842); [Caha–Nagaj, pair-flip model](https://arxiv.org/abs/1805.07168); exact tree-like ("holographic") tensor network for the Motzkin state: [Alexander–Evenbly–Klich, Quantum 5, 546](https://arxiv.org/abs/1806.09626) |
| 10 | length-preserving Thue system from a (semi)group presentation; word problem; Dehn function | local Hamiltonian / circuit whose dynamically disconnected sectors are the classes of the Thue system; Dehn function lower-bounds relaxation time | [C] [Balasubramanian, Gopalakrishnan, Khudorozhkov, Lake, PRX 14, 021034](https://arxiv.org/abs/2312.04562); 2D versions [Khudorozhkov, Stahl, Hart, Nandkishore](https://arxiv.org/abs/2406.19386) |
| 10′ | word problem of a general group | entanglement entropy of the uniform superposition of one sector | [NF]; computed here for `Z`, `Z²`, `F₂` (§3, §7) |
| 11 | word problem context-free ⇔ group virtually free | Cayley graph tree-like | [C] [Muller–Schupp 1983](https://en.wikipedia.org/wiki/Muller%E2%80%93Schupp_theorem) |
| 12 | grammars with complex amplitudes on productions | "quantum context-free languages"; **some are not context-free**, by destructive interference between two unambiguous grammars (their Corollary 6: `{a^i b^j c^k : i=j xor j=k}`); open there: are they context-sensitive? | [C] [Moore–Crutchfield, TCS 237 (2000) 275](https://arxiv.org/abs/quant-ph/9707031); unitarity repaired in [Aruja et al. 2025](https://arxiv.org/abs/2505.13937) |
| 13 | GF(2)-grammars: a word is generated iff it has an odd number of parses (interference mod 2); closed under symmetric difference; `{a^n b^n c^n}` is **not** GF(2)-describable | — | [C] [Makarov, "Bounded languages described by GF(2)-grammars"](https://arxiv.org/abs/1912.13401) |
| 14 | automata with quantum memory | two-way quantum finite automata recognise `a^n b^n` (Kondacs–Watrous 1997); quantum pushdown automata recognise some non-context-free languages | [C, second-hand] for Kondacs–Watrous ([via](https://arxiv.org/abs/cs/9911009)); [C] [Golovkins 2000](https://arxiv.org/abs/quant-ph/0102054). A two-way QFA for `a^n b^n c^n`: [NF] |
| 15 | pregroup grammar reduction (weakly context-free, Buszkowski 2001) | "cups" in a compact closed category; in Hilbert spaces a cup is the (unnormalised) Bell state; teleportation = yanking a wire | [C] [Coecke–Sadrzadeh–Clark 2010](https://arxiv.org/abs/1003.4394); [Abramsky–Coecke 2004](https://arxiv.org/abs/quant-ph/0402130); entanglement of word tensors measured in [Kartsaklis–Sadrzadeh 2014](https://arxiv.org/abs/1405.2874) |
| 16 | cross-serial dependencies (Dutch, Swiss German), mildly context-sensitive grammars (CCG) | need the *symmetry* (swap, crossing wires) of the category, not only cups | [C] [Yeung–Kartsaklis, "A CCG-based version of the DisCoCat framework"](https://arxiv.org/abs/2105.07720) |
| 17 | multiple context-free grammars: a nonterminal derives a tuple of ≤ f substrings (Seki et al. 1991); well-nested subclass | same tree tensor network, but a subtree covers a union of ≤ f intervals | grammar side [C] ([Kanazawa's notes](https://makotokanazawa.ws.hosei.ac.jp/publications/well-nested.pdf)); the tensor-network statement [NF] — Proposition M and table B are the cases checked here |
| 18 | non-crossing pairings | Temperley–Lieb algebra; sectors of spin chains labelled by "dots and non-crossing dimers" | [C] [Moudgalya–Motrunich, PRX 12, 011050](https://arxiv.org/abs/2108.10324) |
| 19 | context-independent assignment of values | non-contextual hidden-variable model = global section of a presheaf; Bell non-locality is the special case of contextuality for spatially separated measurements; GHZ is strongly contextual | [C] [Abramsky–Brandenburger 2011](https://arxiv.org/abs/1102.0264); contextuality tools applied to ambiguous phrases: [Wang, Sadrzadeh, Abramsky, Cervantes 2021](https://arxiv.org/abs/2107.14589) |
| 19′ | context-*sensitive grammar rule* | contextuality | [NF]: no theorem relating the two; in the natural-language papers the "context" is lexical ambiguity, not a grammar class |
| 20 | — | Bell correlations of a singlet can be simulated by shared randomness plus **one bit** sent from one branch to the other | [C] [Toner–Bacon, PRL 91, 187904](https://arxiv.org/abs/quant-ph/0304076) |
| 21 | Chomsky class of the language `{(spin configuration, energy)}` of a classical spin model | 1D Ising: context-free; 2D Ising, all-to-all: context-sensitive (a different dictionary: the language is the Hamiltonian's graph, no entanglement involved) | [C] [Reinhart–De las Cuevas](https://arxiv.org/abs/2208.08301) |
| 22 | **"entanglement = the non-context-free rule"**, literally | — | **[NF]** in about 30 searches. Nearest: rows 12, 13, 16; and [Roll 2026](https://arxiv.org/abs/2603.26494) (a two-qubit model stores context in entanglement; no Chomsky-hierarchy claim) |

Correct reading of rows 1–9: **regular ↔ bounded entanglement along the string (matrix product
state); context-free ↔ bounded entanglement along the derivation tree (tree tensor network), which
on the string shows up as unbounded, typically `log n` or `√n`, entanglement.** In both cases the
states are entangled; in both cases the classical mixtures are latent-variable ("common cause")
models of the same shape.

---

## 3. Computation: entanglement does not track the Chomsky hierarchy

All numbers in bits. `rank` = Schmidt rank, `rows` = Nerode classes of the cut. Full tables:
`out/langstates.out` section A (every prefix cut), D (exact large `n`).

**Table A (middle cut).** **[computed, `n` as shown; ranks certified exactly for `|L_n| ≤ 3000`]**

| language | class | n | words | max rank over cuts | S(mid) | I_cl(mid) |
|---|---|---|---|---|---|---|
| no two adjacent 1s | regular | 20 | 17711 | 2 | 0.414 | 0.156 |
| `{0^n, 1^n}` (GHZ) | regular | 16 | 2 | 2 | 1 | 1 |
| even parity | regular | 14 | 8192 | 2 | 1 | 1 |
| `a^k b^k` | CF | 16 | 1 | 1 | 0 | 0 |
| `a^k b^k c^k` | **not CF** | 18 | 1 | 1 | **0** | 0 |
| `a^k b^k c^m` | CF | 48 | 25 | 13 | 2.720 | 2.720 |
| `a^k b^k c^k d^m` | not CF | 48 | 17 | 12 | 2.409 | 2.409 |
| `a^i b^j c^j d^i` (nested) | CF | 48 | 23 | 23 | 4.524 | 4.524 |
| `a^i b^j c^i d^j` (crossing) | **not CF** | 48 | 23 | 23 | **4.524** | 4.524 |
| `#0 = #1` (Dicke) | CF, one counter | 16 | 12870 | 9 | 2.093 | 2.093 |
| `#a = #b = #c` (MIX) | not CF | 12 | 34650 | 19 | 3.418 | 3.418 |
| Dyck, one bracket | CF, one counter | 16 | 1430 | 5 | 1.557 | 1.557 |
| Dyck, two brackets | **CF** | 12 | 8448 | **85** | 3.425 | 3.425 |
| shuffle of two one-bracket Dycks | **not CF** | 12 | 56628 | **16** | 2.762 | 2.762 |
| palindromes `w w^R` | **CF** | 20 | 1024 | 1024 | **10** | 10 |
| copy `w w` | **not CF** | 20 | 1024 | 1024 | **10** | 10 |
| `{xy : |x|=|y|, y ≠ x^R}` | CF | 16 | 65280 | 256 | 0.068 | 0.006 |
| `{xy : |x|=|y|, x ≠ y}` | CF | 16 | 65280 | 256 | 0.068 | 0.006 |

**Table D (exact, large `n`, from Lemma R; formulas cross-checked against brute-force SVD).**
**[computed, n ≤ 1024 (shuffle: ≤ 256)]**

| n | Dyck-1 (CF) | Dyck-2 (CF) | shuffle (not CF) | WP(Z) (CF) | WP(Z²) (not CF) | WP(F₂) (CF) |
|---|---|---|---|---|---|---|
| 64 | 2.462 | 7.968 | 4.942 | 3.058 | 6.117 | 10.636 |
| 256 | 3.443 | 15.271 | 6.892 | 4.050 | 8.100 | 21.330 |
| 1024 | 4.438 | 29.002 | — | 5.048 | 10.096 | 42.344 |
| S(2n) − S(n) at the top | 0.499 | 7.96 | 0.983 | 0.499 | 0.999 | 12.26 |
| fits | ½ log₂ n | grows like √n (increment ratios 1.35–1.38 → √2) | log₂ n | ½ log₂ n | log₂ n | ≈ 1.32–1.33 √n |

(`WP(G)` = words of length `n` over generators and inverses equal to 1 in `G`.) The `√n` law for
several colours is the Movassagh–Shor result (row 9) **[known]**; the others I did not look up.

What this decides:

* **F1. "Unentangled = context-free" is false.** `|L_n⟩` is a product state iff `L_n` is a
  product set `Σ_1 × … × Σ_n` **[proved here: a 0/1 tensor of rank 1 in every flattening is the
  indicator of a product set]**. Regular languages already give entanglement (rows 1–3 of the
  table), and the smallest context-free example `{00, 11}` is a Bell pair.
* **F2. "Not context-free ⇒ entangled" is false.** `a^k b^k c^k` gives product states. More
  generally any language with one word per length gives product states at every length and cut,
  e.g. `{1^n : n prime} ∪ {0^n : n not prime}` (Codex's example; unary primes are not
  context-free), or the same with "n-th Turing machine halts" in place of "prime". So **no
  function of the entanglement data of the states `|L_n⟩`, one `n` at a time, bounds the language
  class from above — not even decidability** **[proved here]**. The data are non-uniform in `n`
  (like circuit or OBDD width); grammar classes are uniform.
* **F3. No monotone relation above regular.** Context-free languages reach the maximum
  (palindromes: `n/2` bits), and at equal alphabet the context-free Dyck-2 has `√n` while the
  non-context-free shuffle has `log n`; `F₂` (context-free word problem) has `√n` while `Z²` (not
  context-free) has `log n`. Entanglement measures the entropy of "the state reached at the cut",
  i.e. the volume of the space of reachable memories: a stack holds exponentially many contents,
  `d` counters only polynomially many.
* **F4. The one true implication: regular ⇒ bounded.** A DFA with `d` states gives rank ≤ `d`, so
  `S ≤ log₂ d`, at every cut and every `n` **[known, row 1]**. The converse needs uniformity:
  `L` is regular iff the full Hankel matrix over `Σ* × Σ*` has finite rank **[known, row 2; for
  0/1 matrices rank `r` gives at most `2^r` distinct rows, hence finitely many Nerode classes]**.
  Fixed-position cuts are not enough even with all lengths superposed: for `{a^{m²}}` padded with
  blanks every such cut has rank ≤ 2 **[proved here]**.
* **F5. Amplitudes matter, the language does not fix them.** On the full support `Σ^{2m}` the
  uniform amplitudes give a product state and the amplitudes `(−1)^{u·v}` give `m` bits (Codex's
  example) **[computed, m ≤ 6, section G]**.

---

## 4. Computation: planar versus crossing

**Palindromes and copy are the same state up to a permutation of sites.** Both are `n/2` Bell
pairs `(|00⟩+|11⟩)/√2`; the pairing is `i ↔ n+1−i` (nested) or `i ↔ i+n/2` (crossing). Reversing
the second half maps one to the other, so *every* quantity built from entropies of subsets up to
relabelling agrees. **[computed, n = 12: `S_PAL(X) = S_COPY(σX)` for all 4096 subsets; equal at
every prefix cut]** The difference is only in *which* subsets are intervals.

Three widths, each `min over binary trees of max over subtrees of f(leaf set)`:
`mps` (caterpillar tree, prefixes), `ctree` (subtrees span intervals — "planar"), `atree`
(arbitrary leaf order — invariant under permutations of sites).

**Table B (all 2^n bipartitions).** **[computed, n as shown; section B]**

| language | class | n | S: mps | S: ctree | S: atree | log₂rank: ctree | log₂rank: atree | crossing fraction (classical pair MI) |
|---|---|---|---|---|---|---|---|---|
| palindromes | CF | 12 | 6 | **1** | 1 | 1 | 1 | 0 |
| copy | not CF | 12 | 6 | **4** | 1 | 4 | 1 | 1 |
| nested `a^i b^j c^j d^i` | CF | 12 | 2.32 | **0.97** | 0.97 | 1 | 1 | 0.21 |
| crossing `a^i b^j c^i d^j` | not CF | 12 | 2.32 | **1.92** | 0.97 | 2 | 1 | 0.39 |
| Dyck-1 | CF | 12 | 1.40 | 1.31 | 1.31 | 1.58 | 1.58 | 0.17 |
| Dyck-2 | CF | 8 | 2.77 | 2.77 | 2.77 | 3.58 | 3.58 | 0.08 |
| shuffle | not CF | 8 | 2.31 | 2.31 | 2.31 | 3.17 | 3.17 | 0.16 |
| `x ≠ y^R` (NONPAL) | CF | 10 | 0.36 | 0.20 | 0.15 | **1.58** | 1 | **0** |
| `x ≠ y` (NONCOPY) | **CF** | 10 | 0.36 | 0.31 | 0.15 | **4** | 1 | **1** |

Scaling of the planar width (section H): nested stays ≤ 1 bit for n = 8…40 while crossing grows
(1.58, 2.13, 2.73, 3.13, 3.21 bits); palindromes 1, copy `⌈n/3⌉` pairs. **[computed]**

**Proposition M (pairings).** Let `π` be a perfect matching of `{1..2m}` and `|π⟩` the product of
Bell pairs along its arcs, so `S(X) =` number of arcs cut by `X`.
(i) The arbitrary-tree width of `|π⟩` is 1 for every `π` (m ≥ 2).
(ii) The interval-tree width is ≤ 1 **iff `π` is non-crossing**.
(iii) For the copy pairing it is exactly `⌈2m/3⌉`.
*Proof.* (i) Make each arc a cherry. (ii) ⇐: write the Dyck word of `π`; split a concatenation of
blocks into blocks (0 arcs cut), and a block `( B )` as `(` + `B )` then `B` + `)` (one arc cut,
then none). ⇒ (Codex's argument, shorter than mine): if arcs `(a,c)`, `(b,d)` cross,
`a<b<c<d`, restrict the tree to these four leaves; a cherry of the restricted tree is an
interval containing two *adjacent* ones of the four and not the other two, hence one end of each
arc: 2 arcs cut. (iii) Every interval of length `ℓ` cuts `min(ℓ, 2m−ℓ)` arcs. Lower bound
(Codex): a minimal node of size `> m` has children of sizes ≤ `w`, so its size is ≤ `2w`, and it
cuts `2m − size ≤ w` arcs, so `2m − w ≤ 2w`. Upper bound: blocks of sizes `≤ w`. ∎
**[proved here; (ii) verified for all 10395 matchings with 2m ≤ 12, (iii) for 2m ≤ 16]**

So for pairing states "context-free" (nested) versus "mildly context-sensitive" (crossing) is
exactly "the entanglement can / cannot be organised by a tree **whose subtrees are intervals**".
The tree itself exists in both cases (i); a multiple context-free grammar is the same tree with
subtrees covering several intervals (row 17). **Crossing is not more entangled; it is the same
entanglement, laid out non-planarly.**

**…and for languages in general even that fails.** `NONCOPY = {xy : |x|=|y|, x ≠ y}` is
context-free (`S → AB | BA`, `A → xAy | 0`, `B → xBy | 1`; **[known textbook example; proved for
all even lengths in the review, checked n ≤ 10, section F]**). Its indicator is
`(all ones) − (indicator of copy)`, so:

* its Schmidt rank across any cut that separates `c ≥ 1` partner pairs `i, i+m` is ≥ `2^c`
  (fix the other pairs equal; what remains is `J − I` of size `2^c`), so by Proposition M(iii)
  its planar log-rank width is ≥ `⌈n/3⌉`, while its arbitrary-tree log-rank width is 1 (pair the
  partners: across a union of whole pairs the copy indicator has rank 1, so `J − copy` has rank
  ≤ 2) **[proved here (rank bound: Codex's argument); computed: ctree log-rank 3, 4, 4, 5 at
  n = 8, 10, 12, 14]**;
* its classical pairwise mutual information is supported exactly on the crossing matching
  `i ↔ i+m` **[computed n = 10: 7.5e-4 bits on those pairs, 0 elsewhere]**;
* but all its entropies tend to 0: the overlap with the uniform product state is `1 − 2^{-m}`, so
  `S ≤ h₂(2^{-m}) + m 2^{-m}` at every cut **[proved here (Codex); computed: 0.068 at n = 16,
  equal to the bound]**.

So a **context-free language can have a purely crossing correlation pattern** (context-free
languages are not closed under complement, and complementing does not change which pairs are
correlated). Planarity is a property of *grammars and derivations* (pregroup reductions are
non-crossing, row 15), not something readable from the correlation structure of the set of
words. Rank-based (exact-support) and entropy-based (approximate) conclusions must be kept apart:
by entropy, NONCOPY is almost a product state.

---

## 5. What is identical for the mixture and the superposition, and what differs

Identical, for every language **[proved here, trivial]**: the support; every matrix `M_A`, hence
all ranks, Nerode counts and all three widths in their rank form; every statistic of measurements
in the word basis (pairwise mutual informations, correlation decay as in row 8, the crossing
pattern). In the rectangle case also the number `S(A) = I_cl(A : A^c)`. **The grammar class is a
property of the support only, so it is blind to the classical/quantum distinction.**

Different:

| quantity | superposition `|L_n⟩` | mixture `ρ_cl` | status |
|---|---|---|---|
| total entropy | 0, and `S(A) = S(A^c)` | `log₂|L_n|` | definition |
| correlation across a cut, rectangle case | `I_quantum = 2S` | `I_cl = S` | Lemma R |
| correlation across a cut, general | `S ≥ I_cl`, strict for `no-11`: 0.414 vs 0.156 | | Lemma I; computed |
| pairwise mutual information, Dyck-1, sites 2,3, n = 12 | 0.859 | 0.223 | computed, section B |
| CHSH value of `{00,11}` (regular, context-free) | 2.828 = 2√2 | 1.414 (≤ 2 for any settings: separable) | computed, section E |
| Mermin value of `{000,111}` (regular) | 4 | 0 (non-contextual bound 2) | computed, section E |

So Bell non-locality and (Mermin/GHZ) contextuality already appear for **regular** language
states; they need measurements outside the word basis and are invisible to the grammar. The
candidate "non-contextual = context-free, contextual = not" therefore fails as a statement about
language states (row 19′).

---

## 6. Verdict on the sentence, sense by sense

**(a) False.**

1. *Classical = no entanglement = context-free.* F1, F3: regular languages are entangled; the
   most entangled language states are context-free.
2. *Entangled ⇒ needs a non-context-free rule.* A Bell pair is `S → 0S0 | 1S1 | ε` at `n = 2`.
   In the categorical grammar literature the entangled resource **is** the context-free
   ingredient: a pregroup reduction is a cup, and a cup is a Bell state (row 15) **[known]**.
3. *Non-context-free ⇒ entangled.* F2.
4. *Some entanglement measure separates the classes.* No measure invariant under permuting sites
   can (PAL ≅ COPY). No order-aware measure built from ranks or entropies of the states `|L_n⟩`
   can either (F2; NONCOPY).
5. *Contextual = context-sensitive.* §5; no theorem found (row 19′).

**(b) True, with the exact statement.**

1. **Planar versus crossing, for pairings.** Proposition M; in the rewriting picture the
   entangler is the context-free rule and the context-sensitive rule is a swap: with the rule
   `ee ↔ x x⁻¹` (create a pair from blanks — the production `S → x S x⁻¹ S`) and moves of blanks
   one gets nested pairs only (Motzkin chain, free group; row 9, 10); crossing pairs need two
   non-blank symbols to pass through each other, `ab ↔ ba`. A swap maps product states to
   product states: it creates no entanglement, it only moves it. Categorically: cups (row 15) versus the symmetry (row 16)
   **[known for the two rows; the juxtaposition is my reading]**. Compare `F₂` (only pair
   creation, context-free word problem, `√n`) with `Z²` (plus commutation, not context-free,
   `log n`): **adding the non-context-free rule lowers the entanglement** **[computed, table D]**.
2. **Trees of single causes.** A context-free derivation gives every symbol one parent, so the
   classical model is a latent tree (common-cause) model and the quantum one a tree tensor
   network (rows 6, 7); a context-sensitive rule lets two branches interact (a DAG). The
   `geometry/` notes reach the same split ("what context buys is causes"). Bell's theorem lives
   *inside* the tree scenario: a source, two branches, no interaction. It says the correlations
   of an entangled pair have no classical common-cause model with outcomes depending only on the
   local setting **[known, row 19]**, and Toner–Bacon show one bit sent between the branches
   restores a classical model **[known, row 20]**. In grammar words: *a classical derivation that
   reproduces entangled statistics needs a rule in which one branch reads the other's context.*
   That is the sense in which "classical = context-free, entangled = not" is right — as a
   statement about **classical simulations of** entanglement, not about entangled states.
   **[the two theorems are known; the identification of "communication between branches" with
   "context-sensitive rule" is an analogy, speculative as a dictionary entry]**
3. **Interference beyond context-free.** With amplitudes ±1 on productions, the words derived
   by both of two unambiguous grammars cancel and the support becomes a symmetric difference,
   which can be non-context-free (row 12; mod 2: row 13) **[known]**. This is the only place I
   found where "quantum" literally takes a context-free grammar outside the context-free
   languages — and the resource is interference of derivations, not entanglement.
   **[computed illustration, section G: one word cancels at each n ∈ {6, 9, 12}]**

---

## 7. Transfer to the rest of the workspace

**`programs/splitting-grammars/geometry/` (histories that merge).** For a monoid `M` let
`Merge_K = {u # v^rev : |u| = |v| = K, u =_M v}`. At the cut `#` Lemma R applies, with one
rectangle per element `g`:

    S(K) = I_cl(K) = H(q),   q(g) = N_K(g)² / Σ_h N_K(h)²,   Schmidt rank = #{elements reached by words of length K}

**[proved here]**, where `N_K(g)` counts words of length `K` for `g`. For a group this is the
entropy of the midpoint of a uniformly random closed walk of length `2K`. So the entanglement
between two merging histories measures *how many worlds they could have met in* — a growth
invariant of the multiverse, a third thing next to "language class" and "shape":

| worlds | merging language | S(K) | status |
|---|---|---|---|
| free monoid (tree) | context-free (palindromes) | `K log₂|A|`, maximal | exact |
| `N^d` (flat, rank d) | `d` counters | `((d−1)/2) log₂ K` (increments 0.485 for d=2, 0.958 for d=3 at K=24) | computed, K ≤ 24 |
| `Z` / `Z²` / `F₂` (loops of length n) | CF / not CF / CF | `½ log n` / `log n` / `≈1.33 √n` | computed, n ≤ 1024 |

Tree-like worlds (context-free merging) have the *most* entangled merging histories; flat worlds
(non-context-free merging) the least. A natural question for that thread: for groups, is
`S(n) = Θ(log n)` exactly for polynomial growth and `Θ(√n)` for every non-elementary hyperbolic
group, and can `S(n)` be linear? **[open here; not searched beyond row 10′]**

**`programs/update-orders/` (commutative summary fails iff two loops interact).** I expected: "faithful
commutative summary ⇒ `log K`, otherwise faster". **The computation does not support this.**
**[computed, K ≤ 20–24, `out/merge_entropy.out`]**

| graph | commutative weights faithful? | elements at K=20 | S(20) |
|---|---|---|---|
| `C₃` | yes | 117 | 4.11 |
| two disjoint triangles | yes | 6399 | 7.32 |
| two triangles joined by an arrow | yes | 130272 | 7.81 |
| two triangles sharing an arrow | no | 127097 | 5.07 |
| two triangles sharing a vertex | no | 427905 | 6.36 |

The squared-count measure concentrates on few elements (generators are idempotent, so long words
collapse), entropies stay between 3 and 8.3 bits for K ≥ 4 while the rank reaches 5·10⁵, and the two
non-faithful graphs have the *smaller* entropy. What does transfer is only the trivial bound
"Schmidt rank = number of elements = growth function" and the moral of §3: entropy sees the
size of the memory under a particular measure, not whether the memory is commutative.
(Also: "joined by an arrow" reaches 4·10⁵ elements at K = 24 although its commutative summary is
faithful; I did not determine whether that growth is polynomial.) **[negative result; speculative link withdrawn]**

---

## 8. One sharpened question

The owner's intuition, turned into something that can be true or false: *can a planar
(context-free) network produce a crossing correlation exactly, if amplitudes may cancel?*

**Question.** Let `X = {a^i b^j c^i d^j : i, j ≥ 0}` (or `COPY = {ww : w ∈ {0,1}*}`). Is the
indicator series `χ_X ∈ Q⟨⟨Σ*⟩⟩` **algebraic**, i.e. the weight function of a context-free grammar
with rational (or real) weights? Equivalently: is there a bond dimension `k` *independent of n*
and tensors `r ∈ R^k`, `R ∈ R^{k×k×k}`, `E ∈ R^{k×Σ}` such that for every `n` the sum, over all
binary bracketings of `n` leaves, of the tree tensor network with `R` at inner nodes, `E` at
leaves and `r` at the root equals `χ_{X_n}`? Same question with weights in GF(2)
(is `X` generated by a GF(2)-grammar?), and for Moore–Crutchfield's quantum grammars
(is `χ_X` a quantum context-free language?).

What is known around it:
* The "exclusive-or" version is achievable: `{a^i b^j c^k d^l : i=k xor j=l}` is the support of a
  difference of two unambiguous context-free series (row 12's method; row 13's closure under
  symmetric difference) **[known technique]**. Over `Q`, `χ_{i=k} + χ_{j=l} = χ_xor + 2χ_X`, so
  `χ_X` is algebraic iff `χ_xor` is **[proved here, one line]**; row 12 only gets the *square* of
  an algebraic series.
* The three-block analogue `{a^n b^n c^n}` is **not** GF(2)-describable **[known, row 13,
  Theorem 7 there]**. The four-block crossing language and COPY are not treated there
  **[not found]**; over `Q` I found nothing.
* If NONCOPY were an unambiguous context-free language, `χ_COPY = χ_{even} − χ_NONCOPY` would be
  algebraic. The obvious grammar is ambiguous (the number of parses of `xy` is the Hamming
  distance of `x` and `y`; mod 2 it degenerates to the regular language "odd parity")
  **[proved here]**. I did not find the ambiguity status of NONCOPY. **[not found]**
* No rank or entropy of the individual states can decide it (§3 F2, §4): a proof either way needs
  an invariant of the *family* that sees the linear order.

A "no" would be the precise form of "crossing entanglement is not context-free, even with
interference"; a "yes" would say planar grammars with signs already reach copy-type correlations.
**[open as far as I found]**

---

## 9. Corrections after review

Codex reviewed the first version of `langstates.py` while I was still working (its file
`CODEX_REVIEW.md` in this folder; removed after its points were handled, as the coordinator
asked). I checked each point; all were right. Changes made because of it:

* **Rank certification.** The first script compared a rank mod p with a thresholded SVD rank and
  called that "exact". Now `rank_certified` uses the mod-p rank only when it meets the dimension
  upper bound and otherwise eliminates over the rationals; table ranks for `|L_n| ≤ 3000` are
  certified this way. Entropies remain floating point.
* **Classical pairwise mutual information.** A dormant line used cut mutual informations as if
  they were marginal entropies (wrong: for the classical GHZ distribution it would give ½ bit
  instead of 1). Replaced by true marginal Shannon entropies; the "crossing fraction" is now
  normalised by the weight of all pairs of disjoint edges, so it lies in [0, 1]. The classical
  crossing column of table B exists only because of this fix.
* **Proposition M.** I had a longer case analysis for "crossing ⇒ width ≥ 2"; the proof above is
  Codex's cherry argument. My bound for copy was only `≥ 2m/3`; the exact value `⌈2m/3⌉` and its
  upper bound are Codex's (I confirmed it numerically for 2m ≤ 16).
* **NONCOPY.** I had found the example and its rank behaviour; the statement that all its
  entropies vanish (`S ≤ h₂(2^{-m}) + m2^{-m}`), the clean `2^c` rank lower bound, and the warning
  to keep exact-rank conclusions apart from entropy conclusions are Codex's. §4 is worded
  accordingly (my draft called the state "crossing" without that qualification).
* **Examples adopted.** The primes language in F2 and the `(−1)^{u·v}` amplitudes in F5.

Not from the review, but corrected by me while writing: I first intended to claim that bounded
rank at fixed-position cuts of the all-lengths state characterises regular languages; `{a^{m²}}`
refutes that, so F4 states only Fliess's theorem. And the hecke-kiselman conjecture of §7 was
tested and withdrawn.
