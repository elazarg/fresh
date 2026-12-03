# Independent screen of D05 and D03

## D05, first arrival that remembers

The cube example is valid. With left-to-right moves, \(123\) reaches \(111\) while \(231\) reaches \(011\). Every proper subset behaves as on the ordinary cube, since crossing the modified edge requires having already used both other coordinate flips. The proposed prefix bound \(2^{n-2}\) is valid but not sharp. There is an exact minimum, and a stronger characterization based on the number of full endpoints.

Let \(F\) be the \(n\) move indices and \(x_S\) the shared endpoint of the proper subset \(S\). Write \(g_i\) for the involution for index \(i\). For \(S,S\triangle\{i\}\) both proper,
\[
g_i x_S=x_{S\triangle\{i\}}.
\]
For adding an index this follows from proper-subset order independence. For deleting the index it follows from the same equation and involutivity. The adjacent-swap argument in the proposal works because a swap with a nonempty suffix first compares two orders of a proper prefix, so applying that common suffix cannot separate the endpoints.

Suppose \(x_A=x_B\) with \(D=A\triangle B\ne\varnothing\). Apply the edge equation simultaneously to \(S\) and \(S\triangle D\) along any path avoiding \(F\) and \(F\triangle D\). For \(n\ge3\) the cube with these two vertices removed is connected. Split along a coordinate in \(D\). Each half is a cube minus one vertex and therefore connected, and at least one edge between the halves survives. Consequently \(x_S=x_{S\triangle D}\) everywhere both labels are proper.

A full endpoint depends only on its last move \(i\), and equals \(y_i=g_i x_{F\setminus\{i\}}\). If \(D\ne\{i\}\), then \(y_i=x_{F\triangle D}\) by the propagated equality and the same edge equation. Thus if \(|D|\ge2\), every \(y_i\) agrees, contrary to criticality. Two different singleton collapse directions would give \(x_\varnothing=x_{\{i\}}=x_{\{j\}}\), hence a forbidden two-element collapse. There is at most one collapse coordinate.

Without collapse there are at least \(2^n-1\) states. With a single collapse coordinate \(i\), every proper profile identifies exactly with its counterpart omitting \(i\), giving the ordinary \((n-1)\)-cube. The other moves flip its ordinary coordinates and leave this subspace of states invariant. The move \(i\) fixes all its vertices except the top \(x_{F\setminus\{i\}}\), because its image there is the sole remaining full endpoint that could differ. It must swap the top with a **new state**, since every other cube vertex is fixed by it.

Hence the minimum is \(2^{n-1}+1\) for \(n\ge3\), attained uniquely up to relabeling by that cube plus one spare state. The other moves fix the spare when there is just one. For any proper list containing the exceptional move, at least one ordinary coordinate flip is absent, so that move has no effect. For the full list, placing the exceptional move last or earlier gives different endpoints. For \(n=2\) the minimum is three, witnessed by two overlapping transpositions, since all involutions on at most two states commute.

A sharper structural question also has an exact answer. For exactly \(k\) distinct full endpoints and \(n\ge3\), the minimum is
\[
\begin{cases}
2^{n-1}+1 & k=2,\\
2^n & 3\le k<n,\\
2^n-1 & k=n.
\end{cases}
\]
Indeed \(k\ge3\) rules out collapse. With exactly \(2^n-1\) states, the missing top vertex leaves precisely one unpaired vertex \(x_{F\setminus\{i\}}\) for each involution \(i\). Fixing each such vertex makes all \(n\) full endpoints distinct. For intermediate \(k\), add one spare and pair it with the unpaired vertex for each of \(n-k+1\) chosen moves. Leave the unpaired vertices of the other moves fixed.

This uses a partial cube of **reachable states from a designated start**, with local diamonds on all proper move subsets. Trace monoids formalize a globally declared independence relation, while the proposal observes a failure only in a particular reachable context. The local update-order notes concern global identities for idempotent overwrites. Neither statement gives an involutive state-count bound. The search located the general cubical and trace frameworks but did not establish priority for this specific extremal statement. [Cartier and Foata](https://ftp.gwdg.de/pub/misc/EMIS/journals/SLC/books/cartfoa.html) · [Husainov, Cubical Sets and Trace Monoid Actions](https://pmc.ncbi.nlm.nih.gov/articles/PMC3885273/) · [Local update orders](../../../programs/update-orders/NOTES.md)

## D03, borrowing blue

The square needs two loans and two suffice. The first original-to-switched vertex must have every neighbor blue, so it cannot switch from blue itself and needs at least two blue vertices. On a hexagon the first switched vertex leaves both its blue neighbors adjacent to one original and one switched vertex. Neither can be released. The only vertex adjacent to both borrowers is the one just switched. With two loans the only way forward is to undo that flip. On every even cycle of length at least six, three suffice by growing one switched interval, borrowing one vertex ahead and releasing the old boundary borrower after each forward flip.

There is an exact reduction that also settles the proposed monotonicity question. For a connected bipartite graph with at least one edge, let \(H_A\) be the graph on side \(A\) joining vertices with a common neighbor in \(B\), and define \(H_B\) similarly. The optimum is
\[
1+\min\{\operatorname{pw}(H_A),\operatorname{pw}(H_B)\}.
\]
In particular a minimum-peak recoloring can always avoid reverting a switched vertex.

To see it, lift any recoloring path to integer heights initialized at \(0\) on \(A\) and \(1\) on \(B\), with adjacent heights differing by \(1\) and color determined modulo \(3\). A legal single recoloring has neighbors of one common color. Their heights agree because the two neighbor-height choices have distinct residues modulo \(3\). Reflect the vertex height across their common height, changing it by \(\pm2\). Connectedness and height parity imply that a color-swapped lift ends at heights \(4+6k\) on \(A\) and \(3+6k\) on \(B\). Clamp the entire path coordinatewise between its start and the nearer final lift in its direction. Use \((4,3)\) above or \((-2,-3)\) below. Minima and maxima preserve the edge Lipschitz bound, and parity gives absolute adjacent difference one. Bounds are original or switched colors, so clamping never increases the number of blues. After clamping, exactly one side can ever use blue. For the increasing case it is \(A\), at height \(2\), while \(B\) has only heights \(1,3\).

For the lower bound, view the blue vertices of that one side \(A\) as guards in ordinary node search on \(H_A\). Two vertices in A sharing a neighbor cannot have opposite nonblue statuses because the shared \(B\)-vertex never uses blue. In the node-search model, both guarded endpoints clear an edge. Inductively every edge incident to a switched vertex is clear. When a guard is released to switched, its edges to still-guarded neighbors have just been cleared and its other neighbors are already switched. When a guard is released to original, it has no switched neighbor. Contamination never crosses the separator of guards into the switched side. All vertices end switched, so classical node search supplies the lower bound \(\operatorname{pw}(H_A)+1\). If \(H_A\) is a singleton, at least one loan follows directly from the original graph having an edge.

For the upper bound, fix a path decomposition of \(H_A\). Each \(b\in B\) has a neighbor clique in \(H_A\), so pick a bag containing it and flip the vertices of \(B\) in order of their chosen bag indices. Borrow blue at \(a\in A\) just before its first neighboring flip and switch it from blue just after its last neighboring flip. At the flip of \(b\) every occupied borrower lies in \(b\)'s bag by the interval condition for bags. The recoloring is proper and monotone. The construction works either way, establishing the formula. An isolated one-vertex graph uses zero loans.

Thus the original independent-separator question reduces through the height lift to unrestricted classical search on a half-square. The height method is standard in \(3\)-coloring reconfiguration, and the search number is a classical pathwidth characterization. The precise capacity reduction is the part checked here. [Cereceda, van den Heuvel and Johnson](https://doi.org/10.1002/jgt.20514) · [Johnson et al. on height functions](https://arxiv.org/abs/1403.6347) · [Kirousis and Papadimitriou, Searching and pebbling](https://www.sciencedirect.com/science/article/pii/0304397586901465) · [Kinnersley on vertex separation and pathwidth](https://www.sciencedirect.com/science/article/pii/002001909290234M)
