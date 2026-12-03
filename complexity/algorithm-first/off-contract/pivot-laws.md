# Which random binary searches are unbiased on unsorted inputs?

Give position $i$ positive mass $w_i$ and set $S_k=w_1+\cdots+w_k$, $S_0=0$. Write a zero when a key is at most the threshold and a one otherwise. A zero sends upper-bound search right, a one sends it left. On an arbitrary bit word the output is the mass $S_K$ of the returned prefix. Calibration means that its expectation equals the true mass of the zeros. For unit weights this is ordinary rank. The [forward theorem](binary-search.md) proves calibration when pivots in each interval are sampled in proportion to mass.

There are two randomness models. In the first, each interval has its own fixed pivot distribution and draws afresh whenever reached. In the second, draw an arbitrary random binary search tree on the ordered positions before the run. Pivots at different nodes can then be correlated. Neither model sees the bit under a position before deciding to query it.

| Exact mean tests on length-$n$ inputs | Fresh interval draws | Arbitrarily correlated tree |
|---|---|---|
| Every word with exactly one $1\mathbin{\vert}0$ descent | Forces mass-proportional pivots in every interval, hence unbiasedness everywhere | Determines every rooted-subtree frequency. Can still miss bias on another word. |
| Every nonmonotone word | Same unique interval policy | Every one of the $2^n-n-1$ tests is indispensable. For $n\ge4$ different tree laws can still pass all the tests. |

## Recovering the policy from observed mean ranks

Fix an interval $I=[i,j]$ and a cut $i\le k<j$. Make positions before $i$ zero, $i$ through $k$ one, $k+1$ through $j$ zero, and positions after $j$ one. The output is $S_{i-1}$ if the first pivot in $I$ is at or before $k$, and $S_j$ otherwise. Outside queries always steer toward $I$. Once the first query in $I$ is made, the surviving side has only one possible boundary. Its mean $m$ gives
$$
 \Pr(\text{first pivot of }I\le k)=\frac{S_j-m}{S_j-S_{i-1}} .
$$
Successive differences recover $p_I(x)$, the probability that $x$ is that first pivot. Unbiasedness on this suite means exactly $p_I(x)=w_x/\sum_{h\in I}w_h$. There are $\binom{n+1}{3}$ such words, one per choice of $i,k,j$. Singleton interval probabilities are known.

There is a direct inversion from these marginal probabilities to the probability $g_I(x)$ that $I$ is an entire subtree with root $x$. Denote by $I_L,I_R,I_{LR}$ the intervals enlarged by the immediate left neighbor, right neighbor, or both. Then
$$
 g_I(x)=p_I(x)-p_{I_L}(x)-p_{I_R}(x)+p_{I_{LR}}(x).
$$
Omit a term if a boundary it requires is absent. To prove this, give any fixed tree distinct priorities with parents earlier than children. The first node of an interval is its earliest priority. That interval is the full subtree of this node precisely when each existing outside neighbor has earlier priority. Apply inclusion–exclusion to the two neighbors. This argument works for *any* distribution over trees. For fresh draws the pivot distribution on $I$ is therefore $g_I(x)/\sum_y g_I(y)$ whenever its denominator is positive.

Apply this to calibrated data. Independent exponential clocks of rates $w_i$ realize the measured $p_I$, with positive probability of every subtree, and their fresh pivot kernels are proportional to mass. The inversion forces exactly the same kernels at every interval for any calibrated fresh-draw policy. It also recovers a general fresh kernel from means alone on every reachable interval. The suite is irredundant at the positive reference policy: perturb one chosen cut probability slightly, leave all other measured cut probabilities fixed, and take successive differences to obtain interval laws close to the originals. In decreasing order of interval length, the first-hit law on $I$ is a mixture of hitting $I$ from a strict superset and reaching the exact state $I$ first. Both the former contribution and the probability of the latter depend only on strict-superset kernels. The latter probability is positive nearby. Solve for the kernel on $I$ by division. By continuity every solved kernel remains positive for a sufficiently small perturbation, and the probabilities sum to one.

**A maximum-entropy consequence.** Among *all* tree laws passing these one-descent tests, the independent mass-proportional tree law $Q$ uniquely maximizes entropy of the tree shape. For a fixed tree its probability under $Q$ is the product of its node pivot probabilities. Its log probability is therefore a sum of contributions indexed by rooted intervals $(I,x)$. Every calibrated law $P$ has the same frequencies $g_I(x)$ as $Q$. Consequently $\mathbb E_P\log Q=\mathbb E_Q\log Q$ and $H(Q)-H(P)=D(P\|Q)\ge0$, with equality only for $P=Q$. This concerns entropy of the whole tree. Random BST shape entropy and the connection with range minima are established. [Munro and Wild on random Cartesian trees and entropy](https://livrepository.liverpool.ac.uk/3051855/1/1903.02533v1.pdf#page=7)

## Why every unsorted word matters with correlated pivots

Let $f_T(b)$ be the prefix mass returned by a fixed tree $T$ on word $b$. Differences $f_{T'}-f_T$ vanish on all $n+1$ monotone words. **Their linear span is the full space of functions supported on the nonmonotone words.**

Fix an adjacent descent location $k$ and consider the slice $b_k=1,b_{k+1}=0$. For each word in the slice choose as common ancestors all positions to the left of $k$ where that word is zero, in increasing order, followed by all positions to the right of $k+1$ where it is one, in decreasing order. Each required answer sends the search to the remaining interval containing $k,k+1$. Fill the branches off this path identically in two trees. In the surviving interval use pivots $k$ then $k+1$ in the first tree, and $k+1$ then $k$ in the second. These nodes are adjacent positions, so this is one binary tree rotation with an empty middle subtree. Use identical outer subtrees.

If any ancestor answers differently, the two searches coincide. At the rotated pair they coincide on the bit pairs $00,01,11$. On $10$ the first search returns a gap at or left of $k-1$, the second at or right of $k+1$, a strict positive difference under positive masses. Thus the difference is supported on words in this slice containing every prescribed left zero and right one. In particular it is positive on the prescribed word. Ordered by inclusion of these prescribed sets, the resulting vectors form a triangular matrix with positive diagonal on the slice. They span every function supported there. Every nonmonotone word has an adjacent descent. Taking the sum of the slice spans proves the claim.

The reference law $Q$ assigns positive probability to every tree. Any linear combination of tree differences corresponds to a signed perturbation of tree probabilities of total mass zero. A sufficiently small multiple preserves positivity. We can therefore change the mean on **one chosen nonmonotone word alone**, keeping every other word exactly unbiased. More generally all small perturbations of the $2^n-n-1$ means are simultaneously achievable. If $C_n$ is the Catalan number counting ordered tree shapes, the affine dimension of the laws passing every test is $C_n-1-(2^n-n-1)$. It is already two at $n=4$.

**Four-position example.** Start with uniform random priority order on positions $1,2,3,4$. Increase the probabilities of orders $1234$ and $2431$ by $1/24$ each. Decrease those of $1243$ and $2341$ by the same amount. All one-descent tests still pass. On $1010$ the mean gap becomes $25/12$ instead of 2. This is the only incorrect mean among the sixteen inputs.

## The same single-search transcripts can conceal opposite correlations

On five positions use the usual uniform-root tree law except when position 3 is the root. In that case each child interval has length two. Toss one fair coin to choose the root of the left child. For the right child, choose the same relative position in one model, the opposite relative position in another. Any individual search goes down just one side. On *every* input its full transcript, including queried positions and stopping gap, has precisely the original distribution in both models.

Take the array $(2,1,3,5,4)$ and query thresholds 1 and 4 on the same tree. Under the independent-subtree law their covariance is zero by the inversion formula. Conditional on position 3 at the root, the low-threshold gap is 0 or 2 and the high-threshold gap is 3 or 5, with both pairs equiprobable. Matching child orientations adds conditional covariance $1$ and opposing them adds $-1$. Conditional means are unchanged and the altered root event has probability $1/5$. The two alternative laws thus give covariances $1/5$ and $-1/5$. Even knowing every individual run distribution leaves this joint statistic undetermined.

The earlier one-threshold sampler has an antecedent in Kerov. The inverse question here is which implementation assumptions let rank tests certify an unknown sampler. The tree-difference argument establishes the impossibility for all correlated priors. Historical priority for the inverse and test-count statements is unresolved. The [checker](check_pivot_laws.py) independently computes full rank modulo a prime through seven positions, recovers rooted-interval probabilities for two priors, and verifies every word of the four-position example.
