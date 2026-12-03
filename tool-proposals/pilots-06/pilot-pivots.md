# N01 | Universal tournament erasure needs quadratically many pivots

Let \(u(n)\) be the minimum number of auxiliaries in one tournament that can leave all \(n!\) transitive tournaments on a fixed labeled survivor set. For \(n\ge 2\),
\[
 \frac{n-1}{4e}(n!)^{1/(n-1)} \;\le\; u(n) \;\le\; n(n-1).
\]
Thus \(u(n)=\Theta(n^2)\). The lower bound counts every obtainable survivor tournament, including cyclic outputs.

## Erasure and the layered upper bound

Maintain an ordered list of blocks, initially the whole vertex set. All edges between different blocks point from the earlier block to the later one. A directed triangle is confined to one block. Erasing \(p\) therefore replaces its block by two consecutive blocks, the current in-neighbors of \(p\) followed by its current out-neighbors, dropping empty blocks. Across the two new blocks, the only backward edges were in directed triangles through \(p\), so every edge now points forward. Edges inside either child are unchanged. In particular, the tournament induced on every current block is still the original one restricted to that block.

For the draft's construction, put one \(p_{i,x}\) for each survivor \(x\) in each layer \(i=1,\ldots,n-1\). Against survivors, orient \(x\to p_{i,x}\) and \(p_{i,x}\to y\) for \(y\ne x\). Point interlayer arcs from lower to higher \(i\). Choose the original survivor tournament and intralayer arcs arbitrarily. For target \(x_1,\ldots,x_n\), first erase \(p_{1,x_1},\ldots,p_{n-1,x_{n-1}}\) in that order. At step \(i\), \(x_i\) is the only surviving vertex in the left child of the active block. All as-yet-unselected survivors and all pivots in higher layers are in the right child, by their original edges to \(p_{i,x_i}\). After these steps every survivor occupies a different block in the desired order. Erase the unused auxiliaries in any order. The draft's two-survivor example works with either orientation of \(p,q\) for the same reason.

## Prune to at most \(n-1\) pivots

Fix a full erasure schedule and its block history. Keep exactly the erasures whose pivot has survivors on both sides within its own block. Each kept erasure increases the number of blocks containing survivors by one. It starts at one and ends at most \(n\), so at most \(n-1\) pivots are kept.

Run just the kept erasures on the original induced tournament on the survivors and kept pivots. This gives the same survivor output. To see this, compare to the full schedule restricted at each step to the survivors and the kept pivots that are still present. When a discarded pivot is erased, the only edges it can change lie between its two child blocks. A child with no survivors has no remaining kept pivot either, since its descendants can never acquire survivors. Thus that discarded step leaves the restricted tournament unchanged. At a kept step the erasure and restriction commute, since each edge update only tests a triangle on its endpoints and the pivot. The two runs agree by induction through the full schedule. This argument also handles discarded pivots that route other auxiliaries before the first survivor split.

## A fixed set of \(k\) pivots gives at most \(C_k\) outputs

Write \(C_j=\binom{2j}{j}/(j+1)\) for the Catalan numbers. Fix the survivor set and a set of \(k\) auxiliaries, all of which will be erased. Condition on the first pivot \(p\). Its two child vertex sets are fixed. Their erasures are independent, since every cross edge points forward. If \(d_p\) is the indegree of \(p\) in the tournament on the \(k\) auxiliary vertices alone, the two child problems have \(d_p\) and \(k-1-d_p\) auxiliaries. Inducting from \(C_0=1\), the number of outputs is at most
\[
 \sum_p C_{d_p}C_{k-1-d_p}
 \;\le\; \sum_{j=0}^{k-1}C_jC_{k-1-j}
 \;=\; C_k.
\]
The same argument bounds the number of ordered, pivot-labeled partition trees after forgetting the interleaving between the two child schedules. This tree bound is attained by a transitive auxiliary tournament, where the recursion on the auxiliaries is exactly the family of binary search trees on their fixed order. Distinct trees can yield the same survivor output.

For the middle inequality, the increasing indegrees \(d_1,\ldots,d_k\) satisfy \(\sum_{i=1}^r d_i\ge\binom r2\) for each \(r\), by counting the edges inside those \(r\) vertices. At \(r=k\) there is equality. Hence \(0,1,\ldots,k-1\) majorizes the degree sequence. The function on the integer interval \(0,\ldots,k-1\) given by \(f(j)=C_j C_{k-1-j}\) is log-convex, since \(C_{j+1}/C_j=(4j+2)/(j+2)\) increases and reflection preserves log-convexity. A positive log-convex function on an integer interval is convex after piecewise-linear interpolation, by the arithmetic-geometric mean inequality applied to neighboring terms. Karamata's inequality gives the claim.

There is also a direct form of the same convexity step. For \(0\le t\le k-1\) and increasing \(d_i\), write \((a)_+=\max(a,0)\). Then
\[
 \sum_{i=1}^k(t-d_i)_+
 =\max_{0\le r\le k}\left(rt-\sum_{i=1}^r d_i\right)
 \le\max_{0\le r\le k}\left(rt-\binom r2\right)
 =\sum_{j=0}^{k-1}(t-j)_+.
\]
Every convex function on this integer interval is an affine function plus a nonnegative linear combination of these hinges. The affine terms sum equally on both sequences.

## Count the possible witnesses

For \(m\) available auxiliaries and \(n\ge 2\), pruning and the Catalan bound give the necessary condition
\[
 n!\le\sum_{j=0}^{n-1}\binom mj C_j.
\]
This is the finite discriminator for small \(m,n\). For an explicit estimate, universality already gives \(m!\ge n!\) by counting full schedules, so \(m\ge n\). Put \(r=n-1\), use \(C_j\le 4^j\), and take \(z=r/(4m)\in(0,1]\). Then
\[
 \sum_{j=0}^{r}\binom mj C_j
 \le z^{-r}(1+4z)^m
 \le (4em/r)^r.
\]
Rearranging gives the stated lower bound, with asymptotic constant \(1/(4e^2)\) in front of \(n^2\). The weaker observation \(n!\le C_m\) alone gives \(\Omega(n\log n)\). The pruning step upgrades it to quadratic by charging only survivor-splitting pivots.

## Relationship to tournament quicksort

The partition recursion is the tournament quicksort used by Ailon, Charikar, and Newman for ranking. Here the surviving vertices are never chosen as pivots, and a processed auxiliary disappears. The question concerns the output range as the pivot schedule varies over one fixed input, and the useful cost is the number of installed auxiliaries. The ordinary comparison-sorting lower bound counts answers to adaptive binary comparisons on varying inputs. A pivot here makes a whole batch of fixed comparisons, so the Catalan count uses the tournament indegree inequalities instead. [Ailon, Charikar, and Newman, *Aggregating Inconsistent Information: Ranking and Clustering*, STOC 2005](https://users.eecs.northwestern.edu/~nickle/randAlg/AilonCN05.pdf)

A closely related counting technique appears in Acharya et al., Lemma 16. They maximize a convex sum over tournament degrees to bound expected quicksort comparisons. Here the convex sum comes from the products of two Catalan counts. These references establish the partition and degree-sequence precedents. The universal-erasure bound above is derived here, and the search did not establish its publication history. [Acharya et al., *Maximum Selection and Sorting with Adversarial Comparators*, JMLR 2018](https://jmlr.csail.mit.edu/papers/volume19/17-165/17-165.pdf)
