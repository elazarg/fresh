# A stack with several possible inverse letters

Ordinary free-word reduction scans left to right. If the new letter is inverse to the stack top, it pops that top. Otherwise it pushes the new letter. Give the alphabet an arbitrary undirected graph $G$, where an edge means the two letters may cancel. Loops are allowed. A letter may now have several possible partners or none. The unchanged stack can leave letters even when another order of legal cancellations erases the whole word.

An independent task arises when a legal cancellation is also available backwards. Given two words, **what is the minimum number of local edits needed to transform one into the other?** One edit inserts a compatible pair in either order into one gap or deletes a compatible pair at adjacent positions. The alphabet and its graph stay fixed. The answer is a weighted noncrossing matching, and an optimal history needs at most two temporary positions beyond the longer endpoint. [Distance implementation and exhaustive tests](check_pair_edits.py)

## When the literal stack recognizes all erasures

The following three conditions are equivalent.

1. For every word erasable solely by deletions, the stack finishes empty.
2. Whenever $a$ and $c$ have a common neighbor, they have identical neighborhoods.
3. Every nonisolated connected component is either a complete bipartite graph with no loops or a complete graph bearing a loop on every vertex.

If condition 2 fails, choose $a$–$b$–$c$ and a letter $z$ adjacent to $a$ but not $c$, interchanging the names $a,c$ if needed. The stack on $abcz$ cancels $ab$ and retains $cz$. Deleting $bc$ first exposes $az$ and cancels everything. Thus every failure of this universal recognition contract has a four-letter witness, the minimum possible size. Every word the stack erases has a literal deletion certificate.

Condition 2 is the same difunctionality condition on a letter relation that appeared in the [prefix-table string search audit](strings.md). For the stack, a complete bipartite component represents a pair of opposite types.

For the graph characterization, along an even walk consecutive two-step moves preserve the neighborhood by condition 2. In a nontrivial bipartite component this equates the neighborhoods within each side, forcing all cross edges. An odd cycle allows every two vertices to be linked by an even walk, so all have the same neighborhood and the component must be complete with loops. Conversely these components visibly satisfy condition 2.

In a complete bipartite component use two letter types, one for each side, inverse to each other. In a complete looped component use one self-inverse type. Isolated unlooped letters have no inverse. Two types cancel according to the usual free-word rule, so every deletion leaves the reduced type word unchanged. One direct verification of this familiar fact is to scan an adjacent inverse pair from any reduced stack. A push followed by a pop restores it; a pop followed by a push also restores it because the preexisting stack was reduced. Thus a word admitting a full deletion must reduce to empty.

More generally, on any graph one can preprocess a qualitative streaming test for equivalence under insertion and deletion. Identify letters connected by an even walk. Allow cancellation between the classes connected by an odd walk. The resulting type alphabet has exactly the inverse pairs, involutions and isolated letters just described. Each added type equality is implementable by the two-step replacement below, and every new cancellation is implementable along an odd walk. Hence equality of reduced type words is necessary and sufficient for local edit reachability. This decoder forgets the actual cost of changing one equivalent letter into another. The next result recovers that cost.

## Exact edit distance

Let $d_0(a,b)$ and $d_1(a,b)$ be the minimum lengths of even and odd walks from $a$ to $b$ in $G$. Give an impossible walk infinite cost and allow a zero-length even walk at each letter. These distances are shortest paths on two copies of the graph, switching copies on every step.

Place the input word $u$ along the bottom of a rectangle and the target $v$ along the top, both from left to right. In cyclic boundary order this reads $u$ followed by the reversal of $v$. Match every boundary position once, without crossings. For an arc between letters $a,b$ use weight $d_1(a,b)$ when both endpoints lie on the same side, and $d_0(a,b)$ when they lie on opposite sides. The empty matching has weight zero.

**Theorem.** The graph distance between words under the pair edits equals the minimum total weight of these matchings. No finite-weight matching means the transformation is impossible. Whenever it is possible there is a shortest edit history in which no intermediate word exceeds $\max(|u|,|v|)+2$ letters.

**Lower bound.** Draw the positions through time as strands that never cross. At an insertion connect the two newborn strands by a cup. At a deletion join the two dying strands by a cap. This is possible because both operations are adjacent and all other positions keep their order. Each component is a boundary-to-boundary arc or a closed loop. Following an arc, its letter changes across one graph edge at each cup or cap. The time direction reverses each time. Bottom-to-bottom and top-to-top arcs have odd numbers of turns; a through arc has an even number. Their boundary pairs form a noncrossing perfect matching and the sum of their weights is at most the number of edits.

**Upper bound.** A length-two walk $a$–$x$–$b$ replaces $a$ by $b$ in two edits: insert $xb$ just after $a$, then delete $ax$. Repeating this operation realizes any even walk, independent of neighboring letters and holding at most two extra positions at a time. For an odd walk of length $2j+1$, two adjacent endpoints can be erased in $2j+1$ edits: convert the first by its initial $2j$ steps until it neighbors the second, then delete the pair. Reverse that construction to create the pair.

In a noncrossing matching, through arcs preserve order. Each bottom-to-bottom arc lies wholly in a gap between consecutive through endpoints, including the exterior gaps. Erase the nested pairs in these gaps from the innermost out. Convert the surviving letters in place along their through arcs. Finally create the top-only gaps by reversing their erasing histories. Every arc is charged its exact weight. During bottom erasure the baseline length only decreases, conversions leave it unchanged, and top creation is the reverse of an erasure starting at $v$. This proves the peak bound. It is sometimes necessary: for the path $a$–$b$–$c$–$d$, input $ad$ has to increase from length two to four before an edit can remove either original letter.

If every undirected graph edge carries a nonnegative cost charged identically for insertion and deletion, the same argument uses minimum-weight walks of each parity. The proof still constructs an optimal edit history within the same space bound.

**Computing it.** On a boundary interval, pair its first vertex with each possible later partner and minimize the sum of the arc weight, the inside interval cost and the remaining interval cost. Empty intervals cost zero and odd intervals have infinite cost. This is the standard noncrossing-matching recurrence. For total boundary length $L$ its running time is $O(L^3)$ and its space is $O(L^2)$ after the graph distances have been computed. Thus the established interval algorithm gives the shortest number of primitive operations in a different rewriting model. [Nussinov, Pieczenik, Griggs and Kleitman, *Algorithms for Loop Matchings*](https://doi.org/10.1137/0135006)

## The worst erasable word of each length

Suppose $G$ has at least one edge, and let $D$ be the largest finite value of $d_1(a,b)$. Among length-$2m$ words equivalent to the empty word, the greatest shortest edit distance is exactly $mD$. Every such word has a finite matching with $m$ arcs, each costing at most $D$. For the reverse bound choose letters attaining $D$ and take $(ab)^m$. Every arc in a noncrossing perfect matching encloses an even number of positions, so each joins opposite index parities and costs exactly $D$. Matching the consecutive pairs shows this word is erasable with insertions allowed.

Every erasing history has $m$ more deletions than insertions. Consequently the greatest minimum number of inserted pairs at length $2m$ is $m(D-1)/2$. On the four-letter path above, $(ad)^m$ has no legal first deletion, yet erases in exactly $3m$ edits using $m$ insertions and at most two temporary positions. Its repair cost grows without increasing peak scratch space.

## Checks and prior work

Run `python3 -B complexity/algorithm-first/off-contract/check_pair_edits.py`. The checker compares the formula with breadth-first search using only literal adjacent insertions and deletions, for all pairs of words through length three and every undirected three-letter graph including optional loops. It allows the two extra positions at each endpoint-size bound, and separately allows four extra positions on the binary alphabet. It checks the greedy criterion through length four and the sharp extremal cost through length six.

Planar diagrams for local tensor operations and dynamic programming over noncrossing matchings are established techniques. Free-group cancellation norms also have efficient algorithms for a different edit cost, the number of individual letters deleted to trivialize a word. The candidate result here is the parity-weight formula for the stated symmetric pair insertion/deletion distance, including its two-position bound and its exact extremal cost. Historical priority remains open. [Joyal and Street, *The Geometry of Tensor Calculus II*](https://maths.mq.edu.au/~street/GTCII.pdf) · [Brandenbursky et al., *Cancelation norm and the geometry of biinvariant word metrics*](https://arxiv.org/abs/1310.2921)
