# The cost of a crease

For a nonempty finite set $A\subset\mathbb R$, let $F(A)$ be the minimum number of maps $x\mapsto |x-a|$ required to send $A$ to a singleton. Creases may be arbitrary real numbers, and a fold may merge zero marks. Let $G(A)$ be the least $k$ for which $A$ is contained in a translate of a signed sumset on $k$ generators.

**Theorem.** For every integer $r\ge1$ there is a full signed sumset $A_r$ on $3r$ positive integer generators, with $8^r$ distinct marks, such that $F(A_r)=4r$ and $G(A_r)=3r$. In particular the additive overhead is unbounded, even if the folder may choose arbitrary creases after seeing the whole set.

## A counting bound that charges individual trajectories

In an $m$-fold sequence, write $x_i$ for the location of a mark after fold $i$, starting at $x_0=x$, and write $a_i$ for the crease of fold $i$. Charge the trajectory one unit each time $x_{i-1}\ne a_i$. A collapsing sequence for a set of $2^k$ marks in which all trajectories are charged at most $k$ must admit $k$ consecutive exact halvings from its start.

To prove this, build the tree of occupied locations, with time levels $0,\ldots,m$ and edges running backward from each location to its occupied preimages. The singleton at level $m$ has weight 1. A node at 0 has at most the single preimage $a_i$, to which it passes its full weight. A node at positive distance passes half its weight to each occupied preimage. Each leaf at level 0 has weight $2^{-c}$, where $c$ is its trajectory's charge, and all leaf weights sum to at most 1. With $2^k$ leaves and $c\le k$ for each, equality holds. Every node at positive distance must therefore have two occupied preimages. At the first fold the even number of marks then forces all marks to be paired, since the crease can hold at most one unpaired mark. The same argument applies at every subsequent level of even size until the set is a singleton. This takes $k$ folds.

Take
$$
S=\{\pm2\pm3\pm4\}=\{-9,-5,-3,-1,1,3,5,9\}.
$$
The only crease that can pair all eight marks is the midpoint of the extremes, 0. Its output is $\{1,3,5,9\}$, where the two extreme marks sum to 10 and the middle two sum to 8. A second exact halving is impossible. Thus in **every** collapsing sequence on $S$, some trajectory is charged at least four times, regardless of the total number of folds. The centers $0,3,1,3$ give a four-fold collapse, with successive sets $\{1,3,5,9\}$, $\{0,2,6\}$, $\{1,5\}$, and $\{2\}$.

## Separating scales adds the costs

For each fixed nonempty finite set $B\subset\mathbb R$ and all sufficiently small $\varepsilon>0$, the following bound holds.
$$
F(S+\varepsilon B)\ge4+F(B).
$$

For the lower bound, suppose there are arbitrarily small positive scales violating it. Pick a sequence $\varepsilon_j\to0$ of such scales and pad each collapse to $m=3+F(B)$ folds. A line isometry $T$ satisfies $|T(x)-T(a)|=|x-a|$, so we can transport all later creases through any change of coordinates by an isometry. At each step we may replace a crease outside the current interval of marks by the nearest endpoint. The old and new outputs differ only by a translation, which we absorb into the later crease locations. For padding, a fold at a singleton's location preserves the singleton property. With this normalization the creases lie in a common bounded interval. The input sets are uniformly bounded and after each internal crease the output lies between zero and the preceding diameter. The diameter never increases because each fold is 1-Lipschitz.

Pass to a subsequence on which all $m$ crease coordinates converge, and apply their limits to $S$. By continuity, at each time the locations of the original points $s+\varepsilon_j b$ converge to the location of $s$ in the limiting sequence, for every $s\in S$ and $b\in B$. The limiting sequence collapses $S$, since the final locations were equal for each $j$.

Choose the initial mark $s$ whose limiting trajectory has at least four charged folds. At each such fold, the limiting location of $s$ is strictly to one side of the limiting crease. Since $B$ and the number of folds are finite, for all sufficiently large $j$ the entire evolving copy of $s+\varepsilon_j B$ is on that same side of the actual crease at all of these folds. Their restrictions to this copy are line isometries. Delete those steps from the sequence on the copy by transporting the retained creases through the omitted isometries. In detail, keep the modified copy isometric to the original evolving copy. At a deleted step the isometry relating them changes. At a retained step transport the center by the current isometry, so the two resulting sets are equal. This produces a collapsing sequence for $s+\varepsilon_j B$ in at most $m-4$ steps, fewer than $F(B)$ requires. An affine change of coordinates of nonzero slope preserves fold count by rescaling distances and transporting crease coordinates, so this is impossible.

If $B=-B$, there is also a matching upper bound for all sufficiently small positive scales. Run the four exhibited crease centers on $S+\varepsilon B$. Each copy around a coarse mark follows that mark with offsets in $\varepsilon B$. At a coarse input distinct from the crease, choose the scale so that the full copy lies strictly on the same side. Its offsets then retain their signs or all reverse. At a coarse input equal to the crease, its offsets become their absolute values. Both operations keep the offsets in $\varepsilon B$, and there are only finitely many nonzero coarse distances to consider. After four folds all marks lie in $2+\varepsilon B$, which can be collapsed in at most $F(B)$ further folds.

Start with $A_1=S$. Given $A_r$, form $S+\varepsilon A_r$ with $\varepsilon=1/q$ for an integer $q$ sufficiently large for both bounds and for the eight copies to be disjoint. Set $A_{r+1}=qS+A_r$. These are symmetric integer sets. The scale bounds and affine invariance give $F(A_{r+1})=4+F(A_r)$. The generating list adds $2q,3q,4q$, while disjointness multiplies the cardinality by eight. A signed sumset on $k$ generators has at most $2^k$ elements, so $G(A_r)=3r$. The existence of sufficiently large $q$ at each stage is proved by the limit argument. This proof gives no explicit threshold for $q$.

## What survives from the pitch

Unrolling a collapse backward does give $G(A)\le F(A)$. At a single reverse step the candidates for the preimage of $y\ge0$ are $a\pm y$. Expanding repeatedly from the terminal mark gives a translate of a signed sumset on one generator per fold. The cumulative products of the reverse signs are the signs on the generators. Keeping all formal sign choices drops the intermediate nonnegativity conditions, and the theorem quantifies a loss from doing so.

A sorted list does give an exact strategy when the positive generators satisfy $g_i>\sum_{j<i}g_j$ in increasing order. The largest generator separates the signs at the first crease, 0, so the image is a translate by that generator of the signed sumset of the remaining generators. Folding about that new center repeats the reduction, removing one generator per fold. The same sequence collapses any subset of the full signed sumset. For the full set, the $2^k$ marks certify optimality because every fold has fibers of size at most two. For arbitrary generators the examples force $4k/3$ folds for infinitely many $k$. The argument leaves the general worst-case upper bound and the optimal multiplicative overhead open.

## Prior work and priority limits

Asao et al. formulate the related problem of bringing marked planar points to a common point while excluding all unmarked points from its preimage. Their Lemma 3.4 addresses collinear marks using some-layers simple folds. Q04 allows unmarked preimages and applies every fold to the entire current set of marks. [Folding and Punching Paper, Journal of Information Processing 25 (2017), §3 and Lemma 3.4](https://www.jstage.jst.go.jp/article/ipsjjip/25/0/25_590/_pdf)

Cardinal et al. study the number of simple folds on a one-dimensional strip to realize prescribed equidistant mountain-valley creases. Their target is a crease pattern. [Algorithmic Folding Complexity, Graphs and Combinatorics 27 (2011)](https://erikdemaine.org/papers/PleatFolding_GC/)

The targeted literature check found nearby folding models. Priority for the signed-sumset gap and its scale-separation proof remains unverified.
