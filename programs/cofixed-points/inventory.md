# Fixed points in the workspace

The workspace uses fixed points in several materially different ways. Some constructions select the least or greatest solution in an order. Others use a contraction, a topological existence argument, or the elements invariant under a particular operation. The order-based examples give the most literal duals. The transport worklist also gives an exact check on when the backward problem has a single greatest solution.

## Scope and reproduction

The scan covers `fresh` and the eleven neighboring source repositories under the same workspace root. In Git repositories it reads tracked and unignored working-tree text. In `fresh` it uses the visible source tree, including hidden files that pass the same source-type and directory exclusions. It scans basenames and content for case and punctuation variants of “fixed point”, “fixpoint”, and “cofix”, followed by Lean identifiers and relevant aliases, then contextual names. It reports either the first match per file or each matching source-line location and separates filename hits as a subset of direct hits.

The scan excludes build and dependency directories, caches, output directories, copied upstream tests, generated review scripts, its own project, symlinks, binary papers, and data extensions outside the source-type allowlist. The shared Lake store and the `prevail-scans` report/reproduction archive are outside the root list. Curated research notes in working trees remain in scope, including notes that document earlier experiments. There is no authorship metadata in many `fresh` files. The scope is maintained project material rather than verified personal authorship. The counts measure candidate files, including repeated citations and aggregators. The table of constructions below records semantic review at the family level. An unlabeled equation of the form (f(x)=x) can evade a terminology scan.

```sh
python3 -B programs/cofixed-points/inventory_check.py --list
python3 -B programs/cofixed-points/inventory_check.py --uses
python3 -B programs/cofixed-points/inventory_check.py --check
```

| Project | Text files | Direct filename or content | Direct filename subset | Alias only | Context only |
| --- | ---: | ---: | ---: | ---: | ---: |
| fresh | 337 | 11 | 0 | 0 | 0 |
| GameTheory | 1381 | 114 | 8 | 0 | 35 |
| KFOL | 909 | 20 | 0 | 0 | 0 |
| UniformEquilibrium | 7586 | 685 | 15 | 1 | 65 |
| VegasCore | 1224 | 0 | 0 | 3 | 0 |
| kraft | 35 | 0 | 0 | 0 | 0 |
| matheconlib | 335 | 30 | 6 | 0 | 0 |
| multitubes | 178 | 50 | 4 | 0 | 3 |
| prevail | 171 | 16 | 0 | 0 | 0 |
| prevail-rust | 131 | 5 | 0 | 0 | 0 |
| rank-r | 117 | 2 | 0 | 0 | 0 |
| vegas | 189 | 1 | 0 | 0 | 0 |
| **Total** | 12593 | 934 | 33 | 4 | 103 |

## Mathematical constructions and their duals

Paths below are relative to the workspace. The scan command lists individual filename and content candidates with their first matching line.

| Project | Constructions checked | Which dual carries information |
| --- | --- | --- |
| `fresh` | `programs/update-orders/multitubes/BRIDGE.md` and its Lean sketch give edge closures, finite sweep composition and fair worklists. `programs/compositional-ties/NOTES.md` identifies a warning-propagation fixed point for vertex cover. `programs/test-set-principles/NOTES.md` uses fixed-point-free complement on a bit chain. `time/counting-distances/smooth.tex` uses a contraction fixed point of the return map to persist a periodic metric. `observation/invisible-flips/invisible_group_flips.md` uses individual states fixed by symmetries. `time/quitting-game-bounds/quitting_punishment_rate.md` uses a Bellman fixed point. | Reversing a forward sweep to propagate safety bounds uses right adjoints. Invertible symmetries have the same invariant points under inversion. |
| `multitubes` | `Maths/Multitubes/{Basic,Closure,Worklist,Exact,Symmetric}.lean` covers pre- and post-fixed sections, least Bellman majorants, worklist stabilization, and holonomy fixed points. `Mixed/{AdjointOrder,Closure}.lean` already reverses edge constraints by Galois connections. `Maths/Recursion/` treats affine and max-affine recurrence fixed points, plus one- and two-sided reflection. | Greatest feasible seed under a cap, opposite-order sections, and inverse holonomy for invertible labels. Section duality and end-to-end cap propagation are distinct questions. |
| `KFOL` | `KFOL/InfiniteGames/{Buchi,Adequacy,Equilibrium}.lean` includes genuine least reachability, nested greatest/least Büchi acceptance, and the deviation-family greatest fixed point. `KFOL/Core/{OwnerFoldClosure,Peeling,PruningExclusion,SourceCompatibility,AtomicBasis/Lattice}.lean` and `KFOL/Owner/Saturation.lean` use finite closure and stabilization. `KFOL/Algebra/TwoPlayers/Kleene/` supplies the related star algebra. | Complement switches finite reachability to invariant avoidance and dualizes Büchi with the predecessor quantifiers interchanged. The game-theoretic meaning of the equilibrium dual depends on how the deviation quantifier changes. |
| `matheconlib` | `MathEconLib/ForMathlib/Order/{FixedPointLattice,IterateFixedPoint,IterateFiniteSet}.lean`, matching and contracts in `MathEconLib/Matching/`, choice closures in `MathEconLib/Choice/`, and Kakutani/Schauder existence and its equilibrium applications. | Matching already has a substantive opposite-side dual, reversing proposer and recipient optimality where the model warrants it. Kakutani and Schauder guarantee existence without an extremal selection. |
| `GameTheory` | `GameTheory/Analysis/{FeasibleChoiceFixedPoint,LocalChoiceFixedPoint,Nash,ProperExistence}.lean` and stochastic Fink/discounted files, Gale–Shapley, epistemic knowledge, the MAID pruning stabilization work, and Brouwer verifiers in `extensions/complexity/`. | Common knowledge is an interior whose Boolean complement is reachability closure under epistemic links. The least/greatest contrast applies to monotone pruning and closure. Brouwer and contraction fixed points have different hypotheses and meanings. |
| `UniformEquilibrium` | `MathUE/{ShapleyOperator,CaristiFixedPoint,SchauderFixedPoint,MonotoneNonexpansiveIteration}.lean`, `MathUE/Topology/` on continuation and degree, `UniformEquilibrium/VanishingDiscount/` on Fink/Bellman endpoints, and quitting-game root, response-quotient and Bellman files. The `math/`, `Research/`, `Experiments/`, and `docs/` neighborhoods record many applications and variants. | Shapley minimax has a player/payoff dual when the operator has the requisite game structure. Discounted unique fixed points do not split into two choices. At an undiscounted boundary, extremal fixed points can differ and a selection theorem needs separately verified order assumptions. |
| `rank-r` | `RankR/Core/DoubleSkew/SeedBound.lean` gives a Takagi fixed-point form of the bound and `RankR/Core/PartialTrace/Main.lean` applies it. | This is an invariance condition on a vector. The associated orthogonal decomposition is the natural comparison. |
| `prevail`, `prevail-rust` | Forward abstract interpretation computes or approximates invariants with worklists and widening. The C++ architecture and abstract-interpretation docs and the implementations in the two `fwd_analyzer` files are local sources; duplicate imported upstream tests are excluded. | Backward conditions are meaningful under adjunction or complement. Widening and narrowing are approximation tools and cannot in general be obtained by blindly transposing the production update schedule. |
| `vegas`, `VegasCore`, `kraft` | The `vegas` related-work chapter contrasts a Nash operator with LP fixed-point methods. In `VegasCore/Vegas/Pending/`, `EvidenceRequest.FixedBy` records invariance of certified values under a hidden swap and is used in two value-swap proofs. No terminology hit surfaced in `kraft`. | No dual proposed here. |

## Exact backward propagation for transport sweeps

Use the complete-lattice product of the vertex fibers. Suppose every edge map (f_e:L_s	o L_t) preserves arbitrary joins, including the empty join, and let (g_e) be its right adjoint. The forward step (U_e) replaces (x_t) with (x_tee f_e(x_s)). Its right adjoint (V_e) replaces (y_s) with (y_swedge g_e(y_t)), using the original coordinates when the edge is a loop. Indeed (U_exle y) holds exactly when (xle y) and (f_e(x_s)le y_t), equivalently (xle V_ey).

Apply a chronological forward word (e_1,ldots,e_k). The greatest starting seed whose output lies below a cap (b) is obtained by applying the (V_e) steps in reverse chronological order. This follows by moving each (U_e) across the inequality. If the forward map (C) takes the pointwise join over all finite schedules, its right adjoint takes the pointwise meet over all reverse-schedule outcomes. The latter is the greatest common fixed point of the (V_e) below (b). To see this, any (xle b) fixed by all (V_e) is below all reverse-schedule outcomes. Conversely each (V_e) preserves arbitrary meets and is deflationary, so applying it to the meet adds the schedules ending at (e), which leaves the meet unchanged. Thus (C(x)le b) is equivalent to (x) lying below that greatest fixed point.

For a non-loop edge this hypothesis is exact. If (U_e) admits a right adjoint, it preserves arbitrary joins. Vary the source coordinate with the target pinned to bottom and project the output to the target. The resulting map is (f_e), so (f_e) preserves those joins as well. The witness can be read locally: if (f_e(xee x')
otle f_e(x)ee f_e(x')), choose a target cap (f_e(x)ee f_e(x')) and no source cap. Both seeds are individually safe and their join is unsafe. Failure to preserve the empty join instead permits a cap with no safe seed.

## One edge can require exponentially many maximal safe seeds

On a graph with two vertices and one edge, take (L_s=mathcal P([n])), (L_t={0,1}), and clamp the target cap to (0). Define (f(X)=1) exactly when (|X|>lfloor n/2
floor). The safe seeds are all (X) of size at most (lfloor n/2
floor). Every middle-layer set is maximal, so an exact list of principal ideals must use (inom{n}{lfloor n/2
floor}) generators. This is sharp on an (n)-element source because maximal safe seeds are an antichain. With (2m) source symbols one can also use a rule that raises the alarm when both symbols of any designated disjoint pair are present. This rule has just (m) triggering pairs and exactly (2^m) maximal safe seeds. Each chooses one symbol per pair. The count constrains explicit antichain representations. For these examples the rule itself remains compact.

The supplied check enumerates the middle layers up to (n=12), the disjoint-pair example up to (m=6), and the reverse-word adjunction on a three-vertex Boolean cycle for every word of length at most four, seed and cap. The proof covers arbitrary lengths and the stated lattices.

The adjunction and fixed-point reversal are classical. The Boolean certificate blow-up is a direct Sperner and monotone-dualization instance. The consequence for the local worklist is the exact condition distinguishing single backward bounds from an antichain, together with the smallest graph that can realize the representation obstruction. [Cousot and Cousot on temporal forward/backward abstract interpretation](https://www.di.ens.fr/~cousot/publications.www/CousotCousot-POPL-00-ACM-p12--25-2000.pdf) · [Cohen, Gaubert and Quadrat on residuation and duality](https://arxiv.org/abs/math/0212294) · [Sperner’s original theorem](https://geodesic.mathdoc.fr/item/MZ_1928__27_167993/) · [Fredman and Khachiyan on monotone dualization](https://doi.org/10.1006/jagm.1996.0062)
