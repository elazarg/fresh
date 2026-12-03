# The order of forgetting can decide whether history pays twice

Let \(H\) be a uniformly sampled element of a finite history set. A view is a deterministic map on histories. A payout of size \(a\) is a deterministic label in \([a]=\{1,\dots,a\}\), required to be uniform conditional on the current view and all earlier payout labels. Each payout is computed from the original history. The views specify the conditioning information against which uniformity is tested.

For views \(F,G\), a first payout \(X\) of size \(a\) must use each label equally often on every \(F\)-fiber. It can be followed by a payout of size \(b\) exactly when
\[
b\mid \bigl|\{h:G(h)=g,\ X(h)=x\}\bigr|
\qquad\text{for every }g,x.
\]
Necessity follows from equal counts for the \(b\) labels. For sufficiency, partition each nonempty joint fiber into \(b\) equal parts and assign one label to each part.

## A graph makes the two orders explicit

Let \(G\) be a finite simple \(k\)-regular graph with \(k\ge 2\) and at least one vertex. The histories are the flags \((v,e)\) with \(v\in e\). The two views reveal either the vertex or the edge.

**Vertex first, with payouts of sizes \(k\) and \(2\).** The first labels must be distinct on the \(k\) flags at a vertex. The two flags of an edge must have the same first label to leave a joint fiber of size two for the second payout. The common labels therefore give a proper \(k\)-edge coloring. Conversely, such a coloring supplies the first labels and any choice of distinct bits at the two ends of each edge supplies the second labels.

**Edge first, with payouts of sizes \(2\) and \(k\).** The bit must differ on opposite ends of each edge. It must be constant across the flags at each vertex, since a nonempty joint fiber at a vertex has to be divisible by \(k\). These bits give a bipartition. Conversely, a bipartition supplies the bit and numbering the flags at each vertex supplies the second payout.

On \(K_4\), the matchings \(\{12,34\}\), \(\{13,24\}\), and \(\{14,23\}\) supply the three edge colors. A triangle rules out a bipartition. Both one-stage payouts are individually possible. For cubic graphs, deciding vertex-first feasibility is NP-complete by [Holyer’s theorem on cubic edge coloring](https://epubs.siam.org/doi/10.1137/0210055). Edge-first feasibility is decidable by a bipartiteness test.

The same effect occurs with identical payout sizes and identical fiber sizes. In each of the three matchings displayed above, append the vertex \(a\) to the first edge and \(b\) to the second. The resulting six triples on \(\{1,2,3,4,a,b\}\) form a 3-uniform, 3-regular hypergraph, so both views have fibers of size three. Each pair of triples from one matching partitions the six vertices. The matching label of each triple supplies the first payout in vertex-first order, and numbering its three flags supplies the second payout. In edge-first order, each vertex has to carry a constant first label, and each triple must contain all three labels. The four original vertices pairwise co-occur in triples, so they require four labels.

## How much uniformity does the wrong order cost?

Keep the first payout exactly uniform on its view. Measure the defect of the second payout by the mean total variation distance between its conditional law and the uniform distribution, weighted by the probabilities of the conditioning fibers. A fiber of size \(m\) for a payout of size \(s\ge m\) has minimum total variation \(1-m/s\). The support has at most \(m\) points, and assigning distinct labels attains the bound.

In vertex-first order, an edge whose first labels disagree leaves two singleton fibers, with defect \(1/2\) on each. An edge whose labels agree has zero defect. The agreeing edges form a properly \(k\)-edge-colored subgraph. Conversely, a proper \(k\)-edge coloring of a subgraph extends to distinct labels on all flags at each vertex by assigning unused labels to the remaining flags. Hence the optimum is
\[
\frac{d}{2|E(G)|},
\]
where \(d\) is the minimum number of edges whose deletion permits a proper \(k\)-edge coloring.

The Petersen graph gives a positive example of the vertex-first defect. It has ten vertices and fifteen edges. In its usual pentagon, inner star and five spokes drawing, a perfect matching uses one, three or five spokes by parity. Three are impossible because the two remaining outer vertices would have to be adjacent on the pentagon and their inner partners adjacent on the star. With one spoke the remaining matching is forced, giving five rotations. With all five spokes there is one matching. In both types the complement consists of two 5-cycles (check one representative of each type). A proper three-edge coloring would have a color class that is a perfect matching with an even-cycle complement, so none exists. Deleting one edge still cannot suffice: each color misses an even number of vertices, forcing the two deficient endpoints to miss the same color, which would extend the coloring to the whole graph. Deleting one edge from each of the two complementary 5-cycles does suffice. Thus the minimum deletion count is two and the vertex-first defect is exactly \(1/15\).

In edge-first order, the first bits orient the edges. At a vertex with \(m\) flags labeled zero and \(k-m\) labeled one, the best conditional defect averaged over those flags is
\[
\frac{m}{k}\left(1-\frac{m}{k}\right)
+\frac{k-m}{k}\left(1-\frac{k-m}{k}\right)
=\frac{2m(k-m)}{k^2}.
\]
In a cubic graph, this is \(4/9\) if both bits occur at the vertex and zero otherwise. The vertices carrying a single bit induce a bipartite graph, since opposite edge ends have opposite bits. Conversely, given a deletion set whose complement is bipartite, assign a constant bit to each remaining vertex according to its side and extend across edges with deleted endpoints. The minimum number of vertices carrying both bits is therefore the minimum deletion size \(\tau\). The optimum is \(4\tau/(9|V(G)|)\). For \(K_4\), the two optima are \(0\) and \(2/9\), since deleting two vertices is necessary and sufficient to remove its odd cycles.

## Independent repetitions preserve the reverse obstruction

For \(n\ge 1\) independent flags, take the views to be the vertex tuple and the edge tuple. In edge-first order, ask for payouts of sizes \(2^n\) and \(k^n\). The first label must be constant on every vertex-tuple fiber because that fiber has size \(k^n\). For any edge tuple, its \(2^n\) possible vertex tuples must use every first label exactly once.

If \(G\) contains an odd cycle of length \(L\), restrict to tuples of its edges and vertices. There are \(L^n\) edge tuples, each contributing exactly one occurrence of any fixed label. Each vertex tuple carrying that label contributes to exactly \(2^n\) edge tuples, because every vertex of the cycle lies on two of its edges. This forces \(2^n\mid L^n\), an impossibility. If the graph is bipartite, the tuple of side bits gives the first payout and a numbering of each vertex-tuple fiber gives the second. Vertex-first success also extends to repetitions by taking tuples of the original one-copy payout labels.

## A simultaneous variant and where it stops

Requiring a single \(q\)-way payout to be uniform conditional on each of two views separately gives a bipartite multigraph. Its two vertex sets are the view values, and each history is an edge between its values. Divisibility of every fiber size by \(q\) suffices. Split the incident edges at every vertex into groups of size \(q\), make each group a vertex in a new bipartite multigraph, and decompose this \(q\)-regular graph into \(q\) perfect matchings. The matching labels are balanced at each split vertex and therefore on every original fiber. This is a divisible case of [de Werra’s equitable edge coloring](https://www.numdam.org/item/M2AN_1971__5_3_3_0/).

Three views already defeat that criterion. On the four histories of \(\mathbb F_2^2\), use the three distinct nonzero linear functionals as views. Their fibers all have size two, and every pair of histories lies together in a fiber of one view. A simultaneous fair bit would have to differ on every pair of histories.
