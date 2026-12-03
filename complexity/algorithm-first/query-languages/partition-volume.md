# How much material does a one-batch partition test use?

Each of $n$ labeled items has one of at most three unknown types. A test selects at most $b$ distinct items ($2\le b\le n$) and reports the parity of the number of same-type pairs in the pool. The whole batch must be specified before any answers are seen. One **item appearance** is one inclusion of one item in one pool. A pool of 100 items uses 100 appearances even though its response is a single bit.

**Theorem.** There is a randomized one-batch design with a polynomial-time decoder that simultaneously attains the following worst-case resource bounds. For each fixed partition it recovers the partition with probability at least $2/3$. It can report an inconclusive result on failure and never needs to report a wrong partition.
$$
 \begin{aligned}
 \text{number of queries}&=\Theta(n+n^2/b^2),\\
 \text{total item appearances}&=\Theta(n\log n+n^2/b).
 \end{aligned}
$$
The upper bounds use parity of same-type pairs and hold simultaneously for every realized batch as cost bounds. Both lower bounds hold even for expected resource costs and also hold under a promise of exactly three nonempty types and bounded error. In fact the lower bounds apply to **any** one-bit question about the partition restricted to each pool, allowing different questions at different pools. Raw item identities may be used by the question. Type names or comparisons to items outside the pool are unavailable.

Thus pools of size proportional to $\sqrt n$ suffice for linear query count, while pools of size proportional to $n/\log n$ suffice for optimal $O(n\log n)$ total appearances. The [four-mask decoder](partitions.md) already has linear query count with unbounded pools, but has exactly $2n^2$ expected appearances as listed, since each toggled pool is itself uniform. These bounds concern the aggregate, not the maximum load on a particular item. The construction uses a frequently queried anchor.

## The lower bounds

For the quadratic terms use the exceptional-triple experiment. Choose a uniform triple $T$, partition it as a pair and singleton in one of three ways, and make its complement a third class. Even after revealing $T$, a query touching it in at most one place sees the same restricted partition under all three choices. A pool of size $s$ touches it twice or more with probability at most $3\binom s2/\binom n2$. To achieve success $2/3$, the chance of at least one potentially distinguishing query must be at least $1/2$. Hence $E\sum_i s_i^2=\Omega(n^2)$, implying the $n^2/b^2$ and $n^2/b$ bounds. Counting three-class partitions supplies $\Omega(n)$ bits.

The logarithm in the appearance bound has a different origin. Choose a uniform residual set $R$ of size $r$, assign its complement one type and split $R$ uniformly into two nonempty unnamed types. Reveal $R$ after the batch is fixed. There are $2^{r-1}-1$ possible splits. Let $M_R$ count queries meeting $R$ at least twice. For each fixed $R$ and fixed batch randomness, only these queries can convey information about the split, so average success is at most $\min(1,2^{M_R}/(2^{r-1}-1))$. For dyadic $4\le r\le n/2$, success at least $2/3$ therefore requires $E M_R=\Omega(r)$ (if $M_R<r/2$, success is at most $1/2$). A pool of size $s$ contributes at most $\min(1,(sr/n)^2)$ to this expectation by counting pairs. Divide by $r$ and sum over those dyadic scales. For each pool separately,
$$
 \sum_{r=4,8,\ldots}^{n/2}\frac{\min(1,(sr/n)^2)}r=O(s/n).
$$
Below $n/s$ the terms grow geometrically; above it they decay geometrically. The necessary contributions total $\Omega(\log n)$, giving $E\sum_i s_i=\Omega(n\log n)$. This is a worst-input success guarantee; it does not require one fixed batch to succeed on all partitions simultaneously.

## What the parity answers encode

Before seeing any answers, ask every pair between a fixed anchor and another item. These $n-1$ queries will identify its whole class $A$. All additional pools below are chosen in the same batch, without knowing $A$. Afterward let $R$ be the complement. Assign one binary variable to each item of $R$ to encode its two possible types; flipping all variables is immaterial.

From the parity response to $S$ subtract the known contribution $\binom{|A\cap S|}{2}$ modulo two. There are no cross-class collisions with $A$. If $m=|S\cap R|$ and $w$ of those $m$ bits are ones, the remaining parity is
$$
 \binom m2-w(m-w)\pmod2 .
$$
With even $m$, this gives $w\bmod2$, a linear equation; with odd $m$, the response is independent of the unknown bits. Solve all even rows over $\mathbf F_2$. If their rank is $|R|-1$, the solution is unique up to exchanging the two types. If $r=|R|\ge2$ and the rank is $h$, the consistent system has $2^{r-h}$ solutions and thus exactly $2^{r-h-1}$ compatible anonymous residual partitions. Every solution is allowed under the at-most-three promise. Lower rank therefore certifies ambiguity. Empty or singleton $R$ needs no more information.

A competing assignment flips some nonempty proper set $D\subset R$. Put $E=R\setminus D$. It is distinguished by a pool exactly when that pool meets **both sides oddly**. This condition is independent of the true assignment. It lets the same fixed batch do its work across unknown residual sizes.

## A batch meeting both bounds

Put $L=\lceil n/b\rceil$ and use scales $t=L,2L,4L,\ldots$, ending at the first $t\ge n$. Independently draw $Ct$ pools at scale $t$, plus $CL^2$ extra pools at the first scale, for a sufficiently large integer constant $C$. To draw a pool, sample $s=\max(2,\lceil n/t\rceil)$ item indices independently with replacement. Keep each distinct sampled index with probability $1/2$, independently. Every resulting pool has size at most $s\le b$. Empty and singleton pools can be omitted because their responses are known.

The query count, including the anchor pairs, is $O(n+L^2)$. Each scale has $ts=O(n)$ before the factor $C$, including the last scale where $t<2n$. The supplement uses $O(nL)$ appearances. Together this gives $O(n\log b+n^2/b)$, equivalent to $O(n\log n+n^2/b)$ since $\log(n/b)=O(n/b)$.

For fixed disjoint sides of sizes $d,e>0$, the probability of meeting both oddly is exactly
$$
\tfrac14\left[1-(1-d/n)^s-(1-e/n)^s+(1-(d+e)/n)^s\right].
$$
The bracket is the probability the initial draws hit both sides. Given this event, thinning makes their two parities independent fair bits. For a lower bound, ask that the first $\lfloor s/2\rfloor$ draws hit the first side and the remaining draws hit the second. These events are independent. Each half contains at least $s/3$ draws, so their product, including the thinning factor, is at least $c_0\min(1,d/t)\min(1,e/t)$ with $c_0=(1-e^{-1/3})^2/4$, using $s\ge n/t$.

Order the sides so that $d\le e$ and write $r=d+e$. Across all independent queries, the sum of distinguishing probabilities is at least $cC d(1+\log(r/d))$ for an absolute $c>0$:

* For $d\ge L$, every scale from the first $t\ge d$ through the first $t\ge r$ contributes at least $c_0Cd/4$, since $t\le2r$ and $e\ge r/2$. There are at least $\log_2(r/d)$ such scales, and $r/d\ge2$.
* For $d<L\le r$, the same reasoning from $L$ through $r$ supplies the $d(1+\log(r/L))$ term. The $CL^2$ supplement contributes at least $c_0CdL/2$, covering $d\log(L/d)$.
* For $r<L$ the supplement alone contributes at least $c_0Cde$. Since $e\ge r/2$ this covers $d(1+\log(r/d))$.

By independence the probability of missing this split is at most the exponential of minus that sum. There are at most $\binom rd\le(\exp(1)r/d)^d$ choices of the smaller side. Choosing $C$ sufficiently large and summing over $1\le d\le r/2$ bounds the expected number of undistinguished unordered cuts below $1/3$, and hence also the probability of any such cut. Gaussian elimination certifies success on the realized batch. The constants here serve the asymptotic proof; the finite checker also exercises smaller sample budgets.

## Relation to earlier work and checks

Black, Mazumdar and Saha prove the randomized $\Omega(n^2/b^2)$ query bound even when a pool returns its entire induced partition. Their pair-coverage argument also implies the $\Omega(n^2/b)$ appearance term. The related count-of-represented-types oracle has bounded-size query results within logarithmic factors. Black, Lee, Mazumdar and Saha use anchors and multiple scales for that oracle. Montanaro and Shao use finite differences for graph parity. Priority remains open for the universal one-bit $\Omega(n\log n)$ appearance term and simultaneous sharp attainment by parity queries. [Black, Mazumdar and Saha, Theorem 1.3](https://arxiv.org/html/2505.05009v1) · [Black, Lee, Mazumdar and Saha, revised Table 1](https://arxiv.org/html/2409.10908v3) · [Montanaro and Shao](https://doi.org/10.4230/LIPIcs.TQC.2022.1)

The [certainty and confidence bounds](partition-certainty.md) give the cost of requiring a definitive answer on every partition, and the dependence on failure probability with unrestricted pool size.

From the project root run `python3 -B complexity/algorithm-first/query-languages/check_partition_volume.py`. The [checker](check_partition_volume.py) computes parity from the counts of equal pairs and compares the rank certificate with exhaustive decoding, including deliberately insufficient batches. It verified 90,384 cut/pool comparisons and 1,096 distinct transcripts with their compatible partitions. The original clipped sampler reproduced its 264 certified recoveries. The draw-and-thin sampler certified 263 of 264 seeded input and batch combinations through 96 items. One was inconclusive and every certified answer was correct. The checker also verified 55 exact sampler probabilities by enumerating draws and thinning masks, and 71,280 pool answers on pairs of partitions differing only at one item. The uniform success guarantee comes from the proof.
