# Can an inclusion be made in two equal steps?

This round began with two independent prompts. One asked for mathematical objects a visitor could handle. The other asked for an operation that sounds misplaced when carried into a different field. After each had chosen three objects, the same authors tried two more ideas apiece using an MSC2020 draw. The second prompts asked what happens when a background assumption can move, or when a rule only has to hold after a circuit. The spare-state question from round 8 ran alongside these ten proposals.

## 1. Divide face inclusion into two identical steps

Give every jump from a face of a convex polytope to a containing face weight one. Can we replace each jump by two uses of the same rule, with nonnegative weights, so that the weights of the two-step routes still sum to one for every comparable pair? The face can stay put. Its weight for doing so must be one. On every strict interval the equation for a square root then determines the weight recursively.

A triangle works. In a quadrilateral the half-step weight from the empty face to the whole polygon is exactly zero. In a pentagon it would have to be negative. In all dimensions the polytopes that work are exactly the **joins of points and quadrilaterals**. Joining a point means building a pyramid. Multiple quadrilateral factors can occur, beginning with the five-dimensional join of two quadrilaterals. For any exponent strictly between zero and a half only simplices qualify. The join family persists for every $1/2\le t<1/\sqrt{3}$. The triangular prism and its dual first qualify at the upper endpoint. Face figures of dimension at most three suffice to decide the sign test in that range. These weights are evaluations of classical interval zeta polynomials. The simultaneous sign test picks out a family that Werner and Wotzlaw also encountered in the study of vertex-disjoint paths. [Classification and proof](pilots-09/fractional-multichains.md) · [Werner and Wotzlaw, §3](https://arxiv.org/abs/0710.3726)

## 2. Freeze two Euler tours on the same cables

At each four-way junction, red and blue each pair up the four sockets differently. Following either color must traverse all cables in one loop. A move changes one color at one junction. On the complete graph on five vertices, both tours can be stuck. One pair of cyclic itineraries is `0410213243` and `0421431032`.

For a given red tour there is at most one blue tour that makes such a frozen pair. Form the binary matrix recording whose visits alternate on the red tour. A frozen partner exists exactly when every row has even sum and adding the identity makes the matrix invertible. There are simple 4-connected examples of arbitrarily large size. Could a repairer connect any two legal states if the colors were temporarily allowed to agree at one junction? The proof uses the circuit-nullity formula for Euler tours. [Two-tour proof and examples](pilots-09/routing-and-movable-instruments.md#exact-frozen-state-test)

## 3. Eliminate a junction of taut strings

Pin three endpoints in the plane. A freely moving junction minimizes the sum of the three string lengths. Can one remove the junction and put a separate length-dependent cost on each pair of endpoints, as one eliminates an interior vertex in an electrical network? Coalescing two endpoints forces every normalized pair cost to be half the separation. On a unit equilateral triangle that would charge $3/2$, while the actual cost is $\sqrt3$.

One eliminated junction already requires a three-way interaction. The open question is whether planar trees of many junctions can require interactions involving arbitrarily many terminals, if the replacement must be exact for every placement. The three-terminal cost is the classical geometric median objective. [Calculation and bounds](pilots-09/loops-and-elimination.md)

## 4. Send a marked cube on an errand

Roll a cube on a finite connected set of grid cells and return it to its starting cell. Which rotations can the floor plan perform? A lap of a four-cell square gives a rotation of order three. A rectangular ring can give a half-turn. Two suitably joined rings on 17 cells give all three half-turns about coordinate axes, together with the identity. The realizable groups are exactly the subgroups of the alternating group on the four body diagonals, up to conjugacy. Seventeen is an upper bound for the footprint giving the three half-turns. The minimum is open here. [Floor plans and voltage graphs](pilots-09/routing-and-movable-instruments.md#cube-errand)

## 5. Make roots trade places while the graph comes home

Vary the complex edge weights in a graph's Potts partition function along a closed path. A root in the variable counting colors can come back as a different root. For the triangle with two edge weights fixed at one, even a small loop around eight in the third weight exchanges the two nonconstant branches. On an $n$-cycle with one common weight, loops can realize **every permutation of the $n-1$ moving branches**. Every Hamiltonian graph inherits this result by setting off-cycle weights to zero. What happens for other 2-connected graphs when each edge can move independently, but its weight must have positive real part? [Cycle proof and relation to polynomial monodromy](pilots-09/loops-and-elimination.md)

## 6. Recut a tray of bars

Tile a rectangle with straight bars of length two or three. In one move, select a rectangular block of full-width horizontal bars and recut it into full-height vertical bars, or reverse the cut. A $6\times6$ tile uses all four length-and-direction choices and still admits no move. Copies of it fit together without creating a legal cut at the seams. Does allowing *every* retiling of a small rectangle connect the tilings of all $6m\times6n$ trays for some universal size bound? [Explicit tiling and rule](pilots-09/routing-and-movable-instruments.md#splice-tile)

## 7. Move a quadrature rule a few probes at a time

Keep the integrals of every monomial through degree $d$ exact while moving selected sampling sites and their positive weights. With distinct interior sites, the least number of probes that admit any local change is $\lfloor(d+1)/2\rfloor+1$, provided the rack has that many probes. Below this threshold a Vandermonde matrix fixes the selected measure. At the threshold the moment constraints have full derivative rank and leave positive local dimension. Can moves involving just that many probes connect the entire space of such rules? [Two rational specimens and local proof](pilots-09/routing-and-movable-instruments.md#sliding-collocation-rack)

## 8. Close a circuit of inconsistent equations

On a Hilbert space apply a cyclic list of affine updates $u_i=P_i u_{i-1}+a_i$ with finite-rank orthogonal projections and $a_i$ in the range of $P_i$. A nonzero drift makes that individual equation impossible to satisfy at a fixed point. The whole cycle nevertheless closes exactly when the sum of the drifts has zero projection onto the intersection of all the ranges. Two orthogonal unit vectors $f,g$, with projections onto their lines and respective drifts $f,g$, give the orbit $g,f,g$. Can reordering the projections improve conditioning on the complement of the common range? [Proof and relation to cyclic projections](pilots-09/loops-and-elimination.md)

## 9. Let the light switch walk

A token on a graph may cross an edge whose endpoint bits differ. It flips the bit at its departure vertex. On a triangle, two laps restore the token and all three bits. On any finite simple graph a recurrent orbit is possible exactly when the graph has an odd cycle, and the shortest period is twice the length of a shortest odd cycle. Between consecutive visits to a vertex the token's bit has to change, and every visited vertex needs at least two visits in a full period. A bridge can occur in a periodic orbit exactly when each side of it contains an odd cycle. What is the shortest orbit that uses a prescribed bridge? [Construction and proof](pilots-09/routing-and-movable-instruments.md#the-traveling-actuator)

## 10. Make the preferred sign reverse after a circuit

A ring of $n$ sites favors nearby values that agree and site values near $+1$ or $-1$. Across the last seam the sign is reversed. For energy $\sum_i(x_{i+1}-x_i)^2+\lambda\sum_i(x_i^2-1)^2$ with $x_n=-x_0$, the zero state is the sole minimizer for $\lambda$ from zero up to and including $\lambda=2\sin^2(\pi/(2n))$. Above it an antiperiodic Fourier mode lowers the energy. In the large-$\lambda$ limit the minimizing signs have exactly one unsatisfied edge. This is a finite discrete $\phi^4$ model. The question concerns the intermediate regime and whether the sign change centers on a site or between two sites. [Threshold and limiting argument](pilots-09/loops-and-elimination.md)

## Return to the three-instruction machine

The round 8 problem is settled for all ranks. To realize every permutation of $n\ge3$ named states with three fixed idempotent instructions takes exactly $n$ spare states. More generally a noncyclic two-generated permutation group needs exactly one spare per named state it moves. The proof compares two possible immediate predecessors of an instruction. If both occur in successful words, the intersection of their occupied sets requires equally many free targets outside their union. With fewer spares, the successful words are all powers of a single instruction cycle. [Proof and group generalization](pilots-09/three-idempotents.md)
