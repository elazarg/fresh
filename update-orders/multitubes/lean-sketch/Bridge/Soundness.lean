import Maths.Multitubes.Worklist

/-!
# Scratch: Hecke–Kiselman relations for `Maths.Transport.relaxEdge`

Compile-checked sketch for `BRIDGE.md`.  It is built against verbatim copies of six multitubes
source files (`Maths/Graph/EdgeGraph`, `Maths/Graph/WalkLabel`, `Maths/Multitubes/Basic`,
`Morphism`, `Closure`, `Worklist`), not inside the multitubes repository, and makes no attempt to
follow that repository's style rules.

Reading convention.  A list of edges is a schedule, processed left to right by
`Maths.Transport.relaxSweep`.  For two edges `e`, `f`, say that `e` *feeds* `f` when
`G.target e = G.source f`.  The relations below are those of the Hecke–Kiselman monoid of the
line digraph of `G` (vertices: the edges of `G`; `f` reads `e` when `e` feeds `f`):

* `relaxEdge_relaxEdge_self` : `e e = e`              (`e` not a loop)
* `relaxEdge_comm`           : `e f = f e`            (neither feeds the other)
* `relaxEdge_absorb_left`    : `e f e = e f`          (`f` does not feed `e`, `e` not a loop)
* `relaxEdge_absorb_right`   : `f e f = e f`          (`f` does not feed `e`, `f` not a loop,
                                                       `T.edgeMap f` monotone)

`relaxSweep_eq_of_sweepEquiv` lifts them to the congruence they generate on edge lists.

The second half characterizes what a finite schedule computes when edge maps preserve suprema:
`relaxSweep_eq_sublistClosure` says that `relaxSweep edges lower finish` is the join of the lower
data transported along exactly those walks into `finish` whose edge list is a `List.Sublist` of
`edges`.  `Maths.Transport.pathClosure` is the same join over all walks.
-/

namespace Maths
namespace Transport

universe uV uE uF

variable {V : Type uV} {E : Type uE} {G : EdgeGraph V E}
variable {Fiber : V → Type uF} (T : Transport G Fiber)

section Semilattice

variable [DecidableEq V] [∀ vertex : V, SemilatticeSup (Fiber vertex)]

/-- One relaxation stays below any family that dominates the current one and the one transported
value.  Unlike `Maths.Transport.relaxEdge_le_of_le`, the majorant need not be a lax section and
the edge map need not be monotone. -/
theorem relaxEdge_le {family majorant : ∀ vertex, Fiber vertex} (edge : E)
    (hle : family ≤ majorant)
    (hedge : T.edgeMap edge (family (G.source edge)) ≤ majorant (G.target edge)) :
    T.relaxEdge family edge ≤ majorant := by
  intro vertex
  by_cases hvertex : vertex = G.target edge
  · subst vertex
    simp only [relaxEdge_target]
    exact sup_le (hle _) hedge
  · rw [T.relaxEdge_apply_of_ne family edge hvertex]
    exact hle vertex

/-- Relaxing an edge whose constraint already holds changes nothing. -/
theorem relaxEdge_eq_self {family : ∀ vertex, Fiber vertex} (edge : E)
    (hedge : T.edgeMap edge (family (G.source edge)) ≤ family (G.target edge)) :
    T.relaxEdge family edge = family :=
  le_antisymm (T.relaxEdge_le edge le_rfl hedge) (T.le_relaxEdge family edge)

/-- Relaxation is monotone in the family when the two families agree at the source of the edge.
No monotonicity of the edge map is used. -/
theorem relaxEdge_le_relaxEdge_of_source_eq {first second : ∀ vertex, Fiber vertex} (edge : E)
    (hle : first ≤ second) (hsource : first (G.source edge) = second (G.source edge)) :
    T.relaxEdge first edge ≤ T.relaxEdge second edge := by
  apply T.relaxEdge_le edge (hle.trans (T.le_relaxEdge second edge))
  rw [hsource, relaxEdge_target]
  exact le_sup_right

/-- The relaxed value at a vertex depends only on the values at that vertex and at the source. -/
theorem relaxEdge_apply_congr {first second : ∀ vertex, Fiber vertex} (edge : E) {vertex : V}
    (hvertex : first vertex = second vertex)
    (hsource : first (G.source edge) = second (G.source edge)) :
    T.relaxEdge first edge vertex = T.relaxEdge second edge vertex := by
  by_cases h : vertex = G.target edge
  · subst vertex
    rw [relaxEdge_target, relaxEdge_target, hvertex, hsource]
  · rw [T.relaxEdge_apply_of_ne first edge h, T.relaxEdge_apply_of_ne second edge h, hvertex]

/-- `e e = e`: relaxing an edge that is not a loop is idempotent. -/
theorem relaxEdge_relaxEdge_self (family : ∀ vertex, Fiber vertex) (edge : E)
    (hloop : G.source edge ≠ G.target edge) :
    T.relaxEdge (T.relaxEdge family edge) edge = T.relaxEdge family edge := by
  apply T.relaxEdge_eq_self
  rw [T.relaxEdge_apply_of_ne family edge hloop, relaxEdge_target]
  exact le_sup_right

theorem relaxEdge_relaxEdge_le_of_independent (family : ∀ vertex, Fiber vertex) (e f : E)
    (hef : G.target e ≠ G.source f) (hfe : G.target f ≠ G.source e) :
    T.relaxEdge (T.relaxEdge family e) f ≤ T.relaxEdge (T.relaxEdge family f) e := by
  apply T.relaxEdge_le f
  · exact T.relaxEdge_le_relaxEdge_of_source_eq e (T.le_relaxEdge family f)
      (T.relaxEdge_apply_of_ne family f (Ne.symm hfe)).symm
  · rw [T.relaxEdge_apply_of_ne family e (Ne.symm hef)]
    exact (le_sup_right.trans_eq (T.relaxEdge_target family f).symm).trans
      (T.le_relaxEdge _ e _)

/-- `e f = f e`: two relaxations commute when neither edge ends where the other starts.  Edges
with a common target, and edges with a common source, are included. -/
theorem relaxEdge_comm (family : ∀ vertex, Fiber vertex) (e f : E)
    (hef : G.target e ≠ G.source f) (hfe : G.target f ≠ G.source e) :
    T.relaxEdge (T.relaxEdge family e) f = T.relaxEdge (T.relaxEdge family f) e :=
  le_antisymm (T.relaxEdge_relaxEdge_le_of_independent family e f hef hfe)
    (T.relaxEdge_relaxEdge_le_of_independent family f e hfe hef)

/-- `e f e = e f`: if `f` does not end at the source of `e`, a second relaxation of `e` after
`f` is redundant.  No monotonicity is used. -/
theorem relaxEdge_absorb_left (family : ∀ vertex, Fiber vertex) (e f : E)
    (he : G.source e ≠ G.target e) (hback : G.target f ≠ G.source e) :
    T.relaxEdge (T.relaxEdge (T.relaxEdge family e) f) e =
      T.relaxEdge (T.relaxEdge family e) f := by
  apply T.relaxEdge_eq_self
  rw [T.relaxEdge_apply_of_ne _ f (Ne.symm hback), T.relaxEdge_apply_of_ne family e he]
  exact (le_sup_right.trans_eq (T.relaxEdge_target family e).symm).trans
    (T.le_relaxEdge _ f _)

/-- `f e f = e f`: if `f` does not end at the source of `e`, a relaxation of `f` before `e` is
redundant once `f` is relaxed after `e`.  This is the relation that needs `T.edgeMap f` to be
monotone. -/
theorem relaxEdge_absorb_right (family : ∀ vertex, Fiber vertex) (e f : E)
    (hmono : Monotone (T.edgeMap f))
    (hf : G.source f ≠ G.target f) (hback : G.target f ≠ G.source e) :
    T.relaxEdge (T.relaxEdge (T.relaxEdge family f) e) f =
      T.relaxEdge (T.relaxEdge family e) f := by
  have hse : T.relaxEdge family f (G.source e) = family (G.source e) :=
    T.relaxEdge_apply_of_ne family f (Ne.symm hback)
  have hstep : T.relaxEdge family e ≤ T.relaxEdge (T.relaxEdge family f) e :=
    T.relaxEdge_le_relaxEdge_of_source_eq e (T.le_relaxEdge family f) hse.symm
  apply le_antisymm
  · apply T.relaxEdge_le f
    · apply T.relaxEdge_le e
      · apply T.relaxEdge_le f ((T.le_relaxEdge family e).trans (T.le_relaxEdge _ f))
        rw [relaxEdge_target]
        exact (hmono (T.le_relaxEdge family e _)).trans le_sup_right
      · rw [hse]
        exact (le_sup_right.trans_eq (T.relaxEdge_target family e).symm).trans
          (T.le_relaxEdge _ f _)
    · have hsf : T.relaxEdge (T.relaxEdge family f) e (G.source f) =
          T.relaxEdge family e (G.source f) :=
        T.relaxEdge_apply_congr e (T.relaxEdge_apply_of_ne family f hf) hse
      rw [hsf, relaxEdge_target]
      exact le_sup_right
  · exact T.monotone_relaxEdge f hmono hstep

/-! ### Schedules -/

/-- A sweep over a concatenation is the composite of the two sweeps. -/
theorem relaxSweep_append (first second : List E) (family : ∀ vertex, Fiber vertex) :
    T.relaxSweep (first ++ second) family = T.relaxSweep second (T.relaxSweep first family) := by
  simp [relaxSweep, List.foldl_append]

end Semilattice

/-- The defining relations, on edge lists, of the Hecke–Kiselman monoid of the line digraph of
`G`, with the side conditions under which relaxation satisfies them. -/
inductive SweepRel (G : EdgeGraph V E) : List E → List E → Prop
  | idem (e : E) (he : G.source e ≠ G.target e) : SweepRel G [e, e] [e]
  | comm (e f : E) (hef : G.target e ≠ G.source f) (hfe : G.target f ≠ G.source e) :
      SweepRel G [e, f] [f, e]
  | absorb_left (e f : E) (he : G.source e ≠ G.target e) (hback : G.target f ≠ G.source e) :
      SweepRel G [e, f, e] [e, f]
  | absorb_right (e f : E) (hf : G.source f ≠ G.target f) (hback : G.target f ≠ G.source e) :
      SweepRel G [f, e, f] [e, f]

/-- The congruence on edge lists generated by `SweepRel`. -/
inductive SweepEquiv (G : EdgeGraph V E) : List E → List E → Prop
  | rel {u v : List E} : SweepRel G u v → SweepEquiv G u v
  | refl (u : List E) : SweepEquiv G u u
  | symm {u v : List E} : SweepEquiv G u v → SweepEquiv G v u
  | trans {u v w : List E} : SweepEquiv G u v → SweepEquiv G v w → SweepEquiv G u w
  | append {u u' v v' : List E} : SweepEquiv G u u' → SweepEquiv G v v' →
      SweepEquiv G (u ++ v) (u' ++ v')

section Soundness

variable [DecidableEq V] [∀ vertex : V, SemilatticeSup (Fiber vertex)]

/-- **Soundness.**  Schedules that are equal in the Hecke–Kiselman monoid of the line digraph
have the same effect on every family, for every transport with monotone edge maps. -/
theorem relaxSweep_eq_of_sweepEquiv (hmono : T.IsMonotone) {u v : List E}
    (h : SweepEquiv G u v) (family : ∀ vertex, Fiber vertex) :
    T.relaxSweep u family = T.relaxSweep v family := by
  induction h generalizing family with
  | rel hrel =>
      cases hrel with
      | idem e he => exact T.relaxEdge_relaxEdge_self family e he
      | comm e f hef hfe => exact T.relaxEdge_comm family e f hef hfe
      | absorb_left e f he hback => exact T.relaxEdge_absorb_left family e f he hback
      | absorb_right e f hf hback => exact T.relaxEdge_absorb_right family e f (hmono f) hf hback
  | refl u => rfl
  | symm _ ih => exact (ih family).symm
  | trans _ _ ih₁ ih₂ => exact (ih₁ family).trans (ih₂ family)
  | append _ _ ih₁ ih₂ => rw [T.relaxSweep_append, T.relaxSweep_append, ih₁ family, ih₂]

/-- Every walk whose edge list is a sublist of the schedule has been propagated: its transported
lower datum lies below the swept family.  Monotone edge maps and binary joins suffice. -/
theorem walkMap_le_relaxSweep (hmono : T.IsMonotone) (edges : List E)
    (lower : ∀ vertex, Fiber vertex) {start finish : V} (walk : G.Walk start finish)
    (hsub : walk.edges.Sublist edges) :
    T.walkMap walk (lower start) ≤ T.relaxSweep edges lower finish := by
  induction edges using List.reverseRecOn generalizing start finish with
  | nil =>
      cases walk with
      | nil => exact le_rfl
      | concat edge walk => simp [EdgeGraph.Walk.edges] at hsub
  | append_singleton init last ih =>
      rw [T.relaxSweep_append]
      change _ ≤ T.relaxEdge (T.relaxSweep init lower) last _
      cases walk with
      | nil =>
          exact (ih (.nil : G.Walk start start) (List.nil_sublist _)).trans
            (T.le_relaxEdge _ last _)
      | concat edge walk =>
          by_cases hedge : edge = last
          · subst edge
            have hwalk : walk.edges.Sublist init := by
              simpa [EdgeGraph.Walk.edges] using hsub
            rw [walkMap_concat, relaxEdge_target]
            exact (hmono last (ih walk hwalk)).trans le_sup_right
          · have hwalk : (walk.concat edge).edges.Sublist init := by
              have hrev := List.reverse_sublist.2 hsub
              simp only [EdgeGraph.Walk.edges, List.reverse_append, List.reverse_singleton,
                List.singleton_append] at hrev
              rcases List.sublist_cons_iff.1 hrev with h | ⟨rest, hcons, _⟩
              · have := List.reverse_sublist.2 h
                simpa [EdgeGraph.Walk.edges] using this
              · exact absurd (List.cons.inj hcons).1 hedge
            exact (ih (walk.concat edge) hwalk).trans (T.le_relaxEdge _ last _)

end Soundness

section LinearOrder

variable [DecidableEq V] [∀ vertex : V, LinearOrder (Fiber vertex)]

/-- Over linearly ordered fibers the swept value is attained by one walk whose edge list is a
sublist of the schedule.  No monotonicity is used. -/
theorem exists_walk_relaxSweep_eq (edges : List E) (lower : ∀ vertex, Fiber vertex) (finish : V) :
    ∃ (start : V) (walk : G.Walk start finish), walk.edges.Sublist edges ∧
      T.walkMap walk (lower start) = T.relaxSweep edges lower finish := by
  induction edges using List.reverseRecOn generalizing finish with
  | nil => exact ⟨finish, .nil, List.nil_sublist _, rfl⟩
  | append_singleton init last ih =>
      simp only [T.relaxSweep_append, relaxSweep_cons, relaxSweep_nil]
      by_cases hfinish : finish = G.target last
      · subst finish
        rw [relaxEdge_target]
        rcases le_total (T.edgeMap last (T.relaxSweep init lower (G.source last)))
          (T.relaxSweep init lower (G.target last)) with hle | hle
        · obtain ⟨start, walk, hsub, hwalk⟩ := ih (G.target last)
          exact ⟨start, walk, hsub.trans (List.sublist_append_left _ _), by
            rw [hwalk, sup_eq_left.2 hle]⟩
        · obtain ⟨start, walk, hsub, hwalk⟩ := ih (G.source last)
          exact ⟨start, walk.concat last, by simpa [EdgeGraph.Walk.edges] using hsub, by
            rw [walkMap_concat, hwalk, sup_eq_right.2 hle]⟩
      · rw [T.relaxEdge_apply_of_ne _ last hfinish]
        obtain ⟨start, walk, hsub, hwalk⟩ := ih finish
        exact ⟨start, walk, hsub.trans (List.sublist_append_left _ _), hwalk⟩

/-- **Finite-schedule Bellman–Ford.**  Over linearly ordered fibers with monotone edge maps,
sweeping a list of edges yields the greatest value transported along a walk whose edge list is
a sublist of the schedule.  No completeness of the fibers is needed. -/
theorem isGreatest_relaxSweep (hmono : T.IsMonotone) (edges : List E)
    (lower : ∀ vertex, Fiber vertex) (finish : V) :
    IsGreatest {point | ∃ (start : V) (walk : G.Walk start finish),
        walk.edges.Sublist edges ∧ T.walkMap walk (lower start) = point}
      (T.relaxSweep edges lower finish) :=
  ⟨T.exists_walk_relaxSweep_eq edges lower finish, by
    rintro point ⟨start, walk, hsub, rfl⟩
    exact T.walkMap_le_relaxSweep hmono edges lower walk hsub⟩

end LinearOrder

section SublistClosure

variable [∀ vertex : V, CompleteLattice (Fiber vertex)]

/-- The join of the lower data transported along the walks whose edge list is a sublist of a
given list.  With all walks allowed this is `Maths.Transport.pathClosure`. -/
noncomputable def sublistClosure (edges : List E) (lower : ∀ vertex, Fiber vertex) (finish : V) :
    Fiber finish :=
  ⨆ (start : V) (walk : G.Walk start finish) (_ : walk.edges.Sublist edges),
    T.walkMap walk (lower start)

theorem sublistClosure_le_pathClosure (edges : List E) (lower : ∀ vertex, Fiber vertex) :
    T.sublistClosure edges lower ≤ T.pathClosure lower :=
  fun _ => iSup_mono fun _ => iSup_mono fun _ => iSup_le fun _ => le_rfl

theorem sublistClosure_mono {edges edges' : List E} (hsub : edges.Sublist edges')
    (lower : ∀ vertex, Fiber vertex) :
    T.sublistClosure edges lower ≤ T.sublistClosure edges' lower :=
  fun _ => iSup_mono fun _ => iSup_mono fun _ => iSup_le fun h =>
    le_iSup_of_le (h.trans hsub) le_rfl

end SublistClosure

section CompleteLattice

variable [DecidableEq V] [∀ vertex : V, CompleteLattice (Fiber vertex)]

/-- **What a finite schedule computes.**  For supremum-preserving edge maps, sweeping a list of
edges yields the join of the lower data over exactly the walks whose edge list is a sublist of
the schedule. -/
theorem relaxSweep_eq_sublistClosure (hsup : T.PreservesSSup) (edges : List E)
    (lower : ∀ vertex, Fiber vertex) :
    T.relaxSweep edges lower = T.sublistClosure edges lower := by
  apply le_antisymm
  · induction edges using List.reverseRecOn with
    | nil =>
        intro vertex
        exact le_iSup_of_le vertex <| le_iSup_of_le (.nil : G.Walk vertex vertex) <|
          le_iSup_of_le (List.nil_sublist _) le_rfl
    | append_singleton init last ih =>
        rw [T.relaxSweep_append]
        change T.relaxEdge (T.relaxSweep init lower) last ≤ _
        apply T.relaxEdge_le last
          (ih.trans (T.sublistClosure_mono (List.sublist_append_left init [last]) lower))
        refine (hsup.isMonotone last (ih (G.source last))).trans ?_
        rw [sublistClosure, hsup.map_iSup]
        refine iSup_le fun start => ?_
        rw [hsup.map_iSup]
        refine iSup_le fun walk => ?_
        rw [hsup.map_iSup]
        refine iSup_le fun hwalk => ?_
        exact le_iSup_of_le start <| le_iSup_of_le (walk.concat last) <|
          le_iSup_of_le (by simpa [EdgeGraph.Walk.edges] using hwalk) le_rfl
  · intro finish
    exact iSup_le fun start => iSup_le fun walk => iSup_le fun hsub =>
      T.walkMap_le_relaxSweep hsup.isMonotone edges lower walk hsub

/-- Two schedules containing the same walks as sublists agree on every supremum-preserving
transport and every lower datum. -/
theorem relaxSweep_eq_of_sublist_iff (hsup : T.PreservesSSup) {u v : List E}
    (h : ∀ (start finish : V) (walk : G.Walk start finish),
      walk.edges.Sublist u ↔ walk.edges.Sublist v)
    (lower : ∀ vertex, Fiber vertex) :
    T.relaxSweep u lower = T.relaxSweep v lower := by
  rw [T.relaxSweep_eq_sublistClosure hsup, T.relaxSweep_eq_sublistClosure hsup]
  funext finish
  simp only [sublistClosure, h]

end CompleteLattice

/-! ### One sweep on an acyclic graph, and a step count for repeated sweeps -/

section Corollaries

variable [DecidableEq V]

/-- If every walk's edge list is a sublist of the schedule (as for the edges of a finite acyclic
graph listed in a topological order), one sweep reaches the least lax majorant. -/
theorem relaxSweep_eq_leastLaxMajorant_of_forall_sublist
    [∀ vertex : V, CompleteLattice (Fiber vertex)] (hsup : T.PreservesSSup) (edges : List E)
    (hall : ∀ (start finish : V) (walk : G.Walk start finish), walk.edges.Sublist edges)
    (lower : ∀ vertex, Fiber vertex) :
    T.relaxSweep edges lower = T.leastLaxMajorant lower := by
  rw [T.relaxSweep_eq_sublistClosure hsup, ← pathClosure_eq_leastLaxMajorant hsup]
  exact le_antisymm (T.sublistClosure_le_pathClosure edges lower) fun _ =>
    iSup_mono fun start => iSup_mono fun walk => le_iSup_of_le (hall start _ walk) le_rfl

variable [∀ vertex : V, SemilatticeSup (Fiber vertex)]

/-- Iterated sweeps are one sweep over the repeated list. -/
theorem sweepRelaxation_eq_relaxSweep (edges : List E) (seed : ∀ vertex, Fiber vertex) (n : ℕ) :
    T.sweepRelaxation edges seed n = T.relaxSweep (List.replicate n edges).flatten seed := by
  induction n with
  | zero => rfl
  | succ n ih =>
      rw [sweepRelaxation_succ, ih, List.replicate_succ', List.flatten_append, T.relaxSweep_append]
      simp

/-- A list of length at most `n` over a covered alphabet is a sublist of `n` copies of the
covering list. -/
theorem sublist_flatten_replicate {edges : List E} (hcover : ∀ edge : E, edge ∈ edges)
    (word : List E) {n : ℕ} (hlength : word.length ≤ n) :
    word.Sublist (List.replicate n edges).flatten := by
  induction word generalizing n with
  | nil => exact List.nil_sublist _
  | cons head tail ih =>
      cases n with
      | zero => simp at hlength
      | succ n =>
          rw [List.replicate_succ, List.flatten_cons]
          exact (List.singleton_sublist.2 (hcover head)).append
            (ih (Nat.le_of_succ_le_succ hlength))

/-- **A step count for covering sweeps.**  After `n` sweeps over a covering list, every walk of
length at most `n` has been propagated.  Monotone edge maps and binary joins suffice. -/
theorem walkMap_le_sweepRelaxation (hmono : T.IsMonotone) {edges : List E}
    (hcover : ∀ edge : E, edge ∈ edges) (seed : ∀ vertex, Fiber vertex) {start finish : V}
    (walk : G.Walk start finish) {n : ℕ} (hlength : walk.length ≤ n) :
    T.walkMap walk (seed start) ≤ T.sweepRelaxation edges seed n finish := by
  rw [T.sweepRelaxation_eq_relaxSweep]
  exact T.walkMap_le_relaxSweep hmono _ seed walk
    (sublist_flatten_replicate hcover walk.edges (by rwa [EdgeGraph.Walk.edges_length]))

end Corollaries

/-! ### The free supremum-preserving transport -/

section Free

variable (G) in
/-- The free supremum-preserving transport: the fiber at a vertex is the powerset of the walks
ending there, and an edge extends every walk by itself. -/
def freeTransport : Transport G (fun finish => Set (Σ start : V, G.Walk start finish)) where
  edgeMap edge walks := (fun walk => ⟨walk.1, walk.2.concat edge⟩) '' walks

variable (G) in
/-- The generic seed of the free transport: the empty walk at every vertex. -/
def freeSeed : ∀ finish : V, Set (Σ start : V, G.Walk start finish) :=
  fun finish => {⟨finish, .nil⟩}

theorem preservesSSup_freeTransport : (freeTransport G).PreservesSSup := by
  intro edge sets
  change (fun walk : Σ start : V, G.Walk start (G.source edge) =>
      (⟨walk.1, walk.2.concat edge⟩ : Σ start : V, G.Walk start (G.target edge))) '' (⋃₀ sets) =
    ⋃₀ ((fun walks => (fun walk : Σ start : V, G.Walk start (G.source edge) =>
      (⟨walk.1, walk.2.concat edge⟩ : Σ start : V, G.Walk start (G.target edge))) '' walks) ''
        sets)
  rw [Set.image_sUnion, Set.sUnion_image]

/-- Transporting the empty walk along a walk yields that walk. -/
theorem walkMap_freeTransport_nil {start finish : V} (walk : G.Walk start finish) :
    (freeTransport G).walkMap walk {⟨start, .nil⟩} = {⟨start, walk⟩} := by
  induction walk with
  | nil => rfl
  | concat edge walk ih =>
      rw [walkMap_concat, ih]
      exact Set.image_singleton

variable [DecidableEq V]

/-- **The free transport records the schedule's walks.**  After sweeping a list of edges from
the generic seed, the free state at a vertex is the set of walks ending there whose edge list
is a sublist of the schedule. -/
theorem mem_relaxSweep_freeTransport (edges : List E) {start finish : V}
    (walk : G.Walk start finish) :
    (⟨start, walk⟩ : Σ start : V, G.Walk start finish) ∈
        (freeTransport G).relaxSweep edges (freeSeed G) finish ↔
      walk.edges.Sublist edges := by
  rw [(freeTransport G).relaxSweep_eq_sublistClosure preservesSSup_freeTransport]
  simp only [sublistClosure, freeSeed, walkMap_freeTransport_nil, Set.iSup_eq_iUnion,
    Set.mem_iUnion, Set.mem_singleton_iff]
  constructor
  · rintro ⟨start', walk', hsub, heq⟩
    cases heq
    exact hsub
  · exact fun hsub => ⟨start, walk, hsub, rfl⟩

/-- **The free transport separates schedules** among supremum-preserving transports: two
schedules that agree on the free transport from the generic seed agree on every
supremum-preserving transport from every lower datum. -/
theorem relaxSweep_eq_of_freeTransport_eq [∀ vertex : V, CompleteLattice (Fiber vertex)]
    (hsup : T.PreservesSSup) {u v : List E}
    (hfree : (freeTransport G).relaxSweep u (freeSeed G) =
      (freeTransport G).relaxSweep v (freeSeed G))
    (lower : ∀ vertex, Fiber vertex) :
    T.relaxSweep u lower = T.relaxSweep v lower :=
  T.relaxSweep_eq_of_sublist_iff hsup (fun start finish walk => by
    rw [← mem_relaxSweep_freeTransport, hfree, mem_relaxSweep_freeTransport]) lower

end Free

end Transport
end Maths
