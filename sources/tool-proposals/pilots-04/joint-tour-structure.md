# Joint tree counts from root excursions and blocks

Use the rooted, linear tour convention of [the pilot](pilot-tour.md). The joint count factors over all blocks, including in bridgeless graphs. On an individual block, a representation by local arrival–departure bijections reduces the remaining global choice to a partial order on root excursions.

## Cut-vertex product

Let connected graphs $A,B$ meet only at $u$ and have union $G$, with $r\in A$. Restrict the proposed trees to the two sides and root the restrictions on $B$ at $u$. These restrictions are trees since every simple path between vertices on one side stays on that side. Set $g=d_A(u)+\mathbf 1_{u=r}$ and $b=d_B(u)$. Then
$$
N_{G,r}(F,L)=
\binom{g+b-1}{b}\,N_{A,r}(F_A,L_A)\,N_{B,u}(F_B,L_B).
$$

Project a tour by deleting the arcs of the opposite side. Each projection is a tour since a switch of sides must be at $u$. If $u\ne r$, its first arrival and last departure in the original tour belong to $A$, since entering $B$ and returning to $r$ both require passing through $u$. Marks away from $u$ survive projection onto their side.

For the inverse, split the $B$-tour at every return to $u$ into its $b$ ordered excursions. The $A$-tour gives $g$ insertion positions at $u$, one per departure and one at the end if $u=r$. Distribute the ordered list among these positions, allowing empty lists. This gives the displayed weak-composition factor. The resulting tour preserves the marks because every insertion at a nonroot lies between a projected arrival and departure. Its two projections and the number of consecutive $B$-excursions in each position recover all the input data. The proof includes the singleton case.

For the block formula, root the block incidence tree at $r$, with bridges treated as two-vertex blocks. Write $r_C$ for the vertex of block $C$ nearest $r$. For $v\ne r$, write $P(v)$ for the unique block incident to $v$ on the side of $r$. Repeated attachment yields
$$
N_{G,r}(F,L)=
\left(\prod_v
\frac{(d_G(v)-\mathbf 1_{v\ne r})!}
{\prod_{C\ni v}(d_C(v)-\mathbf 1_{v\ne r,\ C=P(v)})!}\right)
\prod_C N_{C,r_C}(F|_C,L|_C).
$$
At $v$, the numerator of each attachment binomial cancels the running-degree denominator of the next one. The initial denominator is $(d_{P(v)}(v)-1)!$ at a nonroot, and $0!$ at the root. Each child block contributes $d_C(v)!$ to the denominator.

In particular, on a cactus every bridge contributes 1 and every cycle contributes either 0 or 1 by the pilot's cycle formula with $r_C$ as vertex 0. Thus a pair is supported exactly when every cycle passes that test. Every supported pair on the same rooted cactus has the same multiplicity, namely the factorial quotient. For instance, two triangles sharing one vertex give a multiplier of 6 when rooted at the shared vertex, and 3 when rooted at another vertex. The cycle tests for a given pair take linear time by a block search and a scan of the cycle edges. The exact count also takes polynomial bit time since all factorials have polynomial bit length.

## Local pairings and an excursion partial order

At each $v\ne r$, choose a bijection $\sigma_v$ from incoming arcs to outgoing arcs. It specifies the immediate successor of each arriving arc. Leave the successor undefined at $r$. The resulting graph on arcs is a disjoint union of root-to-root paths and directed cycles avoiding $r$. Indeed each arc has one successor unless it enters $r$, and one predecessor unless it leaves $r$. The paths start at the distinct root departures. Reject choices with any directed cycle.

Each arrival $a$ at $v\ne r$ now represents the visit $(a,\sigma_v(a))$. Mark the visits represented by $f_v$ and by $\sigma_v^{-1}(\ell_v)$ as the first and last visits at $v$. Require the first mark to precede every other visit at $v$, and every other visit there to precede the last mark. Compare distinct visits on the same excursion by their fixed offsets, rejecting any violation. For visits on different excursions put the corresponding directed edge between excursions. Reject a directed cycle in this graph as well.

For each surviving $\sigma$, the tours inducing $\sigma$ and realizing the pair are exactly the concatenations in topological order. The path decomposition forces an entire excursion once its first arc is chosen. Conversely, concatenating excursions in an allowed order makes every arrival–departure visit consecutive and places both marks at the required extremes. Distinct orders and distinct choices of $\sigma$ yield distinct linear tours. Hence the count is a sum of numbers of linear extensions, with one term for each surviving $\sigma$. The singleton has one empty pairing and one empty order.

### Feasibility search and its limitation

A degree-one vertex has a unique pairing. At degree $d\ge 2$ we can exclude $\sigma_v(f_v)=\ell_v$ before enumerating, since the first and last visits are distinct. This leaves $d!-(d-1)!$ choices, one at degree two. Testing a choice is linear in the arc count, including the excursion-order test, since each visit participates in at most two comparisons as an unmarked visit. This gives a feasibility algorithm in
$$
O\!\left((1+|E|)\prod_{v\ne r:\ d(v)\ge3}[d(v)!-(d(v)-1)!]\right)
$$
time. It does not enumerate root orders. Pairings in the rejected class can be omitted directly by choosing the image of $f_v$ first. As a parameterization, after block decomposition this is fixed-parameter tractable in the maximum cycle rank $k=|E(C)|-|V(C)|+1$ of a block. A non-bridge block has minimum degree two and total degree excess over two equal to $2k-2$. Hence both the number and degrees of branching vertices are bounded by $k$, and $d_C(r_C)\le 2k$. For exact counts in the same parameterization, one may simply enumerate the at most $(2k)!$ excursion orders per pairing and multiply by the block factor.

A relaxation that accepts any pairing covering all arcs by root excursions is insufficient, even if the pilot's arc precedence graph is acyclic. In the triangle with $F=L$ the root star, the forced pairings yield excursions $0,1,2,0$ and $0,2,1,0$. Vertex 1 requires the first excursion to precede the second, and vertex 2 requires the reverse. In $K_4$ with both trees the root star, there are 50 pairings that cover all arcs by root excursions and none survive the visit constraints, by the accompanying enumeration. Thus even with choices at every nonroot, avoiding internal circuits does not by itself solve feasibility. The search remains exponential on general blocks. The result gives neither a polynomial algorithm nor a hardness classification there.

## Verification and targeted prior

Run `PYTHONDONTWRITEBYTECODE=1 python3 joint-tour-check.py` from this directory. The checker compares the pairing sum against direct tour enumeration for every labeled connected simple graph rooted at 0 on at most four vertices, and checks the cut-vertex product on glued triangles and diamonds with both root and nonroot attachment.

- Kotzig's transition systems prescribe which consecutive edge pairs are allowed. That is the local antecedent of the pairing step. Here a pairing also identifies which visits carry the marks, and comparisons between separated visits give the excursion order. [Kotzig, *Moves Without Forbidden Transitions in a Graph* (1968)](https://dml.cz/bitstream/handle/10338.dmlcz/136066/MathSlov_18-1968-1_8.pdf)
- The classical BEST bijection fixes last exits and orders outgoing arcs. Hu, Lyons and Tang's first-entrance version fixes first entrances and orders incoming arcs. These give the one-tree marginals. The construction above instead joins incoming and outgoing arcs into visits before arranging those visits by excursion. [Van Aardenne-Ehrenfest and de Bruijn, Theorems 5a–6](https://pure.tue.nl/ws/files/3311129/597493.pdf) · [Hu, Lyons and Tang, Theorem 3.1](https://rdlyons.pages.iu.edu/pdf/revAB-pub.pdf)

The targeted check found these antecedents and did not establish priority for either the joint block product or the excursion-order formula.
