# Call06 N03 · The Leaf That Gets Carried

Every matching fiber is connected by silent rotations. Contracting the fibers gives the classical flip graph of convex noncrossing perfect matchings, so every matching walk lifts even from a prescribed initial tree. There are two different answers about the delay at a single turn of that walk.

- If both rotation witnesses can be chosen for that turn, **four silent rotations suffice, and four are sometimes necessary**. The general reduction is geometric, and the sharp constant uses an exhaustive check on polygons of at most eight sides.
- If the incoming rotation has already fixed the arrival tree, the worst-case delay is **linear in the leaf count**. With $n\geq 6$ even, an explicit example requires at least $n-3$, and the fiber argument below gives a universal upper bound of $6(n-2)$.

The first result optimizes one pair of successive reconnections. In a longer walk the same effective rotation has to serve at both adjoining turns. Connectivity gives a lift with linear delay at every turn. Whether a uniform bound holds when choosing the lifts of a whole prescribed walk jointly remains open in this note.

## The fiber as a family of triangulations

Put the $n$ leaves on the respective sides $(0,1),\ldots,(n-1,n)$ of a convex $(n+1)$-gon. Side $(n,0)$ is the root side. A subtree on leaves $i+1,\ldots,j$ corresponds to the side or diagonal $(i,j)$. This is the standard bracketing–triangulation correspondence. [Pilaud, *Geometric Graphs, Triangulations and Polytopes*](https://www.lix.polytechnique.fr/~pilaud/enseignement/MPRI/notesCoursMPRI22.pdf)

Draw a noncrossing matching $M$ as chords joining the leaf-side midpoints. Let $D_M$ be the dual tree of the complementary regions, with one edge per matching arc. Label each polygon vertex by its region in $D_M$. Call a diagonal admissible when its two labels have tree distance at most one. This distance counts exactly the matching arcs with one endpoint on each side of the diagonal. In particular the root side has equal labels.

**Fiber characterization.** The triangulations evaluating to $M$ are exactly the triangulations using admissible diagonals.

For necessity, at most one leaf can leave any subtree unmatched. For sufficiency, label each triangle by the labels of its three vertices. Three pairwise equal-or-adjacent labels in a tree are either all equal or take two adjacent values. In the latter case exactly two triangle sides separate the values. Join those two sides by a segment representing the corresponding edge of $D_M$. Across adjacent triangles the segments join to give the original matching. For each edge of $D_M$, the corresponding segments can have no closed component because the triangle adjacency graph is a tree, and the only two endpoints available are the original leaf sides of that edge. The bottom-up cancel/carry rule traces these very segments. Independently, drawing the cancel/carry rule as at most one normal segment per triangle gives noncrossing output for every tree. The same model works in a cyclic polygon with a leaf on *every* side. Root at any one of its sides and pair the final carry from the other sides to the root leaf.

One useful extension fact is that every dissection by admissible diagonals can be completed with admissible diagonals. On the boundary of any remaining polygon the labels trace a closed walk in a tree, with possible holds. There are either consecutive equal labels or an immediate backtrack. In the first case remove one of the two equal vertices as an ear. In the second case remove the middle vertex as an ear. The new side in either case is admissible. Repeat until the polygon is triangulated. In particular every noncrossing matching occurs. The associahedron also gives a cell complex on the fiber. A face determined by a partial dissection belongs to this complex exactly when all its completions use admissible diagonals. Equivalently, every cell of the dissection has pairwise equal or adjacent corner labels.

## Connectivity and linear diameter

For a matching arc $e=(p,q)$ with $p<q$, prescribe the two chords $(p-1,q)$ and $(p,q-1)$ wherever they are genuine diagonals. These run along the two sides of $e$. Each has equal endpoint labels. The prescribed chords are mutually noncrossing. In fact each matched pair of polygon sides lies in the quadrilateral they enclose, or in a triangle when the two sides meet. Every other cell is monochromatic. Each cell therefore has all its diagonals admissible, and the triangulations containing the prescribed cuts form an ordinary associahedron face, a product over the cells.

To insert one prescribed chord $s=(x,z)$ for $e$, sweep from $x$. Until $s$ is present, flip the edge $u v$ opposite $x$ in the triangle that $s$ first enters. Every admissible edge crossing $s$ has its endpoint labels on opposite sides of $D_M-e$. Thus it is labeled by the two ends $A,B$ of $e$, with $x$ of one of these colors. The vertex $w$ across $uv$ has a label at distance at most one from both $A$ and $B$, so its label is $A$ or $B$. The new diagonal $xw$ is admissible and shares $x$ with $s$. This removes a crossing and preserves any prescribed chord already inserted.

Charge the flips for $e$ to diagonals with distinct labels $A,B$. One sweep can recycle such diagonals by adding diagonals incident to its starting vertex, but each newly added diagonal survives that sweep. No sweep for another matching arc can create or remove an $A,B$ diagonal. Consequently the two sweeps for $e$ cost at most twice the initial number of $A,B$ diagonals. Summing gives at most $2(n-2)$ rotations from any triangulation to the prescribed face. Within that face, fans in the cells give paths of length at most $2(n-2)$ between any two triangulations. Concatenation gives the bound $6(n-2)$ on fiber diameter.

The same proof works in the cyclic model. At a matched pair of sides straddling the root, use the same two cuts defined by the corners of the matched sides.

## Reconnections and the quotient

For a rotation $((AB)C)\leftrightarrow(A(BC))$, list the parities of the three block sizes. The only effective case is when all three blocks are odd. The two local pairings are $ab,cd$ and $ad,bc$ in cyclic order, where $a,b,c$ are their carried leaves and $d$ is the external leaf that meets the resulting carry. This can also be read in a quadrilateral. Each of its four sides is crossed by one matching arc, giving one incident strand per side. The original diagonal is crossed zero times and its replacement is crossed twice by the original matching. The flip swaps the two planar ways of joining the four incident strands. If any side carries no strand, a rotation in the quadrilateral is silent.

Two arcs can reconnect exactly when their edges in $D_M$ share a region. The connecting portions of the alternate arcs can be drawn inside that common region. If the arcs have no common region, an intervening matching arc separates them and any alternate connection crosses it. This is the usual two-edge flip in a convex noncrossing matching. [Hernando, Hurtado and Noy, *Graphs of Non-Crossing Perfect Matchings*](https://link.springer.com/article/10.1007/s003730200038) · [Milich, Mütze and Pergel, *On flips in planar matchings*](https://doi.org/10.1016/j.dam.2020.10.018)

Here is a compression that both realizes every such flip and controls the choice of two successive witnesses. Take a connected set $S$ of $k\geq 2$ edges of $D_M$, with $2k$ corresponding leaf-side endpoints around the boundary. Between every two consecutive selected leaf sides, choose a corner adjacent to one of the selected sides in that sector. Either corner facing into the sector has the same label in $S$. Indeed the intervening boundary walk crosses only edges outside $S$, and every component after removing the edges of $S$ meets its vertex set in exactly one vertex. The chosen corners form a $2k$-gon with one selected endpoint in the boundary interval cut off by each core side. Its label sequence is exactly the contour walk of $S$. Thus the core sides are admissible, a triangulation of the cyclic matching on the selected endpoints is admissible in the original polygon, and every silent or effective flip inside the core lifts with an unchanged outside triangulation. In the effective case the four incident strands at the flip belong to exactly the four selected leaf sides involved in the cyclic flip, since no other matching arc crosses a core side.

For a single reconnection, use $k=2$. The core is a quadrilateral with the desired effective flip, and the outside has an admissible triangulation by the extension fact. Surjectivity, this construction, and fiber connectivity prove the graph quotient and path-lifting statements. The known quotient diameter for $n=2m$ is $m-1$. In particular this is also the maximum, over pairs of matching fibers, of the minimum number of *effective* rotations required when silent rotations have zero cost. [Hernando, Hurtado and Noy, *Graphs of Non-Crossing Perfect Matchings*](https://link.springer.com/article/10.1007/s003730200038)

## Four silent rotations for a single turn

For the walk $M^-\to M\to M^+$, write $W^-,W^+\subseteq F(M)$ for the trees with a one-rotation neighbor over $M^-,M^+$, respectively. The optimized local delay is $\min_{T^-\in W^-,\,T^+\in W^+} d_{F(M)}(T^-,T^+)$.

Select the two arcs of $M$ participating in each reconnection. The union has at most four edges in $D_M$.

- If the union has two components, each component consists of the two edges for one reconnection. Their core quadrilaterals can be embedded simultaneously. An unselected matching arc separates their components, and the selected corners and their convex hulls lie on opposite sides of that arc. Both moves can be witnessed at the same tree.
- If the union is connected, use the $2k$-gon above with $k\leq 4$. A shortest silent route between cyclic witnesses lifts to a route of equal length inside the full polygon. The outside triangulation can be kept fixed for the entire route.

The cyclic problem is finite. Root at the last boundary side and enumerate binary trees on the other $2k-1$ sides, attaching the final carry to the root leaf. Group trees by matching, enumerate rotations, and run multi-source BFS in each fiber from the trees that can make each prescribed reconnection. For each pair of moves, minimize the distances over witnesses for the other move. The attached [checker](./leaves_check.py) gives the following exhaustive results.

| Core sides | Triangulations | Matchings | Maximum optimized delay |
|---:|---:|---:|---:|
| 4 | 2 | 2 | 0 |
| 6 | 14 | 5 | 0 |
| 8 | 132 | 14 | 4 |

For a sharp example in the original rooted model, take
$$
 (16,25,34,78)\ \longrightarrow\ (12,34,56,78)\ \longrightarrow\ (12,38,47,56).
$$
Here $ij$ denotes the pair ${i,j}$. The two witness sets each have 14 trees in the middle fiber of size 91. BFS gives minimum distance four. One shortest route removes and inserts the following diagonals in order, starting from the first witness set with diagonals $18,24,25,28,58,68$ in gap coordinates $0,\ldots,8$.

| Remove | Insert |
|---|---|
| $25$ | $48$ |
| $24$ | $38$ |
| $58$ | $46$ |
| $48$ | $36$ |

For a reproducible lower-bound check, the first witness set has the quadrilateral with cyclic corners $1,p,5,q$ where $p\in\{2,4}$, $q\in\{6,8,0}$. The second has $3,r,7,s$ where $r\in\{4,6}$, $s\in\{8,0,2}$. The only possible original diagonal of either quadrilateral joins its even corners. Some witness pairs have three common diagonals, so simply counting missing diagonals gives only a lower bound of three. The checker constructs both sets from the cancel/carry rule and computes the full silent distance of four by BFS.

Padding this example with adjacent matched pairs at the root gap preserves the lower bound. Contract the added boundary sides to recover the old polygon, keeping the root side. Contracting a polygon boundary edge in a triangulation gives a triangulation of the smaller polygon and sends every diagonal flip to a flip or a repetition. For the padded matching, the resulting labels are those obtained by contracting the additional dual edges, so every admissible diagonal projects to an admissible edge or a vertex. The four corners of a witness quadrilateral for either original move stay distinct, since they are in separate sectors between its four original leaf sides. Thus a shorter padded route would project to a shorter eight-leaf route.

## A prescribed arrival can cost linearly

Let $M=(12,34,\ldots,(n-1)n)$ with $n\geq 6$. In the gap polygon every even vertex has the same region label, and each odd vertex is the distinct leaf region of its adjacent matched pair. Use the fan at gap $2$ as the arrival tree. It belongs to $F(M)$ and is a genuine arrival after an effective rotation, because the fan contains the quadrilateral $2,3,4,5$ and exposes the reconnection of $34$ with $56$.

For the next reconnection request $12$ with $34$. Every witness quadrilateral has corners $1,2,3,q$, with $q$ an even gap in the complementary sector. Its sides $1q,3q$ cross every internal spoke $2v$ of the initial fan other than $2q$. Indeed the spokes to vertices strictly between $3$ and $q$ along that sector cross $3q$, and those strictly between $q$ and $1$ cross $1q$. At least $n-3$ of the initial $n-2$ diagonals must therefore be removed before the next effective rotation. This applies even when the outgoing witness can be chosen freely.

## Small cases and limits of the standard models

The six-leaf prompt $16,25,34$ gives exactly four trees, a square of silent rotations. With $X=(cd)$, the cyclic order of its vertices is
$$
 (a((b(Xe))f)),\quad ((a(b(Xe)))f),\quad ((a((bX)e))f),\quad (a(((bX)e)f)).
$$
Each consecutive pair, including the last and first trees, differs by one rotation.

Already at four leaves the fiber of $12,34$ has three vertices, forming a path in the associahedral pentagon. A pentagon has no face with three vertices. It contains the left and right combs, the bottom and top of Tamari, while $((a(bc))d)$ lies outside it. Hence fiber equivalence does not give a Tamari lattice congruence or even order-convex classes.

| Leaves | Trees | Matchings | Largest fiber | Max. optimized delay | Max. delay after prescribed effective arrival | Largest fiber diameter |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 | 0 | 0 | 0 |
| 4 | 5 | 2 | 3 | 0 | 0 | 2 |
| 6 | 42 | 5 | 15 | 0 | 4 | 4 |
| 8 | 429 | 14 | 91 | 4 | 6 | 7 |
| 10 | 4,862 | 42 | 612 | 4 | 8 | — |
| 12 | 58,786 | 132 | 4,389 | 4 | 10 | — |

The observed prescribed-arrival maximum $n-2$ for $n=6,8,10,12$ is stronger than the general lower bound by one. A sharp upper bound for that statistic was not established here. Reproduce both table calculations and the eight-leaf witness with `python3 leaves_check.py 12`.

## Orthogonal invariants and novelty

The product is the pure-vector restriction of the standard spin factor on $\mathbb R\oplus\mathbb R^d$, where
$$
 (s,u)\circ(t,v)=(st+\langle u,v\rangle,sv+tu).
$$
An even bracketed list of pure vectors evaluates to $\prod_{ij\in M}\langle v_i,v_j\rangle$ in the scalar part. An odd list also carries one vector, multiplied by the analogous product. This gives an $O(d)$-equivariant interpretation and explains the pairing diagrams. For $d\geq 2$, two different matchings give different pure-vector evaluations. Assign one pair in the first matching the vector $e_1$ at both ends and assign $e_2$ to every other leaf. The first product is one and the second is zero if it does not contain that pair. In $d=1$ every scalar pairing gives the same product. [McCrimmon, *A Taste of Jordan Algebras*, §3.6](https://old.math.nsc.ru/LBRT/a1/files/mccrimmon.pdf)

The Catalan objects, the inner-product contractions, and the matching-flip graph are standard. Temperley–Lieb diagrams record the output pairing and the local reconnection. The distinct mathematical content here is the connected associahedral lift, the reduction of a locally optimized turn to at most four matching arcs, and the resulting sharp separation between optimized and prescribed-arrival delay. A targeted search found related work on matching flips, colored triangulation flips, and spin-factor identities, but no reference for this specific projection or the sharp delay bound. Treat these as pilot results with a finite check and provisional novelty. The strongest concise version of the pitch is the four-versus-linear result, with whole-walk delay or the sharp prescribed-arrival bound as subsequent questions. [Hernando, Hurtado and Noy](https://link.springer.com/article/10.1007/s003730200038) · [Acharya, Mütze and Verciani, *Flips in colorful triangulations*](https://doi.org/10.4230/LIPIcs.GD.2024.30) · [Drensky and Koshlukov, *Weak polynomial identities for a vector space with a symmetric bilinear form*](https://arxiv.org/abs/1905.08351)
