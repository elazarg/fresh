# Call 01 · First drafts under the tools-only brief

Ten independent first drafts. For the reopened call, see the [ten current proposals](01-proposals.md). Each proposal is preserved as submitted apart from its heading level and anonymous identifier. Conjectures and possible applications belong to the authors. [Panel, prompt experiment and pilot decisions](01-review.md)

## P01 · Factor peeling for boundary counts

Pin two vertices of a graph to chosen binary labels. Sum over the labels of the other vertices, giving each labeling weight (z^d), where (d) counts edges whose ends disagree. Now divide the resulting boundary polynomials by their greatest common divisor. Keep the divisor alongside the reduced polynomials.

For a two-edge path pinned at its ends, equal labels give (1+z^2) and unequal labels give (2z). Attach a leaf at the middle vertex. Each old labeling now has two extensions, one with the same disagreement count and one with an extra disagreement. Both polynomials acquire (1+z). Peeling it off recovers the path’s response.

One use is to search for smaller interchangeable modules. Modules with proportional boundary responses give the same relative weights to exterior labelings when spliced into a larger graph. A second use is to flag hidden appendages from boundary measurements. The conjecture is that some factors retain diagnostic value even when the observed network may contain loops.

The familiar reduction is an Ising partition function with fixed boundary spins, viewed up to a common scalar. To test the diagnostic claim, enumerate small graphs with two marked vertices and match leaf-bearing graphs to leafless graphs with the same number of edges and the same reduced response. If those controls reproduce the same divisors across the sample, drop the diagnostic application.

## P02 · Where the Order of Decisions Matters

Take a rule that declares a string of bits acceptable. Assign each bit either to a planner who wants the rule to pass or to an adversary who wants it to fail. Write down an order for setting the bits. Each player sees the earlier choices. Now swap two neighboring moves and mark the swap if it changes who can force a win. Repeat across all orders to get a map of consequential swaps.

For the rule “the bits must match,” let the planner choose one bit and the adversary the other. If the planner moves first, the adversary can choose the opposite value. If the adversary moves first, the planner can copy it. The sole swap is marked.

One use would be to identify where a scheduling system needs information before committing resources. Another would be to challenge puzzles with alternating moves, looking for pairs whose apparent dependence disappears once other moves are reordered. The nearest familiar reduction is a quantified Boolean formula. Each order gives one such formula, with existential moves for the planner and universal moves for the adversary.

I conjecture that sampling a few orders can reliably rank which pairs matter across unseen orders. First, enumerate all orders for small rules and compare the sample-based ranking with a baseline that simply counts how often the bits occur together. If sampling cannot beat that baseline, drop the proposal.

## P03 · The cost of changing a route one triangle at a time

Take two routes with the same endpoints on a triangulation. Treat each route as a set of edges. Toggle the three edges of a triangle, removing edges already present and adding the others. Record the minimum peak total weight along any sequence connecting the routes. Intermediate edge sets may contain loops.

For a square ABCD cut along BD, give each outer edge weight 1 and the diagonal weight 5. The routes ABC and ADC each weigh 2. Flipping either triangle first introduces BD and leaves two outer edges, giving weight 7. Flipping the other triangle reaches the destination, so the minimum peak is exactly 7.

This tool could measure the spare capacity needed to reroute a cable through local changes. It could also estimate energy barriers between domain walls in a lattice model with weighted edges. Its nearest familiar reduction is relative homology over the two-element field. With the weight cap removed, two routes can be joined precisely when their difference is the boundary of a collection of triangles.

We conjecture that a small number of heavy edges often explains the peak on irregular meshes. First, enumerate all moves on small weighted grids and test whether keeping only the ten heaviest edge weights predicts the peak. Large errors across most instances would kill that proposed shortcut.

## P04 · The Detour Spectrum

Take a network with two marked terminals. Fix a travel budget and call the unused part of that budget the *slack*, with zero slack when the trip is impossible or too expensive. For each pair of edges, measure slack with both present, each absent in turn, and both absent. Add the first and last readings and subtract the middle two. Repeat across budgets. The resulting curve is the pair’s detour spectrum.

Suppose the terminals are joined by two edge-disjoint routes of lengths two and five. Choose one edge from each route. At budget four the four readings are 2, 0, 2, 0, giving a spectrum value of zero. At budget seven they are 5, 2, 5, 0, giving −2. The longer route becomes a usable backup only when the budget reaches five.

The nearest familiar reduction is the second difference of a network reliability indicator. Slack is the integral of the indicator for arriving within budget, so the spectrum accumulates those reliability interactions over arrival thresholds.

The conjecture is that these curves help locate pairs of road closures that overwhelm backups at realistic journey times. A separate use would be to identify redundant wiring paths with distinct delay tolerances. First, on held-out synthetic road networks, test whether rankings built from sampled budgets beat single-threshold reliability rankings at finding disruptive closure pairs under unseen budgets. A tie kills the proposal.

## P05 · How Much of a Strip Can Follow Itself?

Take a strip drawn as a stack of horizontal intervals. Lift a copy by one row, slide it sideways, and record the greatest total overlap. Repeat for every vertical offset to get a profile of how well the strip follows itself. A uniform shear leaves the profile unchanged, since it adds the same sideways displacement to every pair of rows at a given offset.

Consider three unit intervals whose centers are 0, 0, and 1. At a one-row offset, the first pair aligns with no slide and the second needs a slide of 1. The best total overlap is 1. For centers 0, 1, and 2, a single slide aligns both pairs, giving overlap 2. The two strips have identical row lengths.

One use would be to detect bends in scanned fibers even when the scanner introduces a uniform shear. Another would be to test whether overlap measurements at a few offsets can identify a strip when its individual rows are unavailable. This is autocorrelation maximized over horizontal shifts at each vertical offset.

My conjecture is that the full profile identifies most short unit-width strips with integer centers up to shear, translation, and reflection. Enumerate seven-row strips with centers in {0, 1, 2, 3}. If most inequivalent strips share a profile, drop the reconstruction aim.

## P06 · The Cost of Closing a Loop

Put a set of admissible choices at each stop on a loop. Pick one choice per stop, charge one unit whenever it changes between neighboring stops, and include the edge back to the start. The minimum total charge is the loop’s switch cost.

Take three stops with choices {red, blue}, {blue, green}, and {green, red}. Each neighboring pair can agree, but the agreements demand different choices at each stop. Choosing blue, blue, green costs two. Zero would require a color common to all three sets, and one switch cannot close a loop, so two is optimal.

For changing transit schedules, the cost could flag neighborhoods where no single accessible route works through a daily cycle. In geometric reconstruction, choices could be candidate matches between images, with switching charged when a match changes the identity assigned to an object. Loops with high costs could then guide which images to inspect.

The computation reduces to shortest paths in a layered graph. Fix a starting choice, duplicate its layer at the end, and require the path to return to that choice. The conjecture is that costs measured on short, overlapping loops can locate a corrupted match. First, plant single corrupted matches in image grids with known identities. If loop costs localize them no better than counting pairwise disagreements, drop the method.

## P07 · The Median Order Fingerprint

Take any three rows and three columns of a binary table. Take the median across each row, then the median of those three answers. Repeat in the opposite order. Record +1 if rows first gives the larger answer, −1 if columns first does, and 0 if they agree. Keep the two nonzero rates separately across all sampled submatrices. Their difference can vanish even when order often matters.

For example, take the rows `110`, `101`, and `000`. The row medians are 1, 1, 0, giving 1. The column medians are 1, 0, 0, giving 0. If the rows are voters and the columns are clauses, most voters individually support most clauses, yet most clauses lack majority support.

The fingerprint could audit how often a committee’s aggregation rule changes the result on small groups of voters and clauses. In a species-by-site table, it could test whether species and sites play different roles in the clustering of occurrences. Its nearest familiar reduction is a count of small bipartite graph motifs, grouped by their majority outcomes.

I conjecture that the fingerprint can detect asymmetric clustering after controlling for every row and column total. First, plant such clusters in synthetic tables and compare the fingerprint with tables randomized at fixed margins. If its detection rate stays near chance across cluster strengths and table sizes, drop it.

## P08 · A Map of Detour Interactions

Delete two edges of a graph, one at a time and then together. For each pair of vertices, record the extra distance caused by the joint deletion beyond the sum of the individual increases. Cap distances at a fixed penalty so a disconnection has a finite cost. Keep the resulting list of signed numbers as the edge pair’s signature.

Take a square A–B–C–D–A, with unit edges and a penalty of 4. For trips from A to B, deleting AB increases the distance from 1 to 3. Deleting CD alone leaves it at 1. Deleting both disconnects A from B, so the signature entry is (4 − 1) − (3 − 1) = 1. The interaction comes from CD’s role in the detour.

A transit planner could use these signatures to find closures that jointly isolate the same neighborhoods. In an anonymous network, a researcher could compare signatures after sorting their entries to look for repeated backup structures without matching vertex names.

The nearest familiar reduction is a mixed finite difference of shortest-path distance under edge deletion. I conjecture that sorted signatures distinguish common backup structures even when degree and single-deletion distance profiles agree. First, exhaustively compare small graphs with planted rings or parallel detours. Frequent collisions between those two families under those controls would kill the identification idea.

## P09 · When a Loop Swaps the Answers

Place a set of equally good solutions at each setting of an experiment. Between adjacent settings with the same number of solutions, pair them to minimize their total distance. Follow these pairings around a loop and record the resulting permutation, using only pairings whose minimum is unique.

Take three sets of binary strings, A = {000, 111}, B = {100, 011}, and C = {110, 001}. Measure distance by the number of bits that differ. On each leg of A → B → C → A, each string has exactly one partner at distance one. Starting at 000 gives 000 → 100 → 110 → 111. The loop swaps the two answers even though every step has the same small cost.

The familiar reduction is a sequence of minimum-cost assignments. The proposed tool uses the resulting permutations to locate loops where an optimizer that tracks its previous answer may switch branches, or to find inconsistencies when matching unlabeled landmarks across overlapping scans.

The conjecture is that short swapping loops predict long-run label errors in noisy scans better than the costs of the individual pairings. A first experiment would generate overlapping synthetic scans with known landmark identities and compare predictors on held-out scans. If the loop permutations add no predictive value at matched noise levels, drop the scan application.

## P10 · The cost of going around a loop

Take several ways of labeling the same objects, each using the same number of labels. Between two labelings, keep every bijection that maximizes the number of objects whose labels agree after renaming. Around a loop of labelings, compose these bijections. The loop’s defect is the fewest labels that move under the composition, allowing every optimal choice at each step.

Take the six binary triples other than 000 and 111. Label each triple three ways, by its first, second, or third bit. Any two bits disagree on four triples and agree on two, so swapping 0 and 1 is the unique best match for each pair. Three swaps around the loop give a swap. The defect is two, despite three individually optimal matches.

One use would be to flag incompatible coding schemes across annotation teams. Another would be to choose measurement locations in a reconstruction problem by targeting loops where an extra observation could distinguish tied matches. With two labels and no ties, the defect reduces to checking the sign of a cycle in a signed graph.

I conjecture that loop defects help select measurements. First, hide entries in simulated labeling tables and compare defect-guided sampling with sampling the pairs that have the most ties. If both recover equally well at the same budget, drop the loop rule.
