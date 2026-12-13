# The genus measured by inconsistent edge projections

On a connected simple graph, prescribe a signed difference bₑ on each oriented edge e from u to v. The equations xᵥ−xᵤ=bₑ have a solution exactly when all signed sums around cycles vanish. Run the ordinary cyclic Kaczmarz algorithm whether or not this holds. Visit the edges repeatedly in one fixed order. At edge e compute

    t = (bₑ − (xᵥ−xᵤ))/2,       xᵤ ← xᵤ−t,       xᵥ ← xᵥ+t.

This is orthogonal projection onto the specified edge equation. Let qₑ be the limiting value of t at that edge's own visit, one signed transfer per edge. Let h be the least-squares **edge residual**, namely b minus its orthogonal projection onto the space of realizable edge differences. Both are circulations. The factor of two matters: the unsatisfied edge equation just before a visit has residual 2qₑ.

**Theorem.** Give each vertex the cyclic order of its incident edges inherited from the sweep order. Thicken the vertices to disks and the edges to untwisted bands with these cyclic orders, then cap the boundary circles with disks. If the resulting closed oriented surface has genus g, the linear map b ↦ q−h has rank **2g**. Reading all the edge transfers in forward and reversed sweep order and taking their difference also gives a linear map of rank 2g. In particular a genus-zero order returns q=h for every input. The genus here belongs to this ordered drawing of the graph. A planar graph can have orders of positive genus.

The same sweep measures individual edge probabilities. Prescribe a unit difference on one edge and zero elsewhere. The limiting transfer on that edge equals the fraction of spanning quasi-trees that omit it. Joint omission probabilities and genus counts follow from determinants of the pulse response. [Proof and examples](kaczmarz-quasitrees.md)

## The smallest simple example

Use four vertices and five edges in the following orientations.

| Edge | a | b | c | d | e |
|---|---|---|---|---|---|
| Endpoints | 0→1 | 1→2 | 2→0 | 1→3 | 3→0 |

Prescribe (1,1,1,0,0). It is a circulation and is its own least-squares residual. The order **b,a,c,d,e** gives that same vector of limiting transfers. The order **a,b,c,d,e** gives

    (2/3, 1, 1, −1/3, −1/3).

The first order has three faces and genus zero; the second has one face and genus one. A single adjacent swap made corrections appear on both edges of the second triangle that had prescribed difference zero. A graph with cycle rank at most one cannot show this effect, since a skew form in dimension at most one vanishes. Any connected simple graph with fewer than five edges has cycle rank at most one. [Exact sweep calculation](check_kaczmarz.py)

**Two triangles meeting at one vertex.** Take directed edges (01,12,20,03,34,40) numbered 0 through 5, with prescribed differences (1,1,1,0,0,0). Order (0,1,2,3,4,5) gives transfer 1 around the first triangle and 0 around the second. Order (0,3,1,2,4,5) interleaves the triangles at vertex 0. The transfers around them become 9/10 and −3/10. Reverse that order and the second transfer becomes +3/10, while the first remains 9/10. Every input measurement on the second triangle was zero.

## The smallest unavoidable worst-edge error

For a fixed potential $x$, put $r_e(x)=b_e-(x_v-x_u)$ on an edge oriented from $u$ to $v$. The best worst-edge error over all potentials has an order-independent certificate:

$$
\min_x\max_e |r_e(x)| =
\max_{C}\frac{\left|\sum_{e\in C}\sigma_{C,e}b_e\right|}{|C|}.
$$

Here $C$ ranges over simple undirected cycles, $\sigma_{C,e}$ records whether traversal follows the chosen orientation, and the right side is zero on a forest. The residuals in this formula all belong to a single potential. The sweep transfers $q_e$ sample different within-sweep potentials.

For the lower bound, sum the signed residuals around a cycle. The potential differences telescope, so at least one edge has absolute error at least the displayed average. For the converse fix a bound $t\ge0$. The residual inequalities are $x_v\le x_u+b_e+t$ and $x_u\le x_v-b_e+t$. Regard the two right-hand increments as costs on opposite arcs. On a simple cycle their sum is $|C|t+\sum_{e\in C}\sigma_{C,e}b_e$; an immediate reversal has cost $2t$. At the displayed maximum both orientations of every cycle have nonnegative cost. Every closed walk splits into such cycles, so shortest-path distances from a new zero-cost source give feasible potentials. Thus a maximizing cycle and a feasible potential certify the same optimum. This is the exact-edge case of the [additive cycle criterion](https://github.com/elazarg/multitubes/blob/a8648f1fd0dca48108305a649b3efd9fe08d4e86/Maths/Multitubes/Additive/MixedQuantitative.lean).

On the five-edge graph above, prescribe $(1,0,0,0,0)$, concentrating the error on the shared edge. The triangle $0\to1\to2\to0$ gives the lower bound $1/3$. The potential $(0,2/3,1/3,1/3)$ attains it with residual $1/3$ on all five edges. For comparison the least-squares potential $(0,1/2,1/4,1/4)$ has residual $(1/2,1/4,1/4,1/4,1/4)$. That residual has zero divergence at each vertex, which verifies the least-squares normal equations. Its largest edge error is $1/2$. [Exact arithmetic check](check_kaczmarz.py)

## Existence of the limiting transfers

Let B have the edge incidence columns gₑ, each with −1 at u and +1 at v. Potentials have fixed mean throughout. On the mean-zero subspace the linear part of one complete pass is a strict contraction. Each homogeneous step is an orthogonal projection onto gₑ-perpendicular. Equality of the final and initial Euclidean norms would require equality at every step, hence no step could change its vector. A vector fixed by every edge projection is constant by connectivity. Compactness of the unit sphere now gives a contraction factor strictly below one. The affine full pass therefore has a unique fixed point at any specified mean. All starting potentials of that mean converge to it at sweep boundaries. Each within-pass phase converges by continuity. If H=ker B is the real cycle space, return to the same potential after each limiting sweep means Bq=0. Changing the initial mean has no effect on the transfers.

## The skew form behind the iteration

Number edges in visit order and let L be the strict lower triangular part of BᵀB. The diagonal of BᵀB is 2. Write P for orthogonal projection onto H, so h=Pb. If x is the limiting start-of-sweep potential, the edge updates give

    b = Bᵀx + (2I+L)q,      h = (I+K)q,      K = P(I+L)|H.

Indeed the previsit potential at e includes the transfers on earlier edges only. Since (2I+L+Lᵀ)q=BᵀBq=0, K is skew-adjoint on H. Consequently I+K is invertible, q depends only on h, and ⟨h,q⟩=‖q‖². As h ranges over H, q ranges over H, so rank(b ↦ q−h)=rank K. Reversing the order exchanges L and Lᵀ in the original edge coordinates, taking K to −K. The difference of (I+K)⁻¹ and (I−K)⁻¹ has rank K by the inverse-difference identity.

## Counting the rank by swapping endpoint labels

A circulation q is in ker K exactly when (I+L)q=−Bᵀy for some initial vertex labels y. In an edge sweep updating y ← y+gₑqₑ, this last equation says gₑᵀy just before edge e equals −qₑ. Thus this update simply *swaps* the current endpoint labels. Since Bq=0 the full sweep restores y. Conversely, start with labels fixed by the full product of swaps and record the transfers made by these swaps. The same equations give a member of ker K. The transfer vector is zero exactly when the starting labels are constant. Hence

    dim ker K = number of cycles of the vertex swap permutation − 1.

The cycles of this permutation are the boundary circles of the thickened graph. To see this, mark on each vertex disk the gap between its last and first incident edges. A label at a marked gap crosses the first incident edge; after crossing, it takes the next incident edge in increasing order at the new vertex. When there is no larger incident edge, it reaches a marked gap and the sweep ends. These are the boundary walks, cut at their marked gaps. Every boundary must cross a gap because its edge indices cannot increase indefinitely. Following multiple sweeps identifies one entire boundary with one orbit of marked gaps. This correspondence for edge orderings is established in the topology of products of transpositions. [Apostolakis, Section 4](https://fsw01.bcc.cuny.edu/nikolaos.apostolakis/publications/rmj-v54-n3-p01-p.pdf) · [Tsujie and Uchiumi, Section 3](https://arxiv.org/abs/2211.05422)

There are m−n+1 independent circulations on a connected graph with n vertices and m edges. With F boundary components, rank K = m−n+2−F = 2g by Euler's formula.

## The form itself records algebraic intersections

Let q,r be two circulations. At vertex v, list its incident edges in sweep order and let Qᵢ=Bᵥᵢqᵢ and Rᵢ=Bᵥᵢrᵢ be their signed incident flows. At each vertex these flows sum to zero. Expanding the strict triangular matrix gives

    ⟨r,Kq⟩ = ½ Σᵥ Σᵢ<ⱼ (QᵢRⱼ − RᵢQⱼ).

This is the algebraic intersection form on cycles in the ribbon surface, up to the choice of surface orientation. Here is a direct check. Rotating the incident list leaves its sum of determinants unchanged since the signed flows balance. Contract an edge joining two distinct vertex disks. Rotate their lists so that the contracted half-edges are last and first, respectively. Each removed half-edge contributes zero in aggregate because the sum of the remaining flow pairs at that vertex is its negative. Concatenating the remaining lists adds cross terms equal to the determinant of their two total flow pairs; these are opposite vectors, so this also contributes zero. Contract a spanning tree in this way. The resulting one-vertex disk has two endpoints for each remaining band, and the fundamental cycles correspond to individual chords. Two distinct chords give 0 if their endpoints do not alternate and +1 or −1 if they alternate, with the sign determined by the chord orientations. Their representatives intersect exactly this way in the disk. Bilinearity proves the assertion. The surface pairing and chord-intersection rank formulas have extensive precedents. Moran's related formula uses mod-two coefficients. [Moran](https://doi.org/10.1016/0097-3165%2884%2990048-7)

In particular the linear response to prescribed circulations determines the whole pairing: for a measured q with forcing h, Kq=h−q.

**Several loops at one junction.** Suppose oriented simple cycles of lengths ℓⱼ share just one common vertex and otherwise have disjoint vertices and edges. Orient each cycle consistently; let sⱼ be the sum of its prescribed edge differences and qⱼ its uniform limiting per-edge transfer. The corresponding cycle indicators cⱼ form an orthogonal basis of H with squared norms ℓⱼ. Pair h=(I+K)q with cⱼ to obtain

    sⱼ = ℓⱼ qⱼ + Σᵢ εⱼᵢ qᵢ,       εⱼᵢ = ⟨cⱼ,Kcᵢ⟩.

The diagonal coefficients vanish. For distinct loops, only their common vertex contributes to the local determinant formula. If their two pairs of incidences alternate in the cyclic order there, εⱼᵢ is +1 or −1 according to orientation. Otherwise it is zero. This gives the transfers for the two triangles meeting at a single vertex by solving a two-by-two system.

## Recovering the ordinary genus of a graph

There is an intrinsic version in which the graph alone specifies the target. Insert one midpoint on every edge of a connected graph G. On this subdivided network choose any sweep order. For arbitrary prescribed differences record the limiting forward and reverse transfers and let d be the rank of their difference as the readings vary. Then

    min over sweep orders of d = 2 × minimum orientable genus of G.

In particular, G is planar exactly when some sweep gives identical forward and reverse transfers for every set of readings. On each subdivided edge the two limiting transfers agree when oriented along the original edge, by conservation at its midpoint. One transfer per original edge suffices for the readout.

To prove the claim, take any orientable cellular embedding of G and read off its cyclic orders at the original vertices. After subdivision, the incident edge lists at distinct original vertices share no edges. Cut each cyclic list anywhere and concatenate the lists. This single sweep realizes all the specified cyclic orders simultaneously. A degree-two midpoint has only one cyclic order. Conversely, suppressing the midpoints in any sweep-induced embedding preserves its surface. The attainable discrepancy ranks therefore equal twice the attainable orientable embedding genera, including their minima. It suffices to prescribe data on one half of each original edge: arbitrary cycle sums can already be realized this way, and realizable potential differences leave the transfers unchanged.

For a variable bound k, deciding if any sweep on such a network achieves d ≤ 2k is NP-complete. The equality supplies the reduction from graph genus. A proposed sweep is certified by counting the cycles of the swap permutation. This complexity statement concerns the search over orders. For a specified order its genus is obtained directly by counting faces. [Thomassen, *The graph genus problem is NP-complete*](https://www.sciencedirect.com/science/article/pii/0196677489900060)

## Which graphs are insensitive to every sweep order?

All orders give q=h for all b if and only if the graph's simple cycles are pairwise vertex-disjoint. Indeed, vertex-disjoint cycles form a cycle basis with disjoint vertex supports. The local expression above vanishes between different basis vectors and vanishes on the diagonal by skew-symmetry.

Conversely, if removing bridges leaves a vertex of degree at least three, choose a cycle C through that vertex, an incident edge e of C, and a third nonbridge edge f outside C. A cycle D contains f. The e and f coordinate functionals on H are linearly independent, as is seen by evaluating on C and D. Put e and f next to one another in the sweep and exchange them. The difference in the skew forms is, up to sign, $\langle g_e,g_f\rangle(q_e r_f-q_f r_e)$. This is nonzero for a suitable pair q,r because $\langle g_e,g_f\rangle=\pm1$ for two distinct edges of a simple graph sharing a vertex. At least one of the orders therefore has nonzero distortion. If the bridgeless part has maximum degree at most two, each of its nontrivial components is a single cycle, as required.

At the other extreme, some order changes *every* nonzero circulation precisely when there is an order with one face. Tsujie and Uchiumi's Theorem 1.4 makes this an existing graph test: the graph must have a spanning tree such that every component remaining after deleting the tree edges has an even number of edges. The zero-dimensional case is vacuous. [Tsujie and Uchiumi, Theorem 1.4](https://arxiv.org/abs/2211.05422)

## Evidence and priority

Cyclic limiting subsequences for inconsistent Kaczmarz systems and their relationships to least squares and generalized inverses were studied long before this experiment. The surface associated to an edge order, its boundary permutation and the genus of a chord-intersection form are also established. The proposed connection is that the *observable limiting correction discrepancy* of ordinary unrelaxed graph Kaczmarz has exactly this rank, and its inverse response recovers the signed intersection pairing. Targeted searches on cyclic Kaczmarz, incidence matrices, products of reflections, rotation systems and genus did not settle priority for that connection. [Censor, Eggermont and Gordon on inconsistent Kaczmarz](https://math.haifa.ac.il/yair/numermath1983reprint.pdf) · [Hanke and Niethammer on generalized inverses and cyclic Kaczmarz](https://www.sciencedirect.com/science/article/pii/002437959090207S)

Run `python3 -B complexity/algorithm-first/off-contract/check_kaczmarz.py`. It solves for the fixed point of the literal affine sweep by rational Gaussian elimination, measures the limiting transfers on a cycle basis, and independently computes face cycles and endpoint-swap cycles. It tests all 1,909 connected labeled edge-ordered simple graphs on two through four vertices, the displayed diamond and the two-triangle example in forward and reverse order, and 120 larger seeded examples.

The checker also solves the literal forward and reverse fixed points for all 16 rotation systems of a subdivided complete graph on four vertices and all 64 for a subdivided complete bipartite graph with parts of size three. Their attained ranks are respectively {0,2} and {2,4}.
