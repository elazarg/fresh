# When a zero counter remembers its candidate

Boyer–Moore majority vote stores a ballot as its candidate and keeps a counter. Suppose ballots have a symmetric, reflexive agreement relation. A disagreement edge joins two distinct labels that reject each other. Two implementations that agree under equality can now give different answers. Both initialize the first ballot as candidate with counter one. With a positive counter, both increment on agreement and decrement on disagreement, keeping the candidate. They differ on the ballot arriving **after the counter reaches zero**.

| Rule | Action on the next ballot at zero |
|---|---|
| Reset first | Install the incoming ballot as candidate and set the counter to one. |
| Test agreement first | Set the counter to one. Keep the old candidate if it agrees with the incoming ballot, and install the incoming ballot if they disagree. |

Moore's description uses the first rule. With equality, the only ballot that can retain the old candidate under the second rule is a copy of that candidate, so the choice is immaterial. [Moore's worked example](https://www.cs.utexas.edu/~moore/best-ideas/mjrty/example.html)

## The replication threshold

Fix a simple graph $G$ on $t\ge 2$ vertices. One copy of the seed has one ballot per vertex and $t-1$ wildcards. Vertex ballots disagree along the edges of $G$. A wildcard agrees with every ballot. Take $k>0$ copies, permute their ballots arbitrarily, and ask whether some order ends at zero.

A set *totally dominates* if every vertex has a neighbor in the set, including every member of the set. Write $\gamma_t(G)$ for its minimum size. Write $L(G)$ for the fewest **vertex visits**, counting repeats, in a walk whose visited vertices totally dominate. The endpoints are free and each successive pair of vertices in the walk shares an edge. An impossible minimum is infinity.

| Rule | Exactly the positive copy counts that can end at zero |
|---|---|
| Reset first | Even $k\ge 2\gamma_t(G)$ |
| Test agreement first | Even $k\ge 2L(G)$ |

**Proof.** An erasing order has equally many increments and decrements, counting the ballot at zero as an increment. All $k(t-1)$ wildcards increment. If $I$ vertex ballots increment, the balance equation is $k(t-1)+I=kt-I$, hence $I=k/2$. This forces even $k$. A wildcard candidate would accept every later ballot and could never return to zero.

Record the initial candidate and each subsequent change of candidate. Each recorded visit uses an incrementing vertex ballot. The record thus has at most $k/2$ visits. Any vertex with no neighbor in the record would have to increment on every one of its $k$ ballots. That exceeds the entire budget, so the record totally dominates. Testing agreement first also forces every change to follow a disagreement edge, making the record a walk.

Conversely, write $k=2r$. Choose the members of a total dominating set in any order for reset first, or the successive visits of a totally dominating walk for agreement first. The chosen list has at most $r$ entries. Extend it to $r$ block leaders by repeating its last vertex. A repeated leader starts another block with the same candidate.

Set aside one vertex ballot for each leader, then one adjacent ballot as a decrement for each block. Even if reservations concentrate on a single type, every type started with $2r$ copies and there are only $2r$ reservations altogether. Distribute each remaining vertex ballot to a block whose leader is its neighbor. If a block now holds $d\ge 1$ decrementing ballots, spell it as the leader, $d-1$ wildcards, then the $d$ decrements. It starts and ends at zero. The successive leaders satisfy the specified reset rule. The blocks use $(kt-r)-r=k(t-1)$ wildcards, the exact supply.

## Two examples

* Two disjoint edges $ab$ and $cd$ force all four vertices into every total dominating set. With reset first an eight-copy witness is $(a\,w^6 b^7)(b\,w^6 a^7)(c\,w^6 d^7)(d\,w^6 c^7)$, where $w$ is the wildcard. Each block ends at zero. With agreement first every candidate belongs to the same connected component, so no positive number of copies erases.
* Number a seven-vertex path consecutively. The set $\{2,3,5,6\}$ totally dominates. Three vertices could dominate at most six because each has at most two neighbors. Hence reset first needs eight copies. A dominating walk must visit both 2 and 6 to dominate the endpoints. Traveling between them takes five visits, and $2,3,4,5,6$ suffices. Agreement first therefore needs ten copies.

## What the walk costs

For a tree with at least two nonleaf vertices, let $C$ be the subtree induced by its nonleaves, $c=|C|$, and $D$ its diameter in edges. Then
$$L(G)=2c-1-D.$$
Removing any nonleaf splits the tree into at least two components. A walk that avoids this vertex stays in one component and cannot dominate its neighbor in another. Thus every nonleaf must be visited. Conversely $C$ totally dominates, and a walk covering $C$ can start and end inside it. A shortest walk has no need to visit leaves of the original tree. Each edge of $C$ outside the unique path between the walk's endpoints must be crossed twice, and every edge on the path at least once. Taking diameter endpoints and traversing every side branch out and back attains the bound. A star or a single edge has $L=2$.

The cost of revisiting a vertex can be essential. Take a star with three arms and attach a private leaf to each of its four original vertices. Those four vertices are forced by their leaves and totally dominate. A candidate walk must visit all three arms via the center. Five visits suffice and four cannot. Here the two rules again need eight and ten copies, even though the four forced candidates already form a connected set.

**Computational consequence.** Given the disagreement graph and unary ballot counts, erasure for the agreement-first rule is NP-complete even on these seeds with connected $G$. Given a connected graph $H$ on $n\ge 2$ vertices, attach a private leaf to each vertex to obtain $G$. Every totally dominating walk in $G$ must visit all $n$ original vertices. It can do so in at most $n$ visits exactly when $H$ has a Hamiltonian path. In the reverse direction a Hamiltonian path totally dominates the augmented graph because $n\ge 2$. Choose $k=2n$. The explicit ballot list has $2n(4n-1)$ entries and an order certifies a yes answer. For the connected Hamiltonian-path source problem, one can split a vertex of a connected undirected Hamiltonian-cycle instance into two copies with the same former neighbors, and give each copy a private leaf. Those leaves force the endpoints of any Hamiltonian path, which glues back to a cycle. Disconnected cycle instances on at least three vertices are immediate no instances. [Karp, *Reducibility among Combinatorial Problems*](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf)

Dominating walks have a graph-theoretic literature. The watchman's walk minimizes the length of a **closed** dominating walk. The candidate rule allows free endpoints, charges each vertex visit, and requires a neighbor even for a visited vertex. Once a walk has traversed an edge, every visited vertex already has a visited neighbor. Historical priority for the voting interpretation is unresolved. [Dyer, Howell and Pittman, *The watchman's walk problem on directed graphs*](https://arxiv.org/abs/2007.13901)

## Reproduction

Run both scripts with Python 3.9 or newer. Both use only the standard library.

```sh
python3 -B complexity/algorithm-first/off-contract/check_majority.py
python3 -B complexity/algorithm-first/off-contract/check_majority_reset.py
```

The [original checker](check_majority.py) enumerates every labeled symmetric reflexive agreement relation on one through four labels and every histogram with per-label counts 0 through 3 and total size 1 through 8. It compares all reachable outcomes, including candidate and counter, from literal transitions against balanced block partitions. The reported 14,609 counts graph–histogram pairs. Its separate 716 replication decisions compare a flow test to subset enumeration on the graph seeds.

The [reset comparison checker](check_majority_reset.py) enumerates literal erasure decisions for both rules on all labeled graphs of order two and three through six copies and of order four through two copies. It compares them with subset enumeration and breadth-first search over (last vertex, visited set). On every feasible graph through five vertices, it also constructs and executes orders at the predicted first replication and two copies later. The two larger connected examples and the reviewer's 56-ballot witness are checked separately.
