# Witness dynamics and graph color refinement

Start with a finite connected simple graph and uniform observers.
Use either shortest-path distances or the canonical metric with
distance 1 on edges and 2 on distinct nonedges. For counts, write
$$
(Fd)(x,y)=\#\{z:d(x,z)\ne d(y,z)\}.
$$
Dividing by the population turns counts into probabilities at
every positive tick without changing any comparisons.

The all-time trace of **global pair-distance histograms** is
incomparable with ordinary 1-WL. Stable coherent pair refinement,
the usual joint-witness 2-WL, strictly bounds this trace. If the
readout instead includes stable vertex refinement of the complete
distance-colored matrix at every tick, including tick zero, that
enriched protocol is strictly between ordinary 1-WL and 2-WL.

## A distinction first visible at the third tick

On the residues modulo 10, take the undirected circulant graphs
with steps $\pm\{1,2,3\}$ and $\pm\{1,2,4\}$. Both are connected,
6-regular and of diameter two. Ordinary vertex color refinement
has one color in both. Shortest-path and canonical metrics agree.
Translation acts transitively on each resulting metric at every
tick. Thus vertex refinement on the complete distance-colored
graph also keeps just one class, determined by the per-vertex
distance histogram.

Here are the per-vertex histograms, including the self-distance.
A notation such as $4:2$ means two observers at distance four.

| Tick | First graph | Second graph |
|---|---|---|
| 0 | 0:1, 1:6, 2:3 | 0:1, 1:6, 2:3 |
| 1 | 0:1, 4:2, 6:5, 8:2 | 0:1, 4:2, 6:5, 8:2 |
| 2 | 0:1, 6:4, 8:4, 10:1 | 0:1, 6:4, 8:4, 10:1 |
| 3 | 0:1, 4:4, 10:5 | 0:1, 6:4, 8:4, 10:1 |

For a circulant metric, let $r(i)=d(0,i)$. Then
$r'(i)=\#\{j:r(j)\ne r(j-i)\}$, with indices modulo 10, so the
table can also be obtained by counting directly from a single
row. The checker computes the complete matrices independently.
The unordered and ordered pair histograms agree up to tick two
and both differ at tick three. The minimum positive distance
already detects the difference at that tick. Diameter does not.

For a further delay, use residues modulo 21 and steps
$\pm\{1,3,6,7,8\}$ versus $\pm\{1,4,6,7,8\}$. Both graphs are
10-regular of diameter two. Their row histograms agree through
tick three and differ at tick four, with four and two witnesses
at distance eight from each vertex, respectively. This is a finite example,
without a claim of arbitrary delay.

## A distinction lost by global histograms

On the residues modulo eight, start with the square of the cycle
(steps ±1 and ±2), and delete edges `{0,1}` and `{0,6}`.
Compare the resulting graph with its complement. Both have 14
edges and diameter two, so they have the same initial global
histogram in either metric convention. The initial matrices are
obtained from each other by exchanging the entries 1 and 2.
Their first updated matrices are identical, as are all later
matrices, since the update uses equality of readings only.

The original degrees are 2 once, 3 twice and 4 five times.
The complement has degree 3 five times, 4 twice and 5 once.
Ordinary 1-WL sees this difference in its first refinement.
The global trace therefore misses a distinction ordinary 1-WL
makes. The per-vertex row histogram at tick zero already sees
these degrees, so this example does not apply to that readout.
In particular stable vertex refinement on the complete
distance-colored matrix at tick zero subsumes ordinary graph
1-WL. It uses distance 1 as the adjacency color, and can
recover the ordinary refinement by retaining only that color's
witness counts at each step. The delayed examples above then
give strictness in the other direction for the enriched protocol.

## An all-time upper bound by coherent pair refinement

Initialize ordered pair colors by equality, adjacency and
distinct nonadjacency. One joint-witness refinement replaces the
color of $(x,y)$ with its old color and the multiset
$$
\{\!\{(c(x,z),c(z,y)):z\in V\}\!\}.
$$
Use common encodings between graphs and count witnesses within
each graph. Stable pair colors are the coherent closure. In
particular every stable color $\gamma$ has fixed intersection
counts $p_{\alpha,\beta}^{\gamma}$ for the two witness colors.
This is the joint-witness convention for 2-WL.

Canonical distances are constant on these colors. The same holds
for shortest-path distances. To see it, start with distances known
when they are at most one and an infinity sentinel otherwise.
Each refinement determines the min-plus square of the previous
truncated distance array by its witness multiset. This doubles
the known distance radius by splitting a shortest path at an
intermediate vertex. Eventually all finite distances are obtained.
In the canonical metric, even the pair colors after just $t$
refinements already determine the values at tick $t$.

If the distance at tick $t$ on stable color $\alpha$ is $m_t(\alpha)$,
then its next value is
$$
m_{t+1}(\gamma)=
\sum_{\alpha,\beta}p_{\alpha,\beta}^{\gamma}
\,{\bf1}_{m_t(\alpha)\ne m_t(\beta)} .
$$
This uses symmetry of the metric to read $d(y,z)$ by $d(z,y)$.
Inductively, graphs equivalent under stable 2-WL have identical
histograms at every tick. The result also controls each vertex's
row histogram and even stable vertex refinement on any updated
distance-colored matrix. The stable diagonal color of $(x,x)$
determines counts of colors of $(x,z)$ from its witness multiset.
A stable color of $(x,z)$ determines the diagonal color of $(z,z)$,
by selecting its unique witness whose second pair is diagonal.
Thus every vertex refinement step is determined by stable
diagonal colors and their multiplicities.

This is an upper bound on these aggregate and refinement
readouts. Comparing whole metric matrices up to relabeling is a
different test. At tick zero, for example, the metric determines
the original adjacency relation. The distinction persists at
positive ticks for the $4\times4$ rook and Shrikhande graphs.
Both are strongly regular with parameters $(16,6,2,2)$, so
equality, adjacency and distinct nonadjacency already form
matching coherent pair colors. For either graph the update
gives distance 8 on edges and 10 on distinct nonedges. This
metric is fixed under subsequent updates, because the same
pair colors still encode exactly the same reading equalities.
The rook graph has 4-cliques, given by its rows and columns,
while the Shrikhande graph has none. The fixed metrics therefore
remain nonisometric even though all aggregate readouts above agree.

## A strict loss compared with 2-WL

On the residues modulo 9, take the circulant graph with steps
$\pm\{1,2\}$ and its complement with steps $\pm\{3,4\}$. Both are
4-regular and of diameter two. At tick zero their complete
distance-colored graphs agree under vertex refinement, and
their distance histograms agree. The two metrics are obtained
by exchanging the colors 1 and 2. The witness update depends
only on equality of readings, so their updated matrices are
identical even with labels held fixed, for every positive tick.

Nevertheless 2-WL distinguishes them in one refinement. In
the first graph every adjacent pair has at least one common
neighbor. In the second graph some edges have none. This changes
the joint-witness multiset on an edge. Thus an all-time trace
of these readouts can lose information retained by pair refinement.

The stable pair-color machinery is standard. The proof above
specializes the intersection-number recursion to this witness
update. [Fuhlbrück, Köbler and Verbitsky, 2-WL and coherent closure](https://drops.dagstuhl.de/storage/00lipics/lipics-vol154-stacs2020/LIPIcs.STACS.2020.43/LIPIcs.STACS.2020.43.pdf)
· [Coherent configurations and WL2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol334-icalp2025/html/LIPIcs.ICALP.2025.129/LIPIcs.ICALP.2025.129.html).
No priority claim is made for the two circulant examples.

Run `python3 -B time/counting-distances/graph_refinement_check.py`.
