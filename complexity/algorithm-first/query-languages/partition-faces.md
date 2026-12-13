# Fewer parity queries at the exact minimum number of appearances

Each query on a pool of labeled items returns the parity of the number of same-group pairs. The hidden partition has at most three groups. We require one preselected batch to recover every such partition. For $2\le b\le n$, where $b$ is the maximum pool size, the minimum total number of item appearances is exactly $n(n-1)$. [Lower bound](partition-certainty.md)

**Construction.** Let $\alpha=\log_2 3$. There is an explicit batch with exactly $n-1$ appearances of each item and $O(n^2/b^{2-\alpha})$ queries. For $n=2^h+1$ and $b\ge n-1$, it uses exactly $3^h$ queries. With unrestricted pools this gives $O(n^{1.585})$ queries for all $n$. The best bound here without the exact appearance constraint is $\Theta(n^2/b)$.

The cube separating family is the published tensor power of the binary $[3,2,2]$ intersecting code. Cohen and Lempel give this family in Example 5 and credit Miklós. The [six-, ten- and 19-item constructions](partition-codes.md) improve the query bounds at the same exact appearance budget. Priority for this partition-recovery application remains unverified. [Cohen and Lempel](https://doi.org/10.1016/0012-365X(85)90190-6) · [Miklós](https://doi.org/10.1016/0166-218X(84)90018-0)

## The cube with one anchor

Take one item as the anchor and label the other $m=2^h$ items by binary strings of length $h$. Ask the $m$ pair comparisons to the anchor. Also query every face of the cube with at least two vertices. A face fixes some coordinates to zero or one and leaves the others free.

There are $3^h$ faces, including $m$ singleton faces, so the total query count is $3^h$. Each vertex belongs to $2^h$ faces since each coordinate can be fixed to its bit or left free. Omitting its singleton and adding its anchor comparison leaves its load exactly $m$. The anchor itself appears $m$ times.

To see why these pools suffice, first recover the anchor's class. The remaining items have at most two types. Any competing assignment differs by flipping a nonempty proper set $D$ of these remaining items. Write $E$ for the ones left unflipped. A pool's parity changes precisely when it meets both $D$ and $E$ oddly, since exactly the same-group statuses of the cross pairs between $D$ and $E$ are toggled. Flipping all remaining items just renames the two groups.

Choose $x\in D$, $y\in E$ at minimum Hamming distance. Take the smallest cube face containing $x,y$ by fixing the coordinates where they agree. Every other point of this face is strictly closer to both endpoints than the endpoints are to one another. If that point belonged to $D$ or $E$ it would contradict minimality. The face therefore contains exactly one item of each side. It is a queried face and distinguishes the competitor. This proof permits any number of anchor-class items on the same face.

For $n=65$ this gives 729 queries and 4,160 appearances. Testing every pair uses 2,080 queries and the same number of appearances. For $n=257$ the query counts are 6,561 and 32,896 respectively.

## Arbitrary sizes and caps

Set $m=n-1$. Keep the $m$ anchor pairs. Let $B$ be the largest power of two at most $b/2$. Divide the $m$ other items into as many blocks of size $B$ as possible, then use the binary expansion of the remainder. Each smaller size occurs at most once.

* Within each block, query every nonsingleton face of its binary cube.
* For each pair of blocks of sizes $a\ge s$, tile the larger block into $a/s$ groups of size $s$. Label each tile and the smaller block by the same binary strings. For each tile and each face $F$ of the size-$s$ cube, query the union of the two copies of $F$, including singleton faces. Its size is at most $2s\le b$.

If both sides of a residual flip meet the same block, the minimum-distance argument above yields an internal witness. Otherwise choose a block meeting $D$ and one meeting $E$. Choose a tile in the larger block that meets its side. The two sets of occupied labels on the two copies of the cube are nonempty. If they overlap, a shared singleton label gives a two-item witness. If they are disjoint, a nearest pair of labels gives a face meeting each label set exactly once. The query on the two copies distinguishes the flip. Thus the same binary rank decoder works with these pools.

An item in a block of size $a$ appears in $a-1$ internal faces. A comparison with a block of size $s$ adds exactly $s$ appearances to that item. Indeed, one vertex of a size-$s$ tile occurs in $s$ faces, and a vertex on the smaller side participates in all $a/s$ tiles of the larger side, for $a$ appearances altogether. Summing the other block sizes and adding the anchor pair gives exactly $m$ appearances per item.

A block of size $a$ has $a^\alpha$ faces. The internal queries plus the anchor pairs therefore cost $\sum_a a^\alpha$. A pair of blocks of sizes $a\ge s$ uses $a s^{\alpha-1}$ queries. If there are $k=\lfloor m/B\rfloor$ full blocks, full/full pairs cost $O(k^2 B^\alpha)$. The smaller sizes have $\sum_{s<B}s^{\alpha-1}=O(B^{\alpha-1})$ by geometric summation. Charging each remaining pair to its larger block bounds their total by $O(mB^{\alpha-1})$, which also bounds the internal term. Since $B$ is of order $b$ and $B\le m$, both terms are $O(n^2/b^{2-\alpha})$.

These are upper bounds at the exact appearance budget. Whether $O(n^2/b)$ queries are achievable at that budget for every $n,b$ remains open in this project. The decoder has polynomial running time, and generating the listed face pools needs no search for a design.

From the project root run `python3 -B complexity/algorithm-first/query-languages/check_exact_appearances.py`. The [checker](check_exact_appearances.py) verifies per-item loads, caps and distinctness through 64 items, then checks the decoded answers against every partition into at most three groups and every cap through nine items.
