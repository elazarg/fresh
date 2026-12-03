# Hecke–Kiselman schedules and multitubes' `Worklist`

Bridge between `../NOTES.md` (schedules on oriented graphs, `HK_Γ`) and `~/workspace/multitubes`
(read at commit `2639065`, Lean `v4.36.0`, mathlib `fc4f59e`; nothing there was modified or built).

Tags: **[source file:line]** read in the multitubes source · **[lean]** compiled in the scratch
project `lean-sketch/` (see §3 for exactly what that means) · **[proved]** proof written here ·
**[computed]** `accumulate.py` · **[guess]**. "UNCHECKED" marks Lean signatures that were not compiled.

## 0. Answers

1. Multitubes' relaxation step is **per edge** (`relaxEdge`) and accumulates. The object closest
   to "letter `a` overwrites `s_a` with `F_a` of what it reads" is one coordinate of the Bellman
   operator `bellman lower`, which the library only ever applies to all vertices at once. No
   per-vertex (asynchronous) update is defined anywhere in the library. Data flows from the
   source of an edge to its target, so an HK arrow `a → b` ("`a` reads `b`") is a multitubes
   edge from `b` to `a`.
2. Replacing overwrite by accumulate does **not** coarsen the monoid, apart from one trivial
   effect. With vertex letters the accumulate monoid is `HK` of `Γ` with its non-reading vertices
   deleted (those letters act as the identity); there are no other extra relations. With edge
   letters, which is what `Worklist` has, the monoid of `relaxEdge` operators is exactly `HK` of
   the **line digraph** of the graph. Merely monotone edge maps and join-preserving edge maps
   give the same monoid. In multitubes' terms: two finite edge schedules agree on every
   transport iff the same walks have their edge list as a sublist of both.
3. Best statement for the library (compiled in the scratch project):
   `relaxSweep edges lower finish = ⨆ over walks into finish whose edge list is a Sublist of
   edges, of walkMap walk (lower start)` for supremum-preserving edge maps. `pathClosure` is the
   same join over all walks. Soundness of the four HK relations for `relaxEdge` is also compiled.
4. The "two cycles" failure of commuting weights happens at the same place as multitubes'
   two-loop counterexample (`MaxAffine/Farkas.lean`), and that counterexample's own labels
   separate two schedules that every additive weighting identifies. It is the same locus and the
   same mechanism, not the same theorem.

## 1. Dictionary

All names are in namespace `Maths` / `Maths.Transport`.

| Notion | Lean declaration | Where |
|---|---|---|
| directed multigraph | `structure EdgeGraph (V) (E) where source : E → V; target : E → V` | `Maths/Graph/EdgeGraph.lean:111` |
| walk | `inductive Walk (start : V) : V → Type _` with `nil : Walk start start` and `concat (edge : E) (walkSoFar : Walk start (G.source edge)) : Walk start (G.target edge)` (walks grow at the end) | `EdgeGraph.lean:206` |
| transport | `structure Transport (G : EdgeGraph V E) (Fiber : V → Type uF) where edgeMap : (edge : E) → Fiber (G.source edge) → Fiber (G.target edge)` | `Maths/Multitubes/Basic.lean:197` |
| walk map | `def walkMap`: `.nil => id`, `.concat edge walkSoFar => fun point => T.edgeMap edge (walkMap walkSoFar point)` | `Basic.lean:207` |
| holonomy | `def holonomy (T) {base : V} (cycle : G.Walk base base) : Fiber base → Fiber base := T.walkMap cycle`; composition is `holonomy_append` | `Basic.lean:281`, `:289` |
| section | `def IsSection T family : Prop := ∀ edge : E, T.edgeMap edge (family (G.source edge)) = family (G.target edge)` | `Basic.lean:492` |
| lax section | `def IsLaxSection [∀ vertex, LE (Fiber vertex)] T family : Prop := ∀ edge : E, T.edgeMap edge (family (G.source edge)) ≤ family (G.target edge)` | `Basic.lean:516` |
| monotone transport | `def IsMonotone (T) : Prop := ∀ edge : E, Monotone (T.edgeMap edge)` | `Basic.lean:532` |
| incoming join | `def incomingSup family vertex := ⨆ edge : IncomingAt vertex, fiberCast Fiber edge.property (T.edgeMap edge.1 (family (G.source edge.1)))` | `Maths/Multitubes/Closure.lean:126` |
| least-solution closure | `def leastLaxMajorant lower := sInf {family \| lower ≤ family ∧ T.IsLaxSection family}` | `Closure.lean:202` |
| Bellman operator | `def bellman lower family := lower ⊔ T.incomingSup family`; `leastLaxMajorant_eq_lfp` | `Closure.lean:254`, `:277` |
| path closure | `def pathClosure lower vertex := ⨆ (source : V) (walk : G.Walk source vertex), T.walkMap walk (lower source)`; equals `leastLaxMajorant` under `PreservesSSup` (`pathClosure_eq_leastLaxMajorant`) | `Closure.lean:342`, `:379` |
| relaxation step | `def relaxEdge family edge := Function.update family (G.target edge) (family (G.target edge) ⊔ T.edgeMap edge (family (G.source edge)))` | `Maths/Multitubes/Worklist.lean:71` |
| fair schedule | `def IsFairSchedule (schedule : ℕ → Option E) : Prop := ∀ edge n, ∃ k, n ≤ k ∧ schedule k = some edge` | `Worklist.lean:123` |
| scheduled run | `def scheduledRelaxation schedule seed : ℕ → (∀ vertex, Fiber vertex)` (`none` is an idle step) | `Worklist.lean:127` |
| sweep | `def relaxSweep (edges : List E) family := edges.foldl (fun current edge ↦ T.relaxEdge current edge) family` | `Worklist.lean:226` |
| repeated sweeps | `def sweepRelaxation edges seed : ℕ → _` (`n ↦` the sweep applied `n` times) | `Worklist.lean:296` |
| gain transport | `def ofSMul G X label := ofEdgeAct G X fun edge point => label edge • point`; `walkMap_ofSMul_eq_walkLabel_smul` | `Basic.lean:636`, `:647` |
| walk label / product / sum | `walkLabel` (last edge outermost, anti-multiplicative), `walkProd`, `walkSum` (chronological) | `Maths/Graph/WalkLabel.lean:91`, `:154` |
| edge multiplicities | `def Walk.edgeMultiplicity : G.Walk start finish → E → ℕ` | `EdgeGraph.lean:468` |
| additive (max-plus) layer | `def translationTransport G weight := ofEdgeAct G A fun edge point => point + weight edge`; `IsPotential G weight φ := (translationTransport G weight).IsLaxSection φ` | `Maths/Multitubes/Additive/Potentials.lean:154`, `:193` |

Remarks on the dictionary.

* "Fair sweep" is not a term of the library. There are *fair schedules* (`IsFairSchedule`,
  infinite, with idle steps) and *covering sweeps* (the hypothesis `∀ edge, edge ∈ edges` on a
  list). **[source Worklist.lean:123, :262]**
* A finite HK word corresponds to a `List E` fed to `relaxSweep`, read left to right. The
  theorems of `Worklist.lean` are about the limit (`exists_scheduledRelaxation_eq_leastLaxMajorant`
  `:198`, `exists_sweepRelaxation_eq_leastLaxMajorant` `:365`): under the ascending chain
  condition every fair schedule ends at `leastLaxMajorant`. `HK` describes the finite prefixes,
  about which the file says nothing ("No bound on the number of steps is asserted", `:21`).
* Each `fun family ↦ T.relaxEdge family e` (for `e` not a loop, `T.edgeMap e` monotone) is a
  closure operator on the product order: extensive (`le_relaxEdge` `:88`), monotone
  (`monotone_relaxEdge` `:97`), idempotent (`relaxEdge_relaxEdge_self`, §3). Kiselman's semigroup
  was introduced as the semigroup generated by three closure operators **[known]**; `Worklist`
  studies the monoid generated by these closure operators, and `leastLaxMajorantClosure`
  (`Closure.lean:230`) is their join, because a family is fixed by every `relaxEdge` exactly
  when it is a lax section (`relaxEdge_eq_self`, §3) **[proved]**.

Which object is the HK letter? **[source; grep for `Function.update` finds only
`Worklist.lean` and `Closure.lean`]**

* HK letter `a`, overwrite: `s_a ← F_a(s_b : a → b)`. In multitubes the special form
  `F_a = lower_a ⊔ ⨆ T_e(·)` is `Function.update family a (T.bellman lower family a)`. The library
  defines `bellman` and `incomingSup` as maps on whole families and never updates one coordinate.
* `relaxEdge` is finer (one edge, not one vertex) and inflationary (it joins into the old value).
  A vertex-level accumulate step `s_a ← s_a ⊔ ⨆_{e into a} T_e(s_{source e})` is `relaxSweep` over
  the edges into `a`, in any order: those relaxations commute (`relaxEdge_comm`, §3).

Mismatches.

1. **Direction.** `relaxEdge` changes the *target* from the *source*. So "`a` reads `b`"
   (HK arrow `a → b` in `NOTES.md`) is a multitubes edge `b → a`: `Γ` is the simple graph under
   `G.reverse`. A non-reading vertex of `Γ` (out-degree 0) is a vertex of `G` with no incoming
   edge. `matrixGraph` already uses this orientation (`Potentials.lean:585`: edge `(i, j)` goes
   from `j` to `i`).
2. **One map per edge, combined by join.** An HK update is an arbitrary function of all the
   states it reads. A `Transport` has one unary map per edge and no rule for combining them; an
   update exists only once the fibers have joins. This restriction loses nothing: systems of the
   form `s_a ← L_a ⊔ ⨆ T_ab(s_b)` already separate `HK_Γ` (§2, Proposition 3).
3. **Accumulate versus overwrite.** Loses nothing except that non-reading vertices become
   identity letters (§2, Theorem 1). But accumulate needs monotone edge maps for one of the
   relations, whereas overwrite satisfies all of them for arbitrary functions.
4. **Parallel edges, loops, antiparallel pairs.** `EdgeGraph` allows all three; `HK_Γ` in
   `NOTES.md` is for simple oriented graphs. For vertex letters parallel edges are harmless
   (a vertex reads another twice). For edge letters a loop is not idempotent
   (`x ← x ⊔ T(x)` can keep growing) and an antiparallel pair satisfies no relation beyond
   idempotence; both are outside simple oriented graphs (§2, Theorem 2).

## 2. The accumulate monoid

Convention as in `NOTES.md`: words act left to right; `a → b` means `a` reads `b`; for `a → b`
the relations are `aba ≡ bab ≡ ba` (as words: `b` first, then `a`), `aa ≡ a`, and non-adjacent
letters commute. `T(w)` is the tuple of free overwrite terms.

**Accumulate system.** States in join-semilattices, a map `T_ab` per arrow, and
letter `a` acting by `s_a ← s_a ⊔ ⨆_{a→b} T_ab(s_b)`.

**Free join-preserving model.** `s_a` is a set of walks of `Γ` starting at `a`, the seed is
`{(a)}`, and `T_ab` prepends the arrow. By induction on `w` **[proved]**:

    W(w)_a = { walks a = v_0 → v_1 → … → v_k  :  k = 0, or  v_{k−1} … v_1 v_0 is a scattered subword of w }.

**Theorem 1 (vertex letters). [proved; computed]** Let `Γ` be a simple oriented graph, with or
without cycles, `S` its set of non-reading vertices, and `del_S` the deletion of the letters in
`S`. For words `w, w'` the following are equivalent.

1. `w` and `w'` have the same effect in every accumulate system with monotone maps, from every seed.
2. The same for join-preserving maps.
3. `W(w) = W(w')`.
4. `del_S w ≡ del_S w'` in `HK_Γ`, equivalently in `HK_{Γ∖S}`.

So the accumulate monoid is `HK_Γ / ⟨s = 1 : s ∈ S⟩ ≅ HK_{Γ∖S}`. It is a quotient of `HK_Γ`; the
relations `aa = a`, commutation and `aba = bab = ba` all hold; the only extra relations are
`s = 1` for non-reading `s`. (`Γ∖S` may have new non-reading vertices; they are *not* deleted.)

*Proof.* Let `u` be the prefix of `w` before the last occurrence of `a`. In an accumulate system
with monotone maps the states of each vertex increase in time, so the contributions of earlier
occurrences of `a` are dominated by the last one:

    s_a(w) = s_a(ε)                               if a does not occur in w,
    s_a(w) = s_a(ε) ⊔ ⨆_{a→b} T_ab( s_b(u) )      otherwise.

The overwrite terms satisfy the same recursion without the seed: `T(w)_a = X_a`, resp.
`N_a(T(u)_b : a → b)`. Hence the accumulate state is the image of `T(w)` under
`Φ(X_a) = s_a(ε)`, `Φ(N_a(t_b)) = s_a(ε) ⊔ ⨆ T_ab(Φ(t_b))`, which gives 4 ⇒ 1 once one notes that
`Φ(N_s()) = Φ(X_s)` for `s ∈ S` and that deleting the letters of `S` from `w` replaces `N_s()`
by `X_s` in `T(w)` and changes nothing else. 1 ⇒ 2 ⇒ 3 are specializations. For 3 ⇒ 4, in the
free model `Φ(X_a) = {(a)}` and `Φ(N_a(t_b)) = {(a)} ∪ ⋃_b a·Φ(t_b)`. For a reading vertex `a`,
`Φ(t) = {(a)}` iff `t = X_a`, and otherwise `Φ(t_b) = {p : a·p ∈ Φ(t), p starts at b}` recovers
the image of every child. By induction on the size of the terms, `Φ` is injective on terms
without `N_s()`, `s ∈ S`. So `W(w) = W(w')` gives `T(del_S w) = T(del_S w')`, which is
`del_S w ≡ del_S w'` in `HK_Γ` by the theorem of `NOTES.md`. Finally, for words over `V∖S` the
terms over `Γ` and over `Γ∖S` differ only by the constant children `X_s`, so equality in `HK_Γ`
and in `HK_{Γ∖S}` agree. ∎

Without monotonicity `aba = ba` fails **[computed, `extra`]**; `aa = a`, commutation and
`bab = ba` do not need it.

**Proposition 3 (overwrite with a seed, i.e. one coordinate of `bellman`). [proved; computed]**
The systems `s_a ← L_a ⊔ ⨆_{a→b} T_ab(s_b)` with join-preserving `T_ab` separate `HK_Γ`: in the
free model `Φ(X_a) = {(a)}`, `Φ(N_a(t_b)) = {L_a} ∪ ⋃ a·Φ(t_b)` is injective on all terms, sinks
included. The same holds without the seed, for `s_a ← ⨆_{a→b} T_ab(s_b)` with the empty join
`⊥` at a non-reading vertex, which is one coordinate of `incomingSup` itself: `Φ(X_a) = {(a)}`
contains the empty walk and `Φ(N_a(t_b)) = ⋃ a·Φ(t_b)` does not, and the children are recovered
as before (341 DAGs and 7 cyclic graphs, `extra`). So the restriction to joins of unary edge
maps costs nothing; what loses the non-reading letters is accumulation, not the join.

**Corollary (subword criterion for `HK_Γ`). [proved; computed; literature not settled]** For a
simple oriented graph `Γ`, `w ≡ w'` in `HK_Γ` iff the same walks `u_0 → u_1 → … → u_m` of `Γ`
(`m ≥ 0`) have their reversal `u_m … u_1 u_0` as a scattered subword of `w` and of `w'`.
*Proof.* Add a new vertex `ω` read by every vertex. Then no vertex of `Γ` is non-reading,
`Γ⁺∖{ω} = Γ`, and Theorem 1 with the description of `W` gives the statement. ∎
For the complete DAG this says an element of Kiselman's `K_n` is the set of strictly monotone
scattered subwords of any of its words. One web search did not show whether this is stated in
the literature (Kudryavtseva–Mazorchuk use scattered "quasi-subwords" for canonical forms); it
should be checked before being called new.

**Theorem 2 (edge letters, the `Worklist` setting). [proved; computed; partly lean]** Let `G`
be an `EdgeGraph` and `Λ(G)` its line digraph: vertices are the edges of `G`, and `f` reads `e`
when `G.target e = G.source f`. For edge lists `u, v` the following are equivalent.

1. `T.relaxSweep u family = T.relaxSweep v family` for every transport with join-semilattice
   fibers and monotone edge maps, and every family.
2. The same for supremum-preserving edge maps (complete-lattice fibers).
3. Equality on the free transport (fiber at `x` = sets of walks ending at `x`) from the seed of
   empty walks.
4. For every walk of `G`: its edge list is a sublist of `u` iff it is a sublist of `v`.
5. `u` and `v` produce the same free overwrite terms on `Λ(G)`. When `G` has no loop and no
   antiparallel pair of edges, `Λ(G)` is a simple oriented graph and this is `u ≡ v` in
   `HK_{Λ(G)}`.

Status of the implications: 5 ⇒ 1 for the HK relations **[lean]** `relaxSweep_eq_of_sweepEquiv`;
1 ⇒ 2 trivial; 2 ⇒ 3 because the free transport preserves suprema **[lean]**
`preservesSSup_freeTransport`; 3 ⇔ 4 **[lean]** `mem_relaxSweep_freeTransport`; 4 ⇒ 2 **[lean]**
`relaxSweep_eq_of_sublist_iff`; 4 ⇒ 5 ⇒ 1 in general **[proved]** as in Theorem 1: with `u_e`
the prefix before the last `e`, the contribution `y_e` of edge `e` to its target satisfies
`y_e(w) = T_e( X_{source e} ⊔ ⨆_{f feeds e} y_f(u_e) )`, an overwrite system on `Λ(G)`, and the
free image `Φ(X_e) = ∅`, `Φ(N_e(t_f)) = {(e)} ∪ ⋃ Φ(t_f)·e` is injective on all terms. Unlike
Theorem 1 there is no quotient: an edge out of a vertex with no incoming edge still does
something.

The vertex-level monoid sits inside the edge-level one: sending a vertex to the product of its
incoming edges embeds `HK_{Γ∖S}` in `HK_{Λ(G)}` **[proved: both act faithfully on the free state]**.

**Computations** (`accumulate.py`; all **[computed]**).

* All 341 DAGs with ≤ 5 vertices: the free join-preserving accumulate model, a free monotone
  model, and `Γ∖S` overwrite terms induce the same partition of words, and its size is `|HK_{Γ∖S}|`
  by Todd–Coxeter; the Bellman-overwrite model has `|HK_Γ|` elements. No exception.
* Cyclic graphs (`C_3`, `C_4`, `C_3` with a tail in either direction, two triangles sharing an
  arrow or a vertex, `C_3` feeding `C_3`), all words up to length 14: same partitions (up to
  23906 elements).
* Edge letters: 36 simple DAGs with ≤ 4 vertices, two multigraphs and a 5-edge path, exact sizes equal to
  `|HK_{Λ(G)}|` by Todd–Coxeter; triangle, figure eight, an antiparallel pair, a loop with an
  edge, two loops at one vertex: same partition as the `Λ(G)` overwrite terms up to length 8–9.
* Subword criterion: `K_4`, `K_5` (115 and 1710 classes) and the seven cyclic graphs.

| graph (`i` reads `j`) | `\|HK_Γ\|` | accumulate | Bellman overwrite | `\|HK_{Γ∖S}\|` |
|---|---|---|---|---|
| complete DAG `K_2 … K_6` | 5, 18, 115, 1710, 83973 | 2, 5, 18, 115, 1710 | 5, 18, 115, 1710, 83973 | 2, 5, 18, 115, 1710 |
| path `P_2 … P_6` | 5, 14, 42, 132, 429 | 2, 5, 14, 42, 132 | as `HK_Γ` | 2, 5, 14, 42, 132 |
| `0` reads `1..k`, `k = 2,3,4` | 13, 35, 97 | 2, 2, 2 | as `HK_Γ` | 2, 2, 2 |
| `1..k` read `0`, `k = 2,3,4` | 13, 35, 97 | 4, 8, 16 | as `HK_Γ` | 4, 8, 16 |
| diamond `0→1,2→3` | 56 | 13 | 56 | 13 |

Growth (number of elements reachable by words of length ≤ L, L = 0..9):

| graph | `HK_Γ` | accumulate |
|---|---|---|
| `C_3` | 1, 4, 10, 16, 22, 28, 34, 40, 46, 52 | identical (no non-reading vertex) |
| `C_3`, vertex 2 also reads a new vertex 3 | 1, 5, 15, 31, 50, 72, 97, 125, 156, 190 | 1, 4, 10, 16, 22, 28, 34, 40, 46, 52 (= `C_3`) |
| `C_3`, a new vertex 3 reads vertex 2 | 1, 5, 15, 31, 50, 72, 97, 125, 156, 190 | identical |
| two triangles sharing an arrow | 1, 5, 16, 36, 66, 114, 190, 310, 500, 800 | identical |

Edge-relaxation monoids of small multitubes graphs (= `HK` of the line digraph):
path with 1–5 edges: 2, 5, 14, 42, 132 (Catalan); three edges into one vertex: 8; transitive
triangle: 10; diamond: 25; transitive tournament on 4 vertices (6 edges): 196; two parallel
edges followed by one edge: 13.

What this says about `Worklist`. Finite relaxation schedules are governed by `HK` exactly, not
by something coarser. On a finite acyclic `G` the monoid is finite and has a zero, any list
that contains every walk as a sublist (for example the edges in a topological order), and that
zero is the least lax majorant **[lean]** `relaxSweep_eq_leastLaxMajorant_of_forall_sublist`.
With a closed walk the monoid is infinite and no finite schedule works for every transport,
which is why `Worklist.lean` needs the ascending chain condition.

## 3. What could be stated in multitubes

**What "[lean]" means.** `lean-sketch/` is a separate Lake project with the same toolchain and
the same mathlib revision (linked from the shared store; nothing was downloaded and mathlib was
not rebuilt). It contains byte-identical copies (`cmp`) of six multitubes files
(`Graph/EdgeGraph`, `Graph/WalkLabel`, `Multitubes/Basic`, `Morphism`, `Closure`, `Worklist`)
and `Bridge/Soundness.lean` (468 lines, no `sorry`; `Bridge/Check.lean` prints axioms
`propext`, `Classical.choice`, `Quot.sound` only). So the statements below typecheck and are
proved against the real definitions, but **not** inside the repository: the file uses plain
`import`, has not been through `scripts/check.sh`, the style linters or the docstring checks,
and its names are proposals. Rebuild: `cd lean-sketch && lake build Bridge`.

### (a) Soundness of the HK relations — **[lean]**, easy (≈ 150 lines with the sweep version)

```lean
-- [DecidableEq V] [∀ vertex : V, SemilatticeSup (Fiber vertex)]
theorem relaxEdge_le {family majorant : ∀ vertex, Fiber vertex} (edge : E)
    (hle : family ≤ majorant)
    (hedge : T.edgeMap edge (family (G.source edge)) ≤ majorant (G.target edge)) :
    T.relaxEdge family edge ≤ majorant
theorem relaxEdge_relaxEdge_self (family : ∀ vertex, Fiber vertex) (edge : E)
    (hloop : G.source edge ≠ G.target edge) :
    T.relaxEdge (T.relaxEdge family edge) edge = T.relaxEdge family edge
theorem relaxEdge_comm (family : ∀ vertex, Fiber vertex) (e f : E)
    (hef : G.target e ≠ G.source f) (hfe : G.target f ≠ G.source e) :
    T.relaxEdge (T.relaxEdge family e) f = T.relaxEdge (T.relaxEdge family f) e
theorem relaxEdge_absorb_left (family : ∀ vertex, Fiber vertex) (e f : E)
    (he : G.source e ≠ G.target e) (hback : G.target f ≠ G.source e) :
    T.relaxEdge (T.relaxEdge (T.relaxEdge family e) f) e = T.relaxEdge (T.relaxEdge family e) f
theorem relaxEdge_absorb_right (family : ∀ vertex, Fiber vertex) (e f : E)
    (hmono : Monotone (T.edgeMap f))
    (hf : G.source f ≠ G.target f) (hback : G.target f ≠ G.source e) :
    T.relaxEdge (T.relaxEdge (T.relaxEdge family f) e) f = T.relaxEdge (T.relaxEdge family e) f
theorem relaxSweep_eq_of_sweepEquiv (hmono : T.IsMonotone) {u v : List E}
    (h : SweepEquiv G u v) (family : ∀ vertex, Fiber vertex) :
    T.relaxSweep u family = T.relaxSweep v family
```

`SweepEquiv G` is the congruence on `List E` generated by `[e,e] ~ [e]`, `[e,f] ~ [f,e]`,
`[e,f,e] ~ [e,f]`, `[f,e,f] ~ [e,f]` under the side conditions above. Observations the proofs
exposed: only `absorb_right` uses monotonicity, and only of the later edge; no relation needs
"`e` feeds `f`" as a hypothesis, only "`f` does not feed `e`"; all proofs go through
`relaxEdge_le` by antisymmetry, so no `fiberCast` appears. Existing lemmas used:
`relaxEdge_target`, `relaxEdge_apply_of_ne`, `le_relaxEdge`, `monotone_relaxEdge`,
`relaxSweep_cons` (`Worklist.lean:76–107`, `:236`). `relaxEdge_le` generalizes the existing
`relaxEdge_le_of_le` (`:110`), which asks for a lax majorant and a monotone map.

### (b) What a finite schedule computes; the free transport separates — **[lean]** for supremum-preserving maps, medium (≈ 200 lines)

```lean
-- [∀ vertex : V, CompleteLattice (Fiber vertex)]
noncomputable def sublistClosure (edges : List E) (lower : ∀ vertex, Fiber vertex) (finish : V) :
    Fiber finish :=
  ⨆ (start : V) (walk : G.Walk start finish) (_ : walk.edges.Sublist edges),
    T.walkMap walk (lower start)
-- [DecidableEq V]
theorem relaxSweep_eq_sublistClosure (hsup : T.PreservesSSup) (edges : List E)
    (lower : ∀ vertex, Fiber vertex) :
    T.relaxSweep edges lower = T.sublistClosure edges lower
-- only [∀ vertex : V, SemilatticeSup (Fiber vertex)] and monotone maps:
theorem walkMap_le_relaxSweep (hmono : T.IsMonotone) (edges : List E)
    (lower : ∀ vertex, Fiber vertex) {start finish : V} (walk : G.Walk start finish)
    (hsub : walk.edges.Sublist edges) :
    T.walkMap walk (lower start) ≤ T.relaxSweep edges lower finish

def freeTransport : Transport G (fun finish => Set (Σ start : V, G.Walk start finish)) where
  edgeMap edge walks := (fun walk => ⟨walk.1, walk.2.concat edge⟩) '' walks
def freeSeed : ∀ finish : V, Set (Σ start : V, G.Walk start finish) := fun finish => {⟨finish, .nil⟩}
theorem mem_relaxSweep_freeTransport (edges : List E) {start finish : V}
    (walk : G.Walk start finish) :
    (⟨start, walk⟩ : Σ start : V, G.Walk start finish) ∈
        (freeTransport G).relaxSweep edges (freeSeed G) finish ↔ walk.edges.Sublist edges
theorem relaxSweep_eq_of_freeTransport_eq [∀ vertex : V, CompleteLattice (Fiber vertex)]
    (hsup : T.PreservesSSup) {u v : List E}
    (hfree : (freeTransport G).relaxSweep u (freeSeed G) =
      (freeTransport G).relaxSweep v (freeSeed G))
    (lower : ∀ vertex, Fiber vertex) :
    T.relaxSweep u lower = T.relaxSweep v lower
```

`relaxSweep_eq_sublistClosure` is the statement I would add first. It is the finite-schedule
refinement of `pathClosure_eq_leastLaxMajorant` (`Closure.lean:379`), it holds with loops,
parallel edges and antiparallel pairs, and it uses `PreservesSSup.map_iSup` and
`PreservesSSup.isMonotone` (`Closure.lean:320`, `:332`). Two compiled corollaries answer
questions `Worklist.lean` leaves open:

```lean
theorem relaxSweep_eq_leastLaxMajorant_of_forall_sublist
    [∀ vertex : V, CompleteLattice (Fiber vertex)] (hsup : T.PreservesSSup) (edges : List E)
    (hall : ∀ (start finish : V) (walk : G.Walk start finish), walk.edges.Sublist edges)
    (lower : ∀ vertex, Fiber vertex) :
    T.relaxSweep edges lower = T.leastLaxMajorant lower
theorem walkMap_le_sweepRelaxation (hmono : T.IsMonotone) {edges : List E}
    (hcover : ∀ edge : E, edge ∈ edges) (seed : ∀ vertex, Fiber vertex) {start finish : V}
    (walk : G.Walk start finish) {n : ℕ} (hlength : walk.length ≤ n) :
    T.walkMap walk (seed start) ≤ T.sweepRelaxation edges seed n finish
```

The second is a step count: `n` covering sweeps propagate every walk of length ≤ `n`.

Not in the library today and needed here: a transport whose fibers are walks, or labels in a
free monoid (grep finds no `FreeMonoid` and no walk-valued fiber). `freeTransport` is
`RelationTransport.powersetTransport` (`Relational.lean:112`) of the function-graph transport of
"extend the walk by the edge", and `preservesSSup_freeTransport` is then an instance of
`RelationTransport.preservesSSup_powersetTransport` (`RelationalClosure.lean:49`).

UNCHECKED, not attempted:

```lean
-- UNCHECKED. The free transport also separates schedules for merely monotone edge maps.
theorem relaxSweep_eq_of_freeTransport_eq_of_isMonotone
    [DecidableEq V] [∀ vertex : V, SemilatticeSup (Fiber vertex)] (hmono : T.IsMonotone)
    {u v : List E}
    (hfree : (freeTransport G).relaxSweep u (freeSeed G) =
      (freeTransport G).relaxSweep v (freeSeed G))
    (family : ∀ vertex, Fiber vertex) :
    T.relaxSweep u family = T.relaxSweep v family

-- UNCHECKED. Completeness of the presentation (Theorem 2, 4 ⇒ 5).
theorem sweepEquiv_of_sublist_iff
    (hloop : ∀ e : E, G.source e ≠ G.target e)
    (hanti : ∀ e f : E, G.target e = G.source f → G.target f ≠ G.source e) {u v : List E}
    (h : ∀ (start finish : V) (walk : G.Walk start finish),
      walk.edges.Sublist u ↔ walk.edges.Sublist v) :
    SweepEquiv G u v
```

The first needs the "last occurrence" recursion of §2 and an evaluation of a finite set of
walks by recursion on walk length: medium to hard, perhaps 300–500 lines, mostly dependent-type
bookkeeping. The second is the theorem of `NOTES.md` (normal forms, then the size argument)
transported to `Λ(G)`: hard; Graham's Lean development for DAGs is the nearest existing
formalization and is not written against multitubes.

### (c) The additive layer — general form **[lean]**, specializations UNCHECKED

```lean
-- [lean]  [DecidableEq V] [∀ vertex : V, LinearOrder (Fiber vertex)]
theorem isGreatest_relaxSweep (hmono : T.IsMonotone) (edges : List E)
    (lower : ∀ vertex, Fiber vertex) (finish : V) :
    IsGreatest {point | ∃ (start : V) (walk : G.Walk start finish),
        walk.edges.Sublist edges ∧ T.walkMap walk (lower start) = point}
      (T.relaxSweep edges lower finish)

-- UNCHECKED specialization (Bellman–Ford along a finite schedule), by
-- `walkMap_translationTransport` and `monotone_edgeMap_translationTransport`
-- (Additive/Potentials.lean:162, :172)
theorem AdditiveTransport.isGreatest_relaxSweep_translationTransport
    {𝕜 : Type*} [AddCommMonoid 𝕜] [LinearOrder 𝕜] [IsOrderedAddMonoid 𝕜] [DecidableEq V]
    (weight : E → 𝕜) (edges : List E) (φ : V → 𝕜) (finish : V) :
    IsGreatest {x | ∃ (start : V) (walk : G.Walk start finish),
        walk.edges.Sublist edges ∧ φ start + walkSum weight walk = x}
      ((translationTransport G weight).relaxSweep edges φ finish)

-- UNCHECKED. On an acyclic graph, integer weights separate schedules.
theorem AdditiveTransport.sublist_iff_of_forall_relaxSweep_eq [DecidableEq V]
    (hacyclic : ∀ (vertex : V) (cycle : G.Walk vertex vertex), cycle.length = 0)
    {u v : List E}
    (h : ∀ (weight : E → ℤ) (φ : V → ℤ),
      (translationTransport G weight).relaxSweep u φ =
        (translationTransport G weight).relaxSweep v φ) :
    ∀ (start finish : V) (walk : G.Walk start finish),
      walk.edges.Sublist u ↔ walk.edges.Sublist v
```

`isGreatest_relaxSweep` is stated with `IsGreatest`, in the style of
`isGreatest_incomingWeights` (`Potentials.lean:458`), so no completeness of the weights is
needed; `maxIncomingWeight` (`:390`) is the same maximum over all walks that repeat no edge.
Proof of the last statement **[proved]**: given a walk `p` with `p.edges` a sublist of `u`, put
weight `1` on the edges of `p` and `−N` elsewhere, `φ = 0` at the start of `p` and `−N`
elsewhere, `N = |u| + |v| + 1`. The value at the end of `p` is at least `|p|` for `u`, hence for
`v`, and a `v`-walk `q` attaining it starts where `p` does, uses only edges of `p`, and has
`|q| ≥ |p|`. In an acyclic graph a walk repeats no edge and is determined by its start and its
edge set, so `q = p`. Difficulty: medium–hard; the missing ingredient is exactly that last
sentence as a lemma about `Walk.edges` (the library has `edges_nodup_of_visited_nodup`,
`EdgeGraph.lean:274`, and `sccCondensation_no_nonempty_closedWalk`, `Condensation.lean:136`, but
no "a walk of an acyclic graph is determined by its edge multiplicities"). Together with (b) it
gives: on an acyclic graph, schedules that agree on all integer translation transports agree on
all supremum-preserving transports.

Three cautions for this layer.

* The overwrite form `s_a ← max_b (w_ab + s_b)` of `NOTES.md` needs an empty maximum at a
  non-reading vertex. `translationTransport` has fibers in an ordered additive monoid with no
  bottom, so that system is not expressible there without `WithBot`; the accumulate form
  (`relaxEdge` on `translationTransport`) is. **[source Potentials.lean:154, :390]**
* Commutative data sees a walk only through `edgeMultiplicity`:
  `sum_edgeMultiplicity_mul_eq_walkSum` (`Additive/SignedCycles.lean:101`) and
  `multiplicityCharge_edgeMultiplicity` (`Graph/Circulation.lean:324`).
* Max-plus is weaker than commuting weights once there are closed walks, even if every strongly
  connected component is a single cycle. Example **[proved]**: vertices `0, 1`, a loop `a` at
  `0`, a loop `b` at `1`, an edge `x : 0 → 1`. The schedules `x b b a a x` and `x b a x b a x`
  enable the walks `a^i x b^j` for `(i,j)` in `{(i,0), (0,j) : i,j ≤ 2}` and in the same set
  plus `(1,1)`. Since `w_a + w_b ≤ max(2w_a, 2w_b)`, every translation transport over a linear
  order gives the same result for both; the free transport does not (also **[computed]**,
  `extra`: one extra walk, 20000 random integer labellings agree). `NOTES.md` claims max-plus
  faithfulness only for DAGs, so this contradicts nothing there; it blocks the obvious extension.

## 4. Is the two-cycle failure one of multitubes' counterexamples?

The phrase "counterexamples marking where cyclewise criteria fail" is in `PRIOR_ART.md:30–31`,
not in the README. The declarations are:

* `MaxAffineTransport.loopGraph`, `resetLabel` (`x ↦ 10`), `doubleLabel` (`x ↦ 2x`),
  `not_forall_cycle_prefixed_imp_exists_isLaxSection` — one vertex, two loops; every closed walk
  has a pre-fixed point, no lax section exists. **[source MaxAffine/Farkas.lean:134–148, :237]**
* `RelationTransport.cliqueFour`, `threeColoring`, `not_exists_isSection_threeColoring` — the
  relational version. **[source RelationalCycles.lean:70, :76, :144]**
* `pathClosure_update_bot_self` — the positive counterpart: one common pre-fixed point for all
  closed walks at a root is enough. **[source Closure.lean:426]**

Comparison.

* Same place. Both failures need two closed walks at one base that are not powers of a common
  closed walk, i.e. a strongly connected component that is not a single cycle. Where every
  component is a single vertex or a single cycle, the closed walks at a base are the powers of
  one walk, the cyclewise test has nothing to synchronize, and commuting weights are faithful
  (`NOTES.md`, item 5, proved direction).
* Same mechanism. Data attached to closed walks one at a time, or through their edge
  multiplicities, does not determine how two closed walks at a common base interact.
* Different statements. Multitubes' counterexample is about existence of a lax section
  (per-walk witnesses that do not synchronize); the HK failure is about equality of finite
  schedules (abelianized walk data that forgets the order of two cycles). Neither implies the
  other, and the multitubes test already ranges over all composite closed walks.
* A direct link **[computed, `extra`]**: on `loopGraph` with `loopLabel`, from the seed `1`,
  `relaxSweep [false, true]` (reset, then double) gives `20` and `relaxSweep [true, false]` gives
  `10`, while every translation labelling of `loopGraph` gives equal results for the two lists.
  So the library's own two-loop labels are a witness that non-commuting holonomy separates
  schedules which the additive layer cannot. Here the edge-relaxation monoid is the free monoid
  on the two loops (511 elements of length ≤ 8), and additive weights see only the two counts.

UNCHECKED Lean form of that link:

```lean
example :
    (∀ (weight : Bool → ℝ) (φ : Unit → ℝ),
      (translationTransport MaxAffineTransport.loopGraph weight).relaxSweep [false, true] φ =
        (translationTransport MaxAffineTransport.loopGraph weight).relaxSweep [true, false] φ) ∧
    (MaxAffineTransport.toTransport MaxAffineTransport.loopGraph
        MaxAffineTransport.loopLabel).relaxSweep [false, true] (fun _ => 1) ≠
      (MaxAffineTransport.toTransport MaxAffineTransport.loopGraph
        MaxAffineTransport.loopLabel).relaxSweep [true, false] (fun _ => 1)
```

## 5. Corrections to `NOTES.md`, "Relation to `~/workspace/multitubes`"

1. "is one relaxation step of that library's worklist/closure iteration, except that it
   overwrites" — the library's step is per **edge** (`relaxEdge`), not per vertex, and the
   per-vertex overwrite is one coordinate of `bellman` / `incomingSup`, which the library
   applies only to whole families. Directions are reversed: `a` reads `b` is an edge `b → a`.
2. "a word in `HK_Γ` is a relaxation schedule" — a `relaxSweep` list is a word in the edges, and
   its monoid is `HK` of the line digraph, not `HK_Γ`. For vertex-level accumulate steps it is
   `HK_Γ` with the non-reading vertices deleted.
3. "two schedules agree on *every* transport iff they are equal in `HK_Γ`" — correct for the
   per-vertex overwrite `s_a ← ⨆ T_ab(s_b)` once the fibers have joins and a bottom
   (Proposition 3), and the restriction to that special form loses nothing. But the library has
   no definition of that step; for its actual `relaxEdge` the statement is Theorem 2, with
   `HK` of the line digraph and monotone edge maps.
4. "the free transport (gains in the free monoid on arrows)" — a gain transport (`ofSMul`) has
   one value per vertex, so it cannot hold what a vertex reading two others receives. The free
   object is the powerset lift: sets of walks (`freeTransport` in §3). Also `walkLabel`
   multiplies the last edge outermost while `walkProd` is chronological; with non-commuting
   gains the choice matters.
5. "on a DAG the circulation-level data (commuting weights) loses nothing" — in the library a
   circulation is a balanced multiplicity vector, and a DAG has none except zero. The datum
   meant is `Walk.edgeMultiplicity` of an open walk.
6. "it starts losing information exactly where holonomies of two cycles can be composed in two
   orders" — "exactly" is the conjecture of item 5, proved in one direction and verified up to
   5 vertices in the other. The sentence should say so.
7. "the overwrite-vs-accumulate difference would need care" — settled by Theorems 1 and 2:
   accumulation changes nothing except that non-reading vertices become identity letters.

The max-plus bullet is correct as stated (DAGs only); see the caution in §3(c) before extending
it to graphs with cycles.

## 6. Files

* `accumulate.py` — `dag 5` (43 s), `cyc` (2 min), `edge` (2 s), `sub` (45 s), `table` (50 s),
  `extra` (under a minute), with `/home/ubuntu/workspace/fresh/.venv/bin/python`. Timings are from a
  loaded machine.
* `lean-sketch/Bridge/Soundness.lean`, `lean-sketch/Bridge/Check.lean` — the compiled sketch.
* `lean-sketch/Maths/…` — the six copied multitubes files (Apache 2.0, unmodified).

Sources consulted for the literature remark in §2:
[On Kiselman's semigroup](https://arxiv.org/pdf/math/0511374),
[Normal form in Hecke-Kiselman monoids associated with simple oriented graphs](https://ar5iv.labs.arxiv.org/html/1904.10745),
[A graph-dynamical interpretation of Kiselman's semigroups](https://arxiv.org/pdf/1311.3460).
