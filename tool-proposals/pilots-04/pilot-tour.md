# First-entry and last-exit trees of a bidirected Euler tour

Let $G$ be a finite connected simple graph rooted at $r$. Replace each edge by its two opposite arcs. A tour is an arc sequence starting and ending at $r$, using each arc exactly once. Its initial position is distinguished, its first arc is free, and reversal is counted separately when it gives a different sequence. The singleton graph has one empty tour. Write $N_{G,r}(F,L)$ for the number of tours whose two underlying spanning trees are $F$ and $L$, in that order.

The support has an exact subset recurrence, factors across bridges, and admits a closed form on cycles. Even the triangle has an impossible pair with acyclic arc-precedence constraints.

## Exact count and support

Orient $F$ away from $r$ and $L$ toward $r$. At $v\ne r$, let $f_v$ be its prescribed entry arc and $\ell_v$ its prescribed exit arc. Build a directed precedence graph on the arcs of $G$ by imposing the following comparisons at each nonroot vertex:

- $f_v$ precedes every other arc incident to $v$.
- Every other arc incident to $v$ precedes $\ell_v$.

Impose no comparisons at $r$. In a tour, the incident arcs at any nonroot vertex alternate in, out, starting with an incoming arc and ending with an outgoing arc. Thus the comparisons are necessary. Conversely, any root-start tour respecting them realizes the prescribed pair. In particular a precedence cycle certifies impossibility.

Let $A$ be the arc set and $P(a)$ the set of immediate requirements on arc $a$ from the comparisons (transitive closure is unnecessary). For a subset $S\subseteq A$, put $b_S(v)=\operatorname{out}_S(v)-\operatorname{in}_S(v)$. Define the allowable end $h(S)$ as follows. If $b_S=0$, it is $r$. Otherwise, if $b_S=\mathbf 1_r-\mathbf 1_x$ for a nonroot $x$, it is $x$. Otherwise $S$ has no allowable end.

Initialize $D(\varnothing)=1$ and all other entries to zero. In increasing order of cardinality, for each subset with $D(S)>0$, use the updates
$$
 D(S\cup{a})\mathrel{+}=D(S)
 \qquad(a\notin S, \operatorname{tail}(a)=h(S), P(a)\subseteq S).
$$
Then $N_{G,r}(F,L)=D(A)$. With Booleans and OR in place of counts and addition, membership in the support is exactly reachability of $A$ from $\varnothing$ by the same moves. One can omit all subsets that fail either the imbalance rule or closure under prerequisites.

Indeed, the imbalance of a walk prefix telescopes to the indicator of its start minus that of its end. In particular all counted prefixes with the same used set end at the same vertex. Such a prefix extends by precisely the updates shown, and deleting the last arc of any nonempty admissible prefix recovers its unique predecessor prefix. Induction on size proves the count. At $S=A$ the imbalance is zero and the endpoint is $r$. For $k=2|E(G)|$ there are at most $2^k$ states and $k2^k$ candidate updates. This is an exponential algorithm. The checker uses the equivalent memoized recurrence for the number of completions, carrying the endpoint explicitly and visiting only reachable states.

## A forced-transition obstruction

At a degree-two nonroot vertex $v$, the chronological entries are $f_v$ and its other incoming arc, and departures are the other outgoing arc and then $\ell_v$. Pairing each arrival with the immediately following departure is therefore forced. When the parents in $F$ and $L$ agree, this pairing passes through to the other neighbor on both visits. When the parents differ, this pairing immediately returns to the arriving neighbor on both visits.

Consequently, an edge joining two nonroot degree-two vertices whose parents both differ is forbidden. Its two opposite arcs would have to be followed by one another, forming a closed component of the successor relation disjoint from the root. At a nonroot vertex the successor has a strictly larger position in the linear tour, so this is impossible.

A different obstruction shows why precedence alone fails. Suppose the root is adjacent to all vertices and $F=L$ is the root star. If there is any edge between nonroot vertices, consider the first arc on such an edge. Every prior visit to a nonroot vertex has consisted of an arrival from the root followed by an immediate return to the root, except for the current visit to the tail of the chosen arc. If its head has never been visited, the chosen arc violates first entry. If the head has been visited, its only incoming root arc and its prescribed final outgoing root arc have already been used, so the chosen arc violates the last exit condition. Nevertheless all root-to-leaf arcs, followed by all nonroot-to-nonroot arcs, followed by all leaf-to-root arcs is a total order satisfying the precedence constraints. This includes $K_3$. No smaller connected simple graph admits an impossible pair, since it is a tree and a walk recursively traversing each child subtree and returning realizes its unique pair.

## Complete result on cycles

Write $C_n=(0,1,\ldots,n-1,0)$, $n\ge3$, rooted at 0, with edges $e_i=\{i,i+1\bmod n\}$ and $T_i=C_n-e_i$. The full joint count is
$$
 N_{C_n,0}(T_i,T_j)=
 \begin{cases}
 1 & |i-j|=1,\\
 1 & i=j\in\{0,n-1\},\\
 0 & \text{otherwise}.
 \end{cases}
$$
The indices in the first line are ordinary integers. In $T_i$, a nonroot $v\le i$ has parent $v-1$, while $v>i$ has parent $v+1\bmod n$. For $i<j$ the degree-two vertices with differing parents are exactly $i+1,\ldots,j$. Two or more give the forced-transition obstruction above.

For a single differing vertex $s$, the forced pairings give two excursions, one along each simple side from $0$ to $s$. Each turns at $s$ and retraces its side, since all intermediate vertices pass through. The tour uses both excursions, and their order determines which side discovers $s$ and which side supplies its final departure. All other vertices have both tree parents toward 0 on their own side. The two orders therefore realize $(T_s,T_{s-1})$ and $(T_{s-1},T_s)$, once each. When all parents agree, every nonroot passes through, so the tour is two full laps in opposite directions. Its first lap determines the first-entry tree, omitting the edge on which it returns to 0. The second lap makes the same edge the only edge absent from the last-exit tree. There are two lap orders, giving the stated diagonal pairs. This accounts for all cases including $n=3$.

The overlap polynomial is $2(n-1)z^{n-2}+2z^{n-1}$. For the triangle, the matrix in deletion order $e_0,e_1,e_2$ is
$$
 \begin{pmatrix}1&1&0\\1&0&1\\0&1&1\end{pmatrix}.
$$
The pitch's two tours, $0120210$ and $0102120$, occupy entries $(2,2)$ and $(1,0)$ respectively.

## Bridge factorization

Suppose a bridge $uv$ separates $A_0\ni r,u$ from $B_0\ni v$ when removed. Both spanning trees contain the bridge. Write $F_A,L_A,F_B,L_B$ for their restrictions and $d_A(u)=\deg_{A_0}(u)$. Then
$$
 N_{G,r}(F,L)=
 \bigl(d_A(u)+\mathbf 1_{u=r}\bigr)
 N_{A_0,r}(F_A,L_A)N_{B_0,v}(F_B,L_B).
$$
Indeed, $u\to v$ and $v\to u$ enclose a single excursion, inside which every arc of $B_0$ must appear, since these are the only arcs connecting the two sides. Deleting it yields an $A_0$-tour. Its insertion positions are the visits to $u$ before each departure, plus the terminal visit if $u=r$. At a nonroot $u$ the excursion returns before the original final departure and begins after the original first arrival, so its tree marks are preserved. At $v$ the bridge supplies both marks, and the marks elsewhere on the far side are exactly those of the $B_0$-tour rooted at $v$. The inverse insertion proves the product, with the empty tour included on either side if needed. The same factorization holds for overlap polynomials with an additional factor $z$ for the bridge.

## Finite checks

Run `python3 tour_check.py` in this directory. The script independently enumerates arc-by-arc tours and extracts both trees, then compares every pair count to the prerequisite recurrence. It checks all connected labeled simple graphs on at most four vertices with root 0, and cycles through size six. It checks the cycle formula pair by pair, verifies reversal symmetry and the BEST marginal for each tree, and tests bridge insertion at the root and at a nonroot, including singleton sides. For the complete graph on four vertices with root 0, the resulting polynomial is
$$
72+396z+252z^2+48z^3.
$$
There are 150 supported ordered pairs out of $16^2=256$, 16 acyclic precedence graphs among the 106 zero pairs, and 768 tours in total. These figures are finite enumeration results. The general recurrence, cycle formula, bridge factorization, and obstructions have proofs above.

## Relation to primary literature and limits

- Van Aardenne-Ehrenfest and de Bruijn, *Circuits and Trees in Oriented Linear Graphs* (1951), Theorems 5a–5b and 6, give the last-exit tree and the bijection with outgoing arc orders for a fixed initial arc. Briefly, following the local orders with the prescribed tree exits last cannot get stuck except at the root by balance. If it gets stuck there with arcs unused, the unused arcs are balanced, and any vertex with unused departures has its tree exit unused. Following these unused tree arcs forces an unused root departure, a contradiction. The arc orders are read back uniquely from the tour. Last exits from nonroot vertices form a tree because along their parent chains the exit positions strictly increase up to the root. Reversing both sequence and arc directions gives the corresponding first-entry fact. Summing the fixed-initial-arc count over the $d(r)$ choices shows that each tree separately has count $d(r)!\prod_{v\ne r}(d(v)-1)!$. Reversal also gives $N(F,L)=N(L,F)$. Neither marginal specifies its coupling. [Original paper](https://pure.tue.nl/ws/files/3311129/597493.pdf)
- Hu, Lyons and Tang, *A Reverse Aldous–Broder Algorithm* (2021), §2 and Theorem 3.1, compare the one-sided tree fibers using entrance colorings and a measure-preserving walk bijection. Their first-entrance form of BEST gives the same marginal directly. Their cover-time result concerns the law of the reverse tree of a random walk, and their walk bijection relates tree statistics on different walks. The joint table here keeps both statistics on the same fixed-multiplicity tour. [Published article](https://rdlyons.pages.iu.edu/pdf/revAB-pub.pdf)
- Anantharam and Tsoucas's tree-valued process for the Markov chain tree theorem and Fredes and Marckert's related Aldous–Broder tree process concern last-exit updates and tree laws for Markov paths. One can view $N$ divided by its common row sum as a reversible kernel on rooted trees. It conditions on each directed edge occurring exactly once and has no tree-update rule assumed in its definition. [Anantharam and Tsoucas](https://people.eecs.berkeley.edu/~ananth/1987-1989/MC_TreeTheorem.pdf) · [Fredes and Marckert](https://luis-fredes.perso.math.cnrs.fr/docs/AB_RSA.pdf)

The cited classical statements provide marginal counts and tree or walk bijections. I did not locate the joint support formulas above in these sources. This is a limited priority check, and the subset recurrence is a direct dynamic program for precedence-constrained trails. The results leave open whether general feasibility or exact counting has a polynomial-time algorithm and whether the pair support has a simpler characterization beyond the families proved here.
