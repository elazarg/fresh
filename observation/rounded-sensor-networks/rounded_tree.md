# A silent sensor that forces a large jump across another wire

Each vertex holds an integer \(z_v\). Its display reads zero when
\(\left|\sum_{u\sim v}(z_v-z_u)\right|\le1\). The display sees net imbalance, so neighbors above and below can cancel.

**Theorem.** For each \(h\ge1\) there is a simple connected graph of maximum degree at most eight, with \(n=16\cdot2^h-4\) vertices and diameter \(2h+3\), and a specified edge \(uv\) with the following property. If every display reads zero, then either all heights are equal or

\[
                    |z_u-z_v|=2^h=(n+4)/16.
\]

Both signs occur. Up to an additive integer there are exactly three fields. For example, at depth ten there are 16,380 vertices. Silence and a single bit saying that the field varies *somewhere* certify a difference of exactly 1,024 across the specified edge. [One-page diagram of the 60-sensor case](rounded_tree_figure.pdf)

## Force exact arithmetic with ordinary graph edges

Start with two full binary trees of depth \(h\). Join their roots. Join every pair of siblings by an additional edge, creating a triangle with their parent. Attach one new terminal to each bottom vertex. This is the coarse graph. Build the physical graph as follows.

- Replace each tree vertex by a pair of nonadjacent vertices. For each coarse edge between tree vertices put all four edges between the corresponding pairs.
- Replace each terminal by a clique on four vertices. Attach two clique vertices to one vertex of the neighboring bottom pair, and the other two to the other vertex. Each clique vertex has one external edge.

All pairs above the bottom consist of vertices with identical neighbors. The difference between their imbalances is their common degree times their height difference. Since the imbalances differ by at most two and the degree exceeds two, the heights must coincide. At a bottom pair let \(T\) be its height difference in absolute value, and \(E\) the spread of its terminal clique. Its two members have the same neighbors in the parent and sibling pairs. Subtracting the two imbalance equations there and at the clique extrema gives \(6T\le2+2E\) and \(5E\le2+T\), respectively. These inequalities force \(T=E=0\) by integrality.

Write \(a_v\) for the common height at coarse site \(v\). Each physical vertex in a tree pair has two neighbors per coarse incident edge. Its imbalance is therefore twice the coarse imbalance, and must vanish. The heights are **exactly harmonic at all tree vertices**. At a terminal the constraint is \(\lvert a_{\rm terminal}-a_{\rm bottom}\rvert\le1\). Write \(s_\ell\in\{-1,0,1\}\) for this signed difference, the current supplied by terminal \(\ell\) in the coarse graph.

## The triangle that forces distant terminals to agree

Let \(u,v\) be siblings with parent \(p\), and \(J_u,J_v\) the total terminal currents in the two subtrees. Conservation gives

\[
J_u=(a_u-a_p)+(a_u-a_v),\qquad
J_v=(a_v-a_p)+(a_v-a_u).
\]

Subtracting gives \(J_u-J_v=3(a_u-a_v)\). At the bottom the currents are individual terminal values. Two numbers in \(\{-1,0,1\}\) congruent modulo three are equal. Now suppose all terminals in each child subtree have already agreed. Each child has \(2^j\) terminals for some \(j\), so

\[
                 3\mid 2^j(s_u-s_v).
\]

Since \(2^j\) is invertible modulo three, the two child values agree. Induction synchronizes all \(2^h\) terminals of a tree. Conservation over the entire graph forces the other tree's common current to be its negative. The coarse root edge alone carries their total \(2^hs\). Each physical edge connecting the root pairs has precisely this height difference.

Conversely, choose \(s=0,1,-1\) on the first tree and \(-s\) on the second. Set the root difference to \(2^hs\). Moving down the first tree, set a child's height to its parent's height plus the number of terminals below that child times \(s\). Do the same with \(-s\) on the other side, and add the terminal step at the bottom. Siblings have equal heights and the harmonic equations hold. These assignments are unique up to translation because a harmonic function on a finite connected graph with zero terminal currents is constant. The two nonconstant fields each use \(2h+4\) distinct heights and have total height span \(3\cdot2^h\).

There are \(2(2^{h+1}-1)\) coarse tree vertices with two physical copies apiece, and \(2^{h+1}\) terminal cliques of size four. This gives the stated order. Between distinct coarse sites there is a route of at most \(2h+3\) edges. At a terminal endpoint, use its incident bottom twin. Every link along the route between different tree sites is complete bipartite, so those prescribed endpoints can be joined without extra steps. Two representatives of the same tree site are at distance at most two, and vertices in one terminal clique are adjacent. Opposite terminal cliques are separated by exactly \(2h+3\) coarse edges, which every physical path must traverse. This proves the diameter. The maximum physical degree is eight at an intermediate tree vertex when \(h\ge2\).

The order of growth of the forced jump is sharp in the number of vertices. In any connected graph on \(n\) vertices with \(\lVert Lz\rVert_\infty\le1\), take an edge with \(z_u>z_v\) and let \(S=\{x:z_x\ge z_u\}\). Every edge leaving \(S\) contributes positively to \(\sum_{x\in S}Lz(x)\), including \(uv\). The total is at most both \(|S|\) and \(n-|S|\), using \(\sum_x Lz(x)=0\). Thus no edge difference can exceed \(\lfloor n/2\rfloor\).

## Silence can force a quadratic height span

Replace the coarse root edge by a path of \(\ell\) edges, using a new twin pair for each intermediate site. At these degree-four physical vertices the same twin argument forces equal heights in a pair and exact harmonicity. Every edge of the coarse path carries the synchronized current \(2^hs\). The classification remains the same, with a nonconstant height span

\[
       (\ell+2)2^h,\qquad n=16\cdot2^h-4+2(\ell-1).
\]

Taking \(\ell=2^h\) forces span of order \(n^2\) in **every** nonconstant silent field, on graphs of maximum degree eight.

This growth has the largest possible order. For any connected \(n\)-vertex graph, sort the heights \(x_1\le\cdots\le x_n\) of a silent field. A positive gap \(x_{i+1}-x_i\) is crossed by some edge of the cut separating the first \(i\) vertices from the rest. Summing the imbalances over the upper side, as above, bounds that gap by \(\min(i,n-i)\). Therefore

\[
  \max z-\min z\le\sum_{i=1}^{n-1}\min(i,n-i)=\lfloor n^2/4\rfloor .
\]

For \(n\ge2\) a path attains equality by taking its consecutive height increments to be \(\min(i,n-i)\). These increments change by at most one, with unit increments at the two endpoints, so all imbalances satisfy the bound. Equality forces every sorted gap to reach its bound. All heights are then distinct, and every sorted cut must have exactly one crossing edge joining the two consecutive heights. Thus only paths attain this universal maximum. Paths also admit two-level silent fields. The stretched tree forces quadratic span even for the silent field of *smallest nonzero span*.

## Where the mechanism lands

The coarse graph is a cactus made of triangles and bridges. Each triangle tests whether the terminal totals of two equally large subtrees agree modulo three. These are exactly the pairwise difference tests of a binary Haar transform over \(\mathbb F_3\). Its sum-and-difference step is invertible there because two is invertible. Vanishing of all differences leaves the constant vectors on each tree, the ternary repetition code. The sensor interval supplies each residue with exactly one permitted integer representative. This last fact turns algebraic agreement into equality of physical currents. The divisibility itself is also the triangle case of the ordinary graph Jacobian and integer chip-firing. [Baker and Norine on the graph Jacobian](https://arxiv.org/abs/math/0608360)

The current accumulation for a prescribed set of sources follows ordinary circuit theory. The content of the construction is that *every* nonconstant integer solution under local imbalance bounds must use this source pattern. The [checker](rounded_tree_check.py) solves the original vertex inequalities on small examples, checks actual edge drops on larger ones, and compares the exact boundary congruences with all possible terminal assignments through depth two. Priority for the forcing construction is unverified.

With externally prescribed currents, the [port test](rounded_ports.md) recovers the levels and parent edges from feasible unit transfers. A [single-display analysis](rounded_faults.md) gives the precise tolerance at which extra fields appear.
