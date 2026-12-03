# P01 and P05 pilot review

## P01

The full fixed-boundary response cannot identify hidden leaves, even at fixed vertex and edge counts. Pin vertices 0 and 1 in a triangle 012. One graph wedges a second triangle 234 at vertex 2 and attaches leaf 5 there. The other uses disjoint triangles 012 and 345 joined by bridge 23. Both are connected simple graphs on six vertices with seven edges. The first has a leaf; the second has minimum degree two. Their full equal/unequal responses are identically
`(1+z)(1+3z²)(1+z², 2z²)`. A triangle rooted at one vertex contributes `1+3z²` regardless of its root spin, and an internal bridge to a free component contributes `1+z` by summing the two root spin choices. Deduction and exact enumeration agree.

A defensible narrower question is what a specific factor measures. The multiplicity of `z+1` in the boundary gcd equals the minimum size of an edge set D whose odd-degree vertices agree with the graph's odd-degree vertices on the unpinned vertices. Write the interaction as `(1+z)/2 + (1−z)/2 · σᵤσᵥ`. On expansion choose the first term on D. Summing interior spins leaves only terms for which the complementary edges have even degree on the interior. The all-plus pin choice has a strictly positive leading coefficient in powers of `1+z` at −1, so the minimum is attained without cancellation. This is a direct consequence of the [van der Waerden expansion](https://link.springer.com/article/10.1007/s00220-019-03541-1). The order is one on K4 with two pins, although K4 is bridgeless. It is zero on the two-edge path pinned at both ends, even though both edges are bridges. Universal anatomical diagnosis fails; factor valuation supplies a precise parity statement.

## P05

For integer displacements between unit intervals, the optimal total overlap equals the largest displacement multiplicity. At an integer slide each aligned pair contributes one, and the overlap is affine between consecutive integers. Quotient the 16,384 input strings by taking the second difference vector, which kills exactly affine changes of center by row index, then canonically identify its negation and reversal. These two operations are horizontal reflection and reversal of row order. There are 3,570 classes. Only 76 height profiles occur. Only two classes are uniquely identified; the largest bucket has 424 classes. The stated reconstruction conjecture fails on its pilot.

A bounded revision retains all maximizing shifts at each offset k, as well as the maximum. Normalize a maximizing shift d to `6d−k(x₆−x₀)`; the unique shift at offset six provides the shear reference. Identify simultaneous sign reversal of all normalized shifts, since each reflection negates the displacements. This yields 3,311 profiles and uniquely identifies 3,099 of 3,570 classes (about 86.8%). The largest bucket is six. This is pilot evidence for an augmented measurement with the same overlap experiment. It gives no guarantee for longer strips, continuous data or a device that reports just one maximizer.

Run `python3 -B sources/tool-proposals/pilots-01/strip_and_ising.py` to reproduce.
