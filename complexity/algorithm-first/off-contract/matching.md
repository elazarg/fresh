# Serial deferred acceptance with cyclic receiver comparisons

Take two sets of equal size n. Each proposer has a strict complete ranking of the receivers. Each receiver has a tournament on the proposers: for any two, exactly one beats the other, and cycles are allowed. A free proposer visits the next receiver on their list. An empty receiver holds the visitor; an occupied receiver compares just the visitor and its current holder and keeps the winner. A schedule may choose any free proposer. A blocking pair consists of a proposer who prefers a receiver to their final assignment and a receiver whose comparison favors that proposer over its final holder.

Every run ends in a perfect matching. A receiver that has received a proposal remains occupied. A free proposer who had exhausted all n receivers would therefore find all n occupied by other proposers, which is impossible. Each proposer visits each receiver at most once.

## The exact worst-case number of blocking pairs

For every n ≥ 2, the largest number of blocking pairs in an output is **(n−1)(n−2)**. One market attains this value under **every** proposal schedule. For example, 12 of the 25 possible proposer–receiver pairs can block the unique algorithmic output at n=5.

**Upper bound.** Losing proposers to a receiver are exactly the proposers who prefer it to their final assignment. A receiver with k ≥ 2 visitors has at least one loser beaten by its final holder: the holder either replaced someone or held against a challenger. At most k−2 visitors therefore block. The last receiver to become occupied gets exactly one proposal, because all n proposers are matched at that instant. Each of the other n−1 receivers contributes at most n−2.

**Construction.** Use n−1 receivers in a line and leave one receiver for the end. Place distinct proposers at the n−1 receivers, with each ranking that receiver first, and start the extra proposer at the left. Sweep the line from left to right n−1 times. At each visit the incoming free proposer displaces the incumbent, who proceeds to the next receiver. After the rightmost one, continue from the left. After the final sweep the free proposer takes the remaining receiver.

These instructions define valid fixed preferences. A full sweep rotates the ordered sequence of holders and the free proposer by one position, so every receiver along the line sees every proposer exactly once. Give each proposer the list of these visited receivers in its visitation order, followed by the remaining receiver. If a receiver's intended visitors are h₀,…,hₙ₋₁, set each hᵢ to beat its immediate predecessor. Also make every h₀,…,hₙ₋₃ beat hₙ₋₁. These instructions never assign both orientations of the same pair. Fill all other comparisons arbitrarily.

During the first sweep the unscheduled first offers to distinct receivers can interleave with the moving challenger. At the first receiver only its original proposer and the extra proposer can initiate a rejection. Their comparison, in either arrival order, releases exactly the original proposer. Inductively the next receiver has precisely its own original proposer and the challenger available for its first duel. Other as-yet untouched receivers can only receive their designated first offer. No later challenger can bypass this duel. Thus the same sequence of rejections occurs under every schedule. By the end of the first sweep all initial offers have occurred and there is just one free proposer. The remaining sequence is forced. At each receiver on the line the final holder loses to exactly n−2 of the earlier visitors, all of whom prefer that receiver to their eventual assignment.

If exactly q receiver tournaments are cyclic and n ≥ 3, the sharp bound refines to **min(q,n−1)(n−2)**, still attained under every schedule. A transitive receiver cannot contribute a blocker because its final holder beats every earlier visitor. In the construction, keep the cyclic comparisons at the chosen busy receivers and linearly rank the visitors in reverse arrival order at the rest. All intended duels and all resulting schedules are preserved. If q=n, also give the last receiver an arbitrary cyclic tournament.

## Which proposers can block at one fixed receiver?

Fix all receiver tournaments, choose a receiver and a proposed final holder h, and allow the proposer rankings and schedule to vary. Let U consist of h and everyone h beats in this receiver's tournament. The exact possible sets B of blocking proposers at this receiver are given by two conditions:

1. Every member of B beats h.
2. Every member of B is reachable by a directed path from h using only vertices of U ∪ B, with each arc pointing from winner to loser.

**Necessity.** Direct each actual comparison from its winner to its loser. Every visitor except the final holder eventually loses once. Following successive winners back from a rejected proposer ends at h. Hence h reaches all visitors using only visitors. Those visitors who beat h are precisely B.

**Sufficiency.** In the tournament on U ∪ B, h can reach everyone. There is a directed Hamiltonian path starting at h: take a longest such path, and if a path vertex beats an outsider, insert the outsider after the *last* path vertex beating it. Otherwise every outsider beats every path vertex, contradicting reachability. Propose to the receiver in reverse path order. Each next visitor beats the incumbent, leaving h. Give everyone in U ∪ B this receiver as first choice; give each other proposer a distinct other first choice, and each losing visitor a distinct other fallback, all of these other destinations disjoint. Exactly n−1 such destinations suffice. Thus the construction works whatever the other receivers' tournaments are.

In particular the maximum size at holder h is its indegree **inside its own strongly connected component**. A blocker reaches h directly, and h must reach the blocker. Conversely all the in-neighbors of h within its component can be taken together by the criterion. Consequently all proposer rankings and all schedules yield a stable matching exactly when every receiver tournament is transitive. A directed triangle at one receiver already admits a market with a blocker. For the full feasible family of sets B, contracting U to a root gives a directed point-search antimatroid on the reachable threats. Feasible sets are closed under union and every nonempty feasible set can lose a leaf of a search tree and stay feasible. The directed search abstraction is established. [Point-search antimatroids](https://doi.org/10.1016/S0166-218X%2802%2900581-4)

## Fixed preferences can force every schedule to miss a unique stable matching

Use proposers 0,1,2,3 and receivers A,B,C,D. At A, proposer 3 beats everyone, with 0 beating 1, 1 beating 2 and 2 beating 0. At B, C and D the common priority is 0,1,2,3 from highest to lowest.

| Proposer | Ranking |
|---|---|
| 0 | A B C D |
| 1 | B A C D |
| 2 | A C D B |
| 3 | D A C B |

Every schedule produces (B,A,C,D), writing a receiver for each proposer in numerical order. At A, 2 defeats 0; then 0 displaces 1 from B; then 1 displaces 2 from A; 2 takes C. Interleaving the initial offers leaves these comparisons unchanged. The pair (0,A) blocks.

The unique stable matching is (B,C,D,A). To see uniqueness, A cannot hold 0 because 2 wants A, or 1 because 0 wants A. If A held 2, avoiding the block by 1 would require 1 at B. Then 0 would block at B. Thus A must hold 3, and the common priority at the other receivers forces 0 to B, 1 to C, and 2 to D. Direct comparison shows stability. Size four is minimal for an example of this kind in the balanced complete model. Exhaustion of the three-by-three cases is given below.

A classical first-rejection argument survives intact. Fix any stable matching M. If some M-pair is the first such pair rejected, its receiver favored another proposer q in a direct comparison. Stability of M implies q prefers M(q) to this receiver. Consequently q had already been rejected by M(q), a contradiction. Every proposer therefore weakly prefers their assignment in **every** run to their partner in **every** stable matching. This explains how the algorithmic and stable outputs in the example can differ. Farczadi, Georgiou and Könemann apply the first-rejection argument in the same preference model to a modified proposal algorithm. They give a polynomial decision and construction method for asymmetric receiver relations, which include tournaments. [Gale and Shapley](https://doi.org/10.1080/00029890.1962.11989827) · [Farczadi, Georgiou and Könemann, Section 3.2](https://arxiv.org/abs/1407.1853) · [Cseh and Juhos on pairwise preferences](https://hpi.de/friedrich/docs/publications/2019/STACS_a.pdf)

**Which schedules attain a particular matching with fixed lists?** For a perfect target M the events are forced as a set: each proposer must visit exactly their preference prefix ending with M(p). Order the visits separately at every receiver and run that receiver's comparisons on this proposed local agenda. Require its winner to be its target holder. For every earlier losing visitor label its defeat event, either its own arrival or the later arrival that displaced it. Form a directed graph on all the visits. Put arrows between consecutive visits in each receiver agenda, and from the defeat event of a proposal to the proposer's next visit on their prefix. The target can occur exactly if some choice of local agendas passes the winner tests and gives an acyclic graph. Every real schedule orders the arrows forward. Conversely any topological ordering of these events performs each visit only once the proposer is free and preserves every intended local contest. The resulting output is M. This is a finite certificate; the search over local agendas can be large.

## Evidence and scope

The checker enumerates all 1,024 five-vertex tournaments, all nonempty visiting subsets in every serial order, and every possible blocking subset. It also explores all schedules of the extremal family through n=8. For three-by-three markets, fix the first proposer's ranking by receiver relabeling. Of the 18,432 remaining preference profiles, 17,488 admit a stable matching, and on each such profile the algorithm has a single stable output. Among the other 944, the output varies by schedule in 512 and is unique in 432. Every possible output and all six candidate matchings were evaluated. For 60 additional seeded three-by-three markets, an independent search over local agendas reproduced the execution search for all six targets. The four-by-four example uses only one cyclic receiver.

The surrounding stable-matching, tournament and antimatroid models have direct antecedents. A targeted search did not locate the exact worst-case blocker count, the attainable blocker-set characterization, or the schedule-independent four-by-four witness for this literal hold-one procedure. Priority is open. Run `python3 -B complexity/algorithm-first/off-contract/check_matching.py`. [Exact checker](check_matching.py)
