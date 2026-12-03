# One faulty display on the rounded tree

In the [rounded tree](rounded_tree.md), a physical vertex reports zero when its integer imbalance \(Lz(v)=\sum_{u\sim v}(z_v-z_u)\) is between \(-1\) and \(1\). Fix one exceptional physical vertex \(f\). Every other display still obeys the zero constraint. Write \(N=2^h\) for the number of terminal cliques on each side.

## Tolerance up to three preserves all three fields

If \(|Lz(f)|\le 3\), the three silent fields from the original theorem are still the entire solution set up to translation. This holds also when the root edge is stretched into a path of twin pairs.

For a tree site above the bottom, or an intermediate path site, its two physical twins have identical neighbors. The difference of their imbalances is their common degree times the difference of their heights. If neither is exceptional, their imbalance difference is at most two. If one is exceptional, the difference is at most four. In the original graph each such pair has degree at least six. At a path site of degree four, the only possible split would be by one unit with imbalance difference four. If the exception lies at this site, the neighboring pairs have equal heights, so the healthy twin's imbalance is even and must be zero. The exceptional twin would then have imbalance of magnitude four, outside the bound.

For a bottom pair and its attached clique, let \(T\) be the absolute height difference within the pair and \(E\) the spread within the clique. Subtracting the imbalance equations at the pair and at the clique extrema gives
\[
6T\le A+2E,\qquad 5E\le B+T.
\]
Here \(A\) bounds the pair's imbalance difference and \(B\) bounds the difference at the clique extrema. The possibilities are \((A,B)=(2,2),(4,2),(2,4)\). Hence \(28T\le 5A+2B\le24\). Thus \(T=0\) and then \(E=0\).

With all twin heights equal and all cliques flat, each tree or path pair has even imbalance and a healthy member, so its imbalance is zero. Each terminal clique has a healthy member that enforces the original unit bound on its terminal current. The original synchronization and classification apply.

## Bounds four and five on the original graph

For the unstretched graph, the only additional fields with \(|Lz(f)|\le k\), for \(k=4,5\), are obtained by shifting one terminal clique vertex by \(\varepsilon\in\{-1,1\}\). At \(k=4\) the shift can be applied to the constant field. At \(k=5\) it can also be applied to the nonconstant field whose terminal current on the exceptional side is \(\varepsilon\).

If the exceptional vertex belongs to a pair above the bottom, its healthy twin has even imbalance because all adjacent pairs are equal. The common degree is at least six, so the exceptional twin cannot split off. If the exceptional vertex belongs to a bottom pair, the bottom inequalities above use \(A=k+1\) and \(B=2\). They give \(T\le1\) and \(E=0\). Flat terminals and equal neighboring pairs give the healthy bottom twin even imbalance, again ruling out a split because its degree is six.

If the exceptional vertex lies in a terminal clique, the inequalities use \(A=2\) and \(B=k+1\). They give \(T=0\) and \(E\le1\). Since the two bottom heights agree, the imbalance difference of any two clique vertices equals five times their height difference. In particular the three healthy clique vertices agree at a height \(c\), and any nonzero shift of the exceptional vertex is \(\varepsilon=\pm1\). Write \(a\) for the common bottom height. Flattening the clique leaves the imbalance at one bottom vertex intact. That imbalance is even and at most one in magnitude, so it is zero. The flattened field is therefore harmonic at that bottom site, as it is at every other tree site. In the shifted field the healthy clique imbalance is \(c-a-\varepsilon\), and the exceptional one is \(c-a+4\varepsilon\). Imposing their respective bounds gives \(c-a=0\) when \(k=4\), and \(c-a\in\{0,\varepsilon\}\) when \(k=5\). Consequently the flattened field obeys the original constraints. Conversely the described shifts give exactly these imbalances at the clique and change one bottom imbalance by \(-\varepsilon\).

The threshold three is sharp for preservation of the three fields. Shifting a terminal vertex by one unit from a constant field gives imbalance four there and magnitude one at its neighbors. On the stretched graph, shifting an intermediate path vertex by one unit also gives an example at bound four.

## An unrestricted exception

Return to the graph with a direct root edge. If \(f\) is outside the roots, the four physical root edges still have the same signed drop in \(\{-N,0,N\}\). All terminal cliques and pairs in the opposite half are healthy. The subtree conservation equations and sibling congruences there synchronize all \(N\) terminals to a current \(t\in\{-1,0,1\}\). Those equations only use heights within the healthy half. At the healthy root the imbalance is even because the other root pair is equal, so root conservation gives a signed drop \(Nt\) from the healthy half toward the faulty half. This controls the root drop for a nonroot exception. A unit shift at \(f\) from a constant field gives an example with zero root drop.

If \(f\) is a root vertex, write \(a\) and \(a+d\) for the heights of its healthy and exceptional twins and \(b\) for the common height of the opposite root pair. The opposite tree still has uniform terminal current \(t\). The physical imbalance \(r\) at either opposite root vertex satisfies
\[
b-a-\frac d2=Nt+\frac r2,\qquad |r|\le1.
\]
Thus the mean of its two cross-edge drops lies within \(1/2\) of \(Nt\). The individual drops can depart from the original quantization by order \(N\).

For an example, set \(a=0\). Give both child subtrees of the faulty-side root current \(+1\) at every terminal, and the opposite tree current \(0\). Choose \(\eta\in\{-1,1\}\) with \(\eta\equiv-N\pmod 3\), and set
\[
m=\frac{-N-\eta}{3},\qquad d=2m+\eta,\qquad b=m+\eta.
\]
Give both faulty-side child roots height \(N/2+m\). Extend into each subtree by the usual increments from its terminal currents. The healthy twin at \(a\) has imbalance zero because \(N+3m+\eta=0\). The faulty-side child twins each have imbalance \(-\eta\), the opposite root twins have imbalance \(+\eta\), and the exceptional root vertex has imbalance \(6d\). The individual drops from the opposite root are \(m+\eta\) and \(-m\). Their magnitudes are \(N/3+O(1)\).

The [checker](rounded_faults_check.py) tests bounded faults at depth one using integer constraints. The intermediate tree twin at degree eight is covered by the proof. Its stretched-graph check uses stretch four and tolerance three. It also checks the unrestricted-root example directly at larger depths.
