# Call 01 · Panel decisions and prompt experiment

**Give R09, Knots With No Shadows, a short exploratory grant on geometric grounds.** R08 is the alternate. R03 is worth retaining as a question about which arithmetic obstructions survive copying. These are selections for a further look, with no claim of publication priority or requirement for an outside application. The [ten proposals](01-proposals.md) come first; the panel reports and checks below distinguish what the authors proposed from what reviewers discovered afterward.

## The open call

| Slot | What changed the decision |
|---|---|
| R09 · Knots with no shadows | Both blind readers ranked it first. A signed integer point set can cancel on every axis-parallel line while the straight segments joining cancelling partners carry a knot. A corrected construction embeds a grid knot in one connected cloud. The cost of completing a *specified* polygon to such a cloud is a reason to continue. |
| R08 · Forgetting in a circle | Both readers kept it. Four operations on six coordinates, each averaging a partition, return two independent contrasts rotated by 120 degrees and attenuated by 16. A twelve-coordinate example has a normalized angle of infinite order. The open attraction is the arithmetic of angles and losses attainable by exact forgetting on finite sets. Products of projections and the workspace's earlier rotating modes are close precedents. |
| R03 · Can a mean forget its brackets? | Both readers kept it. The four-leaf obstruction in the proposal survives *every* uniform doubling. A divisor argument separates the pure subtrees at any power of two. Which obstructions really do heal under copying remains an attractive question. |
| R10 · When the waits become the alphabet | A secondary lead. The full numeric return times reconstruct the partition; turning equal waits into the next generation's letters discards information. There is already a two-cycle on five positions up to both rotation and renaming. The largest observed period through nine positions is 14. Long periods by themselves would repeat an existing research pattern. |
| R01, R02, R04, R05, R06, R07 | Keep as proposals. The reviewers found quick consequences of the necklace product and the circle surgeries, and found the card-deletion experiment inviting. None earned a place ahead of the three above this time. |

For R09 the projections vanish **as signed counts**. Joining the two opposite signs on each occupied axis-line gives a spatial graph. Connectedness means that no smaller nonempty subset is itself balanced on all lines. A simple cycle in this particular straight-line embedding carries the knot. The first construction by reflection put four points on some lines; offsetting the reflected heights repairs it. One verified instance has 80 signed points and contains a trefoil. The positive direction is to measure an intrinsic completion cost: starting from a prescribed lifted grid polygon, how many extra marked points and how much geometric room are unavoidable to make all three projections cancel? For the specified lift of an order-$n$ grid, the current bounds are $8n$ to $16n$ total points. A more geometric question is whether a signed incidence pattern can force knotting in every allowed placement, even when the abstract graph admits a knotless embedding. The construction settles existence in one placement and leaves that rigidity question for a pilot. Grid diagrams and xyz graphs are established subjects. The follow-up distinguishes those ingredients from the completion problem.

[Knots and arithmetic brackets · construction, sources, and witnesses](pilots-01/knots_and_brackets.md) · [Projection loops and cyclic waits · audit and precedents](pilots-01/rotations_and_waits.md) · [Open panel A](pilots-01/open-panel-a.md) · [Open panel B](pilots-01/open-panel-b.md)

## What we actually varied

Ten independent Sol authors started without the chat history. No author was to browse, inspect the workspace or talk to another author. Five received one paragraph of local examples, five received no paragraph. They all used the same model and the same remaining prompt. They wrote to isolated draft filenames in a scratch directory after composing. This tests textual priming within the same environment. It does not compare two physical working directories, and the authors still share the same model training and platform instructions.

The first substantive brief was:

> Invent ONE short grant proposal for an unfamiliar mathematical tool. Begin with an object or operation; show it doing something on a concrete example. Give two different possible uses, its nearest familiar reduction, and a first experiment whose result could kill it. A proof is optional; distinguish conjecture from fact. Use 150–230 words and a title, written for a mathematically curious generalist. Choose the field freely.

The sole additional paragraph for the primed arm was:

> Recent workspace projects have studied metrics updated by the number of points that distinguish a pair, update orders in networks, exact mixing schedules in finite groups, equality of pairwise crystal overlaps, and reconstruction from critically limited observations.

The condition assignment was fixed before drafting. In Python, shuffle the sorted identifiers P01 through P10 with `random.Random('first-grant-call-preregister')`, mark every second entry starting at index zero as primed, then shuffle the same list again with the same generator for launch order. The neutral output identifier and mechanical save instruction were the remaining per-author differences.

Two fresh Sol readers saw the ten texts, in opposite orders, without the assignments or each other's scores. Each awarded an originality and a transfer score from 0 to 5. The prespecified composite weights both dimensions equally. The means below average proposals and panelists; they describe these ten drafts.

| First-pass condition | Slots | Originality | Transfer | Composite |
|---|---|---:|---:|---:|
| No primer | 02, 04, 06, 08, 09 | 1.20 | 2.20 | 1.70 |
| Workspace primer | 01, 03, 05, 07, 10 | 2.50 | 2.80 | 2.65 |

The most telling repetition was across two independent authors without the primer. P04 varies the travel budget and P08 varies the terminals. For fixed budget and terminals they measure the same second difference up to sign: remaining travel budget equals the budget minus the capped distance. An empty context still leaves authors with strong shared defaults.

After the funder widened the objective, we reopened the **same ten slots**, preserving the first drafts. Every author got the same revision instruction:

> The funder widened the brief. Revise or replace your submission for the SAME one proposal slot. We want convincingly unfamiliar mathematics, even if it never becomes useful. A subtle but enormously useful move, a very strange elegant object, or another persuasive kind of value can earn support. No applications, theorem, scorecard or empirical benchmark required. Imagine several incompatible directions privately and pick the one you would most regret leaving untried. Give a concrete seed the reader can play with and the strongest reason it might only be familiar mathematics in disguise. Admit uncertainties. 120–220 words, own title, accessible, no packet/role commentary.

Two **new** blind readers saw only the revised submissions, in opposite orders. They could select up to two ideas and one wild card on any persuasive kind of mathematical value. Both picked R09 (unprimed); their other selections were R08 (unprimed) and R03 (primed), in opposite orders. R05 and R10 independently revisited gap patterns in circular words, albeit with different dynamics. Several revised proposals still fell into familiar search patterns.

The two panels answered different questions, and every revised author had already had a first attempt. The change in what readers wanted to back is informative for this call; its cause is not isolated. Five drafts per arm give little basis for a recommendation about empty folders in general. For a cleaner next comparison, give fresh authors the broad brief on their **first** attempt, hold model, budget and panel instructions fixed, and randomize only exposure to the workspace primer. Keep the ability to choose something for elegance alone.

## What happened to the tools-only drafts

The strongest first-panel responses went to P01, P03 and P10. Subsequent checks cut back the original claims:

- P01. A leaf-bearing and a leafless graph can have exactly the same two boundary polynomials, even at identical numbers of vertices and edges. One specific factor does measure a precise parity correction by the usual Ising expansion.
- P03. The face-flip cost is a signed Ising energy barrier. Keeping only ten heavy edges can give arbitrarily bad estimates even with cheap endpoints. An exact small mesh does show that temporarily flipping extra faces can help.
- P10. Four labelings of the same objects can have zero independently optimized defect on every simple loop and still have no jointly consistent choice. Whole families reduce to graph coloring. A measurement-selection grant would need evidence beyond the proposed loop score.
- P05. On its seven-row pilot, the maximum overlap heights alone uniquely identified **2 of 3,570** symmetry classes. A reviewer’s revision retained all maximizing shifts as well and identified **3,099** classes. That uses additional observations. It is good reason to distinguish the augmented measurement from the submitted conjecture.

[Original ten drafts](01-first-pass.md) · [Blind first-panel scores and comments](01-first-panel.tsv) · [Boundary polynomials and overlap profiles](pilots-01/strip_and_ising.md) · [Triangle barriers and label alignment](pilots-01/barriers_and_loops.md)
