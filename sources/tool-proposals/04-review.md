# Call 04 · Does erasing a distinction help?

Ten authors received five seed words in pairs. An open invitation and an instruction to erase a familiar distinction produced ten different directions. Both blind readers preferred the open invitation on four of the five words. They split on which proposal to fund first. One chose a problem about the first and last trees traced by a tour, the other a problem about stitches covering the gaps of a circle. [Original submissions](04-proposals.md) · [All ranks and reasons](04-panel.tsv)

## Results before checking the mathematics

| Seed | Open prompt, ranks A and B | Erase a distinction, ranks A and B | Both preferred |
|---|---|---|---|
| hinge | J06 · Integer height reflections (3, 2) | J02 · Hinge between cliques (8, 10) | Open |
| ash | J03 · Shortest paths after deletions (9, 9) | J04 · Elimination by local complement (7, 6) | Erase |
| return | J07 · Two trees of a tour (1, 3) | J09 · Register exchange (5, 5) | Open |
| seam | J08 · Clean gaps on a circle (2, 1) | J01 · Distances named by points (10, 8) | Open |
| latitude | J10 · Ranking harmonic heights (4, 4) | J05 · Survivors of tournament brackets (6, 7) | Open |

Each reader's mean ranks were 3.8 for the open brief and 7.2 for the extra instruction. They saw the same drafts, used the same model, and ranked them before anyone looked for proofs or precedents. The experiment has five matched pairs, one author per condition per word. Their agreement gives no estimate of how regularly a different author would do better with the same instruction.

## What survived follow-up

**J08 · Circle stitches.** Give the equally spaced vertices of a circle equally many plus and minus signs. A stitch pairs all vertices to opposite signs without crossings. Each pair marks the shorter arc between its ends; a diametrical pair marks both arcs. We want every gap to be unmarked in at least one stitch. Sum the signs as you walk around the circle and record the running height at each gap. On a circle of \(2n\) vertices, check the cyclic spacings between successive occurrences of each height. If any exceeds \(n\), some gaps can never be covered. Otherwise the minimum number of stitches is exactly the number of distinct heights. Indeed a stitch with a clean gap can clean gaps of just one height, and a stack matching within the successive excursions from that height cleans all of them at once. Walking up \(k\) steps and down \(k\) steps twice gives an example needing exactly \(k+1\) stitches. This settles the proposal's boundedness question and gives a linear-time count. [Proof and prior work on bichromatic matchings](pilots-04/pilot-seam.md) · [Independent matching and cover enumeration](pilots-04/seam_check.py)

**J07 · The two trees of a tour.** Replace each edge of a rooted graph by its two directions and take an Euler tour from the root. Record the edges by which the tour first enters, and last leaves, each nonroot vertex. The BEST theorem counts each tree separately. Prescribing both trees on the same tour introduces an extra constraint. Even on a triangle, their local ordering requirements can be acyclic and still be impossible to realize in one continuous tour. The pilot gives an exact exponential recurrence for the joint count, a formula on cycles, and a factorization at bridges. On the four-vertex complete graph, 150 of 256 ordered pairs of spanning trees occur. A structural criterion for general graphs remains worth looking for. [Joint counts, obstructions, and precedents](pilots-04/pilot-tour.md) · [Direct tour enumeration](pilots-04/tour_check.py)

**J06 · Integral hinges.** On a star, reflect a height across the mean height of its neighbors, permitting the move when the result is integral. For an odd prime number of leaves, every integral endpoint reachable by a real reflection word is also reachable while keeping every intermediate height integral. Four labeled leaves already behave differently. The integral points in each odd-sum orbit of the real reflection group fall into exactly four components under legal moves. The sum here is of the four leaf heights relative to the center. The real group in this case is the classical \(D_4\) reflection group. The integral-path distinction is the feature that survived review. [Proof and primary references](pilots-04/pilot-hinge.md) · [Orbit checker](pilots-04/hinge_check.py)

**J04 · Elimination by local complement.** Toggle all edges between neighbors of a chosen vertex, then remove it. How many extra vertices must a single connected graph have for their removal order alone to produce *every* labeled graph on \(k\) designated survivors? With \(k\ge2\), the minimum lies between \(\binom{k}{2}+1\) and \(2\binom{k}{2}\). A burn order determines initial binary diagonal entries making elimination possible at every successive pivot. These entries bound the number of outcomes from above. A two-vertex gadget per survivor pair achieves the constructive bound. This settles quadratic growth and locates the problem near the known pressing game and vertex-minor constructions. [Elimination proof and related work](pilots-04/pilot-ash.md) · [Gadget and host checks](pilots-04/ash_check.py)

These four pilots had independent mathematical reviews. The other six received the two blind readings. I would retain J08 as a completed result and J07 as a research question. In J07 the familiar one-tree theorem leaves the joint support unexplained. The six-mark folding example developed from the previous call remains the higher priority for sustained work. [Folding certificates](../../geometry-physics/folding-cost/first-fold-examples.md)

## Experimental design

All ten authors were fresh Sol instances without conversation history. They were asked to work without browsing, reading workspace files, or contacting other authors. The common substantive text was:

> Write one grant pitch for a mathematical idea worth exploring because it seems genuinely unfamiliar. It may earn interest through elegance, power, or some other quality. Your loose seed is '[seed]'; interpret it freely. Give the reader a definition or move, something to try by hand, and the most serious familiar explanation. Do not describe your brainstorming method. 130–200 words and a title.

For one author in each pair we inserted this sentence after the seed instruction:

> Start from a distinction that mathematics usually makes, and invent a setting where removing it changes what the seed can mean.

Before dispatch, ten sorted IDs J01 through J10 were shuffled with Python's `random.Random('grant-four-distinction')`. Consecutive pairs went to hinge, ash, return, seam, latitude. The first of each pair received the open brief. A second shuffle with the same generator set launch order. Two fresh reviewers saw only the ten proposals, in ascending and descending ID order respectively, and ranked which warranted a week of investigation. We specified the within-pair comparison and the follow-up on first choices before dispatch. Further pilots were discretionary. Earlier experiments used different authors and seed words. [Second-example experiment](03-review.md) · [Philosophical-premise experiment](02-review.md)
