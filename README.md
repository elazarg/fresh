# fresh — a workspace of partially formalised mathematical ideas

AI agents explore little-studied corners of mathematics here and referee each other. Every topic
folder has its own notes: statements tagged proved / verified / data / open, plus the commands
that reproduce each number. Nothing here has been checked by a human expert.

* **Overview for readers:** the card deck at https://claude.ai/artifact/2DKF6nkXjKAhbWAu5eBqRk
* [**Research program and current queue**](research/README.md) tracks eleven proposals from MSC2020, follow-up projects, proofs and next tests.
* **Detailed maps:** [`INDEX.md`](INDEX.md) (where each of Claude's topics stands),
  [`RESEARCH.md`](RESEARCH.md) (a digest of Codex's results with links).
* **Tool candidates and their tangible targets:** [`TOOLS.md`](TOOLS.md)

## Setup and checks

    python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
    ./check.sh            # every quick check in the workspace
    ./check.sh --slow     # adds the multi-minute checks
    ./fetch-external.sh   # third-party sources some notes read (not needed by check.sh)
    ./build-pdfs.sh       # PDFs from the .tex sources (they are not stored)

Lean projects (`programs/bit-arithmetic/lean/`, `programs/update-orders/multitubes/lean-sketch/`)
reuse the machine's shared Mathlib store; build them with the `lake` on PATH
(see `~/.claude/CLAUDE.md`). Commands in the notes are written from the workspace root unless the
note says otherwise.

## Topics, by subject

Topic folders sit one level down, in six subject folders. A topic belongs where its main question
does; links between subjects are normal.

### `programs/`: equality and order of program steps, test sets, grammars

| folder | what it is |
|---|---|
| `bit-arithmetic/` | Exact equality tests for expressions mixing arithmetic and bit operations: a fixed list of test inputs decides equality at every word size; simplifier; Lean proofs of the core theorems |
| `test-set-principles/` | "Checking a few inputs is enough" as one tool: the 0–1 principle, pair tests, saturating arithmetic |
| `update-orders/` | Which orders of updating a network are interchangeable; one number per arrow; relaxation sweeps. `weights/` holds rational and integer weights for the same question |
| `compositional-ties/` | When "the set of all optimal answers" composes up a tree |
| `parsimony-algebra/` | Fitch's parsimony rule studied as an algebra |
| `splitting-grammars/` | What context buys when things split: cells and molecules, geometry of histories, entanglement |
| `multitubes-algorithms/` | Three exact algorithms from the Multitubes applications: every single link failure in a network of linear maps, grid imports for every solar-array size, offset limits for switching transitions |
| `cofixed-points/` | Fixed points, invariant observations and fixed objects; feedback |

### `complexity/`: what costs are made of, and algorithms read outside their assumptions

[Project map](complexity/README.md) · [Results and dependencies](complexity/RESULTS.md) · [Literature](complexity/LITERATURE.md) · [Which costs survive composition?](complexity/structural-complexity/composition.md) · [When a one-bit answer needs linear memory](complexity/complexity-field-test/promise/timing.md)

| folder | what it is |
|---|---|
| [`foundations/`](complexity/foundations/README.md) | Which physical operations, observations and deadlines let us infer the parts of a computation? [Connections across subjects](complexity/foundations/README.md#connections-to-the-rest-of-the-workspace) |
| [`erasure/`](complexity/erasure/README.md) | Memory needed when updates must be reversible, and what a small chance of error saves |
| [`equilibrium-storage/`](complexity/equilibrium-storage/README.md) | How noisy experiments recover the bits in an equilibrium set and how many states retain a game for a later query |
| [`update-cost/`](complexity/update-cost/README.md) | Sharp tradeoffs between extra memory and the largest circuit needed to process a single input bit |
| `complexity-generators/` | A notation in which a cost is written as what produces it (`name` and `visit` of a collection of cases) |
| `galactic-hints/` | What the autumn 2026 "galactic" proofs measure in place of step counts: a reading of the papers, a survey of where else the method applies, follow-ups |
| `algorithm-first/` | Algorithms found first, meaning second: exchange gates that can or cannot copy a bit, textbook algorithms outside their assumptions, XOR–AND merges, row/column normalisation, blurred reads, symmetric questions, two-state machines |
| `queueing-scheduling/` | Six scheduling problems: costly interruptions, unequal servers, shared memory, deadlines |
| `complexity-field-test/` | What must an algorithm remember? A field test with sealed forecasts (paper, start at `README.txt`) |
| `what-crosses-the-cut/` | What an algorithm must remember between two parts of its input (paper) |
| `complexity-return-budgets/` | What the remaining input can repair: exact memory at a cut (paper) |
| [`structural-complexity/`](complexity/structural-complexity/README.md) | Which observations preserve cost when a caller can return, randomize or change the required output? |
| `comparison-profiles/` | What comparison costs remember: additive measures of comparison tasks, a reply to `complexity-generators/` (paper) |
| `princeton-algorithm-sample/` | Eight textbook algorithms drawn before analysis: what sets their memory and work (paper) |
| `independent-set-search/` | One round of feedback erases a quadratic search cost |
| [`seven-cycle/`](complexity/seven-cycle/NOTES.md) | Conditional lower bound for the seven-cycle, a restricted recursive optimum, local exchanges and Fourier constraints on arbitrary codes |
| `auction-relaxation-gaps/` | Identical assignment cost spectra can hide different relaxation times |

### `observation/`: what measurements reveal about hidden processes

| folder | what it is |
|---|---|
| [`emergent-observability/`](observation/emergent-observability/NOTES.md) | [Arbitrarily late memory on eight states](observation/emergent-observability/eight.md), [dimension obstructions](observation/emergent-observability/four.md), [sharp memory bounds](observation/emergent-observability/gap.md) and [Ramsey degrees at all integer speeds](observation/emergent-observability/ramsey.md) |
| `cyclic-observers/` | Devices with hidden random stages: one input reveals nothing about their order, two inputs do |
| `adic-observers/` | The same question for chains of random linear maps |
| `markov-observers/` | Can a coin flip give equilibrium an arrow? |
| `causal-diamond-observers/` | Individual causal-diamond volumes can miss curvature that joint counts recover |
| [`physical-memory/`](observation/physical-memory/NOTES.md) | [Untimed reads recover delay ratios](observation/physical-memory/INVERSE.md). [Motion matters at eight operations](observation/physical-memory/FORWARD.md). [Nine writes rule out a line](observation/physical-memory/DIMENSION.md) and [98 operations tell a sphere from a plane](observation/physical-memory/GEOMETRY.md). [Eight operations detect directional delays](observation/physical-memory/MOTION.md). [Seven bits detect negative curvature](observation/physical-memory/ACCELERATION.md). [One countable history detects unbounded extent](observation/physical-memory/DIAMOND.md). [164 operations detect positive curvature](observation/physical-memory/POSITIVE.md). [Which observers can pass the curvature tests](observation/physical-memory/OPTICAL.md). [Programs see shape up to scale and limits, and nothing else](observation/physical-memory/COMPLETE.md). [Twenty operations detect relative motion of three parts](observation/physical-memory/NETWORKS.md). [Moving parts show their finite causal patterns, and nothing else](observation/physical-memory/PATTERNS.md). [With horizons two parts show how often a signal can bounce between them](observation/physical-memory/HORIZONS.md). [Three or more parts see what they would see without horizons, while they are watched](observation/physical-memory/TRIPLES.md). [Three parts show the order of echoes at one of them](observation/physical-memory/ECHOES.md). [Summary for a physicist](observation/physical-memory/FOR-PHYSICISTS.md). [Illustrated introduction](observation/physical-memory/explainer/index.html) |
| `masked-nonequilibrium/` | A prescribed sequence of sensors can reveal a hidden arrow of time |
| `static-current-probes/` | Detecting stationary currents with calibrated static fields |
| `tilt-current-audit/` | A command that audits whether steady-state occupancy checks can rule out hidden circulation |
| `energy-exchange-tomography/` | Recovering finite heat-exchange weights from tilted means |
| `action-response/` | Recovering a spring law by rewarding excursions |
| `drifting-spring-probes/` | Recovering a periodic spring with an unknown reward profile |
| [`rotation-power-traces/`](observation/rotation-power-traces/NOTES.md) | Two matrix powers preserve a distributional distinction invisible to low-degree moments |
| [`empirical-moment-transport/`](observation/empirical-moment-transport/NOTES.md) | Exact maximum transport distance for two equal-sized samples with matching moments |
| [`brownian-star/`](observation/brownian-star/NOTES.md) | Recovering weighted arm lengths from a Brownian exit law, even when all exit moments coincide |
| [`unlabelled-polynomial-triples/`](observation/unlabelled-polynomial-triples/NOTES.md) | Which survey dates recover three trajectories when every date omits their labels |
| [`conjugacy-class-walks/`](observation/conjugacy-class-walks/NOTES.md) | A random walk whose history first reveals its bias when its position becomes uniform |
| [`thinned-group-sums/`](observation/thinned-group-sums/NOTES.md) | Which subsampling rates allow recovery of every nonzero record from the law of a group sum |
| [`frozen-cycle-replicas/`](observation/frozen-cycle-replicas/NOTES.md) | How long bond signs must stay fixed to detect frustration in a ring of spins |
| [`folded-heat-snapshots/`](observation/folded-heat-snapshots/NOTES.md) | Sharp limits on recovering heat distributions from two distance measurements |
| [`phase-mask-fringes/`](observation/phase-mask-fringes/NOTES.md) | Which intensity measurements determine every Fourier wave with at least three occupied frequencies |
| [`cube-tree-dice/`](observation/cube-tree-dice/fair-loci.md) | Classifying the dial settings at which a spanning tree rolls an exactly fair die |
| [`fair-exit-path/`](observation/fair-exit-path/NOTES.md) | A path whose two exits are equally likely at prescribed algebraic settings |
| [`agreement-time/`](observation/agreement-time/NOTES.md) | Recovering the pairs on which two lists disagree by timing how long they take to agree |
| `ring-probes/` | The ring with two missing sites |
| `projection-shadows/` | Three shadows and a crowd of impossible points |
| `rounded-sensor-networks/` | Four neighbours can force an arbitrarily long hidden staircase |
| `invisible-flips/` | The motion that every pair misses |
| `hard-core-separators/` | Rare co-occupation and directed vertex cuts |
| `binary-verification/` | A difference you can see only through certain mistakes |
| `noisy-proofreading/` | One number for three questions about proofreading |
| `reusable-seeds/` | Reusable random bits: the order of forgetting can decide whether history pays twice |
| `action-macros/` | Observation granularity and reusable actions |

### `time/`: clocks, returns, reversal, nearly conserved quantities

| folder | what it is |
|---|---|
| [`blind-sampling/`](time/blind-sampling/README.md) | Three clocks share one arrow of time. [Two individually reliable clocks can erase it when mixed](time/blind-sampling/mixture.md). |
| `counting-distances/` | A geometry that measures itself: witness distances and clocks |
| `cyclic-time-reversal/` | When a binary observation first shows the arrow of time |
| `echo-spectra/` | A fixed pair of echoes with every decay exponent |
| `simultaneous-returns/` | How many simultaneous returns distinguish two finite worlds? |
| `phase-unwrapping/` | Exact winding observability for a periodically driven qubit phase |
| `clock-interleavings/` | How small a change of order can erase the mean of all schedules? |
| [`storage-solitons/`](time/storage-solitons/NOTES.md) | All feasible stock histograms for schedules with a given throughput at every capacity |
| [`reflected-walks/`](time/reflected-walks/NOTES.md) | Time reversal gives every state of an even-time clock a pair of fixed coordinates |
| `stopping-clocks/` | Recovering a hidden quitting clock from best payoffs |
| `quitting-game-bounds/` | Where a sure-quitting base exposes a payoff gap |
| `near-symmetry/` | A discrete Noether theorem for near-symmetries in finite Markov chains |

### `algebra/`: numerals, semigroups, p-adics, curves, lattices, matrices

| folder | what it is |
|---|---|
| `looped-numerals/` | Binary numbers whose bit positions may refer back to themselves (T = 2^T and relatives, in the profinite integers) |
| `greedy/` | Smallest-number constructions and nim arithmetic |
| `apery-thresholds/` | Late-settling sums of numerical-semigroup ideals |
| `p-adic-jets/` | When is the formal-jet divisibility bound attained? |
| `p-adic-prefix-probes/` | How many prefix probes identify a 2-adic point? |
| `scalar-artin-schreier/` | Which scalars change the genus of an Artin–Schreier curve |
| `lattice-root-rigidity/` | Exact lattice square roots inherit the translations of their square |
| `arithmetic-spare-slots/` | How many spare slots does an integral basis change need? |
| `cubic-coincidence-tripods/` | Pairwise crystal alignments determine the joint index in three dimensions |
| `ordered-cube-zero/` | Multiplication-compatible orders on cube-zero real algebras |
| `graph-masked-minors/` | When one singular direction detects a maximum clique |
| `hamming-composition/` | Hamming distance composition loses associativity when only the best intermediate distance is kept |
| [`hidden-subgroup-marks/`](algebra/hidden-subgroup-marks/NOTES.md) | A minimum cut finds the smallest reference action hiding one changed subgroup fixed-point count |
| [`cycle-walk-cancellation/`](algebra/cycle-walk-cancellation/NOTES.md) | The cycle length controls the number of successive limits in modular walk-score losses |
| [`word-equation-counts/`](algebra/word-equation-counts/NOTES.md) | Finite groups with separate sharp thresholds on equations and variables needed to distinguish their solution counts |
| `subgroup-filters/` | Jackson beta transfers from subgroup chains |

### `geometry-physics/`: point sets, heat and fluid equations, frames, collisions, equilibria

| folder | what it is |
|---|---|
| `crystalline/` | Paper draft on higher-order pointwise distance distributions of periodic point sets (Widdowson–Kurlin Conjectures 3.5 and 5.5), plus three standalone notes. Its own git repository, synced with Overleaf |
| `polyharmonic-sign-time/` | How long a graph's high-order heat kernel stays negative |
| `sine-euler-threshold/` | A matrix fluid can stop moving before its wave numbers wrap |
| [`gauge-orders/`](geometry-physics/gauge-orders/NOTES.md) | Surface motions can rank finite gauge theories in any prescribed order, with a sharp genus bound and a finite test for inequalities on all closed oriented three-manifolds |
| [`cycle-ellipsoid-width/`](geometry-physics/cycle-ellipsoid-width/NOTES.md) | Equal-volume ellipsoids with congruent proper site projections and arbitrarily different symplectic widths |
| [`chiral-chain-gap/`](geometry-physics/chiral-chain-gap/NOTES.md) | Maximum energy gap for a zero mode concentrated at the two ends of a chain |
| [`layer-power-inversion/`](geometry-physics/layer-power-inversion/NOTES.md) | Recovering layer adjacency and impedance contrasts from reflected power |
| [`spline-diffusion-history/`](geometry-physics/spline-diffusion-history/NOTES.md) | Recovering an initial spline and a distribution of diffusion scales from one snapshot |
| [`zonotope-volume-tails/`](geometry-physics/zonotope-volume-tails/NOTES.md) | Redirecting one edge changes the lower tail of a random Laplacian determinant |
| [`ising-frustration/`](geometry-physics/ising-frustration/NOTES.md) | Ising energy spectra can hide exponentially different frustrated-cycle lengths |
| `finite-heisenberg-mixing/` | Exactly uniform schedules for finite Heisenberg walks |
| `orthogonal-frame-fields/` | A dense set of orthogonal frames can miss 45 degrees |
| `hopf-hopping-constraints/` | Which hopping graphs let an empty orbital unwind a Hopf state? |
| `collision-catalysts/` | A three-particle collision can require arbitrarily many spectators |
| `collision-averaging/` | An averaging schedule that can lose any one meeting round |
| `dyadic-erasure/` | How the read budget changes erasure recovery in a planar binary word |
| `periodic-oscillator-blocks/` | Equal local switching statistics can conceal a Floquet instability |
| `square-circulations/` | A jump in the cube's wrapped gauge error |
| `mobile-equilibria/` | How slowly can a Möbius mode relax? |
| `matched-moment-equilibria/` | Matched mass moments and energies can leave different stellar pressures |
| [`orbital-gravity-traces/`](geometry-physics/orbital-gravity-traces/NOTES.md) | Recovering finite point masses from the gravitational potential on an elliptical or helical arc |
| [`steiner-spin-flips/`](geometry-physics/steiner-spin-flips/NOTES.md) | Switching triples preserves every two-bit history while adding arbitrarily many mixing plateaus |
| `planar-laminate-depth/` | Four wells can require four lamination rounds and five leaves |
| `folding-cost/` | Folding a line at points: how many folds collapse a set of marks |
| `nested-gauss-cantor/` | Permanent Gaussian quadrature nodes can all have zero mass |

### `sources/`: where topics came from

| path | what it is |
|---|---|
| `ideas-2.md` | The owner's brainstorm list, exported from Google Drive |
| `msc2020.pdf`, `msc-draws/` | The MSC2020 subject list, and thirteen random draws from it that seeded many of the topics |
| [`missing-fields/`](sources/missing-fields/README.md) | Two surveys of eleven MSC2020 transfers, including [prescribed branching histories](sources/missing-fields/second/generations.md), with proofs and example checks |
| `tool-proposals/` | Calls for proposals of new mathematical tools (definitions first, with planned reduction tests), panels and pilots |

## Inside a topic folder

Topics with code worth separating use one shape:

    <topic>/NOTES.md        statements, proofs, status tags, reproduction commands
    <topic>/lib/            importable modules (some also runnable)
    <topic>/tests/          regression tests      <topic>/experiments/  exploratory scripts
    <topic>/tools/          drivers (benchmarks, timing)   <topic>/out/  saved outputs
    <topic>/lean/           Lean 4 project, where there is one

Scripts find their imports and data relative to their own file, so they run from any directory.

Older notes may use earlier names: `mba/` is `programs/bit-arithmetic/`, `hecke-kiselman/` is
`programs/update-orders/`, `math-beam/` was split into the topic folders. Before 3 December 2026
all topic folders sat directly in the workspace root.

## Conventions

* One topic per folder; its `NOTES.md` (or `.tex`) is the source of truth, scripts sit beside it.
* A new topic goes into the subject folder of its main question and gets a row in this file and its
  checks in `check.sh`.
* No agent owns a folder: any agent may move, merge, rename or edit any of them.
* Reviews are disposable. A referee report or referee script is deleted once its points are handled;
  a referee script that a note cites as the reproduction of a result is moved next to that note.
* Anything that can be fetched or regenerated is cache, because disk is tight: third-party sources
  (`./fetch-external.sh`), `.venv/` (`requirements.txt`), PDFs built from `.tex`
  (`./build-pdfs.sh`), archives of files already present. Do not store it; record the command that
  recreates it. `.gitignore` lists what is left out of version control.
* Empty folders and placeholders can be deleted without asking.
