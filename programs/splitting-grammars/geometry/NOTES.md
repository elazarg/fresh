# Splitting grammars: the geometric reading

Seed question: *"If physical universes are split context-sensitively, what grammars do we get?"*

Reading used here. A **world** is a finite configuration (string, multiset, or an element of a
monoid). An **event** is one application of a rewriting rule; a **history** is a finite sequence
of events; the **multiverse** is the graph of worlds with one edge per event. The "grammar we get"
is the language an observer must parse to know that two histories merged:

    Loop(w)  = { histories from w back to w }
    Merge    = { h # h'^rev : h and h' start in the same world and end in the same world }

For a monoid `M = ⟨A | R⟩` (worlds = histories modulo declared merges) `Merge` is the word problem
in the sense of Duncan–Gilman, `WP(M) = { u # v^rev : u =_M v }`; for a group it has the same
language class as the usual `{ w : w = 1 }`.

Nothing here is a physics claim. Everything is about this formal model.

Status tags: **[known, ref]** in the literature, with the source I checked ·
**[proved here]** proof in this file · **[verified, range]** machine-checked on the stated range ·
**[data]** computed, no proof · **[open]** · **[speculative]**.
"Not found" means my web searches did not find it; that is weak evidence of novelty, no more.

Reproduce (from this folder, `PY=../../../.venv/bin/python`; each under 3 minutes, < 300 MB):
`$PY petri_loops.py 6000 7` · `$PY monoid_census.py 4 > out/census4.tsv` (2–3 min) ·
`$PY census_summary.py out/census4.tsv` · `$PY bigon_width.py --census out/census4.tsv 11` ·
`$PY thin_baa_abb.py 15 9` · `$PY thin_candidates.py 32 120` · `$PY hk_transfer.py 10 6`. Saved outputs: the `*.out` files and `out/census4.tsv`.

---

## 0. The answer in brief

1. **The shape of a rule (one symbol on the left or several) does not decide the grammar of
   merging.** In the reversible reading it decides nothing at all (§3, a Tietze move). Rules
   that fire at one end of the world give context-free merging whatever their left sides look
   like (§4.1). Rules that fire anywhere give non-context-free merging already for
   single-symbol rules, as soon as the world has two parts that can each be changed and
   restored (§5: 129 of the 363 sampled one-reactant nets that have any loop, against 204 of 421
   for general nets).
2. **What decides it is geometry, and in the irreversible case it is the geometry of pairs of
   histories with a common start and a common end** ("directed bigons"), not the undirected
   large-scale shape. Three theorems proved here make this precise:
   * multisets (Petri nets): `Loop(m)` is context-free ⇔ one-counter ⇔ the mutual-reachability
     class of `m` contains no quarter-plane (Theorem P, §5);
   * monoids with a clock (length-preserving relations) that embed in a group: `WP` is
     context-free ⇔ merging histories stay uniformly close ⇔ a one-turn stack suffices
     (Theorem M3, §4.3);
   * `⟨a,b | baa = abb⟩` has a context-free word problem, although the same rule made
     reversible gives a 3-manifold group containing `Z²`, and although its Cayley graph looks
     one-ended (Theorem M4). No group can do that: for groups, one end means not context-free.
3. **What context does buy** is causes: with single-symbol left sides every event has one cause
   and a history modulo reordering is a tree; with longer left sides it is a DAG. This shows in
   *reachability* (which worlds exist), not in *merging*: semilinear and NP for one-reactant
   multiset rules, Ackermann-complete for general ones, undecidable for strings (§5, §4.4).
4. **Weakest recogniser of merging, by geometry** (details and status in §6): tree-like →
   pushdown (one counter if the tree is a line); flat of rank `d` → `d` counters, not
   context-free; negatively curved → nothing below "real-time Turing machine / growing
   context-sensitive" is known; arbitrary → context-sensitive always suffices when worlds are
   visible configurations, and nothing suffices (undecidable) when worlds are defined as classes
   of histories.

---

## 1. Set-up: three questions and three places a rule can fire

For a multiverse there are three different languages/problems; mixing them up causes most of the
confusion about "context-free".

| | question | name |
|---|---|---|
| Hist | which sequences of events are possible from a start world | trace / Szilard language |
| Loop, Merge | do two histories end in the same world | word problem |
| Reach | is there any history from world `x` to world `y` | reachability |

and three models, by where rules may fire:

| model | worlds | Hist | Loop / Merge | Reach |
|---|---|---|---|---|
| **End**: rules fire at one end of a string (prefix rewriting = pushdown systems) | strings | context-free | context-free **[known]** | regular sets, polynomial **[known]** |
| **Anywhere, multisets** (Petri nets) | vectors in `N^d` | Petri-net language, context-sensitive **[known]** | intersection of `d` deterministic one-counter languages; context-free iff no quarter-plane **[proved here]** | decidable, Ackermann-complete; NP-complete for one-reactant rules **[known]** |
| **Anywhere, strings** (semi-Thue systems; "multiway systems") | strings | context-sensitive | context-sensitive **[proved here, easy]** | undecidable **[known]** |
| **Class**: worlds are histories modulo declared merges (monoid/group presentations) | elements of `⟨A|R⟩` | all words | the word problem: anything up to undecidable **[known]** | trivial |

The anchor theorem (Muller–Schupp) lives in the last row. Note the link between the last two
rows: Reach for a set of string rules is exactly Merge (the word problem) of the monoid presented
by the same rules. So "undecidable" does not disappear when worlds are made visible; it moves from
"did these histories merge" to "can these worlds be connected".

Sources for the table are given in the sections below.

---

## 2. The reversible dictionary (every rule undoable: groups)

`G` finitely generated, `WP(G)` = words equal to 1. All rows **[known]**; the last column says
how far I verified the source.

| language class of loops | groups | geometry of the Cayley graph | source, verification |
|---|---|---|---|
| regular | finite | bounded | Anisimov 1971, *Kibernetika* 4. Checked via [Wikipedia: Muller–Schupp theorem](https://en.wikipedia.org/wiki/Muller%E2%80%93Schupp_theorem) |
| one-counter | virtually cyclic | a line (2 ends) or bounded | Herbst 1991 (not opened; stated secondhand). Elementary proof via linear growth: Holt–Owens–Thomas 2008, [J. Aust. Math. Soc. 85](https://www.cambridge.org/core/journals/journal-of-the-australian-mathematical-society/article/groups-and-semigroups-with-a-onecounter-word-problem/90F92FFB2C8107410F904CD9FA38AB97) (abstract checked) |
| context-free | virtually free | quasi-isometric to a tree; context-free graph (finitely many end types); decidable monadic theory | Muller–Schupp 1983 *JCSS* 26 + Dunwoody 1985 *Invent. Math.* 81 (accessibility); Muller–Schupp 1985 *TCS* 37; Kuske–Lohrey 2005. Checked via Wikipedia page above and [TCS bib entry](https://ftp.math.utah.edu/pub/tex/bib/idx/tcs1985/37/1/51_75.html). "Quasi-isometric to a tree" is the standard reformulation; I did not check a specific source for that wording |
| intersection of `n` one-counter languages | virtually abelian of rank ≤ `n` | flat, dimension ≤ `n` | Holt–Owens–Thomas 2008 (same paper; abstract + [lecture slides](https://www-users.york.ac.uk/~varg1/RMT-York.pdf) for the rank statement) |
| intersection of finitely many context-free ("poly-CF") | contains all f.g. subgroups of direct products of free groups, up to finite index; **conjecturally** nothing else | products of trees | Brough, [arXiv:1104.1806](https://arxiv.org/pdf/1104.1806). Conjecture open; the class is not quasi-isometry invariant (Bondarenko, [arXiv:2402.07494](https://arxiv.org/pdf/2402.07494)) |
| complement context-free ("co-CF") | virtually abelian, virtually free, closed under direct products and f.g. subgroups; Thompson's `V` (hence `F`, `T`); **conjecturally** exactly the f.g. subgroups of `V` | no geometric characterisation known | Holt–Rees–Röver–Thomas 2005, [J. LMS 71](https://www.cambridge.org/core/journals/journal-of-the-london-mathematical-society/article/abs/groups-with-contextfree-coword-problem/F4EB725D4CFD09DABFEDB0FAB8BF7926); Lehnert–Schweitzer 2007, [arXiv:math/0507090](https://arxiv.org/abs/math/0507090); conjecture: Lehnert, revised by Bleak–Matucci–Neunhöffer, [arXiv:1312.1855](https://arxiv.org/pdf/1312.1855) |
| indexed | no group outside the virtually free ones is known to have an indexed word problem | — | question of Gilman–Shapiro, [arXiv:math/9812028](https://arxiv.org/abs/math/9812028) (partial result for a restricted automaton model); status restated in 2026 in [arXiv:2609.13871](https://arxiv.org/pdf/2609.13871) |
| ET0L | **conjecture**: ET0L word problem ⇔ virtually free | — | Ciobanu–Elder–Ferov, [arXiv:1705.02809](https://arxiv.org/pdf/1705.02809) |
| EDT0L | must be a torsion group; **conjecture**: finite | — | Bishop–Elder–Evetts–Gallot–Levine, [arXiv:2505.20057](https://arxiv.org/abs/2505.20057) |
| complement ET0L | Grigorchuk's group; all bounded automata groups | self-similar | Ciobanu–Elder–Ferov (above); Bishop–Elder, [arXiv:1811.10157](https://arxiv.org/pdf/1811.10157); Al Kohli–Holt–Rees, [arXiv:2408.05323](https://arxiv.org/abs/2408.05323) |
| real-time Turing machine; growing context-sensitive | hyperbolic groups (Dehn's algorithm); also f.g. nilpotent | negatively curved (thin triangles) | Holt–Rees, [*Solving the word problem in real time*](https://www.mas.ncl.ac.uk/~nser/abstracts/realtime.html) (abstract). Growing context-sensitive ⇔ solvable by a non-deterministic Cannon algorithm: Holt–Rees–Shapiro, [arXiv:0801.4533](https://arxiv.org/abs/0801.4533) (abstract); that Dehn's algorithm is a special case is my inference from the definition, not a quoted statement |
| deterministic context-sensitive | f.g. subgroups of automatic groups — "most groups people meet" | — | Shapiro 1994, [arXiv:math/9306204](https://arxiv.org/abs/math/9306204); the deterministic form is as reported by later surveys |
| recursively enumerable, undecidable | some finitely presented groups | — | Novikov 1955, Boone 1959 (textbook; not re-verified by search) |

What the ET0L line of work has delivered so far concerns *complements* of word problems; for word
problems themselves the classical grammar classes strictly between context-free and
context-sensitive (indexed, ET0L) contain, as far as is known, no new groups. That is itself an
answer: **between "tree" and "anything", the grammar hierarchy does not see groups; counters,
intersections, complements and machine classes (real-time, Dehn-type) do.**

---

## 3. Rule shape decides nothing when rules are undoable

**Proposition T [proved here; a Tietze move].** Every finitely presented monoid (or group) has a
finite presentation in which every relation has a single letter on one side.
*Proof.* For each relation `u = v` add a new letter `c` and replace the relation by `c = u`,
`c = v`. ∎

So in the Class reading "context-free rule shape" is no restriction. Even one such relation on two
letters leaves the tree-like world: `a = bab` presents a monoid inside the Klein-bottle group; it
contains a free commutative monoid of rank 2 (`a²` and `b`), so its word problem is not
context-free (census row `aba = b`, certificate `N2!`). **[proved here + verified]**
Among the relations *letter = word* with word length ≤ 4 on two letters: 24 context-free, 2 not
(`b = aba`, `b = abba`; exact certificates), 1 probably not (`b = abab`, range-only pattern),
2 undecided (`b = aaba`, `b = abaa`). **[proved, machine-assisted / data, §4.3]**

What *is* governed by rule shape, for groups, is the existence of a **confluent** rewriting
system of that shape **[known]**: finite special confluent systems present exactly the free
products of finitely many cyclic groups (Cochet); finite monadic confluent systems present exactly
the plain groups = free products of finitely many finite and infinite cyclic groups (Gilman's
conjecture, proved by Eisenberg–Piggott, [arXiv:1806.06155](https://arxiv.org/pdf/1806.06155)); all
of these are virtually free (Diekert 1987). (Cochet and Diekert as cited in Eisenberg–Piggott.)
So "context-free shaped rules *that never need backtracking*" do give tree-like multiverses.

---

## 4. The irreversible case

### 4.1 Rules that fire at one end: always context-free **[known]**

A finite set of rules `u → v` applied only at the left end of a string is a pushdown system; the
left sides may have any length.

* The transition graph is a context-free graph in the sense of Muller–Schupp (finitely many
  isomorphism types of ends), and conversely such graphs are pushdown graphs: Muller–Schupp 1985
  (above); Caucal, *On the regular structure of prefix rewriting*,
  [HAL inria-00075362](https://hal.ccsd.cnrs.fr/INRIA/inria-00075362v1) (abstract checked).
* The set of worlds reachable from a regular set is regular and computable in polynomial time:
  Büchi 1964 (regular canonical systems; cited via the Caucal abstract and lecture notes, not
  opened); Bouajjani–Esparza–Maler, CONCUR 1997,
  [doi:10.1007/3-540-63141-0_10](https://www.doi.org/10.1007/3-540-63141-0_10).
* Hence `Loop(w)` and `Merge` are context-free: run the pushdown forward on the first history and
  backward on the reversed second one (reversed prefix rules are prefix rules). **[proved here,
  immediate]**

For *quasi-transitive* graphs the three conditions "quasi-isometric to a tree", "context-free
graph", "virtually free automorphism group" are equivalent (Rodaro,
[arXiv:2302.06664](https://arxiv.org/pdf/2302.06664), abstract; for inverse graphs). Multiverses of
irreversible rules are not quasi-transitive, which is why §4.3 looks different.

### 4.2 Worlds as classes of histories: what is known for monoids

**[known]**, with the definition `WP(M) = { u # v^rev : u =_M v }` (Duncan–Gilman 2004):

* Regular ⇔ finite; one-counter ⇒ linear growth (Holt–Owens–Thomas 2008, above).
* **Special monoids** (all relations `w = 1`): context-free ⇔ the group of units is virtually
  free. Nyberg-Brodda, [arXiv:2011.09466](https://arxiv.org/abs/2011.09466). This is the one full
  generalisation of Muller–Schupp beyond groups that I found. Decidable for one relation; extended
  to one-relation monoids containing a non-trivial idempotent by "compression"
  ([arXiv:2012.01402](https://arxiv.org/pdf/2012.01402)).
* Closure properties: finite Rees index sub/supersemigroups (Hoffmann–Holt–Owens–Thomas,
  [DLT 2012](https://bibtex.github.io/DLT-2012-0002HOT.html), as reported by Brough–Cain–Pfeiffer);
  free products (Brough–Cain–Pfeiffer, [arXiv:1903.10493](https://arxiv.org/pdf/1903.10493); also
  Nyberg-Brodda [arXiv:2112.10665](https://arxiv.org/pdf/2112.10665)). Not closed under direct
  products (`N × N`).
  Completely simple semigroups: context-free ⇔ Rees matrix semigroup over a virtually free group.
* Context-free word problem ⇒ word-hyperbolic in the sense of Duncan–Gilman (Thomas's
  [slides](https://manchester-semigroups.github.io/NBSAN/slides/nbsan10_thomas.pdf)); monoids given
  by confluent context-free monadic systems are word-hyperbolic (Cain–Maltcev,
  [arXiv:1201.6616](https://arxiv.org/pdf/1201.6616)).
* Quasi-isometry for monoids exists as a notion (directed, "semimetric" spaces; Gray–Kambites,
  [arXiv:0906.0473](https://arxiv.org/pdf/0906.0473)) but no theorem ties it to the word problem.
* The word problem for one-relation monoids is open in general; it reduces to the two shapes
  `bUa = aVa` and `bUa = a` (Adjan–Oganesyan; survey: Nyberg-Brodda,
  [arXiv:2105.02853](https://arxiv.org/pdf/2105.02853)). Note that `bUa = a` is a single
  context-free-shaped relation: by Proposition T's logic the hard core of the problem already has
  that shape.

**The gap [open].** There is no algebraic or geometric characterisation of the finitely generated
(or finitely presented) monoids with context-free word problem, not even for one relation.

### 4.3 What I can add

**M1 [proved here; presumably folklore].** *A monoid presented by a finite confluent monadic
system (every right side has length ≤ 1, every rule shortens) has context-free word problem.*
Proof. For a letter `x` the set `L(x) = { w : w →* x }` is context-free (read the rules backwards
as productions; rules with empty right side become insertions). If `w →* s_1…s_m` with `m ≥ 1`
then `w ∈ L(s_1)…L(s_m)`. A pushdown automaton reads `u`, keeping the normal form on the stack
(after pushing a letter only a suffix can be reducible, and reducing it leaves a suffix); then on
`v^rev` it pops `s_m` and checks a factor in `L(s_m)^rev` using the stack above, pops `s_{m-1}`,
and so on. By confluence `u = v ⇔ v →* nf(u)`. ∎

**M2 [proved here].** *If the right Cayley graph of `M` (from the identity) is a pushdown graph,
then `WP(M)` is context-free. In particular this holds if, for a finite complete rewriting system
with left sides of length ≤ `m`, there is `L ≥ m` such that for every irreducible `s` of length
exactly `L` and every letter `x`, `nf(sx)` agrees with `s` on the first `m` letters.*
Proof. First part: forward run on `u`, backward run on `v^rev`. Second part: for irreducible
`w = p s`, `nf(wx) = p·nf(sx)`, because `p·nf(sx)` has no reducible factor (one would have to
start in `p` and end beyond the `m` letters of `s` that survive). So right multiplication is
rewriting of a bounded suffix on a regular set of stacks; the condition is a finite check. ∎

**The converse of M2 is false, and growth and local finiteness say nothing [proved here].**

* `⟨a,b | ab = b⟩`: confluent monadic, so context-free. Normal forms `b^j a^i`; every `b^j a^i`
  goes to `b^{j+1}` under `b`: infinite in-degree, not a context-free graph.
* Its opposite `⟨a,b | ba = b⟩` (same word-problem class, since context-free languages are closed
  under cyclic shift, which swaps the two sides of `#`): the right Cayley graph is a locally
  finite tree with self-loops, and the number of elements of length ≤ `n` grows like `n²`.
* `⟨a_1..a_d | a_j a_i = a_j (i < j)⟩`: confluent monadic, a tree with self-loops, growth `n^d`.
  For groups context-free forces linear or exponential growth. By Holt–Owens–Thomas these
  monoids are context-free but not one-counter for `d ≥ 2`.

So for monoids the right and left Cayley graphs differ, a tree can have any polynomial growth, and
neither growth nor ends nor local finiteness characterises context-freeness.

**Lemma B (staircase lemma) [proved here; not found].** *If `WP(M)` is context-free there is `K`
such that for all `u =_M v` there are prefixes `(p_0,q_0) = (1,1), …, (p_N,q_N) = (u,v)`, each
step lengthening exactly one of `p`, `q`, with `p_k α_k =_M q_k β_k` for some `|α_k|,|β_k| ≤ K`.*
Proof. Take a grammar in Chomsky normal form and a derivation tree of `u # v^rev`. Each
nonterminal `X` on the path from the root to `#` derives a factor `α # β^rev` with `u = pα`,
`v = qβ`. Replace that subtree by a shortest word `α_X # β_X^rev` derivable from `X` (it contains
`#`, since every word of the language has exactly one): the result is in `WP(M)`, so
`p α_X = q β_X`. `K` = the longest such shortest word. Going down the path one step adds a factor
to `p` or to `q`. ∎

This is the monoid version of "loops have bounded triangulations". It proves non-context-freeness
of `N²` (`u = a^i b^j`, `v = b^j a^i`: no staircase once `i,j > 3K`) and of the Baumslag–Solitar
monoid `⟨a,b | ba = aab⟩` (`u = b^i a`, `v = a^{2^i} b^i`). `bigon_width.py` computes the least `K`.

**Theorem M3 (clocked multiverses) [proved here; not found].** *Let `M = ⟨A | R⟩` with every
relation length-preserving, and suppose `M` embeds in a group `G` generated by `A` (for one
relation `u = v` with `u, v` non-empty it suffices that the first letters differ and the last
letters differ: Adjan 1960, as quoted in [arXiv:2608.01983](https://arxiv.org/pdf/2608.01983),
Thm 1.3; then `G = ⟨A | u = v⟩` as a group). The following are
equivalent.*

1. *`WP(M)` is context-free.*
2. *`WP(M)` is accepted by a deterministic one-turn pushdown automaton (a deterministic linear language).*
3. *Thin bigons: there is `C` with `d_G(u[:i], v[:i]) ≤ C` for all `u =_M v` and all `i`.*
4. *The relation `{(u,v) : u =_M v}` is recognised by a synchronous two-tape finite automaton.*

Proof. (1⇒3) In Lemma B, lengths give `| |p_k| − |q_k| | ≤ K`, so each step adds at most `2K`
letters, and `p_k^{-1} q_k = α_k β_k^{-1}` has length ≤ `2K` in `G`; hence
`d_G(u[:i], v[:i]) ≤ 7K`. (3⇒4) States: the ball of radius `C` in `G`; from `d` read `(x,y)` and
go to `x^{-1} d y`; accept at `1`. Equal words stay inside by (3); a run ending at `1` means
`u =_G v`, hence `u =_M v`. (3⇒2) Push `u`; on `v^rev` run this difference automaton backwards
from `1`, popping one letter per input letter; the backward step `d ↦ x d y^{-1}` is
deterministic. (4⇒1) The same with any synchronous automaton run backwards (nondeterministically).
(2⇒1) trivial. ∎

In words: *if every event advances a common clock, merging is context-free exactly when two
histories that will merge never drift more than a bounded distance apart; and then matching the
two histories letter against letter with a bounded memory of their difference is enough.*
The geometry that matters is that of directed bigons. Trace monoids and braid monoids fall under
M3 (they are length-preserving and group-embeddable): they are context-free only when free.

**Theorem M4 [proved here + verified; not found].** *`M = ⟨a,b | baa = abb⟩` has context-free
(deterministic linear) word problem.*

Proof. The single rule `baa → abb` is complete (no overlaps, moves `a` leftwards); irreducible
words are `a^i z`, `z ∈ {b, ba}^*`. For irreducible `m = m'(ba)^k` with `k` maximal,
`nf(ma) = m' a b^{2k}` and `nf(mb) = mb` (**[verified]** all 6745 irreducible words to length 15).
Normalise a word `w` letter by letter; each letter causes at most one such *cascade*, which
changes the letters in a window `(ba)^k a ↦ a b^{2k}`. After a cascade the window reads `a b^{2k}`
with `2k ≥ 2`; a later cascade needs an alternating suffix `(ba)^{k'}`, which can start no earlier
than the last `b` of that block. So a prefix length `i` lies strictly inside at most one window,
and there `w[:i]^{-1} nf(w)[:i]` is `a b^{-1}` (even offset: `(ba)^j a = a b^{2j−1} b`) or
`b^{-1} a` (odd offset: `(ba)^j b·aa = a b^{2j}·bb`). So every word fellow-travels its normal
form with differences in `D = {1, ab^{-1}, b^{-1}a}`, equal words have differences in `D D^{-1}`,
and Theorem M3 applies. ∎

Checks (`thin_baa_abb.py`): the three-way claim holds for all words of length ≤ 15 (0 violations
in 983,040 prefix comparisons); the resulting equality automaton has 5 live states and decides all
3792 equal pairs of length ≤ 9 correctly. **[verified]**

*Second proof, finite and inside the monoid* (the table and the transitivity check are from
Codex's review; I re-derived the invariant and re-ran the check). States carry
a completion pair `(α,β)` with invariant `pα = qβ` for the prefixes read so far:
0 `(1,1)`, 1 `(bb,aa)`, 2 `(aa,bb)`, 3 `(b,a)`, 4 `(a,b)`; transitions on letter pairs
`0: aa→0, ab→1, ba→2, bb→0`; `1: ba→3`; `2: ab→4`; `3: aa→1, ba→0, bb→1`; `4: aa→2, ab→0, bb→2`;
all others dead. Each transition preserves the invariant by one use of `baa = abb`, so acceptance
at state 0 implies equality. The accepted relation contains the identity and the relation in any
context, and is transitive (47 reachable triples in the triple product, none with the outer two
at 0 and the third elsewhere), so it contains equality. This needs neither the embedding in a
group nor the cascade argument. **[proved; machine-checked]**

Why this is worth having:

* `M` is two-sided cancellative and embeds in `G = ⟨a,b | baa = abb⟩`. With `x = ba^{-1}`,
  `G = F(x,y) ⋊ Z`, `a` acting by `x ↦ y`, `y ↦ y^{-1}x` (abelianised: trace −1, determinant −1,
  so hyperbolic). `ba` commutes with `[ba^{-1}, aba^{-2}]`, so `G ⊇ Z²` and `WP(G)` is not
  context-free. **[proved here; relation and commutation re-checked by machine]**
  *The same rule, made undoable, is not context-free; the flat is there but forward-moving
  histories cannot see it* (no positive word of length ≤ 16 commutes with `ba` except its powers
  **[verified]**).
* The undirected right Cayley graph of `M` stays connected after removing balls of radius 2…7
  inside the ball of radius 14 (one end), in-degree ≤ 2, exponential growth 1.618. **[data]**
  A one-ended group is never context-free.
* So the census observation "the only cancellative context-free ones are the cyclic ones" (below)
  was an artefact of the certificates, and the natural conjecture "cancellative + context-free ⇒
  the group with the same presentation is virtually free" is **false**.

**Census of one-relation monoids `⟨a,b | u = v⟩`, `|v| ≤ |u| ≤ 4`, up to `a ↔ b`**
(`monoid_census.py`, `out/census4.tsv`, `out/census_summary.out`): 240 presentations.

| verdict | count | how |
|---|---|---|
| context-free | 132 | M1: 19 monadic + 10 special; M2: 95 (finite check; for the monoid or its opposite); 5 with a redundant generator; 2 by M4 (`baa = abb` and its mirror image); `aba = 1` by hand (it is the group `Z`) **[proved, machine-assisted]** |
| not context-free | 29 | a rank-2 free commutative submonoid certified exactly (`N2!`: Adjan embedding + torsion-freeness of the one-relator group, or the relation preserves letter counts) **[proved, machine-assisted]** |
| not context-free, candidates | 16 | a crossing pattern (`N2~` 6, `cross` 4) or an apparently non-semilinear one (`nonlin` 6) seen on a finite range of exponents only. Not proofs: in particular unequal first differences do not show non-semilinearity. `aab = ba` (`ba^j = a^{2j}b`, Baumslag–Solitar) is among them and is not context-free by the staircase argument above **[verified, range]** |
| undecided | 63 | 36: no finite complete system found (includes the braid monoid `aba = bab`, which is not context-free by hand: `a` and `(aba)²` commute, and `abba = 1`, the Klein-bottle group); 27: complete system, no certificate |

Observations **[data]**:
* Growth: context-free ones occur with `n`, `n²` and exponential growth; so do the others.
  (Growth *type* is exact when read off the automaton of normal forms; the printed rate is a
  ratio of two sphere sizes; for systems completed with a non-shortlex order, e.g. `aaa = ab`,
  the type itself is a finite-sample estimate, marked `~` in `out/census4.tsv` (19 rows). Ends and
  in-degrees are finite-ball observations.)
* Every certified context-free infinite monoid except the cyclic ones has a right or a left
  Cayley graph whose number of ends grows with the radius removed; on the side where the estimate
  is 1 the graph is not cancellative (in-degrees 3 to 34 inside the ball). `baa = abb` is the
  exception: estimate 1 on both sides, in-degree ≤ 2.
* For the 27 undecided monoids with a complete system, `out/bigon_census.out` gives a sampled lower
  bound on the staircase width `W(n)` for `n ≤ 11`: final value 2 for 18 of them, 3 for 6, 4 for 3, with
  no visible growth. For 17 of them this proves nothing (relations that change length).
* **A dichotomy in the clocked class.** Take the 28 relations `u = v` with `|u| = |v| ≤ 4`, first
  letters different, last letters different (so Theorem M3 applies). 11 contain `N²` (exact
  certificate) and the braid monoid does by hand: not context-free. `baa = abb` and its mirror
  image are context-free (M4). For the other 10 (`baaa = aabb`, `baaa = abab`, `baaa = abbb`,
  `baba = aaab`, `babb = aaaa`, `babb = abaa`, `bbaa = aaab`, `bbab = aaaa`, `bbab = aaba`,
  `bbba = aaab`) the width of random words of length up to 32 against their normal forms is 2 or
  3 (`out/thin_candidates.out`; the control `ba = ab` grows past 8), so by M3 they are almost
  certainly context-free too. 4 have no complete system and were not examined. No case in between
  ("no flat, but fat bigons") was found. **[data; open]**

**Questions [open].**
(Q1) Is the staircase condition of Lemma B, perhaps with a regularity requirement on the
"difference types", sufficient for context-freeness of a finitely presented monoid?
(Q2) Prove thin bigons for the ten candidates (a cascade argument as in M4 should do; two of them
have a two-rule complete system). (Q3) Is it true that a length-preserving, group-embeddable
one-relation monoid has context-free word problem iff it contains no `N²`? `ba = ab` is fat,
`baa = abb` is thin; the proof of M4 suggests the mechanism: a rewritten window cannot be
rewritten again.

### 4.4 Rules anywhere on strings

* **Context-sensitive is always enough [proved here, easy].** For a finite string rewriting
  system and a start world `w`, the set of rule-name sequences that can be applied (at some
  positions) and lead back to `w` is in NSPACE(n): the world has length ≤ `|w| + c·n` after `n`
  events; guess positions. If histories record positions, deterministic linear space suffices.
  So with visible worlds the merge language is never worse than context-sensitive; undecidability
  sits in Reach (Markov–Post). Derivation ("Szilard") languages were studied by Moriya 1973 and
  Penttonen 1974; I only confirmed the bibliographic data, not their theorems.
* **Rule names alone lose the geometry [proved here, example].** `A → BAB`, `B → ε` from `A`:
  the worlds `B^i A B^j` form a quarter-plane, but the rule-name loop language only sees `i + j`
  and is one-counter. For a geometric dictionary the history must determine the world.
* **Histories up to reordering of independent events [known].** Two rule applications at disjoint
  positions commute. Filling in these squares gives the Squier complex of the presentation; its
  fundamental group at a world `w` is the *diagram group* `D(P, w)` (Guba–Sapir; survey: Genevois,
  [arXiv:2211.12068](https://arxiv.org/pdf/2211.12068)). Facts that speak to the seed question:
  - For the single context-free-shaped rule `x → xx` with its undo, the diagram group at `x` is
    Thompson's group `F` (Guba–Sapir; stated in
    [arXiv:math/0005114](https://www.arxiv.org/pdf/math/0005114) and
    [arXiv:math/0301225](https://arxiv.org/pdf/math/0301225)). `F` is not virtually free, so its
    word problem is not context-free; it is co-context-free (subgroup of `V`, §2).
  - A diagram group is free iff it contains no `Z²`; in particular **hyperbolic diagram groups are
    free** (Genevois, [arXiv:1505.02053](https://arxiv.org/pdf/1505.02053)). In this reading there
    is no negatively curved middle ground: tree or flat pieces.
  - Diagram groups act on CAT(0) cube complexes (Farley 2003, as cited in
    [arXiv:1507.01667](https://arxiv.org/pdf/1507.01667)): the multiverse modulo independence is
    non-positively curved and cubical; its cubes are sets of pairwise independent events.

---

## 5. Commutative worlds: multisets, Petri nets

World `m ∈ N^d`; a transition `t = (pre, post)` fires at `x ≥ pre` and gives `x − pre + post`.
Context-free rules = one reactant = `pre` a unit vector (BPP, communication-free nets,
commutative context-free grammars). `Loop(m) = { σ : m —σ→ m }`, letters = transitions.
`SCC(m)` = markings mutually reachable with `m`.

**Proposition [proved here; folklore].** `Loop(m)` is the intersection of `d` real-time
deterministic one-counter languages (one per place: effect zero and never below the precondition).
So in commutative worlds merging is always "flat": checking it is counting.

**Theorem P (Muller–Schupp/Herbst for multisets) [proved here; not found].**
Let `P = { z ∈ N^d ∖ 0 : s, s+z ∈ SCC(m) for some s }`. Then `SCC(m) + P ⊆ SCC(m)`, and the
following are equivalent:

1. `Loop(m)` is context-free;
2. `Loop(m)` is a real-time deterministic one-counter language;
3. `P` has rank ≤ 1 (no two linearly independent elements);
4. `SCC(m)` contains no quarter-plane `s + N z_1 + N z_2` (`z_1, z_2` independent);
5. `SCC(m)` is a finite set, or a finite set plus finitely many parallel rays `f + N q` (so,
   with the metric of its graph, quasi-isometric to a point or to a ray).

Proof. *Pumps act.* If `s, s+z ∈ SCC` and `s' ∈ SCC`, a path `s →* s'` also fires from `s+z`
(monotonicity) and reaches `s'+z`, and a path `s' →* s` takes `s'+z` back to `s+z`; so
`s'+z ∈ SCC`. Hence `SCC + P ⊆ SCC` and `P ∪ {0}` is a submonoid.
*(not 3 ⇒ not 1).* Let `z_1, z_2 ∈ P` be independent; then `m + N z_1 + N z_2 ⊆ SCC`. Take paths
`u_i : m →* m+z_i`, `v_i : m+z_i →* m`. By monotonicity `u_1^i u_2^j v_1^i v_2^j ∈ Loop(m)`, and
any word of `u_1^* u_2^* v_1^* v_2^*` in `Loop(m)` has effect `(i−k)z_1 + (j−l)z_2 = 0`, so
`i = k`, `j = l`. A rational transduction maps this slice onto `{a^i b^j c^i d^j}`.
*(3 ⇒ 5).* Let `F` be the set of minimal elements of `SCC` (finite, Dickson). Every `s ∈ SCC` is
`f + z` with `f ∈ F`, `z ∈ P ∪ {0}`; `P ⊆ N q` for one primitive `q` (and `P = ∅` iff `SCC` is finite, again by Dickson);
`{k : f + kq ∈ SCC}` is a submonoid of `N`, hence finite plus an arithmetic progression.
*(5 ⇒ 2).* Counter = position along the ray, state = which ray and the residue; for large counter
values enabledness and the target ray of each transition are constant, and the shift is constant.
(2 ⇒ 1), (3 ⇔ 4) clear. ∎

`petri_loops.py`, 6000 random nets (2–3 places, 2–4 transitions, weights ≤ 3) **[verified/data]**:

| rules | places | no loop (boxed) | finite SCC (boxed) | one-counter (no witness found) | not context-free (witness) |
|---|---|---|---|---|---|
| one reactant (BPP) | 2 | 1226 | 21 | 155 | 108 |
| one reactant (BPP) | 3 | 1423 | 14 | 44 | 21 |
| general | 2 | 1174 | 57 | 104 | 163 |
| general | 3 | 1393 | 21 | 35 | 41 |

All 333 quarter-plane witnesses pass the exact check "`u_1^i u_2^j v_1^k v_2^l` is a loop iff
`i=k, j=l`" for exponents ≤ 3 (with connecting words; no box). In the one-counter class spheres of
the SCC have at most 3 points and the SCC grows linearly (ratio ≤ 2.4 when the box is doubled).
The SCC is computed inside a box (paths that leave it are ignored), so only the last column is
certified; the first three say "no quarter-plane found". With larger jumps the "finite" label can
be wrong: for `(1,0) → (6,0)` and its reverse, `m = (1,0)`, box 10, the script reports a
two-point SCC although the true one is `{(1+5k, 0)}` (Codex's example; reproduced).
**One-reactant rules produce non-context-free loops about as often as general rules**: the
smallest example is `X → ε`, `X → YY`, `Y → XXX` from `X + Y`.

*Merge instead of Loop.* If a reachable marking `s` has two independent pumps `s →* s+z_1`,
`s →* s+z_2`, then `Merge(m)` is not context-free (same slice). The converse needs the graph, not
the reachable set: `A → A+Y`, `A → B`, `B → B+Z` has a quarter-plane of reachable markings but a
comb-shaped graph and context-free merging; adding `Y → ε` makes it non-context-free.
**[proved here for the examples; general statement open]**

**What context buys here [known].**

* Reachability sets: semilinear for one-reactant nets, with NP-complete reachability (Esparza,
  [Fund. Inform. 31 (1997)](https://www.doi.org/10.3233/FI-1997-3112); the complexity class symbol
  was stripped in the abstract I could read, NP-completeness is confirmed by
  [arXiv:1506.07774](https://arxiv.org/pdf/1506.07774) and attributed there also to Huynh).
  General nets: semilinear up to dimension 5 (Hopcroft–Pansiot 1979, confirmed by search) and not
  in general from dimension 6 (their example; from memory), reachability decidable and Ackermann-complete (upper bound Leroux–Schmitz 2019;
  lower bound Leroux, Czerwiński–Orlikowski, [arXiv:2104.13866](https://arxiv.org/abs/2104.13866)).
  Mutual reachability is EXPSPACE-complete (Leroux, [arXiv:1301.4874](https://arxiv.org/abs/1301.4874)).
* Trace languages (Hist): Petri-net languages are the languages of partially blind multicounter
  machines (Greibach 1978, [TCS 7](https://ftp.math.utah.edu/pub/tex/bib/idx/tcs1975/7/3/311_324.html))
  and are context-sensitive; whether the trace language of a net is context-free is decidable
  (Schwer 1992; Leroux–Penelle–Sutre, [LICS 2013](https://hal.archives-ouvertes.fr/hal-00788744v1):
  context-free iff every intersection with a bounded regular language is; EXPSPACE-complete:
  Leroux–Praveen–Sutre, [CONCUR 2013](https://hal.archives-ouvertes.fr/hal-00851915)). Theorem P is
  the analogue for loops, where one bounded slice suffices and the answer is a rank.
* The systematic classification by rule shape is Mayr's hierarchy of process rewrite systems
  ([Inf. Comput. 2000](https://core.ac.uk/works/16638159)): left/right sides built with sequential
  and/or parallel composition; (1,S) = BPA, (1,P) = BPP, (S,S) = pushdown, (P,P) = Petri nets,
  (1,G) = PA, (G,G) = PRS. Strict with respect to bisimulation, reachability decidable throughout;
  *not* strict for languages in the sequential column (BPA and pushdown both give the
  context-free languages). That is the precise sense in which "context" adds state but not
  grammar when rules fire at one end.
* Causality: with one reactant per event the causal record of a history is a forest (a derivation
  tree up to reordering); with several it is a DAG (a net process in the sense of Goltz–Reisig —
  textbook, not re-verified).

---

## 6. A sharp answer to the seed question

*In this reading the grammar of merging is fixed by the geometry of the multiverse, and the
geometry is fixed by where rules fire and by which events are independent — not by the Chomsky
shape of the rules.*

**What context buys.** (i) Nothing, if every rule can be undone (Proposition T). (ii) Nothing, if
rules fire at one end (pushdown; BPA = PDA as languages). (iii) If rules fire anywhere: events with
more than one cause, hence non-semilinear reachability and the jump NP → Ackermann → undecidable
for Reach; but *not* loops at all scales — those come from independence, which single-symbol rules
already have (Theorem P and its table; Thompson's `F` from `x → xx`).

**Weakest recogniser of merging.**

| multiverse | recogniser | status |
|---|---|---|
| (a) tree-like | pushdown automaton; one counter if the tree is a line; finite automaton if bounded | theorem for groups (Muller–Schupp, Herbst, Anisimov), for prefix rewriting (§4.1), for multisets (Theorem P: only the line occurs), for clocked group-embeddable monoids with "tree-like" read as thin directed bigons (Theorem M3; then a one-turn stack suffices). For general monoids only sufficient conditions (M1, M2) and a necessary one (Lemma B) |
| (b) flat, rank `d` | `d` counters in real time = intersection of `d` one-counter languages; not context-free for `d ≥ 2`; the complement is context-free | theorem for groups (Holt–Owens–Thomas; Holt–Rees–Röver–Thomas); **[proved here]** for multisets |
| (c) negatively curved, not tree-like | Dehn's algorithm: real-time Turing machine, growing context-sensitive grammar; never context-free; no class in between is known to apply | **[known]** for hyperbolic groups; with independence built in, this case does not occur (Genevois) |
| (d) arbitrary | worlds visible: linear bounded automaton (context-sensitive) always suffices. Worlds defined as classes of histories: no recogniser in general | **[proved here, easy]** / **[known]** |

One correction to the intuition behind the question, forced by Theorem M4: for irreversible
multiverses "tree-like" must not be read off the undirected shape. `⟨a,b | baa = abb⟩` looks
one-ended and sits inside a group with a flat, yet its merging is context-free.

---

## 7. Transfer to and from the other folders

Read: `../../../INDEX.md`, `../../update-orders/NOTES.md`, the head of `../../bit-arithmetic/NOTES.md`.

**T1. The Hecke–Kiselman word problem by graph [proved here + data] (`hk_transfer.py`).**
Using their theorem (`w = w'` in `HK_Γ` iff the record trees agree) the Cayley graph can be
explored without a presentation.

* `Γ` acyclic: finite monoid, regular word problem. **[known]**
* `Γ = C_n` (one directed cycle): the record tree at a vertex is a path, so an element is a
  vector `ℓ ∈ N^n` with updates `ℓ_a ← ℓ_{a+1} + 1`. Invariant `ℓ_a ≤ ℓ_{a+1} + 1`, hence
  `max − min ≤ n − 1`: a one-counter graph. **`WP(HK_{C_n})` is a one-counter language** (forward
  run on `u`, backward run on `v^rev` with a bounded guess). **[proved here; verified:
  injectivity and invariant to length 22 for `n = 3,4,5`; spheres constant 6, 16/18, 50]**
  The exact image is the zero vector together with the non-constant vectors satisfying the
  inequalities (Codex's review; **[verified]** for all vectors of sum ≤ 24, 22, 20).
* *Induced-subgraph embedding*: for an induced subgraph `H`, `HK_H → HK_Γ` is injective (terms of
  `H`-words in `Γ` are the `H`-terms with constant children added). **[proved here from their theorem]**
  Hence: **if `Γ` has two directed cycles on disjoint vertex sets with no arrow between the two
  sets, `HK_Γ ⊇ N × N` and the word problem is not context-free.** **[proved here; found by the
  search for two disjoint triangles and for two triangles joined by a path `0→6→3`]**
* Two triangles sharing a vertex, sharing an arrow, or joined by one arrow: exponential growth
  (consistent with Męcel–Okniński: free submonoid iff two cycles joined by a path;
  [slides](https://mimuw.edu.pl/~amecel/referaty/spa-mecel.pdf), [arXiv:1811.09060](https://www.arxiv.org/pdf/1811.09060)),
  and **no** commuting pair generating `N²` among elements of word length ≤ 6. **[data]**
  Triangle with a tail: quadratic growth, no `N²`; I expect context-free (stack = the cycle
  counter in unary, a marker for the tail) but did not prove it. **[speculative]**
* Conjecture **[open]**: `WP(HK_Γ)` is context-free iff `Γ` has no two non-adjacent disjoint cycles.

**T2. "One number per arrow" is abelianisation, and its boundary is not the context-free
boundary [tested].** Commuting weights record, for each walk in a record tree, only how often each
arrow is used (its Parikh vector). Their theorem: faithful iff every strongly connected piece is a
vertex or a cycle, i.e. iff the monoid of closed walks at each vertex is cyclic. The exact
counterpart here is Theorem P: counting suffices iff the loop structure has rank ≤ 1. But the two
boundaries differ, and the test shows it: two **disjoint** triangles have faithful commuting
weights and a **non**-context-free word problem (independent counters), while two triangles
**sharing** a vertex break commuting weights and show no flat in the range searched (the
elements found behave like a free monoid, i.e. like a stack). Failure of abelianisation signals *non-commuting loops at one place* (tree-like,
the one-counter/context-free boundary of Herbst); failure of context-freeness signals *commuting
loops at two places* (the Muller–Schupp boundary).

**T3. Record trees are causal records [observation].** Their word problem is solved by comparing
hash-consed terms: the world *is* the causal record of the history up to dead events. That is the
"worlds visible" situation of §6(d) at its cheapest: linear time, although the grammar class is
beyond context-free whenever `N²` embeds. In Petri nets the world forgets everything but counts;
in `HK` it forgets nothing causal. Both make merging easy for opposite reasons.

**T4. From here to there [untested suggestions].** (i) The staircase width of Lemma B is
computable from the term model and would give evidence for or against the conjecture in T1 on the
figure-eight graph. (ii) M2's finite suffix check applies to any `HK_Γ` with a finite complete
system (Męcel–Okniński give Gröbner bases).

**T5. Small fixed test sets (`programs/bit-arithmetic/`) [analogy, one precise instance].** There a fixed finite list
of inputs decides an identity at every word size. Here the analogous statement is: *one* bounded
slice `u_1^* u_2^* v_1^* v_2^*` decides non-context-freeness of a net's loop language (Theorem P),
and for trace languages bounded regular slices are a complete test (Leroux–Penelle–Sutre). For
monoids no such test exists in general: `baa = abb` has no flat slice and needed a different
argument, and for hyperbolic groups the solution sets of exponent equations are semilinear
(Lohrey, [arXiv:1807.06774](https://arxiv.org/pdf/1807.06774)), so bounded slices should not detect
their non-context-freeness. **[the last clause is speculative]** I did not find a transfer in the
other direction.

---

## 8. Limits of what is here

* Novelty claims (Lemma B, M3, M4, Theorem P, the `HK` statements) rest on a handful of web
  searches. Lemma B and M3 are close in spirit to the theory of automatic and word-hyperbolic
  semigroups and may be known in other words.
* The 16 "candidate" negative census verdicts and all "ends" figures are finite-range
  computations. The Petri classification into finite / one-counter is inside a box.
* Sources marked "abstract" or "secondhand" in §2–§5 were not opened in full. Herbst 1991,
  Cochet, Diekert, Büchi, Novikov–Boone, Goltz–Reisig, Moriya, Penttonen are cited from memory or
  from other papers' reference lists. Adjan's embedding theorem (used in M3, M4 and the `N2!`
  certificate) I saw only as a truncated quotation; the `N2!` certificate also uses that a
  one-relator group whose relator is not a proper power is torsion-free (Karrass–Magnus–Solitar,
  from memory).
* I did not look at graphs (as worlds) at all, nor at the biology/chemistry readings (see
  `../bio-chem/`).


## 8a. Corrections after review

Codex reviewed this folder (reruns at reduced ranges plus a reading of the scripts). I checked
every point; all of them held. What changed:

| what I had written | what it is now | why |
|---|---|---|
| `hk_transfer.py` called the map elements of `HK_{C_n}` → vectors with `ℓ_a ≤ ℓ_{a+1}+1` a bijection | an injection; the exact image is `0` plus the **non-constant** such vectors (§7 T1) | a positive constant vector is unreachable: the last update leaves `ℓ_a = ℓ_{a+1}+1`. Checked for all vectors of sum ≤ 24/22/20. The one-counter statement is unaffected |
| Petri script comment "genuinely finite"; table columns "finite SCC", "one-counter" | "boxed"/"no witness found"; only the non-context-free column is a certificate (§5) | paths leaving the box are ignored; Codex's two-transition net with jumps of 5 is mislabelled (reproduced). Theorem P does not depend on this |
| census: "not context-free: 45" in one row | 29 proved + 16 candidates in separate rows (§4.3); `b = abab` in §3 downgraded to "probably not" | the 16 are finite-range patterns; unequal first differences do not prove non-semilinearity |
| staircase widths printed as `W(n)` | "sampled lower bound on `W(n)`"; `>Kmax` is a cutoff flag | pairs are sampled |
| Theorem M4 checked by an automaton whose states were defined through normal forms, on encountered pairs only | plus an explicit 5-state table with a hand-checked invariant and a transitivity certificate (§4.3, second proof) | Codex's upgrade; it removes the dependence on Adjan's embedding and on my cascade argument |
| growth column mixed exact and estimated types | estimated ones marked `~` (19 rows) | the fallback completion has no normal-form automaton |
| `out/census4.tsv` had 310 rows (a presentation and its letter-swap could both occur) | 240 rows | the swap was not re-normalised; all counts in this file were already taken after deduplication and did not change |

Codex also gave independent proofs of the rank-two half of Theorem P, of Lemma B, and of the
`N²` in the Hecke–Kiselman example with a joining path; they agree with the ones here.

## 9. Files

| file | what |
|---|---|
| `petri_loops.py`, `out/petri_loops.out` | Theorem P: sampling, witnesses, exact checks |
| `monoid_census.py`, `out/census4.tsv` | census of 240 one-relation monoids with certificates |
| `census_summary.py`, `out/census_summary.out` | cross-tables and the list of undecided cases |
| `bigon_width.py`, `out/bigon_census.out` | staircase width (Lemma B) |
| `thin_candidates.py`, `out/thin_candidates.out` | width of long random words for the ten candidates of §4.3 |
| `thin_baa_abb.py`, `out/thin_baa_abb.out` | checks for Theorem M4 |
| `hk_transfer.py`, `out/hk_transfer.out` | Hecke–Kiselman transfer test |
