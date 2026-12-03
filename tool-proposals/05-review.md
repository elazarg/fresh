# Call 05 · Should the author make the first idea harder?

Two independent authors submitted the same mathematical problem under the same title, *How Much Room Does a Carry Need?* They gave two notations for tokens of value \(2^a3^b\), the same two reversible moves, the same bound on temporary storage, and the same example of representing six. One author received the open prompt and one the harder-version instruction. Both received the word *carry*. The first refers to carry-stable endpoints and the second to sets with at most one chip per site. These are equivalent: any repeated token already permits a binary carry. The available author transcripts for these two show a draft write and no file-reading or search command. [Ten original pitches](05-proposals.md) · [Blind votes and reasons](05-panel.tsv)

## What the readers chose

| Seed | Open prompt, ranks A and B | Harder-version prompt, ranks A and B | Both preferred |
|---|---|---|---|
| shadow price | V10 · Returning to an optimum (7, 2) | V01 · Closing a loop of constraints (9, 10) | Open |
| hollow | V03 · Protected integer midpoints (2, 5) | V07 · A vacancy that stays put (10, 9) | Open |
| twist | V04 · Twisted parenthesizations (3, 6) | V08 · Signs on a particle ring (6, 8) | Open |
| aftertaste | V09 · Averaging and reversal (4, 7) | V05 · Random graph elimination (1, 4) | Harder version |
| carry | V02 · Tokens and carries (5, 1) | V06 · Chips and carries (8, 3) | Open, for two presentations of the same problem |

Each reader preferred the open brief on four of five words, or three of four after setting the carry pair aside. Mean ranks were 4.2 for open and 6.8 for the additional instruction. Reader B initially transposed the IDs on the carry and midpoint rows. We asked both readers to check their own reasons against the drafts while preserving their judgments and blindness. B corrected the IDs on ranks 1 and 5. The rank order of the reasons stayed the same. Reader A's reason for ranking V02 ahead of V06 partly relied on a distinction between the endpoint conditions that does not exist.

Several pitches also converged across calls. V05 recovered the exact four-vertex witness from J04, including the pendant edge, and went on to ask for the distribution of outcomes under a random order. V09 independently returned to averaging around a closed sequence of partitions, the subject of R08. V10 reused the idea of unique optimal matchings around a loop from Q01, this time on sets of matroid bases. These are similarities in the submitted mathematics; the authors had no workspace primer. [Earlier graph witness](04-proposals.md#j04) · [Earlier averaging pitch](01-proposals.md#r08) · [Earlier matching pitch](03-proposals.md#q01)

## What happened to the proposals

- **V02 and V06, carrying.** The storage barrier is unbounded even for two representations with no repeated token. Start with widely spaced powers of three. Under a fixed allowance of spare tokens, the pieces descended from different starting tokens can never get small enough to meet. Yet the same total has a representation using fewer tokens than the number of starting families. Finiteness for positive solutions of an S-unit equation supplies the separation. The proof gives no numerical spacing for a prescribed allowance. [Proof and examples](pilots-05/pilot-carry.md)
- **V05, random graph elimination.** When the vertices to be eliminated form disjoint paths, an interval recursion gives the exact probability of a final edge in cubic time measured in integer arithmetic operations. Two small gluings show why recording the final edge on a shared boundary loses information. [Recursion and obstruction](pilots-05/pilot-ash.md) · [Permutation cross-check](pilots-05/ash_check.py)
- **V10, returning to an optimum.** The proposed permutation is always the identity for the stated matroid availability moves. This still holds if the optimum value changes. A unique cheapest matching can then change the optimal bases only by the same exchange in every basis. [Proof and scope](pilots-05/pilot-matroid.md)
- **V03, protected midpoints.** Two sufficiently separated copies of the same seed evolve independently if one copy is translated by an odd integer. Swapping the two source labels pairs up every possible cross-copy birth. Three seeds produce a protected gap of seven with occupied runs of lengths seven and eight on either side. Whether boundedly many seeds can do this at arbitrary lengths stays open. [Construction and finite example](pilots-05/pilot-midpoint.md) · [Reproduction](pilots-05/midpoint_check.py)

The carry question is the strongest new lead from this call. The midpoint dynamics retain a concrete open problem. The matroid result explains the panel's attractive example by identifying precisely which availability move it cannot realize.

## Experimental design and interpretation

The common brief was:

> Write one grant pitch for a mathematical idea worth exploring because it seems genuinely unfamiliar. It may earn interest through elegance, power, or some other quality. Your loose seed is '[seed]'; interpret it freely. Give the reader a definition or move, something to try by hand, and the most serious familiar explanation. Do not describe your brainstorming method. 130–200 words and a title.

One author per word received this extra sentence immediately after the seed:

> Privately make your first mathematical idea harder in a way that could change what is interesting about it, then pitch whichever version deserves a week.

Ten fresh Sol authors worked independently without browsing or inspecting the workspace, under the same save instructions. Assignment and outcome were fixed before dispatch. Shuffle V01 through V10 with Python's `random.Random('fifth-grant-harder')` and assign consecutive pairs to shadow price, hollow, twist, aftertaste, carry. In each pair the first ID is open. Shuffle again for launch order. Two new blind Sol readers ranked the texts in ascending and descending ID order respectively. Their task was to decide which direction warranted a week. The primary outcome was their preference within each word, followed by a separate mathematical audit of their first choices and discretionary additional pilots.

Across the four calls using this paired design, both readers preferred the open pitch on 13 of 20 seeds, both preferred the extra instruction on five, and they split on two. Each call tried a different instruction and used different seeds. The repeated carry idea illustrates a limit of the tally: ranked prose can give an apparent winner even when the mathematical direction is identical. The folding project, one of the most productive leads after extended work, came from an extra instruction. I would keep the open invitation as the baseline and judge proposed prompt changes on the distinct directions that survive mathematical follow-up as well as the initial rankings. [Calls 02](02-review.md), [03](03-review.md), and [04](04-review.md)
