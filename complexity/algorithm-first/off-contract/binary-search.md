# What binary search measures on an unsorted array

Let $a_1,\ldots,a_n$ be comparable keys in arbitrary order. An upper-bound search maintains adjacent candidate gaps from $l$ through $r$, initially $0$ through $n$. It queries a pivot $l<i\le r$. If $a_i\le t$, replace $l$ by $i$. Otherwise replace $r$ by $i-1$. Return the surviving gap $K_t$. In particular equality goes to the right. This loop always terminates. With sorted input it reports the number of keys at most $t$.

## A single sorted array explains every answer of a fixed tree

Fix the pivot tree before seeing the threshold, for example by always taking the midpoint. There is a unique nondecreasing array $b$ on the original value alphabet such that **binary search on $a$ answers every threshold exactly as search on $b$ would**. Compute $b$ recursively. Leave the root pivot value $v$ at its position, cap every value to its left at $v$, raise every value to its right to at least $v$, then recurse on the two subarrays. If $v\le t$, the entire capped left side belongs below the threshold and raising the right side preserves its comparison with $t$. If $v>t$, the symmetric argument applies. Induction proves the claim. The counts at successive distinct thresholds recover every multiplicity, giving uniqueness. Applying this procedure again fixes $b$. The output may lose some original keys and duplicate others. On input $(2,1)$ choosing the first pivot gives $(2,2)$ and choosing the second gives $(1,1)$.

## Random pivots and the inversion counts

Choose a uniform random ordering of the positions once. In each interval use the earliest position in that order. Each individual search thus has a uniform random pivot in its current interval. All thresholds use the **same** random tree. There is also a weighted version: give position $i$ a positive mass $w_i$, draw independent exponential clocks of rates $w_i$, and use increasing clock order. The root of each interval is chosen in proportion to its masses. Let $S_k=\sum_{i\le k}w_i$, with $S_0=0$, and report $X_t=S_{K_t}$. Ordinary random-pivot search is the case $w_i=1$.

**Joint moment theorem.** For thresholds $s\le t$,
$$
\mathbb E X_t=\sum_{a_i\le t}w_i,\qquad
\operatorname{Cov}(X_s,X_t)
=\sum_{i<j:\ a_i>t,\ a_j\le s}w_iw_j .
$$
The first formula makes the search an unbiased rank estimate on *every* input. Setting $s=t$ gives its exact variance. The second formula counts the inversions which cross both cuts. With independent trees for the two searches their covariance would vanish.

**Proof.** For a single threshold, color indices low or high. Conditional on choosing root $r$, apply the mean formula inductively in the surviving subinterval. If $r$ is low the conditional mean exceeds the true low mass by the high mass strictly left of $r$. If $r$ is high it falls short by the low mass strictly right of $r$. In the average over roots, each high-before-low pair contributes equal amounts with opposite signs, since its root probabilities are proportional to its endpoint masses. This proves the mean, including empty intervals.

For two thresholds color the keys $L$ if $a_i\le s$, $M$ if $s<a_i\le t$, and $H$ if $t<a_i$. Write $H_{<r}$ for the total mass of earlier high keys, and similarly for the other colors. Conditional on the root, the mean deviations for the two searches and the subtree carrying their joint randomness are as follows.

| Root | Deviation at $s$ | Deviation at $t$ | Common subtree |
|---|---:|---:|---|
| $L$ | $H_{<r}+M_{<r}$ | $H_{<r}$ | right |
| $M$ | $-L_{>r}$ | $H_{<r}$ | none |
| $H$ | $-L_{>r}$ | $-L_{>r}-M_{>r}$ | left |

Conditional on the root the subtrees have independent clock orders, by the memoryless property. Let $C$ be the claimed sum over $H$-before-$L$ pairs. By induction the conditional covariance retains just the pairs in the common subtree. The law of total covariance adds the average of the products of the two deviations. Here is the cancellation explicitly. Multiply by total mass $W$. For a pair $i<j$ colored $H,L$, factor out $w_iw_j$. In the products of deviations, the $L$-root row with $r=j$ contributes $H_{<j}+M_{<j}$. The $H$-root row with $r=i$ contributes $L_{>i}+M_{>i}$. The $M$-root row subtracts the mass of the middle colors strictly between $i$ and $j$. Together the coefficient is $H_{<j}+L_{>i}+M_{\rm all}$. These are exactly the root choices for which the pair is lost from the common subtree. The remaining roots contribute through the conditional covariance. Each pair consequently has total coefficient $W$. Division by $W$ completes the induction.

**Probe cost without sortedness.** In the unweighted case let $z$ and $o$ be the counts of keys on either side of the threshold. The expected number of probes is at most $H_z+H_o$, where $H_k=1+1/2+\cdots+1/k$ and $H_0=0$. Equality holds exactly when every low key precedes every high key. Indeed, use $H_z+H_o$ on the remaining interval as a potential. Given a low pivot, the number of remaining lows is uniform on $0,\ldots,z-1$, so its expected harmonic number is $H_z-1$. The number of highs can only decrease. A high pivot gives the symmetric calculation. Summing the expected drops proves the bound. A cross-threshold inversion gives positive probability of discarding an opposite-color key at the very first pivot, making the bound strict. Thus a single unbiased rank estimate uses logarithmically many comparisons in expectation even on the inputs with high variance.

## The search histogram remembers a permutation

Let $N_v$ be the mass assigned to key $v$ by the sorted array represented by this tree, the difference of $X$ at consecutive thresholds. Its expectation is the original mass at $v$. For distinct values $u<v$, taking finite differences of the covariance formula gives
$$
\operatorname{Cov}(N_u,N_v)=-\sum_{i<j:\ a_i=v,\ a_j=u} w_iw_j .
$$
Since the total mass is fixed, each diagonal covariance is the sum of the corresponding positive inversion weights. Thus for every real scoring function $f$,
$$
\operatorname{Var}\!\left(\sum_v f(v)N_v\right)
=\sum_{i<j:\ a_i>a_j}w_iw_j\big(f(a_i)-f(a_j)\big)^2 .
$$
This is the quadratic form of the weighted inversion graph on key values. For a permutation with unit weights every off-diagonal covariance is either $0$ or $-1$. Its value tells which of those two keys appeared first. Hence the covariance matrix determines the entire original permutation. This is an identifiability result about exact population moments. One run need not recover the input. For $(3,1,2)$, in increasing key order the covariance matrix is
$$
\begin{pmatrix}1&0&-1\\0&1&-1\\-1&-1&2\end{pmatrix}.
$$
With repeated keys the same calculation returns inversion counts by value pair.

There is an even simpler inversion formula for a permutation of $1,\dots,n$. Let $V_k$ be the variance of the single search at threshold $k$, with $V_0=0$. If the $k$ keys below or equal to the threshold occupy positions $j_1<\cdots<j_k$, the inversion count across the cut is $\sum_{h=1}^k(j_h-h)$. Therefore
$$
 \operatorname{position}(k)=k+V_k-V_{k-1}.
$$
These single-threshold variances already recover the permutation, even if separate runs use fresh randomness. The joint theorem additionally gives the inversion count for *each pair of values* in words with repetitions.

## One threshold already appears in Young diagram theory

For a fixed threshold write a zero for $a_i\le t$ and a one otherwise. Add a zero sentinel on the left and a one on the right. Put a valley at coordinate $S_k$ for every gap $0|1$ and a peak there for every gap $1|0$. If $V,H$ are the sets of valley and peak coordinates, the exact marginal probability at $v\in V$ is
$$
\Pr(X_t=v)=\frac{\prod_{h\in H}(v-h)}
                      {\prod_{u\in V\setminus\{v\}}(v-u)} .
$$
All other gaps have probability zero. In fact the whole one-threshold distribution determines its original bit word when the grid is known: the poles of its Cauchy transform give the valleys and the interlacing zeros give the peaks. Together with the sentinels these list every change of bit. In Young diagram coordinates this is Kerov’s transition measure, whose residues are the displayed probabilities. Kerov also gave an interval-shrinkage sampler. Long stretches of equal outcomes can be grouped by their total width in the formula. For a centered integer Young diagram the distribution describes where one box is added in Plancherel growth. The univariate law and this sampling principle have direct antecedents. [Kerov, transition probabilities](https://storage.lpetrov.cc/courses/ART2022/Kerov_ART_book.pdf#page=61) · [Kerov, interval shrinkage](https://storage.lpetrov.cc/courses/ART2022/Kerov_ART_book.pdf#page=180)

For a direct derivation, gap $k$ is reached precisely when every visited pivot agrees with searching for gap $k$ in a sorted array. Looking left from the gap, position $i$ is on that search path exactly when its clock is the earliest on $[i,k]$; on the right use $[k+1,i]$. On either side the indicators of successive new minima are independent. Indeed the minimum time in a prefix is independent of the relative order in that prefix by the exponential race, so the next clock beats it with probability equal to the new mass divided by the new total. The two sides also use disjoint clocks. Multiply the probabilities that none of the wrong-colored indices is such a minimum. Along a consecutive wrong-colored block the factors telescope, giving the corner formula. For example the bit word $11010$ has valleys $0,3,5$, peaks $2,4$, probabilities $8/15,1/6,3/10$, expected gap $2$ and variance $5$.

Local monotonicity reconstruction also studies consistent random repairs of arbitrary arrays, with guarantees in Hamming distance. The question here is which array a specified search already represents and how the shared pivots couple its histograms. Targeted searches located the one-threshold law and shrinkage sampler, but did not locate the inversion-covariance identity for the joint searches. That priority remains unverified. [Saks and Seshadhri](https://doi.org/10.1137/080728561)

Run `python3 -B complexity/algorithm-first/off-contract/check_search.py`. The checker computes marginal probabilities by exact interval recursion, and independently enumerates clock orders to compare all histogram means and covariances with the pair counts. [Checker](check_search.py)

The converse problem asks which pivot laws are forced by unbiased rank observations. The same setup gives exact calibration tests and an example with identical individual search transcripts but opposite joint correlations. [Inverse results](pivot-laws.md)
