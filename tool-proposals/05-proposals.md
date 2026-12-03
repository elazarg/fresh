# Call 05 · Should the author make the first idea harder?

The ten pitches are reproduced in ID order as submitted, apart from headings. Two authors independently submitted the same title. The [review](05-review.md) records the comparisons and subsequent checks.

| ID | Seed | Proposal |
|---|---|---|
| V01 | shadow price | [The Price of Closing a Loop](#v01) |
| V02 | carry | [How Much Room Does a Carry Need?](#v02) |
| V03 | hollow | [The Midpoint That Two Pairs Keep Empty](#v03) |
| V04 | twist | [The Cost of Coming Back Twisted](#v04) |
| V05 | aftertaste | [The Aftertaste of a Deleted Vertex](#v05) |
| V06 | carry | [How Much Room Does a Carry Need?](#v06) |
| V07 | hollow | [The Vacancy That Stays Put](#v07) |
| V08 | twist | [The Twist Left by a Returning Pair](#v08) |
| V09 | aftertaste | [The Aftertaste of Averaging](#v09) |
| V10 | shadow price | [The Price of Returning to the Same Optimum](#v10) |

<a id="v01"></a>

## V01 · The Price of Closing a Loop

Give each equality constraint a price by asking how much it raises the minimum of \(\|x\|^2\). A bundle of constraints can have a price invisible in every smaller bundle. How large can that hidden price be if the constraint normals are nearly orthogonal?

Try three unit normals whose pairwise inner products have magnitude (1/4). Set (a_1\cdot x=1) and (a_2\cdot x=a_3\cdot x=0). Compare the case where all inner products are positive with the case where only (a_2\cdot a_3) is negative. Invert the two Gram matrices. Every singleton and pair costs the same in both examples, but the triple costs (10/9) in one and (6/5) in the other.

The familiar explanation is the Schur complement, or equivalently the expansion of an inverse into weighted closed walks. I’d spend a week asking whether that expansion yields a sharp bound when the graph of nonorthogonal normals is a single long cycle. Can two signings that agree on every proper bundle still produce a substantial price gap when both Gram matrices are uniformly well conditioned?

<a id="v02"></a>

## V02 · How Much Room Does a Carry Need?

Imagine a numeral whose tokens have values (2^a3^b), with (a,b) nonnegative. A carry replaces two equal tokens by one worth twice as much, or three equal tokens by one worth three times as much. You may also run either move backward. For two representations of the same integer, define their carry barrier as the least possible peak token count along a path between them, minus the larger endpoint count.

Try (6) and (4+2). Splitting (6) into (2+2+2) gives a path with barrier one. Can you see why going through (3+3) cannot keep the count below three? Now look for two carry-stable representations, meaning neither permits a forward move, whose barrier is at least two.

The familiar explanation is a commutative rewriting system: equal-value representations lie in one fiber of a monomial map, and these moves generate its congruence. Connectivity follows by splitting everything into ones. The question is how much of that connectivity survives a storage limit. Is the barrier uniformly bounded for carry-stable endpoints, or can a compact representation force arbitrarily large temporary expansion?

<a id="v03"></a>

## V03 · The Midpoint That Two Pairs Keep Empty

Start with a set of marked integers in a finite interval. In each round, mark every empty site that is the midpoint of exactly one unordered pair of distinct marked sites. A second pair permanently protects an empty site, since marks are never erased.

Try the seeds 0, 2, 6, and 8 on the interval from 0 to 8. The first round marks 1, 3, 5, and 7. The two pairs (0, 8) and (2, 6) already protect 4, so the process ends with a single hole. Now remove seed 2. The first round marks 3, 4, and 7, and 4 stays marked even after new pairs acquire it as their midpoint.

Can a bounded number of seeds produce an arbitrarily long consecutive block of permanent holes between two intervals that each grow to arbitrary length? The familiar explanation is additive representation counting: once the two flanks get dense, their cross-sums can protect a whole block. The difficulty is timing. Each site in the block must avoid a round with exactly one representation while the flanks are still growing.

<a id="v04"></a>

## V04 · The Cost of Coming Back Twisted

Give each letter in a word a positive integer weight, and weigh a block by summing its letters. A state consists of a full parenthesization and an integer dial. Whenever you rotate `((AB)C)` to `(A(BC))`, advance the dial by the product of the weights of A and C. Subtract the same amount for the reverse move.

Try four letters of weights 2, 1, 1, and 3. Go from `(((ab)c)d)` to `(a(b(cd)))` along the two sides of the rotation pentagon. The two-move route adds 17 and the three-move route adds 11. Follow one route and reverse the other to return to the same parentheses with six more ticks.

The familiar explanation is an integer edge labeling on the associahedron. Squares contribute zero, pentagons contribute the product of their outer block weights up to sign, and these faces determine which dial changes are possible. I propose studying the shortest return that realizes the smallest positive change. Can a word with weights drawn only from 2 and 3 force that return to pass through parenthesizations that differ from the starting one at a linear number of internal nodes?

<a id="v05"></a>

## V05 · The Aftertaste of a Deleted Vertex

Mark two vertices of a simple graph as terminals. To erase any other vertex, toggle every edge between two of its neighbors, then delete the vertex. Erase all unmarked vertices in a uniformly random order. The aftertaste is the probability that the terminals end up adjacent.

Try a triangle on $a,x,y$ with a pendant edge $yb$, keeping $a,b$. Erasing $x$ first removes $ay$, so the surviving terminals are disconnected. Erasing $y$ first creates $ab$ and removes $ax$, so $ab$ survives. The aftertaste is one half.

Gaussian elimination over the two-element field offers the most direct explanation. Each erasure takes a Schur complement after setting the next pivot’s diagonal to one. The order therefore determines which diagonal must be added to the original adjacency matrix to make every pivot equal one.

I’d spend a week counting how often each diagonal assignment arises. On graphs built by gluing triangles along edges, can those counts be compressed into a recursion across the shared edge? Two boundary vertices carry only one edge bit, but erasures on opposite sides can interleave with the deletion of the boundary itself.

<a id="v06"></a>

## V06 · How Much Room Does a Carry Need?

Place finitely many chips on the nonnegative integer grid, giving a chip at ((i,j)) value (2^i3^j). A carry replaces two chips at a site by one immediately east, or three by one immediately north. Allow both moves in reverse. Call a configuration sparse if each site holds at most one chip. Between two sparse configurations of equal value, measure the least peak chip count along any path, minus the larger endpoint count.

Try value six. The single chip at ((1,1)) can become a pair at ((1,0)) and ((2,0)) by first splitting into three chips at ((1,0)). Can you rule out a path that uses only two chips at a time?

Double-base representations explain the endpoints, and the two carry rules generate every equality between them by expanding everything to units. That argument gives a path with a potentially enormous peak. I’d spend a week asking whether the excess is bounded by an absolute constant. Small examples can be settled by drawing the graph under a chip cap. A family of disconnected pairs under increasing caps would show that even sparse representations can demand arbitrarily much room to rewrite.

<a id="v07"></a>

## V07 · The Vacancy That Stays Put

Put black and white stones on a square grid, with white denoting vacancy. A move takes three consecutive sites in a row or column. If the middle site is white and the ends differ, exchange the ends. The vacancy that permits the jump stays put. The vacancy created at the departure site can permit a later jump in a perpendicular direction.

On a four-by-four board with open edges, place four black stones, one in each of the four coordinate parity classes. Start with the central two-by-two block, then relocate one stone to the corner of matching parity. Which other placements can you reach? Then start with a placement outside that component and ask whether both components contain moves in both directions.

I would spend a week looking for two mobile configurations with identical parity counts whose separation persists when surrounded by arbitrarily many white sites. The familiar explanation is kinetically constrained exclusion. Parity counts come from the jump geometry, and extra components may come from local jamming. The test is whether padding the board dissolves every separation between mobile states, or whether a finite arrangement can carry a further obstruction into open space.

<a id="v08"></a>

## V08 · The Twist Left by a Returning Pair

Put labeled particles on a ring, at most one per site, and give each a sign. A particle can hop into a neighboring vacancy when exactly one of the two sites flanking the hopping edge is occupied. Flip the sign of that stationary particle. The move is reversible. Which sign changes can a sequence of hops leave behind when every label returns to its starting site?

Try two adjacent particles on a five-site ring. Slide the leading particle one step forward, then bring the trailing particle up behind it. Both signs flip. Repeat this two-hop translation five times and both labels return with reversed signs. Now add a third particle on a seven-site ring and try to reverse just one sign. Each flip costs one hop, so the parity of the number of reversed signs equals the parity of the total winding.

The familiar explanation is a graph cover with binary edge labels. A week would test whether winding and particle order determine the possible flips, or whether two zero-winding routes can leave different sign patterns. Start by computing the span of these patterns for three particles as the ring grows.

<a id="v09"></a>

## V09 · The Aftertaste of Averaging

Partition a finite population into groups and replace each person's number by their group mean. Start with numbers constant on a partition A, then average on B, on C, and back on A. Which contrasts between the original groups can come back with their signs reversed?

Try it with three people. Let A, B, and C single out persons one, two, and three respectively, pairing the other two. Start at (2, −1, −1). The successive averages are (½, −1, ½), (−¼, −¼, ½), and (−¼, ⅛, ⅛). The initial contrast comes back multiplied by −⅛, although each step uses only nonnegative weights.

The familiar explanation is a product of orthogonal projections. With two groups per partition, the mean-zero calculation reduces to three lines, and their Gram matrix bounds the reversal. I propose asking how many independent contrasts can reverse at once when every group has the same size. Integer overlap counts then constrain the projections. Can partitions reverse an entire space of contrasts as strongly as the three-person example reverses one?

<a id="v10"></a>

## V10 · The Price of Returning to the Same Optimum

When a constraint changes, its shadow price tracks the change in optimal value. Suppose the value stays fixed but the set of optimal policies changes. Between two menus with equally many optima, match their optima bijectively to minimize total switching cost. Along a loop of menu changes, compose these matchings. The resulting permutation measures which policies return to themselves when the original menu returns.

Try three policies A, B, and C at pairwise switching distance one, all with the same objective value. Cycle through the menus AB, BC, CA, AB. Each cheapest matching is unique because it keeps the shared policy fixed. Follow A and B around the loop. They trade places. An operator starting at either policy must eventually pay for an extra switch to return to the starting policy.

The familiar explanation is holonomy of a discrete connection. The research question is what optimality forces on that connection. For menus of minimum-weight matroid bases and switching cost measured in element exchanges, which permutations can loops of single-element availability changes force when the number of optima stays constant and every cheapest matching is unique?
