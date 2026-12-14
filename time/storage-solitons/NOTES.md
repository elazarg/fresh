# What every storage-capacity test can miss

Play the same schedule of unit deposits and withdrawals through an initially empty store of every integer capacity. Record the total number of accepted deposits at each capacity. Even this entire curve can leave a factor asymptotic to $\sqrt n$ undetermined in the cumulative stock carried by an unlimited store during a schedule of $2n$ steps. The exact curve gives a finite description of *every possible stock-level histogram*.

Assume $n\ge1$ deposits and $n$ withdrawals, with at least as many deposits as withdrawals in each prefix. Thus the unlimited stock is the height of a Dyck path. At capacity $k$ a deposit into a full store is rejected and a withdrawal from an empty store does nothing. Let $E(k)$ count accepted deposits, with $E(0)=0$. Sample stock just after each of the $2n$ operations. Its sum in the unlimited store is the holding cost $A$ at unit cost per item per step.

## Independent shifts describe all possible histograms

Define positive integer lengths $L_1,\ldots,L_b$ by
\[
\#\{i:L_i\ge k\}=E(k)-E(k-1),\quad k\ge1,
\qquad H=\max_i L_i.
\]
These are the soliton lengths of the box–ball capacity test. They sum to $n$. For a length $L$ and a shift $s$, form a multiset of $2L$ stock readings
\[
T(L,s)=\{s+1,\ldots,s+L\}\;\uplus\;\{s,\ldots,s+L-1\}.
\]

**Theorem.** The possible multisets of unlimited stock readings for a given test curve are exactly
\[
\mathop{\biguplus}_{i=1}^b T(L_i,s_i),
\qquad s_i\in\{0,1,\ldots,H-L_i\}\quad\text{independently}.
\]
Every allowable set of shifts can be realized using just one main branch to support all the others. In particular the same two schedules attain the extreme costs simultaneously for every nondecreasing cost per stock level.

**Reading the lengths.** Split the word into consecutive runs $U^aD^b$ with $a,b\ge1$. Prune every adjacent $UD$ peak simultaneously. Each run pair becomes $U^{a-1}D^{b-1}$; empty runs are allowed here. Compare capacity $k\ge1$ on the original and $k-1$ on the pruned word. Suppose their stocks agree at the start of a run pair, at $q\le k-1$. The counts of accepted up steps are $\min(a,k-q)$ and $\min(a-1,k-1-q)$, differing by one. Their peak stocks therefore differ by one, and after $b$ versus $b-1$ withdrawals their stocks agree again. Induction from zero gives
\[
E_w(k)=\#\{\text{peaks of }w\}+E_{\mathrm{prune}(w)}(k-1).
\]
Thus $E(k)-E(k-1)$ equals the number of peaks deleted in round $k$.

View each matched pair of steps as a vertex. Its directly nested pairs are its children in a rooted ordered forest; top-level pairs are roots. Give each vertex height equal to the number of vertices on its longest descending path, so a leaf has height one. Pruning deletes all leaves. Exactly the vertices of height $k$ disappear in round $k$. At each nonleaf mark one child of greatest height. The marked edges give disjoint chains partitioning the vertices, and a chain of length $L$ contains one vertex of every height from $L$ down to one. This proves that the chain lengths are precisely the $L_i$ above and that $H$ is the largest root-to-leaf vertex count.

**Reading and realizing the shifts.** If a chain begins below $s$ ancestor vertices, its vertices lie at depths $s,\ldots,s+L-1$, counting roots as depth zero. Opening and closing the matched pair at depth $j$ contribute the two stock readings $j+1,j$. This gives $T(L,s)$, and $s+L\le H$.

Conversely, start a chain of length $H$ at the root level. Place every other zero-shift chain as a separate root. For each positive $s_i$, attach the top of its chain as an extra child of the main chain's vertex at depth $s_i-1$. Every attachment ends at or above the final depth of the main chain. Its continuation can therefore still be the marked greatest-height child, with ties resolved in its favor. This forest has the required chain lengths and shifts; opening and closing its vertices in depth-first order yields the desired schedule.

## Sharp costs and missing values

Put $S=\sum_iL_i^2$. The exact set of holding costs is
\[
\left\{S+2\sum_i L_i s_i:0\le s_i\le H-L_i,\quad s_i\in\mathbb Z\right\}.
\]
The minimum is $S$ and the maximum is $2Hn-S$. With lengths $(5,3,2)$ the successive throughputs are $3,6,8,9,10$ at capacities one through five. The possible costs are $38+2(3a+2b)$ with $0\le a\le2$, $0\le b\le3$. Both $38$ and $62$ occur, while $40$ and $60$ are impossible despite having the right parity.

At fixed $n,H$, the largest ratio of maximum to minimum cost is
\[
\frac{2Hn}{H^2+n-H}-1.
\]
Indeed $S\ge H^2+(n-H)$, with equality for one length $H$ and $n-H$ lengths one. Comparing the formula at adjacent heights gives a positive difference precisely when $n>H(H+1)$ and equality when $n=H(H+1)$. A maximizing height is therefore the smallest positive $h$ with $h(h+1)\ge n$. This gives ratio $(1+o(1))\sqrt n$. For example, with 100 deposits and 100 withdrawals the test curve of one ten and 90 ones admits costs 190 and 1810. The low-cost schedule charges and drains to ten once, then executes 90 single deposits and withdrawals at zero. The high-cost schedule reaches nine, executes the 90 pairs there, visits ten, and drains.

## The full answer at a finite operating capacity

Fix $1\le k\le H$. Replace each $L_i$ by $l_i=\min(k,L_i)$. Apply the independent-shift formula to these shorter lengths with maximal height $k$. Finally add $n-E(k)$ copies each of stock readings zero and $k$. This is exactly the set of possible histograms at capacity $k$. For $k\ge H$ the unlimited formula applies directly.

To see necessity, couple stores of capacities $j\le k$ from zero. Their stock levels satisfy $0\le q_k-q_j\le k-j$ after every step, by induction under the two clipping updates. Whenever a deposit is rejected at $k$, every smaller store is full too. Whenever a withdrawal fails at $k$, all smaller stores are empty. Delete these idle steps. The store at $k$ ends empty because its level is bounded by the unlimited level, which ends at zero. Thus it rejects as many deposits as withdrawals. The retained steps form a Dyck word of height at most $k$, with the same throughput through capacity $k$. Its lengths therefore have exactly the original increments through $k$ and zero increments thereafter, giving the truncated multiset $\{l_i\}$. The deleted steps contributed just the stated readings at zero and $k$.

For sufficiency use the one-main-branch construction on the truncated lengths. Choose child order so that every attached short branch is traversed **before** continuing down the main branch toward its tip. Every chain truncated at length $k$ starts at root level. Restore each such chain to its desired original length $L_i$ by extending its tip by $L_i-k$ vertices. In the contour word this inserts $L_i-k$ extra up steps upon reaching level $k$ and extends the uninterrupted final descent by $L_i-k$ down steps. At operating capacity $k$ the extra ups occur at full stock and the extra trailing downs at zero. All other readings match the chosen truncated histogram. The extended forest has the prescribed original chain lengths.

For $k\le H$ the extreme holding costs are consequently $S_k=\sum_i L_i\min(k,L_i)$ and $2kn-S_k$. In the 100-deposit example, even a five-unit store can carry total stocks from $140$ to $860$ at the two extremes while passing the same throughput tests.

In fact **one pair of schedules realizes the opposite extremes for all operating capacities at once**, even for any nondecreasing cost per stock level. For the minimum concatenate $U^{L_i}D^{L_i}$. For the maximum reserve one longest length $H$. Start with $U^H$, execute a dip $D^{L_i}U^{L_i}$ for every remaining length, and finish with $D^H$. At capacity $k$ each dip starts and ends at $h=\min(k,H)$ and has the reflection, about level $h/2$, of the corresponding minimum-cost readings. The initial climb and final descent together have the same symmetric histogram as the separate length-$H$ excursion. This realizes the top shifts at each capacity without retuning the schedule.

## Antecedents

The finite-capacity carrier, its energy increments, and identification of soliton lengths with successive leaf prunings are established box–ball theory. Ferrari and Gabrielli develop the branch decomposition of the excursion tree; Levine, Lyu and Pike give the leaf-trimming and longest-path correspondences in Table 2. The independent shifts above describe the feasible stock histograms at a fixed soliton partition and operating capacity. Several words can realize one histogram. A different reservoir model in this repository identifies the level sizes of a tree from a tagged item's survival law. [Ferrari and Gabrielli](https://arxiv.org/abs/1906.06405) · [Levine, Lyu and Pike](https://doi.org/10.1093/imrn/rnaa166) · [Finite-capacity carrier processes, §3.2](https://doi.org/10.1017/fms.2024.74) · [Tagged-item reservoir](../../complexity/algorithm-first/off-contract/reservoir.md)

For two different operating capacities, which pairs of individually feasible histograms come from the same schedule?

Run `python3 -B time/storage-solitons/check.py` to enumerate all schedules through ten deposits, compare full histograms with the independent-shift prediction, and verify the extremal ratio at every size tested.
