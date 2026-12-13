# Edge pulses measure spanning quasi-tree probabilities

Fix a connected simple graph on at least two vertices, orient its edges, and visit them in a fixed order. At an edge from $u$ to $v$, transfer $(b_e-(x_v-x_u))/2$ from $u$ to $v$. Pulse edge $f$ by setting $b_f=1$ and all other prescribed differences to zero on every sweep. Write $R_{ef}$ for the limiting signed transfer at the visit to $e$. The earlier rank theorem identifies the genus of the surface obtained by thickening each vertex to a disk and attaching edge bands in sweep order. [Genus theorem and convergence proof](kaczmarz.md)

A **spanning quasi-tree** retains all vertex disks and a subset of the edge bands so that their union has exactly one boundary circle. Every spanning tree qualifies. Higher-genus quasi-trees can have more edges.

**Theorem.** Choose a spanning quasi-tree $Q$ uniformly. For every set $F$ of edges,

$$
\Pr(Q\cap F=\varnothing)=\det R_{F,F}.
$$

Thus the limiting transfer on the pulsed edge is its own omission probability. To measure a joint probability, pulse each edge of $F$ in turn and read only the transfers on $F$. For an absolute count, take $F$ to be the complement of any spanning tree $T$. The only spanning quasi-tree contained in $T$ is $T$ itself. The reciprocal of this principal minor therefore counts **all** spanning quasi-trees, using $m-n+1$ pulse inputs on a graph with $m$ edges and $n$ vertices. The empty minor is one.

## Two triangles with positively correlated omissions

Orient the triangles $0\to1\to2\to0$ and $0\to3\to4\to0$. Number their edges consecutively from 0 to 5. The block order $(0,1,2,3,4,5)$ has nine quasi-trees, each obtained by deleting one edge from each triangle. In the interleaved order $(0,3,1,2,4,5)$ the full graph also has one boundary circle, giving a tenth quasi-tree.

For this interleaved order, pulse edges 0 and 3 in separate runs. The two diagonal readings are both $3/10$. The off-diagonal readings have opposite signs and product $-1/100$. Their principal minor is $1/10$. Indeed, three of the ten quasi-trees omit edge 0, three omit edge 3, and just one omits both. The covariance is $1/10-(3/10)^2=1/100$. In the block order those two omissions are independent.

## Counting by a cofactor of one sweep

We prove a weighted form. Give each edge an omission weight $w_e>0$ and use the update multiplier $p_e=1/(1+w_e)$ in place of $1/2$. Let $R(w)$ denote the resulting matrix of limiting pulse transfers, and set

$$
Z(w)=\sum_Q\prod_{e\notin Q}w_e.
$$

A homogeneous step acts by $I-p_e g_e g_e^\top$, where $g_e$ is the signed incidence column. It preserves the perpendicular space of $g_e$ pointwise and multiplies its span by $1-2p_e\in(-1,1)$. Connectivity therefore makes the full pass a strict contraction on mean-zero potentials by the same norm argument as for ordinary projections. All the pulse readings exist.

Number edges in visit order. Let $B$ be the incidence matrix, $D$ the matrix obtained by dropping one vertex row from $B$, and $L$ the strict lower triangle of $B^\top B$. Put $T=\operatorname{diag}(1+w_e)+L$. Summing the earlier transfers before each visit gives $Tq=b-B^\top x$, where $x$ is the start-of-pass potential. At a limiting pass $Bq=0$. Set the dropped vertex potential to zero and collect the remaining potentials in $y$. The limiting equations become

$$
J(w)\binom{q}{y}=\binom{b}{0},\qquad
J(w)=\begin{pmatrix} T&D^\top\\-D&0\end{pmatrix}.
$$

For a homogeneous pass starting at an arbitrary $x$, the final potential is $x+ Bq=Mx$, so $I-M=BT^{-1}B^\top$. Taking the Schur complement in $J$ gives

$$
\det J(w)=\left(\prod_e p_e^{-1}\right)\det (I-M)_{\widehat v,\widehat v},
$$

where the hat drops the same vertex as in $D$.

To evaluate that cofactor, allow each $p_e$ to range over $[0,1]$ in the product $M$ of homogeneous steps. Holding all other factors fixed, varying $p_e$ changes $M$ by a rank-at-most-one matrix times $p_e$. The cofactor is affine in each variable, since a determinant has no quadratic or higher terms in a rank-one perturbation. It therefore equals its expectation when each $p_e$ is independently replaced by a Bernoulli variable of mean $p_e$.

At a binary choice a homogeneous step either fixes every vertex label or swaps its two endpoint labels. For the resulting permutation matrix $M$, the cofactor is zero if the permutation has several cycles, by nullity. For a single cycle it is one, since deleting a vertex breaks the cycle into a path and the reduced $I-M$ is triangular with unit diagonal in path order. The cycles of this permutation count boundary circles of the selected spanning subgraph. Following a vertex label through the selected swaps traces the boundary from the gap after its last incident edge to the next such gap. An isolated vertex contributes one fixed label and one disk boundary. Thus the cofactor is the probability that the selected edges form a quasi-tree. [Tsujie and Uchiumi on ordered transpositions and embeddings](https://arxiv.org/abs/2211.05422)

Multiplying that probability by $\prod_e p_e^{-1}$ leaves a factor $(1-p_e)/p_e=w_e$ for each omitted edge. This proves $\det J(w)=Z(w)$. A spanning tree gives a positive summand, so $J(w)$ is invertible and its upper left inverse block is $R(w)$.

## Extracting probabilities and genus counts

Change the weights to $w+t$. This adds $\operatorname{diag}(t)$ to the edge block of $J$. The determinant lemma gives the polynomial identity

$$
\frac{Z(w+t)}{Z(w)}=\det\bigl(I+\operatorname{diag}(t)R(w)\bigr).
$$

Compare coefficients of $\prod_{e\in F}t_e$. Under the distribution that gives $Q$ mass proportional to $\prod_{e\notin Q}w_e$, the result is

$$
\Pr_w(Q\cap F=\varnothing)=\left(\prod_{e\in F} w_e\right)\det R(w)_{F,F}.
$$

Setting every $w_e=1$ proves the theorem. Setting all $t_e=z-1$ at these unit weights gives a second readout. Let $N_j$ count spanning quasi-trees of genus $j$, let $N=\sum_j N_j$, and put $\beta=m-n+1$. A genus-$j$ quasi-tree has $n-1+2j$ edges by Euler's formula. Hence

$$
\det(I+(z-1)R)=\frac1N\sum_j N_j z^{\beta-2j}.
$$

In particular, the determinant of the ordinary response restricted to the cycle space is the fraction of quasi-trees that are spanning trees. Indeed $R$ takes values in that space and annihilates potential differences, so the leading coefficient on the left is its cycle-space determinant. On the right the leading coefficient is $N_0/N$. For $K_{3,3}$, label the nine edges $(u,v)$ lexicographically for $0\le u\le2$ and $3\le v\le5$, starting at edge 0. Order $(8,5,6,2,3,7,4,1,0)$ gives $(81z^4+21z^2+1)/103$ and cycle-space determinant $81/103$.

Determinantal enumeration of orientable spanning quasi-trees predates this calculation. Merino, Moffatt and Noble give a Matrix–Quasi-tree Theorem, including a weighted version. The identification proved here is with the signed edge transfers of the specified iterative solver. Priority for that identification is open. [Merino, Moffatt and Noble, Section 6](https://arxiv.org/abs/2308.13342)

Run `python3 -B complexity/algorithm-first/off-contract/check_kaczmarz_quasitrees.py`. The checker solves the fixed points of the literal pulse sweeps with rational arithmetic. Independently, it walks the boundary of every candidate subgraph and counts which sets of edges it omits. It compares every principal minor for all 120 orders of $K_4$ starting at edge 0, both triangle orders above, a tree, and the displayed genus-two order. Nonuniform rational weights exercise the weighted theorem on a graph with a bridge and on the reversed genus-two order.
