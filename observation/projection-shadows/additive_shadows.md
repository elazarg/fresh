# Three shadows and a crowd of impossible points

An array's shadow records how much mass remains at each position after deleting one coordinate. A point is a candidate when it appears in every shadow. It is a phantom if no nonnegative array with those shadows can put mass there.

## A unique answer with a large phantom population

Fix $d\ge3$, $k\ge1$, and $r=d-1$. Take the set
$$
P=\{(x,y_1,\ldots,y_r):y_i\in\{0,\ldots,k-1\},\ x=\textstyle\sum_i y_i\}.
$$
Each shadow has $m=k^r$ ones. Any nonnegative array with those shadows has the same total of $(x-\sum_i y_i)^2$ as $P$, namely zero. Each term in the expansion involves at most two coordinates, and each such marginal is obtained by summing a shadow because \(d\ge3\). All mass therefore lies on the plane, where the shadow deleting $x$ fixes the mass of every point.

For a candidate point write $t=x-\sum_i y_i$. The shadow deleting $x$ requires all $y_i$ to belong to the grid. The shadow deleting $y_i$ requires $y_i+t$ to belong to it. Each coordinate has $k-|t|$ choices for $|t|<k$, so the candidate count is
$$
J=k^r+2\sum_{j=1}^{k-1}j^r\sim \frac2d\,m^{d/(d-1)}
$$
as $k$ tends to infinity with $d$ fixed. The discrete Loomis–Whitney inequality gives $J\le m^{d/(d-1)}$ for any equal-size collection of shadows. The exponent is therefore optimal even for unique nonnegative reconstruction. For $d=3$ there are $(2k^3+k)/3$ candidates and only $k^2$ actual points.

### Intervals maximize the count for product grids on the additive plane

Replace the coordinate grids by arbitrary factor sets $A_i\subset\mathbb R$ of size $k$ and keep the plane $x=\sum_i y_i$. Let $r_i(t)$ be the number of elements $a\in A_i$ with $a+t\in A_i$. The same candidate condition gives $J=k^r+2\sum_{t>0}\prod_i r_i(t)$.

For any $q$ positive differences, the $j$th smallest point of $A_i$ has at most $\min(j-1,q)$ predecessors with one of those differences. Summing over $j$ shows that the $q$ largest $r_i(t)$ sum to at most the sum of the first $q$ entries of $(k-1,k-2,\ldots,1,0,\ldots)$. Both lists have total $\binom{k}{2}$.

Sorting the lists in the same order can only increase the sum of products. To see this, express each entry as a sum of level-set indicators. An intersection of level sets has size at most the smallest level set, attained simultaneously when the lists are aligned. Then replace each sorted list in turn with $(k-1,k-2,\ldots,1,0,\ldots)$. Summation by parts bounds its dot product with the decreasing product of the other lists by the dot product of the replacing list. Common-step arithmetic progressions attain equality.

### Cutting the plane by a cube improves the constant in three dimensions

Take all integer points in $[-n,n]^3$ with $a+b+c=0$. Each shadow has $m=3n^2+3n+1$ ones. Candidates satisfy $|a+b|,|a+c|,|b+c|\le n$ inside the same cube. The squared-sum argument again proves uniqueness.

After scaling by $n$, each of the six mixed-sign octants contributes volume $1/2$, since only the sum of the two same-sign coordinates adds a restriction. In each of the two same-sign octants, order the absolute coordinates $u\ge v\ge w$. The constraint reduces to $u+v\le1$, giving volume $6\int_0^{1/2}v(1-2v)\,dv=1/4$. The total volume is $7/2$. The boundary consists of finitely many planes, so the lattice count divided by $n^3$ tends to that volume. Hence $J/m^{3/2}$ tends to $7/(6\sqrt3)>2/3$. The best constant for unrestricted supports remains undetermined here.

## Four shadow bits can change the entire answer

Use two labels $X=\{\mathrm N,\mathrm S\}$ and take the occupied $YZ$ shadow to be an even bipartite path $y_0,z_1,y_1,\ldots,z_n,y_n$. Prescribe one incident edge of each label at every degree-two vertex. Set the labels at the endpoints to $\mathrm N,\mathrm S$ respectively. The unique reconstruction labels edges alternately from the first endpoint. Propagation also fixes the labeling among nonnegative real arrays. On any interior edge the opposite label is a phantom.

Switch the two endpoint labels. The $YZ$ and $XZ$ shadows stay identical, and four bits of one $2\times2$ rectangle in the $XY$ shadow change. Every edge now takes the opposite label, making the two $2n$-point reconstructions disjoint. Four bits are minimal for any nonzero change in just one shadow. The other two fix its row and column sums, so every affected row and column must have at least two changes.

For any consistent binary shadows with two labels, the $YZ$ graph has degree at most two, since each vertex can have at most one edge of each label. Each path has one feasible assignment by propagation from an endpoint. Each cycle has both alternating assignments and can also split mass fractionally between them. Uniqueness thus forces a union of paths. A path of length $\ell\ge2$ contributes $2\ell-2$ candidates, and a singleton edge contributes one. With $M\ge2$ edges in the $YZ$ shadow, the candidate count is at most $2M-2$, attained by a single path. The three shadows can have different sizes here. The uniqueness statement for real mass follows from propagation, while the finite path check enumerates binary labelings.

## Relation to known work

The squared-sum certificate is a special case of additive discrete tomography, where the separating function is a sum of functions visible in the shadows. The candidate counts above use this familiar certificate. [Fishburn, Lagarias, Reeds and Shepp on additivity and sets of uniqueness](https://doi.org/10.1016/0012-365X(91)90106-C). See [Onn and Vallejo, Permutohedra and minimal matrices](https://doi.org/10.1016/j.laa.2005.07.017) and [Discrete tomography for inscribable lattice sets](https://doi.org/10.1016/j.dam.2013.03.025).

The path uses the standard alternating-edge mechanism for bipartite matching. Fixed-shadow changes of arbitrarily large size are also known in three-way tables. The example above changes four shadow bits and compares the two resulting unique reconstructions. See [De Loera and Onn, Markov bases of three-way tables are arbitrarily complicated](https://www.sciencedirect.com/science/article/pii/S0747717105001185).

Run the finite checks with `python3 additive_shadows_check.py` from this folder.
