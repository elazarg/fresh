# Tenth draw from MSC2020

On 9 December 2026 an operating-system random seed gave three groups of four subjects before the problems were chosen. The table records every selection in order and abbreviates the labels in the [classification](../msc2020.pdf).

| Group | First | Second | Third | Fourth |
|---|---|---|---|---|
| 1 | 90B05 · inventories, storage and reservoirs | 31C12 · potential theory on manifolds and other spaces | 39A36 · integrable difference and lattice equations | 80M35 · asymptotic analysis of thermodynamics and heat transfer |
| 2 | 19A22 · Frobenius induction and Burnside rings | 39B82 · stability and extension of functional equations | 05C35 · extremal graph theory | 01A65 · development of contemporary mathematics |
| 3 | 46L08 · C*-modules | 53D35 · global symplectic and contact geometry | 97K50 · probability education | 01A55 · history of nineteenth-century mathematics |

## Results

1. **Storage and integrable dynamics.** Replay a schedule through a store at every integer capacity and count the accepted deposits. The differences of those counts encode the lengths of box–ball solitons. The lengths also specify all feasible histograms of stock held at a given capacity, through independent integer shifts. Two schedules with 100 deposits each pass the same tests at every capacity but hold cumulative stocks of 190 and 1,810 with unlimited space. [Histogram theorem and simultaneous extrema](../../time/storage-solitons/NOTES.md)
2. **Burnside rings and graph cuts.** A subgroup query counts the points fixed by every permutation in the subgroup. For each candidate secret plane, construct an action agreeing with one common reference on all subgroup queries except that plane. A weighted minimum cut gives the smallest possible reference for any specified family of planes. Over the binary field, the worked family of 37 planes requires exactly 2,432 points. [Extremal formula and certificate](../../algebra/hidden-subgroup-marks/NOTES.md)
3. **Symplectic geometry and probability.** Two equal-volume ellipsoids on a ring have sitewise congruent projections onto every proper set of sites. Their Gromov widths can have arbitrarily large ratio. On three sites a finite rational certificate already gives a factor above 600. Corresponding Gaussian energies have identical proper marginal distributions, but their full product moments differ. [Proof, finite certificate and extension to graphs](../../geometry-physics/cycle-ellipsoid-width/NOTES.md)

In parallel, the previous session's open question about unique fair settings led to a classification. Weighted cube spanning trees with cyclic labels realize exactly the finite sets of positive real cyclotomic numbers closed under positive conjugacy, as well as the entire positive axis. [Classification](../../observation/cube-tree-dice/fair-loci.md)

## Replay

Use the [ninth draw's Python script](msc_draw_nine.md#replay) from the workspace root with seed string `0a454c9444c82709d167f79b` and three iterations of the outer loop. The family sampling and leaf choices are identical procedures.
