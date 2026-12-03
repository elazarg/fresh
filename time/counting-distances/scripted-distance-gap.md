# A single distance gap can read any finite binary word

Take the largest and the second-largest **distinct** distance values in a metric space and subtract the second from the first. This one isometry-invariant number can spell an arbitrary finite binary word under the witness update \(F\), with a constant separator on every intervening tick. The observer measure never changes during an orbit. The distance readout uses no chosen pair, labels, or new witness rule.

The alphabet is fixed across all words of a given length, in the usual probability units of \(F\). For the construction here its separation is of order the inverse square of the length. This loss of scale is unavoidable within the cumulative-mass construction below. It is not a universal bound for other initial geometries.

## Exact construction

For a nonempty word, write the length-\(L\) word as \(\sigma_0,\ldots,\sigma_{L-1}\in\{1,2\}\). Set \(q=L-1\) and use the following **unnormalized** masses, with fixed total \(Z\):
\[
 \epsilon=\frac1{100L},\qquad Z=4(L+1),\qquad
 M_0=1,\qquad M_j=1+\epsilon\sum_{i=1}^{j}\sigma_i\quad(1\le j\le q).
\]
In the initial quotient include:

- A piece of mass \(H=3\) with two atoms of mass \(3/2\), at internal distance \(3/Z\). Its internal metric is stationary.
- Two singleton pieces of masses \(1-\epsilon\sigma_0\) and \(1\).
- For each \(j\ge1\), a chain of singletons with total mass \(M_j\). Its masses are two copies of \(M_j/2^j\), then \(M_j/2^{j-1},\ldots,M_j/2\).
- Distinct positive padding singleton masses less than \(1/2\), to bring the total to \(Z\).

The padding can be taken rational. Its total depends on the word, and its pieces never contribute either of the two largest distances. It must avoid the finitely many masses that can occur anywhere in a chain, including its terminal mass. To construct it, use an even number \(K=2Z\) and start from the positive remaining mass divided by \(K\), which is less than \(1/2\). Place \(K\) rational masses in a short arithmetic progression centered there. A sufficiently small positive common difference keeps all masses in the desired interval. Only finitely many differences hit any forbidden value. The even choice of \(K\) avoids a pinned central mass.

Give the points in different initial pieces distance one, and divide the raw masses by \(Z\) to define the probability measure. The initial metric is ultrametric. The two-tick rule from [the equal-mass cascade](equal-mass-cascade.md) applies. The raw masses from distinct chains never agree, since the ratio of distinct \(M_j\)'s is strictly between \(1/2\) and \(2\), and is unequal to one. A chain's preterminal pieces are smaller than \(0.51\), and avoid the original larger pieces. Thus chain \(j\) creates one block of mass \(M_j\) precisely at the \(j\)-th even tick pair.

At tick \(2j+1\), different active pieces of raw masses \(u,v\) have distance \((u+v)/Z\). The two largest distinct values come from joining \(H\) to the two largest remaining raw masses. The latter are \(M_j,M_{j-1}\) for \(j\ge1\). At \(j=0\) they are the two baseline masses. These two cross distances exceed every other cross distance, since \(H=3\) and every other raw mass is at most \(1.02\). They also exceed every internal distance, since the latter is at most its piece mass divided by \(Z\). At each even tick all active cross distances are one. The second-largest distinct distance is exactly \(3/Z\) in the two-point piece. Therefore, for the gap \(G\),
\[
 G(d_{2j})=1-\frac3Z,\qquad
 G(d_{2j+1})=\frac{\epsilon}{Z}\sigma_j\quad(0\le j\le q).
\]
After the script ends, the even delimiter and last odd value repeat. At least three distinct active masses remain, so the eventual orbit has genuine isometry period two. The odd snapshots are themselves nonultrametric. The proof uses distinct distance values rather than counting the multiplicity of the longest pairs.

A nine-point example reads the word \(2,1,2\). Use two atoms of mass 60 in the stationary piece, then singleton masses \(32,40,22,22,13,13,26\), all divided by 288. The stationary piece has distance \(120/288\) within. Every other initial distance is one. In order, the odd gaps are \(1/36,1/72,1/36\), while every even gap is \(7/12\).

## Scale and fixed probability spaces

The gap alphabet is \(\{\Delta_L,2\Delta_L\}\) with \(\Delta_L=1/[400L(L+1)]\). The same delimiter and alphabet work for every length-\(L\) word. There are \(O(L^2)\) weighted atoms, since chain \(j\) has \(j+1\) and padding has \(O(L)\). The metric rule \(F\) and the scalar readout are exactly the same for all lengths. A fixed nonzero numerical gap independent of length is not claimed.

In this type of construction the gap scale cannot be improved to order \(1/L\). In physical probability units let \(m_j\) denote the successive increasing terminal masses, with \(m_j-m_{j-1}\ge g\) for \(1\le j\le q\). All these terminals are disjoint and present in the same fixed measure, so
\[
 1\ \ge\ \sum_{j=1}^{q}m_j\ \ge\ \frac{q(q+1)}2\,g .
\]
The lower and upper scale statements thus match in order as \(L\) grows. The upper bound assumes successive distinct terminals and does not rule out another kind of fixed-scale encoder.

All masses are rational. If a single probability measure is desired **across all scripts of one length**, choose a sufficiently large common denominator for the finitely many constructions of that length. Replace each weighted atom by the corresponding number of points in a uniform probability space and give distinct copies distance twice their individual mass. This is the duplication simulation from the cascade proof. Every cross distance between different original atoms is at least the sum of their original masses, including within the \(H\) piece. If either atom has several copies, the cross distance strictly exceeds the copy distance, so the update on the quotient is unchanged. The common denominator can be chosen large enough that the copy distance lies below \(3/Z\), so the top two distinct values are unchanged as well. Thus for fixed length the **same uniform measure on the same finite set** is possible, with only the initial metric changing. No economical bound on this common denominator is asserted here.

## Why a fixed pair and diameter cannot replace the gap in this class

For every finite ultrametric start with positive atomic weights, consider any fixed pair and its least original tree node containing both targets. The trees and modules in the cascade proof keep the two targets in that node's independent quotient evolution. Until the active groups containing the targets merge, the odd-tick distance is the sum of their masses. Those masses are nondecreasing. Once their groups merge, the distance freezes at the sum in the preceding odd tick. Thus the pair's odd-tick distance is nondecreasing for the entire orbit. Its even-tick distance from tick two is constant at the original node mass until the merge, when it can only fall to the frozen distance. The even- and odd-subsequence conclusions hold for the diameter too by taking maxima over the same collection of pairs. The initial metric scale can differ at tick zero.

This obstruction does not concern arbitrary nonultrametric starts. The script above uses a difference of two intrinsic order statistics, both nondecreasing on the script's odd ticks. Its nonmonotone trace comes from their changing gap. It is compatible with the two-cycle theorem for ultrametric input because the word occupies the transient.

## Related constructions and checks

The earlier [synchronized zoom](zoom-rigidity.md) places a known finite witness orbit on successive levels. The [long clock](long-clock.tex) keeps pre-existing periodic pieces isolated under a large cross distance. Neither gives a prescribed finite scalar word by that construction alone. Here the symbol is determined by endogenous mass merges during actual witness updates. Mémoli and Needham study distance distributions as intrinsic summaries, and Vershik, Veprev and Zatitskii study metric dynamics from a supplied measure-preserving transformation. Those tools inform the setting, while the time update here is \(F\) on the current distance matrix alone. The targeted search did not establish priority for the scalar programming result. [Mémoli and Needham](https://doi.org/10.1111/sapm.12526) · [Vershik, Veprev and Zatitskii](https://arxiv.org/abs/2311.14550)

Run the direct witness-update check with

    python3 -B time/counting-distances/scripted_distance_gap_check.py
