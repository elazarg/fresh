# Call 03 · What happens after the first example?

Ten fresh authors worked independently in five pairs, with one seed word per pair. These are their submissions as read by the panel, apart from headings. The [experiment report](03-review.md) records subsequent checks.

| ID | Seed | Proposal |
|---|---|---|
| Q01 | residue | [The Residue of a Best Match](#q01) |
| Q02 | residue | [What a Walk Leaves Behind](#q02) |
| Q03 | pause | [Where a Walk Can Pause](#q03) |
| Q04 | crease | [The Cost of a Crease](#q04) |
| Q05 | inside out | [Which Segments Can Share a New Point?](#q05) |
| Q06 | inside out | [When a Hidden Junction Shows Through](#q06) |
| Q07 | owe | [Debts That Remember Their Order](#q07) |
| Q08 | owe | [Who Owes the Missing Triangle?](#q08) |
| Q09 | pause | [Pausing a Color](#q09) |
| Q10 | crease | [The Creases of a Resistor Network](#q10) |

<a id="q01"></a>

## Q01 · The Residue of a Best Match

Take three unordered clouds of (k) points in the plane. On each edge of the triangle of clouds, match the points by minimizing total squared displacement. Assume each optimum is unique. Follow the three matchings around the triangle. The cycle type of the resulting permutation is the residue. Give each edge a margin, the extra cost of its second-best matching.

Try two-point clouds formed by the endpoints of unit diameters at (0^circ), (60^circ), and (120^circ). The best match twice preserves the indicated endpoint and once exchanges it. All three margins are equal, yet a point returns as its antipode.

The familiar explanation is permutation holonomy. For diameters, shortest rotations trace a loop in the space of unoriented lines, and a labeled endpoint detects its winding parity. I propose to study what the margins force in larger clouds. For three centered clouds with unit total squared radius, what is the largest possible minimum margin for a prescribed residue? Can a three-cycle beat the best construction using three points in isolation by recruiting extra points that return to themselves? A sharp bound would quantify how decisively three locally optimal decisions can disagree.

<a id="q02"></a>

## Q02 · What a Walk Leaves Behind

Put a blank at a vertex of a graph and a different token at every other vertex. Walk the blank along edges, swapping it with each token it encounters. A closed walk returns the blank and leaves a permutation of the tokens. Call that permutation its residue.

Go around a square by hand. The three tokens rotate, and the net number of turns determines the residue. Now draw three two-edge paths from (x) to (y), through (a,b,c). Start the blank at (x). Let (A) go out through (a) and back through (b), and let (B) go out through (a) and back through (c). Try (ABA^{-1}B^{-1}). Every edge is traversed equally often in both directions, yet tokens move.

Graph sliding puzzles give the familiar explanation. The two loops act as noncommuting permutations, and zero net edge counts pick out the commutator subgroup of the graph’s fundamental group. I propose studying the cost of that constraint. Among nonidentity residues attainable with zero net edge counts, how large can the ratio of shortest constrained to shortest unrestricted walk be on an (n)-vertex graph? Can bounded degree alone keep that ratio bounded?

<a id="q03"></a>

## Q03 · Where a Walk Can Pause

Give a walker permission to pause at most once at each vertex. For each based closed walk of length \(m\), mark any set of pauses among the first \(m\) positions and give the result weight \(z\) per mark. A vertex visited \(r\) times contributes \(1+rz\), since there are \(r\) moments at which to spend its pause.

Try the square with your starting corner fixed and \(m=4\). The two walks that go all the way around contribute \(2(1+z)^4\). The six returning walks that reverse direction contribute \(4(1+2z)(1+z)^2+2(1+2z)^2\). The coefficient of \(z^4\) picks out the tours.

The familiar explanation is to insert a diagonal matrix of vertex variables into the adjacency trace and discard every monomial with a repeated variable. I would sum over starting vertices and test the four-pause coefficient on adjacency-cospectral graphs with matching multisets of vertex-deleted spectra. At four marks, inclusion-exclusion first has to count two separate pairs of coincident visits. Can that term detect a relationship between vertices that the entire collection of single-vertex deletions misses?

<a id="q04"></a>

## Q04 · The Cost of a Crease

Mark finitely many points on a strip. A crease at $a$ replaces every marked coordinate $x$ by $|x-a|$, merging coincident marks. How many creases does it take to leave one mark?

Try $\{0,1,3,4\}$. Crease at $2$, then at $1.5$. Now try $\{0,1,3,7\}$. It also has four marks, but its six pair sums are distinct. A first crease can merge only one pair, so a second crease cannot finish. The relevant symmetry is pairing about a common center, and the choice of center also changes which pairings will be available next.

The strongest familiar explanation comes from additive combinatorics. Read the folds backward and each crease offers two reflected preimages. Expanding these choices puts the original marks inside a translate of a signed sumset with one generator per crease. But some formal choices pass through negative intermediate distances, so the sumset alone ignores a constraint of the strip.

I propose to quantify the cost of that constraint. Can a set fit inside a signed sumset with $k$ generators while requiring arbitrarily more than $k$ creases, or can we always choose an order that keeps the overhead bounded?

<a id="q05"></a>

## Q05 · Which Segments Can Share a New Point?

Given a finite metric space, call a collection of pairs *pierceable* if one can add a single point that lies metrically between the endpoints of every pair in the collection. The move turns a question about the interior of segments into a question about which segment interiors can be realized together.

Try six points (x_i,y_i), with indices modulo three. Set (d(x_i,y_i)=1), set (d(x_i,y_{i+1})=1.1), and give every other distinct pair distance (0.9). Ask the new point to lie on all three segments (x_i y_i). If its distance to (x_i) is (t_i), its distance to (y_i) must be (1-t_i). The cross distances force (t_i − t_{i+1} ≥ 0.1), an impossible circuit. Try just two segments by assigning their (t_i) values (0.55) and (0.45) in cyclic order and giving the remaining two points distance (0.65).

The familiar explanation is tight-span geometry and linear feasibility. The proposed research asks which simplicial complexes arise as pierceability complexes, and whether the metric restricts how their minimal obstructions can overlap.

<a id="q06"></a>

## Q06 · When a Hidden Junction Shows Through

Give each spoke of a three-terminal star energy (t^2+\varepsilon t^4), where (t) is the voltage drop and (\varepsilon>0). Measure the star from outside by fixing the terminal voltages and minimizing over the hub voltage. Compare it with a triangle whose edges have energy (t^2/3+\varepsilon t^4/9).

Try terminal voltages ((-1,0,1)). Symmetry pins the hub at zero, and both networks give (2+2\varepsilon) exactly. Now try ((-1,-1,2)). At hub voltage zero the energies still agree, but the derivative with respect to the hub voltage is (-24\varepsilon). Letting the hub move lowers the star’s energy at order (\varepsilon^2).

Ordinary star–triangle reduction explains the quadratic match. A polynomial identity explains why the quartic match extends to every voltage triple at first order. The question is how long this concealment can last. I propose studying the first power of (\varepsilon) at which a network’s minimized energy can no longer be written as a sum of functions of terminal voltage differences, one function per pair. Can the arrangement of hidden junctions predict that order, or can their effects cancel across an entire network?

<a id="q07"></a>

## Q07 · Debts That Remember Their Order

Give each event in a finite partially ordered set a short word in (a,b,a^{-1},b^{-1}). Execute the events in any order that respects precedence. After each event, append its word to the ledger and cancel adjacent inverse pairs until none remain. A schedule settles if its final ledger is empty. Its cost is the largest reduced ledger length observed after an event. How small can that cost be?

Try four events. Both issues, (a) and (b), must precede both repayments. Issue (a) first, then (b). Repaying (b) first settles at cost two. Repaying (a) first leaves the commutator (aba^{-1}b^{-1}), even though each account balances separately. Now add the precedence rule that (a) must be repaid first. Can changing the issue order rescue settlement?

The closest familiar model is precedence-constrained scheduling with a stack. Here a single event can pop several letters and then push several more, and either sign can initiate a debt. I would start with two chains of events and ask whether bounded ledger cost permits a polynomial-time algorithm, then test how the running time depends on the cost bound.

<a id="q08"></a>

## Q08 · Who Owes the Missing Triangle?

Suppose each arrow in a ledger is a one-dollar debt, and everyone owes as much as they are owed. A clearing move erases the three arrows of a directed triangle. Three people who owe each other in a loop can clear immediately. Can a larger ledger clear whenever every debt belongs to some triangle?

Try five people numbered modulo five. Each owes one dollar to the people one and two places ahead. Every arrow lies in a triangle, but each triangle uses one step of size one and two steps of size two. The ledger has five of each. Even erasing fractional amounts around triangles cannot reconcile that mismatch.

I propose studying ledgers that pass the stronger test. Assign nonnegative weights to triangles so that the weights through each arrow sum to one. Can bounded local changes turn such a fractional clearing into an actual one? The familiar explanation is exact cover, whose fractional relaxation can have an integrality gap. The question is how much of that gap survives when the sets must be directed triangles of a balanced ledger, and what small configurations force it.

<a id="q09"></a>

## Q09 · Pausing a Color

In a proper three-coloring of a graph, pause a vertex by erasing its color and suspending its incident constraints. Recolor the other vertices one at a time, then restore the paused vertex to its original color. How much can a pause change if we count how long the vertex stays blank?

Try a triangle colored (1,2,3). Pause the (1), send the (2) through (1), and swap the two remaining colors in three moves. The missing color acts as a temporary spare. Now try the cycle colored (1,2,3,1,2,3). Pause the first vertex and try to reach (1,3,2,1,3,2). Here the same pause reverses the winding of the entire coloring around the color triangle. Any ordinary recoloring preserves that winding.

The familiar explanation is that erasing one vertex cuts the cycle into a path, whose three-coloring reconfiguration graph is connected. That settles reachability and leaves a quantitative question. For a fixed paused vertex, when does restoring a coloring with a prescribed change in cycle winding require far more recolorings than the number of vertices that end up changing color?

<a id="q10"></a>

## Q10 · The Creases of a Resistor Network

Give the labeled boundary vertices of a resistor network arbitrary voltages and let the interior voltages equilibrate. Now imagine an observer who sees only the creases in voltage space. An edge draws a crease wherever its endpoints have equal voltage. Keep the resulting hyperplanes, erasing their edge labels and multiplicities. How much of the network can this observer recover?

Try a star with three unit resistors and boundary voltages (a,b,c). Its center sits at their mean, so one crease is (2a=b+c). Draw all three on the plane (a+b+c=0), then double one conductance and see which line stays put. A triangle on the same boundary draws a different picture, although suitable triangle conductances reproduce the star’s boundary currents for every voltage assignment.

The strongest familiar explanation is that this is a hyperplane arrangement obtained by restricting the graphic arrangement to the space of harmonic voltages. The inverse question is whether that restriction remembers the graph that produced it. We propose starting with trees whose leaves are the boundary and whose interior vertices have degree at least three. Can their unlabeled creases recover both the branching and the conductance ratios?
