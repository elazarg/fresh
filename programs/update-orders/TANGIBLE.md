# T3: interchangeable update orders in a real solver (Clang's dataflow framework)

Started 26 November 2026 (Claude). This is the TOOLS.md row T3 test: "A schedule-equivalence
checker for a real iterative solver"; kill criterion "No real solver reorders updates in a way
the check could inform".

Tags: **[proved]** argued here · **[verified]** checked by computation on every case stated ·
**[data]** a measurement · **[source]** read in the external source at the stated commit ·
**[open]** not settled.

## 0. Verdict

**The solver.** Clang's dataflow framework (`clang/lib/Analysis/FlowSensitive`, used by the
clang-tidy unchecked-optional-access and nullability checks) runs a priority worklist over the
CFG and **widens** at loop back-edge blocks [source]. Its block order is a real, revisited
design choice:

* PR #80030 (commit `2c5a0d39`, Jan 2024) reversed the DFS child order behind the RPO priority.
  The stated reason was to save work. Its effect on results was not discussed.
* `WTODataflowWorklist`, an alternative order from an interval-based WTO, was added in D153071
  (`9824ec87`, Jun 2023). Today it is defined and unit-tested but never used [source].

So the reordering that the kill criterion asks about exists. The question is whether it changes
analysis results.

**Headline [data, verified].** I ran a faithful model of Clang's solver loop on 1,320 real Clang
CFGs (all functions of Lua and zlib, dumped by clang 21), with 20 random analyses per CFG in each
of three families. Results:

1. **Exactly one back edge (222 functions): the order never matters.** All orders give identical
   results for every analysis, including widening and non-monotone transfer functions. This is
   **[proved]** (§4.1) and matches the data: 0 differences in 3 × 4,440 run pairs per order pair.
2. **Several back edges (70 functions): the order changes results when widening is used.**
   * **#80030 itself** (old vs new RPO): results differ in 23 of 70 functions with interval
     widening, and in 58 of 70 with non-monotone transfers.
   * **Today's order vs the unused WTO list:** 9 and 14 functions.
   * **Neither order is more precise in general.** In `luaS_init` (nested loops) today's order is
     more precise than both the old RPO and the WTO list. In `luaD_precall` (a `goto retry`
     loop) it is less precise than both (§5).
   * Without widening (finite-height monotone family) there is never a difference, as the
     chaotic-iteration theorem predicts [known; verified, 0 of 29,200 pairs].
3. **What decides it is loop closure.** Call an order *loop-closed* if every block of each
   natural loop precedes every exit target of that loop. Whenever both orders are loop-closed,
   the two runs leave **the same free terms**, so the update-orders checker certifies them equal
   for every choice of update functions. This held in all 1,020 such run pairs per family, with
   0 differences [verified; general statement open, §4.2].
   * Among the 70 multi-loop functions, today's RPO is loop-closed in 41, the WTO list in 5,
     the pre-#80030 RPO in 1, and Bourdoncle's recursive WTO (not in Clang) in all 70.
4. **Work [data].** Total block visits with widening:

   | order | block visits | vs today's order |
   |---|---|---|
   | today's RPO | 169,576 | baseline |
   | pre-#80030 RPO | 174,419 | +2.9 % |
   | WTO list | 182,867 | **+7.8 %** |
   | Bourdoncle | 167,095 | −1.5 % |

   * So #80030 did save work, as claimed.
   * The unused WTO list, documented as bounding visits "when combined with widening", costs
     more than the order Clang already uses.
   * On Clang's own `NestedWhile` unit-test program it takes 21 visits, against 16 for today's
     order (§5.3).

**Kill criterion: not met, but the lead is narrower than hoped.**

* *Why not met.* A real solver reorders updates, and the reordering changes results. The
  checker's sense of equivalence is exactly what certifies result-identity in the cases that
  are safe. That is every loop-closed pair, and 16–18 % of the certified pairs need the
  Hecke–Kiselman relations `aa = a`, `aba = ba`, not only commutation (§6).
* *Gap 1: the checker cannot decide the question in advance.* A worklist's schedule depends on
  the data (a block is re-queued only when a neighbour's value changed), so the checker
  certifies a pair of runs after the fact.
* *Gap 2: the decision rule is not a monoid statement.* The structural criterion that predicts
  safety (one back edge, or loop closure) is about loop structure. In 20–30 % of pairs results
  agree for a different reason: monotone convergence makes the free terms differ while the
  values do not ("M" in the tables).
* *Gap 3: the classic case gives the checker nothing.* For textbook dataflow (monotone,
  finite height, iterate to fixpoint, no widening) any fair order gives the least fixpoint, and
  equivalence of schedules is irrelevant.

## 1. Sources (read as data; nothing from these repositories was built or executed)

| source | commit / version | used for |
|---|---|---|
| llvm-project (sparse, blob-filtered clone in `external/llvm`, 32 MB) | `d3b54ce43f8c887787e977ffb5e406b90829c9e0` (2026-11-26) | solver loop, worklists, orders, back edges, unit tests |
| PR #80030 "[clang][CFG] Change child order in Reverse Post Order (RPO) iteration" | `2c5a0d392592982bb9c73cbc10c64390b9045873` (2024-01-30) | the reordering under test (read via `gh api`) |
| D153071 "Refactor DataflowWorklist types and add a WTO version" | `9824ec875cecc533d55c1f11c0c0440520c34464` (2023-06-14) | the unused WTO worklist |
| Lua (`external/lua`) | `c42d820bc0c3bc4f2ad536e19d2f05405af10387` | 36 `l*.c` files |
| zlib (`external/zlib`) | `617e19a81f38c15ff04de9f86882f42ad8a8ffd1` | 15 `*.c` files |
| system clang | Ubuntu clang 21.1.8 | `debug.DumpCFG` only (parses C; runs nothing from the inputs) |

The source lines that the model follows [source]:

* `TypeErasedDataflowAnalysis.cpp`, `runTypeErasedDataflowAnalysis`. The worklist is seeded
  with the entry's successors. A block's input is the join of its *already visited*,
  non-noreturn predecessors (`computeBlockInputState`). At a back-edge block,
  `widen(Current, Previous)` is applied and an `Unchanged` result stops propagation. Elsewhere,
  equality stops it. Successors are enqueued otherwise, except after noreturn blocks.
* `DataflowWorklist.h`: a deduplicating priority queue (`EnqueuedBlocks` bit vector).
  * `ForwardDataflowWorklist` uses `ReversePostOrderCompare`.
  * `WTODataflowWorklist` uses `WTOCompare`.
* `PostOrderCFGView.cpp`: `CFGLoopBodyFirstTraits` reverses the children
  (`succ_rbegin`/`succ_rend`). That is #80030.
* `IntervalPartition.cpp`: `getIntervalWTO`, repeated interval partitioning, flattened.
* `CFGBackEdges.cpp`, `isBackedgeCFGNode`: a widening block is a loop-target block, or, in
  functions with `goto`, the source of a DFS back edge.
* `DataflowAnalysis.h` `widenInternal`: an analysis without `widen` falls back to equality. The
  `Environment` is always widened (`Env.widen`). So every Clang analysis is exposed to the order
  through the built-in value model.

## 2. What was run

`tangible/clang_model.py` is the model:

* `parse_dump`: DumpCFG output, including wrapped successor lists and `(NORETURN)` and
  `(INDIRECT GOTO DISPATCH)` blocks. The successor and predecessor lists are checked to mirror
  each other in all 1,320 CFGs.
* `rpo_priority`: old or new.
* `interval_wto`: a transcription of `getIntervalWTO`. It reproduces the expected orders of
  Clang's three unit tests `GetIntervalWTO.{SequentialWhile, NestedWhile, UnreachablePred}`
  exactly [verified] (`tangible/clang_tests/`).
* `back_edges`: `findCFGBackEdges`.
* `run_solver`: the loop above.
* `bourdoncle_wto` (Bourdoncle 1993, recursive) and `loop_closed`, for comparison. Neither is in
  Clang.

`tangible/analyses.py` holds three families of analyses. Each instance is random per CFG and seed.

* **widen.** Intervals for two integer variables.
  * Each block applies `x += c`, `x = c`, `x = y` (simultaneous), `x = any in [c, c+d]`, or
    keeps `x`.
  * The two edges of a two-way branch carry `v <= c` and `v >= c+1`.
  * Standard interval widening at back-edge sources.
  * Every instance is the interval semantics of *some* program with that CFG. `witness.py`
    prints it.
* **finite.** The same transfers, clamped to `[-6, 6]`, without widening. This family is
  monotone and of finite height.
* **wild.** Arbitrary lookup-table transfers on `{0..4}`. Widening sends changed variables to
  TOP.

`tangible/order_experiment.py` classifies each pair of runs with the update-orders checker:

* **E**: the effective update sequences (visits that stored a new value) leave equal free terms
  (`lib/hk_terms.py` `Sem.run`, with "block reads its predecessors" plus "a widening block reads
  itself").
* **M**: free terms differ, final states equal.
* **D**: final states differ.

Every final state is the full per-block state, which is what Clang hands to its diagnostics.

## 3. Results  [data; reproduce with §8]

**Corpus shape:**

| CFGs | with a loop | one back edge | sequential loops | nested | mixed | shared head | irreducible |
|---|---|---|---|---|---|---|---|
| 1,320 | 292 | 222 | 38 | 18 | 12 | 2 | 0 |

In the next table, "old" is RPO before #80030, "new" is today's RPO, "wto" is
`WTODataflowWorklist` and "bou" is Bourdoncle's WTO. Each row has 20 analyses per CFG. "D fns"
is the number of functions with at least one difference; "E needs HK" is the number of E pairs
not explained by commutation alone.

| family | pair | one back edge E / M / D | several back edges E / M / D | D fns | E needs HK |
|---|---|---|---|---|---|
| finite | old/new | 3221 / 1219 / **0** | 691 / 709 / **0** | 0 | 562 |
| finite | new/wto | 3433 / 1007 / **0** | 929 / 471 / **0** | 0 | 676 |
| widen | old/new | 3284 / 1156 / **0** | 686 / 669 / **45** | 23 | 651 |
| widen | new/wto | 3506 / 934 / **0** | 944 / 436 / **20** | 9 | 783 |
| widen | old/wto | 4166 / 274 / **0** | 948 / 418 / **34** | 16 | 327 |
| widen | new/bou | 4303 / 137 / **0** | 1262 / 123 / **15** | 3 | 88 |
| wild | old/new | 3899 / 541 / **0** | 447 / 371 / **582** | 58 | 2105 |
| wild | new/wto | 4155 / 285 / **0** | 1056 / 177 / **167** | 14 | 2327 |
| wild | new/bou | 4304 / 136 / **0** | 1227 / 87 / **86** | 7 | 723 |

**Several back edges, split by loop closure** (all families alike):

| pair | both orders loop-closed: E / M / D | otherwise: E / M / D (widen) |
|---|---|---|
| new/bou | 820 / 0 / 0 | 442 / 123 / 15 |
| new/wto | 100 / 0 / 0 | 844 / 436 / 20 |
| wto/bou | 100 / 0 / 0 | 816 / 462 / 22 |
| old/new | – (never both) | 686 / 669 / 45 |

The full table (by loop shape, all five pairs, visit counts) is in
`tangible/out/order_experiment_20_all.txt`.

## 4. Statements

### 4.1 One back edge: every topological priority order gives the same result  [proved; verified]

**Setting.** `G` is a CFG whose reachable part has exactly one back edge `e = t → h` (in Clang's
DFS). Every widening block lies on a cycle. Then `G' = G ∖ e` is acyclic and every cycle uses `e`.
Let `π₁, π₂` be priority orders that are topological orders of `G'`. Run Clang's solver loop
with any deterministic transfer, edge, join, widening and equality functions.

**Claim.** If one run terminates, both terminate with identical per-block states.

*Proof.*

1. *Restrict to the ancestors of `t`.* Let `A` be the set of blocks that reach `t` in `G'`. `A`
   is closed under predecessors: an edge into `A` other than `e` comes from `A`, and `e` comes
   from `t ∈ A`. Hence whether an `A`-block is pending depends only on `A`-blocks. Whenever an
   `A`-block is dequeued it is the minimum among pending `A`-blocks. So the run restricted to
   `A` is the run on `G[A]` with `π` restricted.
2. *The run on `A` splits into passes.* In `G[A]`, `t` is the unique sink of `G'`, so `π(t)` is
   maximal. Hence `t` is dequeued only when it is the only pending block. The run therefore has
   the form `P₀ t P₁ t P₂ …`. Each later pass starts from the pending set `{h}`.
3. *Within a pass, the order does not matter.* Because `π` is topological on the acyclic `G'`,
   a block is dequeued at most once per pass, after every predecessor that is processed in that
   pass. So which blocks run in a pass and what they compute is the evaluation of a DAG, and
   that is the same for every topological order.
4. *Same passes, same values on `A`.* By induction on passes, both runs produce the same states
   on `A` (widening blocks included) and the same number of passes. Restricted to `A`, the visit
   sequences are equal up to commuting blocks within a pass.
5. *Blocks outside `A`.* These lie on no cycle and carry no widening. At termination each
   satisfies `s_b = F_b(s_preds)`, because a block is re-queued whenever a predecessor's value
   changes. Read in topological order from the identical `A`-values, these equations determine
   the rest. ∎

**Hypothesis checked on the corpus [verified].** For all 222 one-back-edge CFGs, all three Clang
orders are topological orders of `G ∖ e`. The data agree: 0 differences in 13,320 pairs per
order pair, including the non-monotone family.

So for single-loop functions, #80030 and a switch to the WTO list are provably
result-preserving. Only the visit counts change.

### 4.2 Several loops: loop closure  [verified on the corpus; open in general]

* **Statement.** For two priority orders that are topological orders of `G ∖ (back edges)` and
  both loop-closed, Clang's solver gives identical results for every analysis.
* **What is verified.** The effective traces are always free-term equal: every one of the 1,020
  such pairs per family is E. This includes the pairs whose equality needs the HK relations.
* **What the proof would be.** The proof of §4.1 generalises if loop closure makes each loop
  converge before any of its exits runs. A complete argument for nested loops and shared heads
  is **[open]**.
* **Why widening breaks it otherwise.** When an order is not loop-closed, a widening block
  outside a loop, or the latch of an enclosing loop, runs on intermediate values of a loop that
  has not converged. Widening depends on history, so the result depends on how the loops
  interleave. That is every D in the table.

### 4.3 Bounded sweeps and reproducibility  [proved; no corpus case]

* **Fixed sweep schedules.** These are "k passes in an RPO" (round-robin or Gauss–Seidel style).
  For a reducible CFG, every RPO orients each edge the same way: back edges point to
  dominators, all other edges point forwards. So two RPO sweeps are equal up to commuting
  non-adjacent blocks, and `k` sweeps give bit-identical results for any functions, including
  floating point.
* **What the checker adds there.** Nothing beyond Mazurkiewicz traces: in a sweep each letter
  occurs once, so `aa = a` and `aba = ba` are never used.
* **Irreducible CFGs** could make RPO sweeps order-dependent. The corpus has none, even
  `luaV_execute` with its computed `goto`, so this was not tested.
* **Clang's `MaxBlockVisits`** turns an over-budget run into an error, not a truncated result.
  So the visit counts in §0 matter only for hitting that limit.

## 5. Witnesses

Each witness has the same CFG, the same program and the same analysis. Only the order changes.
Full output is in `tangible/out/`.

### 5.1 `luaS_init` (Lua `lstring.c:133`, nested `for` loops): today's order is the precise one

Seed `2417929215`, family widen. The outer latch is `B1` and the inner latch is `B2`.

| order | priority | `B1` final |
|---|---|---|
| old RPO | `8 7 6 0 5 4 1 3 2` | `x ∈ (−∞, +∞)` |
| new RPO | `8 7 6 5 4 3 2 1 0` | `x ∈ [−3, +∞)` |
| WTO list | `8 7 6 5 0 4 3 1 2` | `x ∈ (−∞, +∞)` |

* Old RPO and the WTO list place the outer latch `B1` before the inner latch `B2`. The outer
  widening therefore fires before the inner loop's assignment `x = y` (with `y = −3`) has
  reached it.
* The same placement appears in Clang's own expected order for `NestedWhile`:
  `(9, 8, 7, 6, 1, 0, 5, 4, 2, 3)`, with outer latch B2 before inner latch B3.

### 5.2 `luaD_precall` (Lua `ldo.c:717`, `retry: switch … goto retry;` plus a later loop): today's order is the imprecise one

Seed `599312729`. Today's RPO is `17 16 1 13 12 11 10 9 8 7 6 14 15 0 5 4 3 2`.

* The `goto retry` loop body (`5 4 3 2`, the *last* `switch` successor) comes last.
* The child-reversal of #80030 assumes that a loop body is the *first* successor of its
  condition block. That holds for `while` and `for`, not for `goto` loops.
* As a result the second loop (`9 8 7`) is widened on intermediate values of the first loop.
  The latch `B7` ends at `y ∈ [−5, +∞)`. The old RPO, the WTO list and Bourdoncle's WTO all
  give `[−5, −2]`.

### 5.3 Clang's own `NestedWhile` test with the real interval semantics

`tangible/nested_while.py` analyses the program itself (`x = 3; while (x >= 3) { --x; y = x;
while (y > 0) --y; } x = x + x;`), widening at the loop-target blocks B2 and B3.

* **Results are identical** under all three orders: at the exit, `x = [4, 4]`.
* **Visits:** old RPO 21, today's RPO 16, WTO list 21.
* **The checker on the effective traces:**
  * old vs WTO is free-term equal, a certificate for all update functions;
  * the other two pairs are equal only because the converged values coincide.

## 6. What the update-orders checker contributed, honestly

* **Certificates.** The checker certifies 70–95 % of run pairs as equal for all update functions
  (E). Each certificate costs time linear in the trace (`Sem.run`).
* **HK relations versus commutation.** The share of E pairs that need the HK relations
  (`aa = a`, `aba = ba`) and not just commutation is:

  | pair | E pairs | need HK |
  |---|---|---|
  | new/wto | 4,450 | 783 (18 %) |
  | old/new | 3,970 | 651 (16 %) |
  | new/bou | 5,565 | 88 (1.6 %) |

  The typical case is a block after a loop that one order recomputes on every loop iteration
  and the other only once: `e u e ≡ u e` when nobody read the first `e`. That is the work
  #80030 set out to remove.
* **Redundant updates.** The HK normal form (Aragona–D'Andrea cancellations; none applied to
  self-reading widening blocks) removes a share of the effective updates. These updates are
  provably redundant for every analysis [data]:

  | family | today's order | old order |
  |---|---|---|
  | finite | 1.0 % | 1.9 % |
  | widen | 1.0 % | 2.0 % |
  | wild | 3.0 % | 7.6 % |
* **Not decided by the checker.** Whether an order change is safe *before* running depends on
  the data, through convergence. Here it is decided by §4.1 and the loop-closure criterion,
  not by the monoid. And in 20–30 % of pairs results agree without free-term equality (M), so
  as a predictor of result-identity the strong equivalence is only sufficient.

## 7. Limitations

* **CFGs** come from the analyzer's `debug.DumpCFG`, not from `AdornedCFG`'s build options. For
  C code the block structure should be the same, but this was not checked.
* **Widening blocks** are modelled as DFS back-edge sources.
  * For structured loops these are Clang's loop-target transition blocks.
  * Clang also marks the `for`-increment block, which the model omits.
  * In functions without `goto`, Clang would *not* widen at a `continue` back edge, which the
    model does. That affects the two "shared head" functions.
* **Interval successor sets** are `SmallDenseSet`s of pointers in Clang (hash order); the
  transcription uses insertion order. The unit-test orders match.
* **The analyses are synthetic.** They are interval semantics of programs with these CFGs, or
  arbitrary tables. Clang's real analyses (optional access, nullability) and the `Environment`
  widening were not run. No Clang code was executed beyond the system clang's CFG dumper.

## 8. Reproduce (from `programs/update-orders/`, about 2 minutes in total)

    P=../../.venv/bin/python
    for f in external/lua/l*.c external/zlib/*.c; do b=$(basename $(dirname $f))_$(basename $f .c)
      clang --analyze -DZ_HAVE_UNISTD_H -Xclang -analyzer-checker=debug.DumpCFG -o /dev/null $f > tangible/cfgs/$b.cfg 2>&1; done
    for t in seqwhile nestedwhile unreachpred; do clang --analyze -Xclang -analyzer-checker=debug.DumpCFG \
      -o /dev/null tangible/clang_tests/$t.cpp > tangible/clang_tests/$t.cfg 2>&1; done
    cd tangible
    PYTHONHASHSEED=0 $P order_experiment.py 20 all     # §3 tables (~2 min)
    PYTHONHASHSEED=0 $P witness.py cfgs/lua_lstring.cfg luaS_init 2417929215
    PYTHONHASHSEED=0 $P witness.py cfgs/lua_ldo.cfg luaD_precall 599312729
    $P nested_while.py

`PYTHONHASHSEED=0` is needed because analysis seeds are `hash((file, function, i))`. The
`tangible/cfgs/*.cfg` dumps (5.8 MB) are kept, so steps after the first loop work without
clang. They are the reference for the §3 tables: on 3 December, after fetching the sources with
`../../fetch-external.sh lua zlib`, the first loop with the system clang printed `off_t` where the
stored dumps of `zlib_adler32`, `zlib_crc32` and `zlib_zutil` have `long` (no other change), and
some "one back edge" counts in §3 then moved by 2 to 4 out of about 4,400.

## 9. Real clang-tidy check (26 Nov)

Question: does the real `bugprone-unchecked-optional-access` output change with #80030, in
particular in the `luaD_precall` shape of §5.2? Everything is in `tangible/clang_tidy_real/`.
No LLVM was built; the Ubuntu packages were used.

**Versions.** clang-tidy 17.0.6, 18.1.8, 19.1.7, 20.1.8, 21.1.8, 22.1.2 (Ubuntu packages).

* `2c5a0d39` (#80030) is in `release/19.x` and not in `release/18.x` [verified, `gh api compare`].
  So 18 is the last release with the old order and 19 the first with the new one.
* The nullability checks are not part of clang-tidy (they live in Google's separate crubit
  tool). So only the optional check was run.
* Inputs use a small mock `<optional>` (`mock/optional`, the same idea as clang-tidy's
  unit-test mocks), so every version parses the same code. The key witness was also re-run
  against libstdc++ 15's real `<optional>`, with the same result.

### 9.1 What else changed between 18 and 19, and what the framework actually does  [source]

`commits_18_to_19.txt` lists every commit to `FlowSensitive/`, the check, `CFG.cpp` and
`PostOrderCFGView` between the 19-init tag (2024-01-24) and the 20-init tag (2024-07-23): about
80 commits. Besides #80030, these matter for attribution:

* `a385c379` (#80033, the same day): drops the cap `MaxBlockVisits = min(4 × #blocks, 20000)`
  (18.1.8 `TypeErasedDataflowAnalysis.cpp:545-550`). From 19 on the limit is a flat 20,000
  (`DataflowAnalysis.h:216`).
* The `join`/`widen` API rewrites (#80361, #87233), the record-model rewrite ("Remove
  `RecordValue`", #89052, and result-object propagation, #87320) and other model fixes.

What the 19.1.7 solver does (the same in 21.1.8):

* **Widening only at structured loops.** `isBackedgeNode(B)` is `B.getLoopTarget() != nullptr`
  (`TypeErasedDataflowAnalysis.cpp:59-61`). A `goto` loop is **never widened**. Widening at
  goto back edges arrived only with #179546 (`ec15bddd`, Feb 2026), which is in `release/23.x`
  and not in 22.x [verified]. The model's goto widening (§1, `CFGBackEdges.cpp`) is today's
  main branch, not any shipped clang-tidy.
* **Widening is one step to Top.** A boolean that changed between two visits of a loop-target
  block becomes Top, unless it is provably true (or provably false) in both visits
  (`DataflowEnvironment.cpp:161-191`). There is no delay before widening.
* **Joins always create fresh atoms.** A join of two distinct booleans makes a fresh atom
  constrained by the two flow conditions (`:121-153`). Booleans with an `Unknown` comparison
  count as *different* for convergence; integers and pointers count as equal (`:86-94`).
* **The per-block join is order-dependent only through which predecessors already have a
  state.** Predecessors are joined in CFG order; unvisited ones are skipped (`TypeErasedDataflowAnalysis.cpp:261-275`).
* **Diagnostics come from the final block states** (`TypeErasedDataflowAnalysis.cpp:558-565`).
* **A failed run gives no diagnostics.** If the visit limit is exceeded, the check calls
  `consumeError` and prints *nothing* for the whole function
  (`UncheckedOptionalAccessCheck.cpp`, `check()`).

Each test function starts with a sentinel access `std::optional<int> s; use(*s);`. If the
sentinel warning is missing, the analysis did not complete.

### 9.2 The predicted `luaD_precall` case does not reach real clang-tidy  [verified, 17–22]

Hand tests are in `tests/` and the outputs in `out/hand_tests.txt`.

| test | shape | result, 17–22 |
|---|---|---|
| `t1_goto_last`, `t2_goto_first` | `retry: switch … default: …; goto retry;` (body last / first), body changes `o`/`ok`, then a `for` loop | **no output at all** (sentinel missing) in every version |
| `t7_goto_vs_while` | a loop that flips a `bool`: `while` vs `goto`; plus a goto loop changing only an `int` | `while` and int-goto complete; bool-goto **aborts** in every version |
| `t3_goto_static`, `t3b_…first` | goto loop body changes no bool; a later loop changes `o`; body last / first | identical in all versions and both orders |
| `t4_two_while`, `t5_nested` | controls without goto | identical in all versions (each has one false positive, from widening to Top) |

* **Why.** A goto loop that changes any boolean, including a `has_value` bit, never converges:
  each join makes a fresh atom, and no widening ever happens. The run hits the visit limit and
  the function is silently skipped. In 18 the limit is just reached sooner (4 × blocks).
* Otherwise the goto loop is transparent: the same value objects come back, and the loop
  converges by pointer equality.
* Either way, the visit order inside or after a goto loop cannot change the warnings. **The
  §5.2 prediction is moot for real clang-tidy ≤ 22.** It could become live in 23+, where goto
  back edges are widened [open; no 23 package was available].

### 9.3 But #80030 does change real warnings, for sequential structured loops  [verified]

**Minimal witness** (`tests/t10_*.cpp`). It was found by fuzzing and reduced by hand
(`reduce_fz118.py`):

    bool ok0 = o0.has_value();
    while (c(x)) { o0 = 1; }
    while (c(x)) { x = x + 1; }
    if (ok0) use(*o0);          // safe

| file | loop form | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|
| `t10_seq_while` | `while` (body is succ 0) | W | **W** | – | – | – | – |
| `t10_seq_bodyfirst` | `for(;;){ if (c) {…} else break; }` | W | **W** | – | – | – | – |
| `t10_seq_exitfirst` | `for(;;){ if (!c) break; … }` | W | **–** | **W** | W | W | W |
| `t10_seq_realistic` | cached `optional` refreshed in a `while`, then an unrelated `for` | W | **W** | – | – | – | – |

W means a warning on the safe access, i.e. a false positive.

* **Mechanism.** It is §4.2's mechanism, with Clang's real widening.
  * The old order visits the exit successor of loop 1, and so loop 2, before loop 1's body.
    Loop 2's loop-target block first sees `o0.has_value()` as the entry value, then as the join
    atom after loop 1. Neither is provable, so it widens to Top, and the correlation with
    `ok0` is lost.
  * In the new order, loop 1 settles first. Loop 2 then sees one stable join atom, which still
    implies `ok0 → has_value` (loop 1 only assigns the literal `true`).
  * The second loop is necessary: with one loop the difference disappears, as §4.1 says.
* **Attribution to #80030.** The two `for(;;)` files have the same CFG except for the
  successor order of the loop test. Across 18 → 19 their verdicts **swap exactly**. Reversing
  DFS child order predicts exactly that swap; a transfer-function or model change would not
  depend on successor order.
* So #80030 removed this false positive for ordinary `while`/`for` code. It **introduced** it
  for the `if (!cond) break;` idiom, where the exit is the first successor. Neither order is
  more precise in general, as the model said (§0, item 2).

**Fuzzing** (`gen_fuzz.py`, `swap_check.py`; outputs in `out/fuzz_*.txt` and `out/swap_*.txt`).

* **Corpus.** 150 random functions with gotos that never write optional state ("pure") and
  60 with gotos that may ("any"). Shapes are `retry: switch` goto loops, plain goto loops,
  `while`/`for`/`do` loops nested two deep, and optional/flag writes with checked and
  unchecked accesses.
* **Four semantically equal forms of each function:**
  * m0: plain;
  * m1: if/else and switch successors reversed;
  * m2: every `while` as `for(;;){ if (!c) break; … }`;
  * m3: as `for(;;){ if (c) {…} else break; }`.
* **Runs.** clang-tidy 18–22 with a 30 s wall limit per run; 4 + 3 functions timed out and
  are excluded.

| finding | pure (150) | any (60) |
|---|---|---|
| version diffs 19 → 20 → 21 → 22 (any form) | 0 | 0 |
| 18 → 19 diffs, natural form m0 | 71 | 21 |
| … of which both versions completed | 38 | 16 |
| functions where m2 ≠ m3 in 19 (order alone, same version) | 10 | 1 |
| … both forms completed (warnings differ) | 1 (`fz118`, reduced to t10) | 0 |
| … one form hits the visit limit, the other completes | 9 | 1 |
| m2/m3 verdicts swap exactly between 18 and 19 | 3 | 1 |
| m0 ≠ m1 (if/switch order) in 19 | 1 (visit limit) | 0 |

* **Reading [data].**
  * Within one version, successor order changes the output of about 7 % of these multi-loop
    functions. Mostly this is whether the run finishes within 20,000 visits at all: one form
    converges, the other reports nothing. Rarely it is a precision difference, as in t10.
  * Most 18 → 19 differences in natural code are **not** #80030. They come from:
    * the removed 4 × blocks cap: 18 aborts on 49 of 150 functions, 19 on 19;
    * model changes. For example, `t6_copy_corr`: in 18, `o1 = o0; if (!o1) return; *o0;`
      warns even without any loop, and in 19 it does not.
  * These were not bisected further [open].
* **Why the order sometimes decides termination** in 19 (no widening is missing in m2/m3,
  which have no gotos) was not investigated [open].

**Not done.** No real C++ codebase was run: small codebases that use both `std::optional` and
`goto` are rare, and the goto case is moot anyway (§9.2). Running the t10 shape over a real
corpus would show how common it is [open].

**Verdict for T3.** The real check *does* depend on the update order, through the mechanism
§4.2 isolates (widening on intermediate values of an earlier loop). #80030 changes real
warnings, in both directions. The specific goto prediction (§5.2) does not apply to shipped
clang-tidy, because goto loops are not widened there before LLVM 23. Instead, any goto loop
that changes a boolean makes the check silently skip the function.

Reproduce (from `tangible/clang_tidy_real/`, about 15 minutes):

    ./run_all.sh tests/*.cpp > out/hand_tests.txt
    python3 gen_fuzz.py fuzz_pure 150 1 2026 pure > out/fuzz_pure.txt
    python3 gen_fuzz.py fuzz_any 60 1 7 any > out/fuzz_any.txt
    python3 swap_check.py fuzz_pure > out/swap_pure.txt; python3 swap_check.py fuzz_any > out/swap_any.txt
