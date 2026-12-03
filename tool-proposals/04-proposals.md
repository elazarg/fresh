# Call 04 · What can you erase?

These are the ten original submissions as the readers saw them, apart from the headings. The [review](04-review.md) gives prompt assignments, votes, and subsequent research.

| ID | Seed | Proposal |
|---|---|---|
| J01 | seam | [The Seam Has an Address](#j01) |
| J02 | hinge | [The Hinge Between Cliques](#j02) |
| J03 | ash | [The Ash of a Shortest Path](#j03) |
| J04 | ash | [What the Ash Can Still Connect](#j04) |
| J05 | latitude | [The Latitude of an Order](#j05) |
| J06 | hinge | [When an Integer Hinge Opens](#j06) |
| J07 | return | [What a Tour Keeps on the Way Home](#j07) |
| J08 | seam | [How Many Seams Does a Circle Need?](#j08) |
| J09 | return | [A Return That Exchanges the Registers](#j09) |
| J10 | latitude | [Latitude Without a Metric](#j10) |

<a id="j01"></a>

## J01 · The Seam Has an Address

A metric usually distinguishes a point from the number measuring the distance between points. Let every point instead carry a real coordinate, and let each prescribed distance be the absolute coordinate of another point. A triple $(i,j;k)$ imposes $|x_i-x_j|=|x_k|$. Points may coincide. Wherever $x_k$ is nonzero, the triple has a sign given by $x_i-x_j=\pm x_k$. Call a seam an inclusion-minimal nonempty set of signs that can flip together at a common boundary point of two open sign regions.

Try $(a,b;c)$ and $(b,a;c)$. The two signs can flip when $a$ and $b$ meet, but only together. Now replace the second triple by $(b,c;a)$. The signs $(-,+)$ give a plane of solutions, while $(+,-)$ gives the line $b=0$, $a=c$. Find where you can pass from the plane to the line, then check which signs the crossing changes.

The strongest familiar explanation is a linear subspace arrangement subdivided by hyperplanes. I propose to find which families of sign flips can occur when each defining equation must reuse a point coordinate as its distance.

<a id="j02"></a>

## J02 · The Hinge Between Cliques

A state and a test usually belong to different sets. Give them the same set of names, and use a graph with a loop at every vertex to say which names pass which tests. For a set (S), write (S^*) for the names adjacent to every member of (S). Keep only sets with (S^{**}=S), and let a move go between two kept sets when one contains the other with no kept set in between.

Maximal cliques are exactly the sets fixed by the star. Between two such cliques, call a shortest walk a hinge if applying the star to every step gives a second walk that shares only its endpoints with the first. Try the looped path (a-b-c). The cliques (ab) and (bc) can pass through the shared vertex (b) or through the whole graph, and the star exchanges the routes.

Formal concept analysis already supplies the lattice and its order-reversing symmetry. When does this symmetry give two genuinely independent shortest routes between maximal cliques, and what features of the original graph force the routes to meet again?

<a id="j03"></a>

## J03 · The Ash of a Shortest Path

Delete the vertices of a graph one at a time. Whenever a deletion strictly increases the distance between two surviving vertices, leave one grain of ash on that pair. Count disconnection as an increase to infinity. The ash on a pair is its total when the first of its endpoints is deleted. For each deletion order, square the pair totals and sum them. How large can this score be?

Try a pentagon labeled cyclically. Delete vertex 2 and watch the distance from 1 to 3 rise from two to three. Now delete vertex 5. The same pair disconnects and earns a second grain. Reverse those first two deletions and the pair earns only one grain. Squaring makes repeated damage to one pair worth more than scattering the same number of grains.

The strongest familiar explanation is shortest-path interdiction. A deletion earns a grain exactly when it hits every current shortest path for a pair. The open question is how much this local test explains about the global score. Can a bounded-degree graph force an optimal order to spend its first several deletions earning no ash at all?

<a id="j04"></a>

## J04 · What the Ash Can Still Connect

Matrix elimination usually distinguishes a pivot that is available from one that must be made available. Suppose every vertex of a graph is always available. To burn a vertex, toggle the edge between each pair of its current neighbors, then erase the vertex. Call any graph left on a chosen set of surviving vertices an ash of the original graph.

Draw a triangle on (a,x,y) and attach a leaf (b) to (y). Keep (a,b). Burning (x) first breaks the edge (ay), so the ash is two isolated vertices. Burning (y) first creates (ab) and breaks (ax). The edge (ab) survives the next burn.

The closest familiar explanation is symmetric Gaussian elimination over (mathbb F_2). Each burn is a Schur complement after forcing its pivot to one. Forcing the diagonal anew lets the order change the effective matrix. I propose to characterize which graphs can occur as ash on a fixed survivor set. Can every pattern of survivor edges be realized from a single connected graph with only a linear number of burnable vertices?

<a id="j05"></a>

## J05 · The Latitude of an Order

An ordered list usually tells us what comes before what. A tournament tells us who beats whom. Put both kinds of order on the same names, and let a win turn two adjacent names into one. The winner inherits the pair’s place in the list and can fight again. Stop distinguishing a contestant from the result of a contest, and a fixed order acquires latitude.

Define the latitude of a list to be the set of names that can survive when you choose which adjacent pair fights at each step. Try rock, paper, scissors in that order. Start on the left and scissors survives. Start on the right and rock survives. Paper beats rock yet cannot survive this list.

The familiar explanation is nonassociative evaluation. Each fight schedule amounts to a parenthesization of a word in a conservative algebra, where every product returns one of its inputs. I propose studying an inverse problem. Given a tournament, what is the shortest list in which every name can survive, or what certifies that no such list exists? Start with strongly connected tournaments and ask whether the shortest length is bounded linearly in the number of names.

<a id="j06"></a>

## J06 · When an Integer Hinge Opens

Give each vertex of a connected graph an integer height. A hinge move reflects one height across the average height of its neighbors, provided the result is an integer. The move preserves the sum of squared height differences along edges. At a vertex of degree two it simply swaps the two successive slopes. At a vertex of degree three, whether the hinge opens depends on the other heights, and moving elsewhere can change that answer.

Try a three-leaf star with center height zero and leaf heights (0,0,3). Reflecting the center gives height two. Instead, first reflect the last leaf to height (-3), then reflect the center to height (-2). In each case, follow the moves modulo simultaneous translation and ask whether you can get back to center height zero with three distinct leaf heights.

Over the reals these moves are orthogonal reflections for the graph’s energy form after quotienting out translations. Reflection groups are therefore the strongest familiar explanation. I propose testing where that explanation stops by classifying the extra orbit splits caused by requiring every intermediate height to be integral, starting with stars.

<a id="j07"></a>

## J07 · What a Tour Keeps on the Way Home

Replace each edge of a connected graph with two opposite arrows and take an Euler tour from a chosen root. For each other vertex, mark the edge by which the tour first enters it and the edge by which the tour last leaves it. The two sets of underlying edges are spanning trees. Count their common edges, then sum (z) to that power over all tours, with the starting position fixed at the root.

Try a triangle rooted at 0. The tour (0120210) gives identical trees, while (0102120) gives trees sharing only the edge (02). Now add a fourth vertex adjacent to all three and tally the coefficients. Which pairs of trees can actually occur together?

The BEST theorem gives the serious familiar explanation. Last exits encode an Euler tour together with local orders on the remaining arrows, and reversal gives the corresponding first-entry description. I propose asking whether specifying both trees leaves a tractable count. Even a criterion for when the count vanishes would show how much the first half of the encoding can tell us about the other.

<a id="j08"></a>

## J08 · How Many Seams Does a Circle Need?

Write equally many plus and minus signs around a circle. A stitch is a noncrossing perfect matching of opposite signs. A gap is clean for a stitch if it lies on none of the shorter boundary arcs between matched signs. For a diametrically opposite pair, mark both arcs. Define the seam number as the fewest stitches whose clean gaps together cover every gap, with infinity allowed.

Try six alternating signs. The two matchings that use only neighboring pairs cover all six gaps between them, and every stitch marks at least one gap, so the seam number is two. Now group the three pluses together and see which gaps can still be cleaned.

I propose to ask whether finite seam numbers are bounded by a universal constant. The most serious familiar explanation is set cover with a noncrossing matching oracle. Interval dynamic programming can decide whether a prescribed group of gaps can all be clean at once by forbidding the corresponding pairs. The open issue for this project is whether the geometry of those forbidden pairs forces a bounded cover, even when the same sign pattern offers exponentially many stitches.

<a id="j09"></a>

## J09 · A Return That Exchanges the Registers

An arithmetic register has an address and a value. Erase the addresses, and a computation can return every value while exchanging where the values came from.

Start with an unordered pair of distinct residues modulo a prime. A move replaces either entry by the sum of both entries. Discard moves that make the entries equal. Call a loop exchanging if, when you track the two registers on paper, their values finish in opposite registers. Modulo seven, try starting with ((3,2)) and updating the right, left, left, right, right, then left register. You arrive at ((2,3)).

The familiar explanation is a two-sheeted graph cover. Ordered pairs lie above unordered pairs, and an exchanging loop lifts to a path between the two sheets. The arithmetic question is how soon an exchange becomes possible. I propose to count the starting pairs whose shortest exchanging loop has length at most (k), as (k) and the prime vary. Scaling removes one coordinate, so the first computations can use ratios. Do most ratios exchange on the same timescale as the earliest ones, or are the shortest loops concentrated on a small set of exceptional ratios?

<a id="j10"></a>

## J10 · Latitude Without a Metric

Pin two vertices at heights zero and one in a connected graph. Give each edge an arbitrary positive conductance and let every other vertex settle to the weighted average of its neighbors. Call a partial ranking *portable* if some choice of conductances makes it true. How many comparisons can be portable in isolation yet impossible to realize together?

Try two paths from s to t, one through a then b and the other through c then d. Realize b < c and d < a separately by assigning heights and taking conductances reciprocal to the absolute height differences. Together those comparisons would close a cycle through the forced inequalities a < b and c < d.

The familiar explanation is flow decomposition. Orient each unequal edge downhill. Every such edge must lie on a strictly descending path from one pin to the other. Conversely, sum a unit flow along one such path for each unequal edge, then divide each edge’s flow by its height drop to recover positive conductances. Equal-height edges can take any positive conductance. I propose studying the smallest incompatible sets of partial comparisons, starting with series-parallel graphs.
