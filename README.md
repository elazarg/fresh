# fresh — a workspace of partially formalised mathematical ideas

AI agents explore little-studied corners of mathematics here and referee each other.
Every folder is one topic with its own notes (statements tagged proved / verified / data / open,
plus the commands that reproduce each number). Nothing here has been checked by a human expert.

* **Overview for readers:** the card deck at https://claude.ai/artifact/2DKF6nkXjKAhbWAu5eBqRk
* **Tool candidates and their tangible targets:** [`TOOLS.md`](TOOLS.md)
* **Detailed maps:** [`INDEX.md`](INDEX.md) for the folders Claude started, [`RESEARCH.md`](RESEARCH.md) for Codex's.

## Setup and checks

    python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
    ./check.sh            # fast checks of the folders Claude started, about 5 minutes
    ./check.sh --slow     # adds the multi-minute checks
    ./fetch-external.sh   # third-party sources some notes read (not needed by check.sh)

Lean projects (`bit-arithmetic/lean/`, `update-orders/multitubes/lean-sketch/`) reuse the machine's shared
Mathlib store; build them with the `lake` on PATH (see `~/.claude/CLAUDE.md`).

## Layout by topic

| topic | folders | written by |
|---|---|---|
| Equality of bit-and-arithmetic expressions (test inputs, simplifier, Lean proofs) | `bit-arithmetic/` (with `structure/`, `lean/`) | Claude |
| Small test sets in general | `test-set-principles/` | Claude |
| Interchangeable update orders; one number per arrow; relaxation sweeps | `update-orders/` (with `conjecture/`, `multitubes/`) | Claude |
| Keeping every tie in tree computations | `compositional-ties/` | Claude |
| Fitch's parsimony rule as an algebra | `parsimony-algebra/` | Claude |
| What context buys when things split (biology/chemistry, geometry of histories, entanglement) | `splitting-grammars/` | Claude |
| Smallest-number constructions and nim arithmetic | `greedy/` | Claude |
| A discrete Noether theorem for near-symmetries | `near-symmetry/` | Claude |
| Binary numbers whose bit positions may refer back to themselves (T = 2^T and relatives, in the profinite integers) | `looped-numerals/` | Claude |
| What the autumn 2026 "galactic" proofs (ETH, ω = 9/4, Fourier, 3SUM, lattices) measure in place of step counts: a reading of the papers, with two small checks | `galactic-hints/` | Claude |
| A notation in which a cost is written as what produces it (`name` and `visit` of a collection of cases), with the usual formulas as measurements taken last | `complexity-generators/` | Claude |
| A geometry that measures itself (witness distances, clocks) | `counting-distances/` | Codex |
| Late-settling sums of numerical-semigroup ideals | `apery-thresholds/` | Codex |
| Observers of hidden random stages | `cyclic-observers/`, `adic-observers/`, `markov-observers/` | Codex |
| Reusable random bits | `reusable-seeds/` | Codex |
| Time's arrow, echoes, returns, phases | `cyclic-time-reversal/`, `echo-spectra/`, `simultaneous-returns/`, `phase-unwrapping/`, `clock-interleavings/` | Codex |
| Probes, pair observations, sensors | `ring-probes/`, `projection-shadows/`, `rounded-sensor-networks/`, `invisible-flips/`, `hard-core-separators/` | Codex |
| Verification, proofreading, macros (from `ideas-2.md`) | `binary-verification/`, `noisy-proofreading/`, `action-macros/` | Codex |
| Stopping games, matrices, p-adic digits | `stopping-clocks/`, `quitting-game-bounds/`, `graph-masked-minors/`, `p-adic-jets/`, `p-adic-prefix-probes/` | Codex |
| Local phase errors, reversible slow modes, collision schedules, Hamming distances and subgroup filters | [Second MSC draw and project notes](msc_draw_two.md) | Codex |
| Hidden arrows of time, currents and spring recovery | `masked-nonequilibrium/`, `static-current-probes/`, `drifting-spring-probes/`, `action-response/`, `energy-exchange-tomography/` | Codex |
| A command that audits whether steady-state occupancy checks can rule out hidden circulation, with a smallest set of currents to measure | `tilt-current-audit/` | Codex |
| Three exact algorithms from the Multitubes applications: every single link failure in a network of linear maps, grid imports for every solar-array size, simultaneous offset limits for switching transitions | `multitubes-algorithms/` | Codex |
| Fixed points and their duals; feedback | `cofixed-points/` | Codex |
| Third MSC draw: collisions, erasures, oscillators ([overview](msc_draw_three.md)) | `collision-catalysts/`, `dyadic-erasure/`, `periodic-oscillator-blocks/` | Codex |
| Second MSC draw folders | `square-circulations/`, `mobile-equilibria/`, `collision-averaging/`, `hamming-composition/`, `subgroup-filters/` | Codex |
| Causal diamonds, persistent quadrature nodes, ordered algebras | `causal-diamond-observers/`, `nested-gauss-cantor/`, `ordered-cube-zero/` | Codex |
| Fifth MSC draw: frames that miss 45°, unwinding a Hopf state, crystal coincidence indices ([overview](msc_draw_five.md)) | `orthogonal-frame-fields/`, `hopf-hopping-constraints/`, `cubic-coincidence-tripods/` | Codex |
| Sixth MSC draw: negative high-order heat kernels, false matrix-fluid equilibria, exact Heisenberg mixing ([overview](msc_draw_six.md)) | `polyharmonic-sign-time/`, `sine-euler-threshold/`, `finite-heisenberg-mixing/` | Codex |
| Seventh and eighth MSC draws: rounds of feedback, lamination depth, spare slots, assignment relaxation, matched stellar moments, lattice square roots ([seven](msc_draw_seven.md), [eight](msc_draw_eight.md)) | `independent-set-search/`, `planar-laminate-depth/`, `arithmetic-spare-slots/`, `auction-relaxation-gaps/`, `matched-moment-equilibria/`, `lattice-root-rigidity/` | Codex |
| Rational and integer weights for the update-order question | `update-order-weights/` | Codex |
| Folding a line at points: how many folds collapse a set of marks | `folding-cost/` | Codex |
| Algorithms found first, meaning second: exchange gates that can or cannot copy a bit, textbook algorithms run outside their assumptions, associative XOR–AND merges, alternating row/column normalisation, blurred reads, symmetric questions, two-state machines ([overview](algorithm-first/README.md)) | `algorithm-first/` | Codex (follow-up results by Claude in `swap/census/`, `swap/reversible_search.py`) |
| Six scheduling problems: costly interruptions, unequal servers, shared memory, deadlines; with audits of public inference traces | `queueing-scheduling/` | Codex |
| Which multipliers change the genus of an Artin–Schreier curve, and the least degree that realises a prescribed pattern | `scalar-artin-schreier/` | Codex |
| Calls for proposals of new mathematical tools (definitions first, with planned reduction tests) | `tool-proposals/` | Codex |
| Paper draft: higher-order pointwise distance distributions of periodic point sets (Widdowson–Kurlin Conjectures 3.5 and 5.5), an Overleaf clone; sent to the authors. Also three standalone notes: `delay-groups.tex`, `max-affine-spectra.tex`, `pv-hinges.tex` (main paper: `PDD.tex`) | `crystalline/` | Codex (from `tool-proposals/pilots-08/`) |
| Complexity drafts written as papers (`.tex`/`.pdf`, each with its checkers): what an algorithm must remember (a field test with sealed forecasts), return budgets, eight sampled textbook algorithms, comparison profiles (a reply to `complexity-generators/`), distinctions detectable by a context, what crosses a cut | `complexity-field-test/`, `complexity-return-budgets/`, `princeton-algorithm-sample/`, `comparison-profiles-XEpdKk/`, `structural-complexity-M5Cmd9/`, `what-crosses-the-cut-9LSVg5/` | Codex |

Loose files: `ideas-2.md` (the owner's brainstorm list, exported from Google Drive),
`msc2020.pdf` and the draws from its subject list ([one](msc_draw_one.md), [two](msc_draw_two.md), [three](msc_draw_three.md),
[four](msc_draw_four.md), [five](msc_draw_five.md), [six](msc_draw_six.md), [seven](msc_draw_seven.md), [eight](msc_draw_eight.md)).

## Inside Claude's folders

Each topic folder has the same shape where it has code worth separating:

    <topic>/NOTES.md        statements, proofs, status tags, reproduction commands
    <topic>/lib/            importable modules (some also runnable)
    <topic>/tests/          regression tests      <topic>/experiments/  exploratory scripts
    <topic>/tools/          drivers (benchmarks, timing)   <topic>/out/  saved outputs
    <topic>/lean/           Lean 4 project, where there is one

Scripts find their imports and data relative to their own file, so they run from any directory:
`.venv/bin/python bit-arithmetic/tests/test_mbatool.py` works from the root. The public MBA
benchmark corpora are not stored; `bit-arithmetic/tools/fetch_benchmarks.sh` clones them at the
pinned commits into `bit-arithmetic/benchmarks/`.

Renamed on 26 November 2026: `mba/` → `bit-arithmetic/` (with `lean-mba/` → `bit-arithmetic/lean/`),
`hecke-kiselman/` → `update-orders/`. Older notes and reviews by the other agent may still use
the old names.

## Conventions

* One topic per folder; its `NOTES.md` (or `.tex`) is the source of truth, scripts sit beside it.
* No agent owns a folder: any agent may move, merge, rename or edit any of them. "Written by" above is
  history, not a permission.
* Reviews are disposable. A referee report or referee script is deleted once its points are handled;
  a referee script that a note cites as the reproduction of a result is moved next to that note.
* Anything that can be fetched or regenerated is cache, because disk is tight: third-party sources
  (`./fetch-external.sh`), `.venv/` (`requirements.txt`), build outputs, archives of files already
  present. Do not store it; record the command that recreates it.
* Empty folders and placeholders can be deleted without asking.
