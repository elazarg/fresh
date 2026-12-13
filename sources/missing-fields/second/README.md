# Four more transfers from MSC2020

12 December 2026 · [First seven proposals](../README.md) · [Live register](../../../research/README.md) · [Checks](check.py)

**Start with branching processes.** Given any finite list of integers
at least two, we can prescribe those and only those numbers of irreducible
generations behind a single population distribution. Repetitions prescribe
the exact number of different histories of a given length. The proof
reduces admissible histories to maximal chains in an ordering of integers.

The [first inventory](../check.py) supplies the field list. In this pass
I looked for a question that survives a change of mathematical object.
What are all its factorizations? Which experiments separate it? What
is the cheapest path between exact solutions? What survives a collision?
The codes below are anchors in the [classification](../../msc2020.pdf).
Page numbers count PDF pages from one. This is a selective second survey.
A missing heading gives no evidence of priority.

| Transfer | What the operation asks in its new setting | Result and reason to continue |
|---|---|---|
| **BR** · Factorization properties 13F15 (p. 31) → branching processes 60J80 (p. 163) | [Which lists of complete history lengths can a population law have?](generations.md) | All finite nonempty multisets of lengths at least two occur. The [two-length construction](gaps.md) comes within a factor eight of the elementary degree bound. The [leading degree cost](fixed_length.md) is the same for every fixed length. At length two the [extra cost over divisor counting](surcharge.md) is also known to leading order on a log scale. |
| **RG** · Optimal designs 62K05 (p. 167) under graph connectivity 05C40 (p. 13) → Boolean functions 06E30 (p. 16) | [How many separately biased connected regions identify a device?](regions.md) | Pair separation gives the exact answer on trees and cycles. It first fails at seven vertices through cancellation between two detectable signals. Even when [two blocks separate every matching](ratio.md), recovery can take linearly many blocks. [Four neighbors suffice](layers.md) for this phenomenon. |
| **XB** · Single-site dynamics 82C20 (p. 201) → linear codes 94B05 (p. 218) | [How much rejection must a path between solutions incur?](barriers.md) | A single binary path minimizes rejection at each distance for every mixture of XOR test sizes. Does simultaneous optimality survive over three symbols? |
| **CT** · Inverse additive questions 11P70 (p. 24) → cooperative games 91A12 (p. 209) | [When do individual marginal responses along one curve reveal the game?](coalitions.md) | Equal-sum incidence ranks decide recovery. A nine-player obstruction survives the exclusion of disjoint collisions. Can schedules beat binary weights by an unbounded factor? |

## How to assess these bets

1. **BR has the strongest positive result.** Composition already occurs
   in [random clocks](../clocks.md). The new question concerns every
   atomic decomposition of one law. Unequal lengths in restricted
   polynomial systems have precedents, including
   [Bavula's cusp](https://arxiv.org/abs/0711.0913). The claim to check
   here is complete control of multiplicities under probability constraints.
2. **RG has the most informative failed conjecture.** The seven-vertex
   example distinguishes seeing each product separately from seeing
   their span. The ratio is now known to be unbounded. The next test is whether that remains true when every vertex has at most three neighbors.
3. **XB links reconfiguration to transcendence.** The [worst step](thue_morse.md)
   for four inputs encodes Thue–Morse. An infinite family of rational
   mixtures gives [algebraically independent limiting positions and
   heights](independence.md). [Two dense sets](switches.md) give ties
   and rational unique peaks, respectively.
4. **CT needs an asymptotic result.** The reduction to incidence matrices
   is elementary. The cost of enforcing independence in every equal-sum
   family is the part that could sustain a project.

The linked notes give arguments and nearby literature. These are research
drafts awaiting review. Targeted searches do not certify that the questions
are unprecedented. The second survey leaves the active Markov-chain
question CO18 in place.

From the repository root run `.venv/bin/python -B research/track.py --check BR`
for the shared examples and branching checks, `--check RG` for the graph
certificates, or `--check all` for the entire
register. Finite checks validate examples and searches. The general results
depend on the proofs.
