# Four neighbors can force an arbitrarily long hidden staircase

Give each vertex of a finite connected simple graph an integer height \(z_v\). Its sensor measures the sum of its height differences to its neighbors, \(Lz(v)=\sum_{u\sim v}(z_v-z_u)\). The display rounds \(Lz(v)/3\) to the nearest integer. Thus the whole network reads zero exactly when \(\lvert Lz(v)\rvert\le1\) everywhere. An example on sixteen vertices has exactly these possibilities, up to adding the same integer to every height.

| Class of vertices, from left to right | Left end | Pair | Pair | Pair | Pair | Right end |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Number of vertices | 4 | 2 | 2 | 2 | 2 | 4 |
| First possible field | 0 | 0 | 0 | 0 | 0 | 0 |
| Second possible field | 0 | 1 | 2 | 3 | 4 | 5 |
| Third possible field | 0 | −1 | −2 | −3 | −4 | −5 |

**Theorem.** For every \(m\ge4\) there is a connected simple 4-regular graph on \(2m+4\) vertices whose only fields with zero display are \(z(v)=a+s\,i(v)\), where \(i(v)\) is its layer in \(\{0,\ldots,m-1\}\), \(a\in\mathbb Z\), and \(s\in\{-1,0,1\}\). Every nonconstant possibility uses all \(m\) levels. Four is the smallest maximum degree that can force arbitrarily many levels.

## The wiring and proof

Use a clique on four vertices at each end. Every intervening layer consists of two vertices. Join consecutive intervening pairs by all four edges. Split each end clique into two pairs and attach the two vertices of each pair to a single vertex of the adjacent intervening layer, using both adjacent vertices. Every vertex now has four neighbors. The construction uses \(m\ge4\) so that each end-adjacent pair has another pair as its next layer. With only one intervening pair, its two vertices would instead see different clique vertices at each end.

At either end let \(E\) be the spread of the four clique heights and \(T\) the absolute difference of the two heights in the adjacent layer. For two clique vertices \(u,v\), subtracting their Laplacians gives \(5(z_u-z_v)\) minus the difference between the heights of their external neighbors. Taking clique extrema gives \(5E\le2+T\). The two adjacent vertices see exactly the same two vertices in the next layer. Their other neighbors are two vertices each in the clique. Subtraction there gives \(4T\le2+2E\). Together the inequalities imply \(18E\le10\). Integrality gives \(E=T=0\). The same argument works at the opposite end, including when \(m=4\). The two vertices in every remaining layer have identical neighbors, so their height difference has absolute value at most \(2/4\). It too is zero.

Write \(a_i\) for the common height in layer \(i\). At an interior vertex the imbalance is \(2(2a_i-a_{i-1}-a_{i+1})\), an even integer with absolute value at most one. Therefore consecutive steps are equal. Each end vertex sees three equal heights and one vertex in the adjacent layer, giving \(\lvert a_1-a_0\rvert\le1\). Conversely, the three claimed slopes give zero imbalance in the interior and absolute imbalance at most one at the ends.

There is also a direct averaging interpretation on this graph. Each of four neighbors casts a vote equal to its height. The fields in the theorem are precisely those for which every vertex's current height is the **unique** nearest integer to its neighbors' mean. An internal voter on a ramp sees the exact mean. An end voter sees a mean a quarter-unit away.

## Why degree four is the threshold

A binary height field produces absolute imbalance equal to the number of edges crossing its cut at each vertex. A two-level zero-display field therefore exists exactly when the graph has a matching cut (take heights zero and one). Moshi proved that every connected simple graph with maximum degree at most three and at least eight vertices has a matching cut. This supplies a two-level field on every sufficiently large subcubic graph. Combined with the explicit four-neighbor family, it proves the degree threshold. [Moshi, *Matching Cutsets in Graphs*](https://cedric.cnam.fr/~bentzc/INITREC/Files/CP13.pdf)

In fact every connected subcubic graph admitting any nonconstant zero-display field admits one with two levels. Only sizes two through seven require an additional check. Among the 112 connected subcubic graphs of these orders in the Graph Atlas, eight have no matching cut. On each of the eight, pin one height to zero and enumerate the prospective imbalances in \(\{-1,0,1\}^{|V|}\) of sum zero. The reduced graph Laplacian is invertible. Its inverse gives an integral field only for the zero imbalance in these eight cases. This last finite step uses the completeness of the atlas. [Read and Wilson's Graph Atlas data in NetworkX](https://networkx.org/documentation/stable/reference/generated/networkx.generators.atlas.graph_atlas_g.html)

The [checker](rounded_degree_check.py) reproduces that enumeration with exact integer arithmetic and independently asks an integer solver to find a fourth normalized field on the strips with four, five and eight layers. It also verifies each of the three fields directly. The [companion construction](rounded_laplacian.md) lets the smallest detectable binary imbalance grow arbitrarily large while a multilevel field keeps imbalance one. The matching-cut theorem is prior work. Priority of the four-neighbor rigidity construction is unverified.
