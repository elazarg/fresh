# Thirteenth draw from MSC2020

On 10 December 2026 four groups of four subjects were drawn before choosing problems. The table keeps their original order and abbreviates the labels in the [MSC2020 classification](../msc2020.pdf). Code 43A05 occurred in two different groups.

| Group | First | Second | Third | Fourth |
|---|---|---|---|---|
| 1 | 68P27 · data privacy | 44A55 · discrete operational calculus | 32C30 · integration on analytic spaces and currents | 33C05 · classical hypergeometric functions |
| 2 | 31A10 · two-dimensional integral representations and operators | 19J35 · obstructions to group actions in K-theory | 05B07 · triple systems | 76A05 · non-Newtonian fluids |
| 3 | 43A05 · measures on groups and semigroups | 82D30 · disordered materials and spin glasses | 41A25 · rates of approximation | 78M12 · finite volume and finite integration methods in optics and electromagnetism |
| 4 | 97P30 · systems and databases in education | 14B25 · local structure of morphisms | 43A05 · measures on groups and semigroups | 20F18 · nilpotent groups |

## Results

1. **Reconstructing a population from random sums.** Retain each record independently with probability $h$ and report just the sum in a finite abelian group. For every rational $h\in(0,1)$ outside $1/3,1/2,2/3$, the exact law determines every nonzero record multiplicity. The real rates admitting collisions are countable dense on the group of order three and number exactly seven on the group of order five. For arbitrary finite abelian groups, the exponent determines whether the exceptional set is finite or dense. [Proofs, exceptional rates and exact population thresholds](../../observation/thinned-group-sums/NOTES.md)
2. **Four rules that double the reachable state space.** Flip the bits of a uniformly chosen Steiner triple with probability one half. On the projective system the whole state mixes around $(v/6)\log v$ steps. Replacing four triples on six points preserves the trajectory law of every pair of bits but makes the full walk stay at total variation distance near one half until order $v^2$. Several trades can produce any fixed number of plateaus, with separate relaxation times. [Spectral gaps, transition profiles and finite checks](../../geometry-physics/steiner-spin-flips/NOTES.md)
3. **How long must a spin experiment keep its disorder fixed?** On a ring of $L$ spins, one hidden bond is active per snapshot. If the random bond signs are redrawn before any batch reaches $L$ observations, the two possible products of their signs give identical data forever. For weak contrast $a$, freezing the signs for order $a^{-2}$ snapshots reduces the total cost of reliable testing from order $a^{-2L}$ with minimum-length batches to order $a^{-2}$. [Batch-size theorem and limiting testing curve](../../observation/frozen-cycle-replicas/NOTES.md)
4. **When one equation can never replace two.** Two groups of order $3^{34}$ give identical solution counts to every single word equation and to every system of equations in seven variables. Two commutator equations in eight shared variables distinguish them. More generally, both the equation count and variable count needed for the same pair can be arbitrarily large, with a witness attaining both thresholds at once. [Explicit groups, joint witness and general construction](../../algebra/word-equation-counts/NOTES.md)

## Replay

Use the [ninth draw's Python script](msc_draw_nine.md#replay), substituting the seed string `616ee5729c5af613a453b3ba`. Keep the four iterations of the outer loop. The 96-bit seed came from the operating system.
