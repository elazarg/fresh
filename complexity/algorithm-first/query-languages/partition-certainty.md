# How much does a guaranteed answer cost?

A hidden partition assigns the $n$ labeled items to at most three anonymous classes. A query selects a pool of at most $b$ items, $2\le b\le n$, and returns the parity of its number of same-class pairs. All pools are chosen before the first answer. An appearance counts one item in one pool.

| Required guarantee | Optimal query count | Optimal total appearances |
|---|---:|---:|
| For each partition, return it with probability at least $2/3$ and otherwise report inconclusive | $\Theta(n+n^2/b^2)$ | $\Theta(n\log n+n^2/b)$ |
| One fixed batch identifies every partition | $\Theta(n^2/b)$ | exactly $n(n-1)$ |

The first row is proved in the [bounded-pool note](partition-volume.md). The two asymptotic bounds in each row are simultaneously attainable. Testing every pair attains the exact appearance minimum in the second row. The [intersecting-code constructions](partition-codes.md) attain that exact minimum with fewer queries for large caps. Whether the exact appearance minimum and $O(n^2/b)$ queries can always be attained together remains unresolved here. With $b=n$ both guarantees take only order $n$ one-bit answers. Requiring certainty raises the item appearances from order $n\log n$ to order $n^2$.

## Every item needs its own full-rank system

Fix an item $i$. For every nonempty set $E$ of other items, consider two possible partitions. In the first, $i$ is alone, $E$ is a class, and all remaining items form a class if any remain. In the second, merge $i$ into $E$. Exactly the pairs $\{i,j\}$ for $j\in E$ change their equality status. Thus the responses differ on pool $S$ precisely when
$$
i\in S \quad\text{and}\quad |S\cap E|\equiv1\pmod2.
$$
Keep only the pools containing $i$, remove $i$ from each, and write the remaining incidence vectors as rows of a binary matrix $H_i$ on $n-1$ columns. A nonzero vector in its kernel would be a choice of $E$ invisible to the whole batch. Consequently $H_i$ has rank $n-1$ and $i$ appears at least $n-1$ times. Sum over $i$. Querying each unordered pair once uses exactly $n(n-1)$ appearances and determines every class. The lower bound uses the promise of **at most three** classes, including partitions with different numbers of classes.

This argument also applies to a randomized batch required to identify each input with probability one. There are finitely many possible inputs, so almost every realized choice of coins works for all of them.

## Optimal query count with a size cap

The appearance bound divided by $b$ gives at least $n(n-1)/b$ queries. For the upper bound, split the items into blocks of size at most $\lfloor b/2\rfloor$. On the union of every two blocks, use a fixed list of $O(m)$ parity queries distinguishing all partitions of its $m\le b$ items into at most three classes.

Here is a local list with fewer than $5m$ queries. A uniform pool meets each of two fixed disjoint nonempty sets $D,E$ oddly with probability $1/4$. There are fewer than $3^m$ ordered choices of $D,E$. For $4m$ independent pools the probability that some choice goes undetected is at most
$$
3^m(3/4)^{4m}=(243/256)^m<1.
$$
Fix a successful family and add $m-1$ comparisons to one local anchor. After those answers reveal its class, every nonconstant residual flip defines disjoint nonempty sides. Some pool meets both oddly, distinguishing the flip. The rank decoder therefore recovers the local partition for every input. This argument proves existence and permits exhaustive offline design.

The block pairs use $O((n/b)^2 b)=O(n^2/b)$ queries and $O(n^2)$ appearances in all. Every item pair lies in some union, so the local partitions determine the global equivalence relation. Decoding the local lists and reconciling their equality answers takes polynomial time given the design.

There is also a direct coding-theoretic source of lists. On an $m$-item union include the local anchor queries. Use as additional pools the rows of a binary matrix $G$ defining an injective map from $m$ message coordinates into a binary intersecting code. For nonempty disjoint residual sets $D,E$, their indicator vectors have nonzero codewords $G1_D,G1_E$. Intersecting codes guarantee a coordinate equal to one in both, exactly the required pair of odd intersections. A positive-rate family gives order $m$ pools at the supported dimensions, and extra unused message coordinates can be set to zero. Binary intersecting codes and constructive positive-rate families have an established literature. [Cohen and Zémor, *Intersecting codes and independent families*](https://doi.org/10.1109/18.340462)

## The confidence curve for unrestricted pools

Let $b=n$ and $0<\delta\le1/3$. A single random parity batch can return the correct partition with probability at least $1-\delta$ on each input, certifying its answer whenever it returns one. The optimal total appearances, up to absolute constants, are
$$
\Theta\!\left(n\log n+n\min\{n,\log(1/\delta)\}\right).
$$
A batch attaining this order uses $O(n)$ queries. The lower bound even allows occasional incorrect outputs and counts appearances in expectation.

For a decoder that only reports certified partitions, the lower bound has a quantitative form for every pool cap and $0\le\delta\le 1/3$:
$$
\mathbb E L\ \ge\ -n\log_2\!\left(\delta+(1-\delta)2^{-(n-1)}\right).
$$
Indeed, let $h_i$ be the rank of $H_i$ for the random batch. Fix a nonempty $E$. If $H_i1_E=0$, the two partitions constructed above give the same transcript. A correct certificate is impossible on that transcript, so this event has probability at most $\delta$ on the random design. For a realized $H_i$ exactly $2^{n-1-h_i}-1$ of the nonempty sets $E$ lie in its kernel. Averaging the indicators over $E$ and including the always-invisible empty set gives
$$
2^{-\mathbb E h_i}\le \mathbb E[2^{-h_i}]
\le \delta+(1-\delta)2^{-(n-1)} .
$$
The first inequality is Jensen's. Each appearance of $i$ contributes at most one to its rank. Taking logarithms and summing gives the displayed bound, including $n(n-1)$ at $\delta=0$. For a decoder allowed incorrect answers, couple both runs using identical coins. Both answers are correct with probability at least $1-2\delta$, so the same proof uses $2\delta$ in place of $\delta$ and gives the same asymptotic confidence term. Combine with the independent $\Omega(n\log n)$ bound.

For the upper bound, the proof of the bounded-pool theorem makes the expected number of undetected nontrivial residual cuts at most $1/3$ on every fixed input. Append $h=\lceil\log_{4/3}(1/\delta)\rceil$ independent uniform pools to the same batch. Any one surviving cut has disjoint nonempty sides. A uniform pool meets both oddly with probability exactly $1/4$. The expected number still undetected is at most $(3/4)^h/3\le\delta$, bounding the chance of an inconclusive answer. These pools add at most $nh$ appearances. When $h>n$, use the certain $O(n)$-query construction above instead.

In particular, asking for failure at most $n^{-10}$ still costs order $n\log n$ appearances. Asking for failure at most $2^{-n}$ already costs order $n^2$. The proofs concern one nonadaptive batch. Historical priority for the sharp appearance bounds is unresolved.
