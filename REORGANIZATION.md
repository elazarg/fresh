# Reorganization: survey, cleanup done, plan (3 December 2026)

A planning note, to be deleted once the reorganization is done. The rules it follows are in
`README.md` under "Conventions":

* no agent owns a folder;
* reviews are disposable;
* anything fetchable or regenerable is cache;
* empty things can go.

## 1. Done on 3 December (cleanup only, no regrouping yet)

| what | detail |
|---|---|
| Deleted reviews | The five `REVIEW.md` files, all of `codex-review-scripts/` (5 reports, about 55 referee scripts), and the three review zips in `complexity/algorithm-first/`. |
| Kept nine cited scripts, now beside their notes | `programs/bit-arithmetic/structure/mba_digit_certificate.py`, `observation/hard-core-separators/rarity_independent_check.py`, `time/counting-distances/design_landmarks.py`, `sources/tool-proposals/pilots-01/xyz_optimal_orders.py`, `complexity/algorithm-first/swap/census/` (five files), `complexity/algorithm-first/swap/reversible_search.py`, `complexity/algorithm-first/normalization/{slow_examples,norm_common}.py`, `observation/invisible-flips/group_silent_check.py`, `algebra/graph-masked-minors/rank_r_paired_minors_numeric.py`. Every link and command that named them was rewritten, and each runs from its new place. |
| Deleted empty items | The empty Overleaf clone `6b089e2b…/` (same remote as `geometry-physics/crystalline/`), the empty `.claude/`, and three stray `__pycache__/` folders. |
| Deleted cache: clones | The 11 third-party clones (about 130 MB). `./fetch-external.sh` recreates them at their pinned commits; this was tested, and all 11 trees came back identical. |
| Deleted cache: archives | Five source/evidence zips whose every member is a file already present beside them. |
| Deleted cache: generated SMT files | `programs/bit-arithmetic/upstream/benchmarks{,_merged}/`. Both regenerate byte for byte; the commands are in `MASKING.md` §7. |
| Kept, not cache after all | `programs/update-orders/tangible/cfgs/` (6 MB of clang dumps). Today's clang prints `off_t` for `long` in three zlib dumps, and that moves some table counts by 2 to 4. Noted in `programs/update-orders/TANGIBLE.md` §8. |
| Kept, not cache after all | `programs/bit-arithmetic/external/masking/` (4.7 MB of papers). There is no reliable fetch command. |
| Fixed | `requirements.txt` now pins `bitwuzla` and `cvc5`, which `.venv` had but the file lacked. |
| Fixed | `README.md`: conventions, the deleted rows, a row for the six folders that were missing, and the owner column renamed "written by". |

Size: 547 MB → 420 MB. 354 MB of what remains is `.venv/`, which is cache as well but in use.

## 2. What is still disorganized

* **No version control.** `fresh/` is not a git repository.
* **Root.** 79 folders side by side, plus 18 loose files (8 of them MSC draw notes). 45 folders hold four files or fewer.
* **Three maps that overlap and are grouped by history, not subject.**
  * `README.md` groups by MSC draw.
  * `INDEX.md` groups by wave; its header is dated 25 November, and it has a frozen Codex section.
  * `RESEARCH.md` is a 71 KB digest that misses 13 folders.
* **Three folders still carry a `mktemp` suffix**: `complexity/comparison-profiles/`,
  `complexity/structural-complexity/` and `complexity/what-crosses-the-cut/`, all mode 700.
* **Inside folders, three different shapes.**
  * Some use `lib/ tests/ experiments/`.
  * Some are flat: `programs/compositional-ties/`, `programs/parsimony-algebra/`, `programs/test-set-principles/`,
    `programs/splitting-grammars/`.
  * Some are paper-shaped (`.tex`/`.pdf` with checkers).
  * 33 folders have no `NOTES.md` or `README.md`.
* **Two runners, one partial each.**
  * `check.sh` covers only the folders Claude started.
  * Codex's 68 reproduction commands sit in `RESEARCH.md`, mixing `python3` (20) and
    `.venv/bin/python` (48).
* **One question split across folders**:
  * `programs/update-orders/` and `programs/update-orders/weights/`;
  * `programs/update-orders/multitubes/` and `programs/multitubes-algorithms/`;
  * `complexity/complexity-generators/`, `complexity/galactic-hints/` and six complexity drafts.

## 3. Proposed layout: a few subject folders, each holding its topic folders whole

With no owners, there is no reason to split by agent. Topic folders stay intact, so their internal
paths keep working, and move one level down into a subject folder.

    fresh/
      README.md          one table per subject folder; setup; conventions
      check.sh           every check, from both former runners
      requirements.txt   fetch-external.sh
      sources/           sources/ideas-2.md, sources/msc2020.pdf, msc-draws/ (the eight draw files)
      programs/          equality and ordering of program steps, test sets, parsimony, grammars
      complexity/        what costs are made of; algorithms read outside their assumptions; scheduling
      observation/       what measurements reveal about hidden processes; sensors, probes, verification
      time/              clocks, returns, reversal, near-conserved quantities, self-measuring distance
      numbers/           numerals, semigroups, p-adics, function fields, lattices
      geometry-physics/  point sets, PDE signs, frames, collisions, oscillators, equilibria, folding

Draft placement. Folders marked `?` need their notes read before they are placed.

| subject | folders |
|---|---|
| `programs/` | bit-arithmetic, test-set-principles, update-orders + update-order-weights (one folder), multitubes-algorithms, compositional-ties, parsimony-algebra, splitting-grammars, cofixed-points, tool-proposals ? |
| `complexity/` | complexity-generators, galactic-hints, the six complexity drafts (suffixes dropped), algorithm-first, queueing-scheduling, independent-set-search, auction-relaxation-gaps |
| `observation/` | cyclic-, adic- and markov-observers, causal-diamond-observers, ring-probes, projection-shadows, rounded-sensor-networks, invisible-flips, hard-core-separators, masked-nonequilibrium, static-current-probes, drifting-spring-probes, action-response, energy-exchange-tomography, tilt-current-audit, binary-verification, noisy-proofreading, reusable-seeds, action-macros |
| `time/` | cyclic-time-reversal, echo-spectra, simultaneous-returns, phase-unwrapping, clock-interleavings, stopping-clocks, quitting-game-bounds, counting-distances, near-symmetry |
| `numbers/` | looped-numerals, greedy, apery-thresholds, p-adic-jets, p-adic-prefix-probes, scalar-artin-schreier, lattice-root-rigidity, arithmetic-spare-slots, ordered-cube-zero, cubic-coincidence-tripods ?, nested-gauss-cantor ? |
| `geometry-physics/` | crystalline, polyharmonic-sign-time, sine-euler-threshold, finite-heisenberg-mixing, orthogonal-frame-fields, hopf-hopping-constraints, collision-catalysts, collision-averaging, dyadic-erasure, periodic-oscillator-blocks, square-circulations, mobile-equilibria, matched-moment-equilibria, planar-laminate-depth, folding-cost, graph-masked-minors ?, hamming-composition ?, subgroup-filters ? |

**Cost of the move.** About 305 commands are written relative to the root
(`.venv/bin/python <folder>/…`, mostly in `RESEARCH.md`, `check.sh` and the notes). There are also
37 Markdown links between folders, 18 relative `.venv` paths, a few scripts that reach a sibling
folder, and the deck's folder→card map. All of these are mechanical: one script moves the folders
and rewrites every path, with the same fail-if-not-found approach used for the review folder
today.

## 4. Order of work

0. **Version control.** Run `git init` and leave cache untracked: `.venv/`, `**/.lake/`,
   `**/external/` (except `masking/`), `**/benchmarks/`, `__pycache__/`, and `geometry-physics/crystalline/.git`.
   Commit the present state.
1. **One runner.** Fold `RESEARCH.md`'s 68 commands into `check.sh` and run it. This gives the
   baseline for the move.
2. **The move.** Run the script from §3, then `check.sh`. Merge `programs/update-orders/weights/` into
   `programs/update-orders/` and drop the `mktemp` suffixes.
3. **Maps.** Rewrite the README as one table per subject. Fold `INDEX.md` into it, keep
   `RESEARCH.md` as the digest of results, and update the deck's `coverage.md`.
4. **Inside folders, as they are touched.** Give the flat folders the `lib/ tests/ experiments/`
   shape, and add `NOTES.md` where a folder lacks a front file.
