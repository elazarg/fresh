# Call 06 · Starting somewhere else

Ten fresh authors received the same five seeds used in the preceding call. Their original pitches follow, with normalized headings. [Panel and outcomes](06-review.md)

| ID | Seed | Proposal |
|---|---|---|
| N01 | aftertaste | [What Can a Deleted Vertex Leave Behind?](#n01) |
| N02 | twist | [A Twist That Breaks the Braid](#n02) |
| N03 | carry | [The Leaf That Gets Carried](#n03) |
| N04 | shadow price | [When Two Separations Share a Price](#n04) |
| N05 | aftertaste | [What a Vacant Root Leaves Behind](#n05) |
| N06 | twist | [What a Poset Can Do to an Empty Row](#n06) |
| N07 | carry | [How Much Room Does a Carry Need?](#n07) |
| N08 | shadow price | [The Price of Changing a Shadow](#n08) |
| N09 | hollow | [How much room does a hole need to move?](#n09) |
| N10 | hollow | [How Long Can a Matrix Product Hide?](#n10) |

<a id="n01"></a>

## N01 · What Can a Deleted Vertex Leave Behind?

Start with a tournament, an orientation of every edge of a complete graph. To erase a vertex, reverse the edge opposite it in each directed triangle through that vertex, then delete it. The move puts every in-neighbor ahead of every out-neighbor, with all edges between the two groups pointing forward. Later erasures cannot undo this cut.

Try keeping only \(a,b\), with \(a\to b\), \(b\to p\to a\), and \(a\to q\to b\). Orient the edge between \(p,q\) either way. Erase \(p\) first and \(b\) wins. Erase \(q\) first and \(a\) wins.

How many auxiliary vertices does it take to make every linear order on \(n\) survivors attainable, using a single starting tournament and varying only the erasure order? Quadratically many suffice. Use \(n-1\) layers, each containing a vertex that can split off any chosen survivor at the front, and point all edges between layers forward. The serious familiar explanation is quicksort partitioning. Here its pivots disappear, and the same fixed comparisons must serve every desired output. I would investigate whether a linear supply of pivots can do that.

<a id="n02"></a>

## N02 · A Twist That Breaks the Braid

Write a row of residues modulo an odd prime. A move on neighbors (a,b) swaps them and adds their squared sum to the new left entry, subtracting it from the new right entry. The move preserves the row total and undoes itself when repeated.

Try ((0,0,1)) modulo five. Move on the left pair, then the right, then the left again to get ((1,1,4)). Starting from the same row, go right, left, right to get ((1,4,1)). Ordinary swaps give the same result in both orders. Here the choice changes what later moves can act on.

For a fixed prime, does every sufficiently long row with at least one available change reach every other such row of the same total? The strongest familiar explanation is that overlapping reversible gates generate a large permutation group. The obstacle is that the same quadratic rule governs every gate and can freeze an entire row. I propose to look for short move sequences that transport a change through a frozen stretch, or for an invariant that prevents such transport.

<a id="n03"></a>

## N03 · The Leaf That Gets Carried

Put an even number of leaves in a row and choose a full parenthesization. Each leaf starts out unpaired. At each pair of parentheses, if both children pass up a leaf, pair those two leaves and pass up nothing. If just one child passes up a leaf, carry it upward. The result is a noncrossing matching, even though the rule never checks for crossings.

Try rotating `(((ab)c)d)` into `((a(bc))d)`. The first tree pairs `a` with `b` and `c` with `d`. The second pairs `b` with `c` and carries `a` upward to meet `d`. With six leaves, take the matching `af`, `be`, and `cd` and try to connect all parenthesizations that produce it using rotations that preserve every pair.

Temperley–Lieb diagrams offer the strongest familiar explanation. An effective rotation reconnects two arcs in a planar matching. The question is whether that diagram forgets anything needed for motion. I’d map which matching paths lift to tree rotations and measure how many rotations that leave the matching fixed are needed between successive arc reconnections.

<a id="n04"></a>

## N04 · When Two Separations Share a Price

Give a capacitated graph a set of marked vertices. For a matching on those vertices, quote the price of the cheapest cut that separates the endpoints of every matched pair. The same cut must serve all the demands. How much of this price schedule can a weighted tree with extra, unmarked vertices reproduce?

Draw a unit path in the order 1–2–3–4 and a unit star with leaves 1, 2, 3, 4. Both quote one for every single pair. Ask them to separate 1 from 3 and 2 from 4 in the same cut. The path charges one for cutting its middle edge. The star charges two, since either side that excludes the center must contain at least two leaves.

The strongest familiar explanation is terminal cut sparsification. A matching price is the minimum of the ordinary terminal cut values over all terminal bipartitions that split its pairs. A sparsifier preserving those values therefore preserves every quote. The proposed test goes the other way. If some tree reproduces the quotes for every matching of size at most two, must some tree reproduce them for all matchings?

<a id="n05"></a>

## N05 · What a Vacant Root Leaves Behind

Give each vertex of a finite rooted tree an independent uniform clock on [0,1]. As clocks ring, accept a vertex if it has no accepted neighbor. Run this twice with the same clocks. In one run the root starts occupied, and in the other it starts vacant and never rings. Erase the root from both records. The aftertaste at distance d is the expected accepted count in the vacant run minus that in the occupied run at that distance by time t.

Try two trees with two children and two grandchildren. Give both grandchildren to one child in the first tree, and one to each child in the second. At distance one, the vacant-root run has an expected count of 2t − t² + t³/3 in the first tree and 2t − t² in the second. Integrate the chance that a child rings before all its own children.

I want to know whether the full family of curves determines the rooted tree. The most plausible familiar explanation is the random greedy process’s subtree recursion. The question is whether that recursion can be inverted after summing over each distance.

<a id="n06"></a>

## N06 · What a Poset Can Do to an Empty Row

Give each position in a linear extension of a finite poset a token. Walk through linear extensions by swapping adjacent incomparable elements. When the swapped elements share a lower cover, swap the tokens in those two positions as well. Otherwise leave the tokens where they are. A closed walk restores the extension and may permute its tokens.

Try the poset with \(p<a\) and \(p<b\), and an isolated element \(c\). Hold \(p\) first and walk the suffix through \(abc, bac, bca, cba, cab, acb, abc\). Only the two crossings of \(a\) and \(b\) move tokens. They act in different positions, so the three suffix tokens cycle.

The familiar explanation is monodromy in the chamber graph of the braid arrangement restricted to the poset’s order cone. Its elementary loops are squares and hexagons. Squares act trivially, and hexagons act by the identity or a three-cycle. Consequently the group of token permutations from closed walks is a product of alternating groups on disjoint sets of positions. Can we read those sets from the Hasse diagram and the starting extension without enumerating the extensions?

<a id="n07"></a>

## N07 · How Much Room Does a Carry Need?

Imagine a register that holds loose tokens of value $2^i3^j$, with $i,j\geq 0$. Two equal tokens can become one token of twice the value, and three equal tokens can become one of triple the value. You may reverse either move. For two registers of the same total value, define their carry barrier as the least possible peak token count along a connecting sequence, minus the larger endpoint count. A path always exists by splitting everything into ones.

Try exchanging $2+3$ for $4+1$. With three slots, the only possible first move splits the 2, and the only move from there undoes it. Four slots suffice: split the 3, pair two ones, then pair the twos. The barrier is two.

The first question is whether every exchange in this register has a bounded barrier. A serious familiar explanation is that this is a binomial rewriting system, and a finite completion might supply local shortcuts. The test is whether those shortcuts can be ordered so their temporary slot costs never accumulate.

<a id="n08"></a>

## N08 · The Price of Changing a Shadow

Put (k) pegs on a circle of (n) numbered holes. The shadow records how many unordered peg pairs occur at each circular distance. Two layouts can cast the same shadow. To move between them, shift one peg to any vacant hole at each step. To charge an intermediate layout, sum the absolute differences from the original distance counts and divide by two. The price of the transition is the smallest peak charge along any route.

Try twelve holes. Both ({0,1,4,6}) and ({0,1,3,7}) give one pair at each distance from one through six. Move (4) to (3), then (6) to (7). At the intermediate stop, one distance-four pair has become an extra distance-three pair, so the route costs one. Can you find a free route?

The shadow determines the autocorrelation, which keeps Fourier magnitudes and discards phase. The ambiguity is familiar from phase retrieval. I propose asking whether those ambiguities have a geometry of their own. Can the price grow without bound as the circle and peg count grow, or can a bounded number of errors in the distance counts always suffice?

<a id="n09"></a>

## N09 · How much room does a hole need to move?

Put integer-radius Hamming balls at fixed vertices of a binary cube. Call the radius assignment hollow when the balls have empty common intersection. A move transfers one unit of radius between two centers, keeping every radius between zero and the cube dimension and preserving hollowness. If we also allow single-radius changes that preserve hollowness, how far below the starting total must we dip before returning to it with emptiness witnessed by two balls?

Try the square with radius one at every vertex. Each ball excludes just the opposite corner, so all four are needed. Transfer a unit from `00` to `01`. The ball at `00` is now a singleton, and the ball at `11` excludes it. This hole can collapse at no cost.

Complementing each ball turns the problem into covering-code reconfiguration. A transfer shrinks one covering ball and grows another. I would start with perfect codes, where every point lost by the shrinking ball must be picked up by the growing ball, and ask whether these exact covers force a temporary radius deficit that grows with dimension.

<a id="n10"></a>

## N10 · How Long Can a Matrix Product Hide?

Take two lists of \(n\) real matrices of size \(d\times d\). For each subset of positions, multiply the retained matrices in their original order and record the trace. Call the pair hollow if the records agree for every proper subset but differ for the full list. How long can a hollow pair be at fixed \(d\)?

Try \(X=\begin{pmatrix}0&1\\1&0\end{pmatrix}\) and \(Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\). Compare \((X,Z,XZ)\) with \((-X,Z,XZ)\). The singleton and pair traces vanish, and the full traces are \(-2\) and \(2\). A directed cycle of matrix units gives length \(d\) by the same sign flip.

The strongest familiar explanation is a dimension bound for weighted automata. The paired prefix products, including the empty prefix, must be linearly independent. In a putative dependence, multiply by the suffix after the longest prefix and take the difference of traces. Only the longest prefix can survive. Thus \(n+1\le 2d^2\). The project asks whether matrix multiplication and cyclic trace force a linear bound, or whether a quadratic number of factors can genuinely hide from every deletion.
