# Call 02 · Five words, ten proposals

Each pair of authors started with the same word. The pitches below preserve what the reviewers read, before mathematical checks. The [prompt comparison](02-review.md) gives the assignments, paired votes, and follow-up results.

| ID | Seed | Proposal |
|---|---|---|
| D01 | beside | [Can a Graph Tell Its Left from Its Right?](#d01) |
| D02 | leftover | [The Leftover Between Two Tilings](#d02) |
| D03 | borrow | [How Many Vertices Can Borrow Blue?](#d03) |
| D04 | leftover | [The Missing Leftover](#d04) |
| D05 | arrive | [The First Arrival That Remembers](#d05) |
| D06 | twice | [The Third Beat on a Twelve-Hour Clock](#d06) |
| D07 | twice | [Can Two Shifts Detect a Hole?](#d07) |
| D08 | borrow | [Borrowing Bits from a Future Decoder](#d08) |
| D09 | arrive | [How Many Rooms Must Change Their Winner?](#d09) |
| D10 | beside | [The Extra Order in a Shared Gap](#d10) |

<a id="d01"></a>

## D01 · Can a Graph Tell Its Left from Its Right?

Take a closed walk in a graph. At each stop, call a neighbor lateral if it is neither the previous nor the next stop. Match the lateral neighbors at consecutive stops by edges of the graph. Each perfect matching transports the lateral neighbors across one step. When every step admits a matching, ask whether some choice of matchings brings every lateral neighbor back to itself.

Try drawing a strip with three rows and four columns. Join consecutive columns along each row and join consecutive rows within each column. Close the strip by joining the last column to the first, reversing the row order at the seam. On the middle-row circuit, each matching is forced, and the two lateral neighbors exchange places. Now add both cross-edges between the outer rows of one pair of consecutive columns. Can you erase the exchange by choosing a different matching there?

The familiar explanation is permutation holonomy. A fixed choice of matchings already gives a discrete connection along the walk. The research question is whether the *set* of available matchings admits compact certificates for when a circuit forces a twist, even though no individual step forces a particular transport.

<a id="d02"></a>

## D02 · The Leftover Between Two Tilings

A board can be perfectly tiled in two ways and still have an unavoidable leftover. It appears during the passage from one tiling to the other. Allow one move at a time, either lifting a tile or placing one on vacant squares. Define the vacancy barrier between two perfect tilings as the smallest peak number of vacant squares along any such passage.

Try straight trominoes on a three-by-three square. To get from three horizontal bars to three vertical bars, look at the instant before the first vertical bar goes down. It crosses all three horizontal bars, so all nine squares must be vacant. Can straight trominoes force arbitrarily large barriers on simply connected boards?

The most serious familiar explanation is a large indivisible relation between tile placements. The difference between two tilings is an integer relation among their incidence vectors, and a Markov basis gives exchanges that connect all tilings. But a large exchange need not entail a large vacancy barrier if its pieces can be threaded through intermediate partial tilings. I propose studying when such relations force simultaneous vacancies, and when a few vacant squares can serve repeatedly.

<a id="d03"></a>

## D03 · How Many Vertices Can Borrow Blue?

Start with a connected bipartite graph properly colored red and green. Swap the two colors by recoloring one vertex at a time, keeping the coloring proper at every step. At most k vertices may borrow blue at once. How small can k be?

Try a square. Color two opposite vertices blue, flip the other two, then return the borrowed color. On a hexagon, try to get past the first flip with only two blue vertices. The first flip needs both neighbors blue, and each of those neighbors now sits between a flipped vertex and an unflipped one. Three loans suffice if you put one entire side in blue.

At every stage, the blue vertices separate the vertices that still have their original color from those that have switched. The closest familiar explanation is a graph search with a moving vertex separator. Here the separator itself must be independent. I would test whether an optimal recoloring can always avoid sending a vertex back to its original color after its first flip. A counterexample would show that even with a single borrowed color, reversing progress can reduce the peak number of loans.

<a id="d04"></a>

## D04 · The Missing Leftover

Write a word in (A,B,C). Erase any three consecutive letters containing one of each, then close the gap. Keep going until no move remains. Which lengths can the final word have?

Try `AABBCACBC`. Erasing `ACB` leaves `AABBCC`, where play stops. Erasing `BCA` instead lets you erase everything. Check every possible first move by hand and you’ll find that a leftover of length three is impossible. Can a word have just two possible terminal lengths, zero and (3m), for arbitrarily large (m)? Juxtaposing copies is a tempting construction, but even independent copies would allow intermediate totals. The choices have to affect one another.

The familiar explanation is nonconfluence in a terminating string-rewriting system. Overlapping erasures explain how two plays diverge, and an interval grammar can track which gaps can disappear. The question is whether an overlap can force a choice whose effect grows with the word, or whether every sufficiently large difference in terminal lengths must contain an attainable intermediate length.

<a id="d05"></a>

## D05 · The First Arrival That Remembers

A destination can forget the order of every shorter journey and still remember the order of yours. Pick a starting state and a list of moves, each its own inverse. Call the list critical if every proper sublist ends at the same state in every order, but the full list has two orders with different endpoints.

Try this on a cube. Start at 000 and let the three moves flip one coordinate each. In the first move, replace the swap between 011 and 111 with two fixed points. Check the three pairs, then compare starting with the first move and ending with it.

The familiar explanation is noncommutativity. An adjacent swap must change the endpoint somewhere, and criticality puts that swap at the end. Criticality asks how many distinct moves are needed to reach a state where that swap matters. If two subsets of that prefix reach the same state, reversibility lets you cancel their symmetric difference and witness the swap with fewer moves. A critical list of length n therefore needs at least 2ⁿ⁻² states. The cube uses 2ⁿ. I propose determining the minimum and classifying the systems that attain it.

<a id="d06"></a>

## D06 · The Third Beat on a Twelve-Hour Clock

A rhythm can have a perfect echo and still be impossible to identify from that echo. Put beats at a set of positions on a clock. For each delay, count how often a beat is followed by another beat exactly that many ticks later. The resulting twelve numbers are what you learn by listening to two copies at every possible offset.

Try beats at {0, 1, 4, 6} and {0, 1, 3, 7}. In each rhythm the six unordered pairs give circular distances 1 through 6 exactly once. The echoes agree, though the rhythms differ even after rotations and reflections. Now count occurrences of three beats at offsets 0, 1, and 4. One rhythm gives one and the other gives zero.

The familiar explanation is Fourier phase retrieval. Pair counts retain the squared magnitudes of Fourier coefficients and discard their phases. I propose studying how little of the third-order data we need to restore what was lost. On a larger clock, can a fixed menu of three-beat patterns distinguish every pair with identical echoes? How does the smallest such menu grow with the clock size and number of beats?

<a id="d07"></a>

## D07 · Can Two Shifts Detect a Hole?

Draw a finite, edge-connected patch of squares on graph paper. Copy it one square to the right and erase every square covered twice. Do the same with a fresh copy shifted one square up. Call the patch doubly connected if each of the two resulting pictures is edge-connected.

Try the eight squares around the center of a three-by-three block. After the right shift, the middle row becomes a solid strip of four squares, joining the two surviving squares in each outer row. Symmetry handles the up shift. Now fill in the center and watch both pictures split. Can a patch with more than one square pass both tests without enclosing a hole? Count a hole as a finite edge-connected component of the unoccupied squares.

The familiar explanation is that each picture is a finite difference modulo two. Every run of occupied squares leaves two endpoints, and cumulative parity recovers the original rows or columns. The question is whether the ways those endpoints can join in two perpendicular directions force a hole in the recovered patch.

<a id="d08"></a>

## D08 · Borrowing Bits from a Future Decoder

A sender knows a secret. At each deadline, the receiver learns a pair of possible secrets and must identify the true one using the bits already sent. Give each deadline a graph whose edges are its possible pairs. The sender assigns each secret a binary string in advance. An edge at deadline (t) requires its endpoints’ strings to differ within the first (t) bits. How much does an early promise cost when you also have to keep a later one?

Try five secrets. At the first bit, require separation along the path (0-1-2-3-4). At the second bit, require separation among (0,2,4). Each deadline alone fits its bit budget, and the union graph is three-colorable. Yet the first deadline forces the three even vertices to share their first bit, leaving only two strings for them at the second.

Zero-error source coding with decoder side information gives the familiar explanation. What is the smallest uniform delay \(s\) that lets \(t+s\) bits meet every deadline \(t\)? Can this delay grow when every cumulative graph fits its own budget and each deadline introduces only a forest?

<a id="d09"></a>

## D09 · How Many Rooms Must Change Their Winner?

People enter a building in a single file. Each room posts a guest list and records only which listed person arrived first. Suppose the records conflict. Define the repair cost as the fewest rooms whose recorded winner must change to make one entrance order possible. How much of that cost can you certify from small groups of rooms?

Try guest lists `{a,b}`, `{b,c}`, and `{c,a}`, with winners `a`, `b`, and `c`, respectively. Any two records can stand. All three force a cycle, and changing one winner suffices. Now add a room listing all three, with winner `a`. Check which rooms can be repaired by changing their winner alone.

A room contributes precedence arrows from its winner to every other guest. Deleting rooms until the arrows are acyclic is equivalent to repair, since a topological order supplies new winners for the deleted records. The familiar explanation is feedback arc deletion, except that one changed record can remove an entire star of arrows. I would test when packing directed cycles that use disjoint rooms gives a sharp repair bound, starting with guest lists that are intervals in a common seating order.

<a id="d10"></a>

## D10 · The Extra Order in a Shared Gap

Two tasks can compete for the same place in a schedule and thereby create more schedules. Take a finite partially ordered set and set aside two incomparable tasks, $x$ and $y$. Fix one legal order of the remaining tasks. For each set-aside task, mark the gaps where it can be inserted alone, including the two ends. Multiply the two counts. Restoring both tasks gives exactly that product plus the number of shared gaps, since each shared gap permits two internal orders.

Try three tasks with the sole constraint $a<x$. After setting aside $x,y$, the order is just $a$. There are two independent gap choices and one shared gap, giving three schedules.

This is ordinary insertion counting, and each task’s allowed gaps form an interval. For three tasks, the common gap count is the smallest of their three pair counts. For a fixed set-aside antichain, average the shared-gap counts over legal orders of the remaining tasks. Can those pairwise averages predict the expected number of gaps shared by three tasks? If they cannot, how far apart can two examples with identical pairwise averages be?
