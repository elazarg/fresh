# Call 06 · Starting somewhere else

Both blind readers chose the same two proposals. Their first choice was a matrix product whose trace difference is hidden by every possible deletion. Their second was a tournament in which deleting auxiliary players can produce every ranking of the survivors. Both authors had been asked to abandon their first obvious starting object. Among the five open-prompt authors, one independently submitted *How Much Room Does a Carry Need?* That makes three authors across two calls with the same title, moves, and bounded-storage question. [Original pitches](06-proposals.md) · [Individual votes](06-panel.tsv) · [Previous carry proposals](05-review.md)

## Paired rankings

| Seed | Open brief, ranks A and B | Change starting object, ranks A and B | Both preferred |
|---|---|---|---|
| Shadow price | N04 · Terminal cuts (3, 4) | N08 · Homometric pegs (7, 10) | Open |
| Hollow | N09 · Hamming balls (10, 6) | N10 · Matrix traces (1, 1) | Change |
| Twist | N02 · Reversible pair move (9, 9) | N06 · Tokens on a poset (4, 7) | Change |
| Aftertaste | N05 · Random greedy trees (6, 5) | N01 · Erasing a tournament (2, 2) | Change |
| Carry | N07 · Temporary storage (5, 3) | N03 · Matching leaves (8, 8) | Open |

The readers agreed on all five comparisons. The extra sentence won three. Reader A's mean ranks were 6.6 for open and 4.4 for changing the starting object. Reader B's were 5.4 and 5.6, respectively. The two highest-ranked projects and three paired wins make this instruction worth another trial on fresh words. Five pairs from one model support only a pilot comparison.

The carry repetition matters for interpreting the votes. N07 gives a different example and allows arbitrary endpoint multisets. Its uniform boundedness question is equivalent to the preceding sparse-endpoint version. Repeated binary carrying reaches a sparse representation without increasing storage. Connecting the sparse forms and reversing the second reduction uses at most the same allowance above the larger original endpoint. The two blind readers both preferred this repeated question to the other carry pitch. Their ranking measures interest given the text they saw. Their brief supplied no history against which to measure rediscovery. [Earlier unboundedness proof](pilots-05/pilot-carry.md)

## Experimental design

We reused the preceding call's five seed words deliberately. This let us observe recurrence across independent calls as well as preference within pairs. Each of ten fresh Sol authors received the same open brief as in Call 05. One author per word received this additional sentence immediately after the seed.

> Privately name the most obvious mathematical object the seed suggests and choose a different starting object.

Authors received no workspace primer and were asked to write independently without browsing. Before dispatch, we shuffled N01 through N10 using Python's random generator seeded with the string “sixth-grant-obvious-start”. Consecutive pairs went to shadow price, hollow, twist, aftertaste, and carry. The first ID in each pair received the open brief. A second shuffle with the same generator set launch order. Two fresh readers saw only the original proposals, one in ascending ID order and one in descending order. They ranked which direction deserved a week. The preassigned primary outcome was the comparison within each pair. Follow-up covered both first choices and selected further pitches. Neither proof outcomes nor recurrence changed the original ranks. [Baseline wording](05-review.md#experimental-design-and-interpretation)

## Mathematical follow-up

- **N10, deletion-invisible traces.** For real \(d\times d\) matrices there are examples of length \(2d-1\) for every \(d\ge2\), and a six-factor example in dimension three. A rank bound across a cut gives \(n\le 2d^2-2d+1\). Dimension two has exact maximum three. Whether the maximum grows faster than linearly is open here. [Constructions and bounds](pilots-06/pilot-trace.md) · [Exact subword checks](pilots-06/pilot_trace_check.py)
- **N01, tournament erasure.** A single tournament needs \(\Theta(n^2)\) auxiliary vertices to make all \(n!\) rankings of \(n\) survivors available. Each attainable outcome has a certificate using at most \(n-1\) effective pivots. For each fixed subset of pivots the Catalan numbers bound how many outcomes their order can encode. This gives the lower bound matching the layered construction in the pitch. [Proof](pilots-06/pilot-pivots.md) · [Exhaustive checks](pilots-06/pivots_check.py)
- **N04, terminal cuts.** Six terminals suffice for a graph to agree with a tree on the cheapest common cut for every one- or two-pair matching, while no weighted tree reproduces all its prices for three pairs. Two of the prices force incompatible splits. Six is the minimum terminal count at which the question can distinguish the models. [Counterexample and proof](pilots-06/pilot-cut.md)
- **N08, homometric pegs.** For \(k=m^2\) and \(m\ge4\), there are two noncongruent peg layouts on a circle with identical multisets of pair distances. The cheapest possible first move from either costs \(k-1-\sqrt k\), measured by half the distance histogram's \(\ell_1\) change. This proves an unbounded transition price. The twelve-hole example has price one. [Proof](pilots-06/pilot-pegs.md) · [First-move checks](pilots-06/pegs_check.py)
- **N03, matching leaves.** The parenthesizations giving one matching are connected by rotations that preserve all pairs. For two successive reconnections, choosing the incoming and outgoing representative trees together takes at most four such rotations between them. Four are sometimes necessary. If the incoming rotation has already determined the tree, the worst delay grows linearly with the leaf count. A uniform delay for a jointly chosen lift of an entire prescribed walk remains open. [Proof and finite reduction](pilots-06/pilot-leaves.md) · [Rotation checker](pilots-06/leaves_check.py)
