# Which negative edges can ordinary Dijkstra tolerate?

Suppose the graph is known before its arc lengths arrive. Some arcs may have either sign. Which sign permissions guarantee that one ordinary Dijkstra scan will produce **every** correct distance, for every assignment of permitted lengths?

Use a finite directed graph with a source s. Each settled vertex is scanned exactly once. Relax edges into unsettled vertices, and break equal-label ties arbitrarily. Restrict to reachable vertices. For statements about true finite distances assume there is no reachable negative cycle. An arc in the permission set N may have any real weight; every other arc must have nonnegative weight. A vertex u *dominates* t when every path from s to t contains u.

**Theorem.** The guarantee holds if and only if, for every simple path from s to t, the tail of each permitted negative arc on that path dominates t. Each unsafe permission has a counterexample with that single arc negative, no negative cycle, and failure under every tie order. Consequently all individually safe permissions can be enabled together.

For example, s→u→v→t with a bypass s→t can fail when only u→v is negative. Even though u dominates the head v, the downstream vertex t can settle before u. Giving the four arcs lengths 5, −5, 0, 1 respectively makes the reported cost of t equal one while the optimum is zero.

## Proof

A finite tentative label is witnessed by a path whose strict internal vertices have already settled. In particular, any proper dominator of t must settle before t. Assume all earlier settlements were correct, and choose a simple shortest path P to the vertex t being settled. Each prefix is a shortest path to its endpoint.

If P contains a negative arc, start at the tail u of its last such arc. By hypothesis u has already settled correctly. If there is no negative arc start at s. Just before t settles, find the first unsettled vertex x of the suffix strictly after that starting vertex. Its predecessor settled correctly by induction and relaxed x, so x has the correct tentative distance. The path segment from x to t has nonnegative length. Therefore t's label, as a minimum unsettled label, is at most the true cost to x and hence at most the true cost to t. Its witness supplies the reverse inequality.

Conversely let P witness a violation, with arc (u,v) and endpoint t. Let D be the vertex set of the suffix from v through t. Take B larger than the number of vertices. Give (u,v) length −B, all arcs into u length B, arcs entering D from outside length 1 except the designated negative arc, and all remaining arcs length zero. The prefix of P reaches u at cost B, then its suffix reaches t at cost zero. Every cycle containing the negative arc pays at least B to reenter u. Every path reaching D which uses the negative arc also pays B before using it. Thus the true distance of t is zero. There is a path to t avoiding u, on which the length is at most |V|. Until u is scanned, this path always offers an unsettled frontier of cost less than B, provided t has not yet settled. Indeed, along the avoiding path take the first unsettled vertex and induct on the settlements to bound labels of its settled predecessors by their prefix lengths, using the same frontier comparison as in the envelope below. Equivalently, before u can settle the scan proceeds exactly as on the nonnegative graph with its outgoing arcs deleted. There, t has distance less than B, while every route to u costs at least B. Hence t settles before u under every tie choice. Every route into D available so far has cost at least one. This proves failure.

## Computing the maximal safe permission set

Precompute dominators. For the tail u of a potential negative arc, let A be u and its dominators, and let D be u and its dominated vertices. Delete A. In the remainder, mark every vertex from which a vertex outside D can be reached, using one reverse search. The unsafe outgoing arcs of u are exactly the arcs whose heads are marked. This costs one linear graph search per distinct tail after finding the dominator tree and identifying its ancestor and descendant sets. [Lengauer and Tarjan on dominators](https://doi.org/10.1145/357062.357071)

To see the equivalence, a simple violating path has already visited all of A upon reaching u, so its suffix avoids A and reaches outside D. Conversely, take a simple path from the head v to its first vertex y outside D while avoiding A. Since y does not dominate u, there is a simple source-to-u prefix avoiding y. No strict descendant of u in the dominator tree can occur on that prefix. It therefore avoids every suffix vertex before y as well. The prefix, arc and suffix concatenate to a simple violating path. This includes y=v.

If every arc may be negative, correctness for all allowed weight assignments is equivalent to uniqueness of the simple vertex path from s to each vertex, after merging parallel arcs. Indeed, applying the theorem to each prefix of any simple path shows that the tail of each forward edge dominates its head. It is the head's immediate dominator, since the edge jumps directly to the head and any intervening dominator would also have had to occur before the tail. Thus each simple path follows the unique dominator-tree path. Conversely unique simple paths make every predecessor dominate every downstream vertex on the path.

## The sharp guarantee from one path alone

Suppose only the successive lengths w₁,…,wₖ of a specified simple source-to-t path are known. For every completion by other edges and vertices, the settled distance satisfies

    d(t) ≤ w₁ + max(w₂,0) + ⋯ + max(wₖ,0).

This bound holds even in the presence of a negative cycle. In its absence, a shortest path of that form bounds the possible error by the total negative variation after the first edge.

Set Uᵢ equal to the displayed bound through path index i. The Uᵢ are nondecreasing for i≥1. Prove d(vⱼ)≤Uⱼ by induction on the settlement order restricted to path vertices. Just before vⱼ settles let vᵢ be the first unsettled vertex on its path prefix. If i=1 its label is at most w₁. Otherwise its already-settled predecessor relaxed a candidate of at most Uᵢ₋₁+wᵢ≤Uᵢ. Extracting a minimum gives d(vⱼ)≤Uᵢ≤Uⱼ.

For sharpness, add arcs s→vᵢ of cost Uᵢ for i≥2 and keep only the specified path arcs besides them. Break ties by decreasing path index. On any plateau of the Uᵢ all later vertices settle before the earlier ones can deliver their negative edges. Edges between consecutive plateaus have precisely the positive length of the increase. The output is therefore Uₖ. The original path is shortest since each added shortcut costs at least its matching original prefix. This acyclic example attains the bound for every list of real edge lengths.

## Scope and checks

Dijkstra's original positive-weight setting and the distinction between settled-once and revisiting algorithms are classical. Dinitz and Itzhak use a hybrid of repeated Bellman–Ford and Dijkstra scans and bound the number of rounds using negative edges on optimal paths. That solves a related recovery problem. Cantone and Faro's Two-Levels Greedy algorithm is an earlier direct study of Dijkstra-style methods with negative arcs. Their method uses two levels of selection and works when every negative edge lies outside all directed cycles. Here the graph test characterizes weight-sign permissions for the original single-scan procedure. [Cantone and Faro, author copy](https://www.dmi.unict.it/faro/papers/journal/faroJ1.pdf)

Searches for dominators, safe negative arcs and label-setting graph characterizations did not turn up the sign-permission equivalence above. Historical priority remains unresolved. [Dijkstra](https://doi.org/10.1007/BF01386390) · [Dinitz and Itzhak](https://www.cs.bgu.ac.il/~dinitz/Course/SS-12/BFD.pdf)

Run `python3 -B algorithm-first/off-contract/check.py`. Exhausting all source-reachable four-vertex directed simple graphs gave 16,512 arc tests and 4,992 explicit failure certificates. The checker compares the simple-path condition with the deletion test and evaluates the bad assignments under opposite tie orders. It checks 2,592 safe signed-weight and tie-order combinations on a five-vertex DAG, all path envelopes over 15,625 signed complete-DAG assignments and equality for 243 prescribed lists. The independent review also exhausted every tie choice on its 29,217 exhaustive four-vertex safe assignments and tested further random assignments, as recorded in the [review](../REVIEW.md). [Exact checker](check.py)

The systematic search now covers fifteen procedures, including three classical sorts tested on the same tournaments. [Census](census.md) · [Independent brainstorm](ideas.md)
