# One round of feedback erases a quadratic search cost

A graph is known, and one of its vertices is hidden. Each yes/no test may name an independent set and ask whether it contains the hidden vertex. A deterministic strategy that needs at most $d$ fully adaptive tests can always be replaced by a one-round strategy using at most $d(d+1)/2$ tests, and that quadratic bound is sharp. With two rounds and $d\ge1$, the sharp number is
$$
 2d-\left\lfloor\frac{1+\sqrt{8d-7}}2\right\rfloor .
$$
The same complete multipartite graph is worst for every number of rounds. For fixed $r\ge2$, its exact leading and square-root terms in the $r$-round budget are
$$
 \frac{r}{r-1}d-\frac{\sqrt2}{(r-1)^{3/2}}\sqrt d+O_r(1).
$$

A round is a batch fixed before any answers in that batch are seen. Every experiment can use at most $r$ such batches, and its cost is the maximum total number of individual tests on any answer path. The graph, its allowable tests and all answers are exact. The task is to identify the vertex, with zero error. Empty queries may be omitted. A single known candidate requires no test.

A follow-up [separates feedback from recall](feedback.md).
[One bit choosing the next batch](one-bit.md) gives an exact
[One delayed bit](delay.md) can make partial first tests essential.
At depth 100 a delay of 25 slots costs no extra tests without
an archive and thirteen extra with a full archive.
formula for every number of labels saved for the decoder.

## Why the same graph is always worst

Follow the all-no spine of a depth-$d$ strategy. For each $i=1,\ldots,d$, let $I_i$ be the still-possible vertices that would first answer yes at the $i$-th test, padding missing levels with empty sets. These disjoint sets are independent, and their respective sizes are at most $2^{d-i}$, because after their yes answer there remain at most $d-i$ binary tests. There is at most one remaining vertex after all no answers.

Conversely, any partition of the graph into independent sets of these sizes and an optional residual singleton gives a depth-$d$ strategy: ask the independent classes in order until an answer is yes, then binary search the resulting class. Every subset of that class is an allowed query. This proves an exact capacity test for adaptive depth.

Let $T_d$ be the complete multipartite graph with part sizes
$$
 2^{d-1},\,2^{d-2},\,\ldots,\,2,\,1,\,1 .
$$
For $d=1$ this means two singletons, and $T_0$ denotes one vertex. The parts can be queried by this strategy, and its $2^d$ vertices force adaptive depth at least $d$ by the ordinary binary leaf count. Any graph of adaptive depth at most $d$ embeds into $T_d$ as a subgraph, by placing each spine class in its own part. Removing vertices or edges cannot make search harder. Therefore $T_d$ maximizes the cost of $r$ rounds for every $r$.

## Exactly one round

A one-round strategy is an injective binary signature assigned to each vertex. On a complete multipartite graph an independent query lies inside one part, so its coordinate cannot be shared between parts. A part with $n$ vertices requires at least $\lceil\log_2(n+1)\rceil$ coordinates if it avoids the all-zero signature, and at least $\lceil\log_2 n\rceil$ if it uses it. At most one part may use it. Conversely allocate exactly those disjoint coordinate blocks and choose the required number of signatures. This gives the exact one-round cost for any complete multipartite graph.

For $T_d$, the parts of sizes $1,2,\ldots,2^{d-1}$ cost $1,2,\ldots,d$ coordinates if nonzero signatures are required. Use the all-zero signature for the additional singleton. Assigning it instead to a different part would also save only one coordinate. Hence $T_d$ costs exactly $d(d+1)/2$.

## Exactly two rounds

For a second-round budget $t\ge0$, define
$$
 L(t)=\max\{\ell\ge1:\ell(\ell-1)/2\le t\}.
$$
Among $\ell$ unqueried parts of $T_d$, the $\ell$ smallest ones form the easiest instance for the last round. They give $T_{\ell-1}$, so the all-zero first-round branch cannot include more than $L(t)$ completely unqueried parts.

For the upper bound, choose $t=d-1$. In round one, ask one whole-part membership test for each of the $d+1-L(d-1)$ largest parts. A nonzero outcome gives one independent part of size at most $2^{d-1}$, distinguishable in $d-1$ parallel tests. The all-zero outcome leaves the $L(d-1)$ smallest parts at one-round cost at most $d-1$. Total cost is $2d-L(d-1)$.

For the lower bound, suppose there are $q$ first-round tests and no branch needs more than $t$ second-round tests. Every first-round coordinate belongs to one part. Its pattern is always zero for vertices in other parts. All nonzero patterns are confined to one part, while there is only one common all-zero outcome.

If $t\ge d-1$, the unqueried-part bound gives $q+t\ge d+1-\min(L(t),d+1)+t$. This expression is nondecreasing at integer $t$, since $L(t)$ increases by at most one per step. Its value at $d-1$ is the upper bound just achieved.

If $t<d-1$, call a part of size $2^j$ large when $j>t$, and put $u=d-1-t$. A large part requires at least $j-t$ first-round tests by the binary leaf count. If it uses exactly $j-t$ tests, the nonzero patterns can contain at most $(2^{j-t}-1)2^t$ of its members. At least $2^t$ remain in the common zero branch. This fills that entire branch, so every other part must be removed from it. In particular there is at most one large part using exactly $j-t$ tests. Every other large part needs at least $j-t+1$, whether it leaves some zero vertices or none.

There are $t+2$ small parts, including the extra singleton. If every large part uses at least $j-t+1$ tests, the small parts contribute at least $t+2-L(t)$ first-round tests, and
$$
 q+t\ge t+\frac{u(u+3)}2+t+2-L(t)
       =2d+\frac{u(u-1)}2-L(t)\ge2d-L(d-1).
$$
In the exceptional case with one underallocated large part, save one large-part test but all $t+2$ small parts must now be queried. This gives $q+t\ge2d-1$, also at least the announced bound. The upper and lower bounds coincide.

For example $T_4$, with part sizes $8,4,2,1,1$, costs $10$ one-round tests, $5$ two-round tests, and $4$ fully adaptive tests. The two-round strategy asks membership in the parts of sizes $8$ and $4$, then uses three parallel tests in each possible branch.

## Any fixed number of rounds

Write $D_r(d)$ for the $r$-round cost of $T_d$. The same graph extremality proved above means this is also the worst cost for any graph of adaptive depth at most $d$.

For $r\ge2$, ask whole-part membership for the $k$ largest parts in the first round, where $1\le k\le d$. A positive branch needs at most $d-1$ further tests in one batch. The all-zero branch leaves a copy of $T_{d-k}$. This gives
$$
 D_r(d)\le
 \min_{1\le k\le d}\{k+\max(d-1,D_{r-1}(d-k))\}.
$$
For a lower bound, consider a first batch of $q$ tests touching $k$ parts, of which $q_1$ tests lie in one largest part. Some pattern still represents at least $2^{d-1-q_1}$ members of that part, so the total cost is at least $q+d-1-q_1\ge k+d-2$. The common zero branch also contains every vertex of each unqueried part. For $1\le k\le d$, its induced graph contains $T_{d-k}$ by selecting the smallest capacities, hence total cost is at least $k+D_{r-1}(d-k)$. For $k=0$, the first batch cannot help and the cost is at least $D_{r-1}(d)$. For $k=d+1$, the preceding largest-part bound is already $2d-1$. Thus for the intermediate $k$, lower and upper recursions differ by only one.

To obtain the fixed-$r$ expansion, start with $D_2(d)=2d-\sqrt{2d}+O(1)$. Suppose $D_{r-1}(m)=a m-b\sqrt m+O_r(1)$, uniformly in the integer $m\ge0$, with $a>1$. Put $m=d-k$ in the recursions. Up to an additive $O_r(1)$, they minimize $d-m+\max(d,a m-b\sqrt m)$. For large $d$ the crossing lies at
$$
 m=d/a+b\,a^{-3/2}\sqrt d+O_r(1).
$$
Below that crossing the expression decreases with $m$. Above it the expression increases, since $a-1-b/(2\sqrt m)>0$ there for large $d$. Rounding $m$ changes the result by $O_r(1)$. The cases $k=0,d+1$ are larger to leading order for $r\ge3$. Therefore $a$ updates to $2-1/a$ and $b$ to $b/a^{3/2}$. This yields the claimed coefficients for each fixed $r$.

## Draw and antecedents

This crossing applies a graph requirement on vertex subsets (05C69) to membership search (90B40). The graph is supplied, so independence restricts the eligible membership queries. Graph reconstruction with independent-set queries starts with an unknown graph. General separating systems and search in rounds already formalize membership tests. The targeted sources did not supply the sharp extremal graph-and-round formulas above. Vatter's graph connection concerns maximal independent sets and the size of inclusion-minimal separating covers, a different extremum. [Katona, Rounds in Combinatorial Search](https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.09281.6), [Rounds in a combinatorial search problem](https://doi.org/10.1016/j.dam.2019.11.016), [Vatter](https://arxiv.org/abs/0911.4204), [Michel and Scott on graph reconstruction with MIS queries](https://arxiv.org/abs/2404.03472).

Other crossings were set aside. Resampling empirical independent-set weights at ties leads to the standard bootstrap difficulty for maxima of linear estimators. Resampling the Cartan weights of tensor products leads to known random walks in Weyl chambers and radial corrections in spin addition. A Fourier formulation of graph independence led to the standard orthogonal-representation relaxation, rather than an exact test constraint. [Fang and Santos on directionally differentiable functionals](https://arxiv.org/abs/1404.3763), [Grabiner and Magyar on tensor-power multiplicities](https://users.math.msu.edu/users/magyarp/papers/RandomWalk.pdf), [Lovász on Shannon capacity](https://doi.org/10.1109/TIT.1979.1055985).

For this draw, split `pdftotext -layout msc2020.pdf -` output into physical pages at form feeds. Use the pagewise multiline regular expression `^[ \t]*(\d\d[A-Z]\d\d)[ \t]+([^\n]+)` and exclude codes ending in `99`. The resulting 4,969 leaves span 63 two-digit families. Use `random.Random("msc2020-seventh-sedge")` to sample eight distinct families from the sorted prefixes and then draw one leaf from the sorted eligible leaves of each chosen family with the same generator.

| Code | PDF page | Label |
|---|---:|---|
| 00A22 | 4 | Formularies |
| 22E47 | 64 | Representations of Lie and real algebraic groups: algebraic methods (Verma modules, etc.) [See also 17B10] |
| 86A70 | 206 | Vulcanology; magma and lava flow |
| 42A10 | 112 | Trigonometric approximation |
| 62F40 | 165 | Bootstrap, jackknife and other resampling methods |
| 05C69 | 13 | Vertex subsets with special properties (dominating sets, independent sets, cliques, etc.) |
| 80A05 | 195 | Foundations of thermodynamics and heat transfer |
| 90B40 | 207 | Search theory |

Run `python3 -B complexity/independent-set-search/check.py` to enumerate direct strategies on 75 small labeled graphs and verify the one- and two-round formulas by enumerating allocations for the first six extremal graphs.

[Feedback in stages](stages.md) separates two schedules with
equal total capacity. [Explore the exact comparison](stages.html).
