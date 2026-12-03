# Exact order weights for the terminal edge

If the burners induce a disjoint union of paths, an interval recursion computes the exact terminal-edge probability in $O(m^3)$ integer additions and multiplications, where $m$ is the number of burners. It also gives an arithmetic circuit for the joint generating polynomial of the forced diagonal and the terminal edge. This covers triangle fans with the apex and any rim vertex kept. For arbitrary edge-glued triangles, the final edge on a two-vertex boundary can lose information even if it is recorded separately for every private order.

## What the order weights count

Let $S=\{a,b\}$ be the fixed terminals, $T$ the burners, and $C,B,A$ the terminal adjacency block, the terminal-by-burner block and the burner adjacency block. All adjacency calculations are over $\mathbb F_2$. A burn with neighbor column $u$ adds the off-diagonal part of $uu^{\mathsf T}$ to the remaining adjacency matrix. As auxiliary data, also track the diagonal of this rank-one update. It flips the bit at each remaining neighbor. These bits do not affect the simple-graph burns.

For an order $\pi$, let $h_r(\pi)$ be the parity of such flips at burner $r$ before it burns. The unique initial diagonal that realizes $\pi$ as symmetric elimination with unit pivots is $d_r(\pi)=1+h_r(\pi)$. Indeed, each prescribed pivot then has diagonal one, and eliminating it adds $uu^{\mathsf T}$, so the simulation and the elimination agree inductively. Conversely, unit pivots force the same initial entries. For $M_d=A+\operatorname{diag}(d)$, let $w(d)$ count the full-length successful pressing sequences with initial diagonal $d$. These are exactly the orders encoding $d$. For $w(d)>0$, $M_d$ is invertible and the terminal edge is
$$
e(d)=\bigl(C+B M_d^{-1}B^{\mathsf T}\bigr)_{ab}.
$$
This is the Schur complement after all the burner variables are eliminated. Therefore the probability is $\sum_{d:\,w(d)>0,\,e(d)=1}w(d)/m!$.

There is a general exact baseline for an individual weight. For a fixed $d$, put $F(\varnothing)=1$. For nonempty $U\subseteq T$, put
$$
F(U)=\mathbf 1_{\det M_d[U]=1}\sum_{r\in U}F(U\setminus\{r\}).
$$
The determinant of a prefix is the product of its pivots when the shorter prefix has unit pivots. Thus $F(U)$ counts exactly the good prefix orders of $U$ and $w(d)=F(T)$. This costs $2^m\operatorname{poly}(m)$ per diagonal. The interval algorithm below avoids enumerating the diagonals for the terminal probability.

## Interval recursion with the last burner exposed

First suppose $T$ induces the path $1,\ldots,m$. Edges from terminals to path vertices are arbitrary. For an interval $I=[i,j]$, use the boundary
$$
D_I=S\cup(\{i-1,j+1\}\cap T).
$$
An empty interval between two consecutive positions uses the two flanking positions when they exist, along with $S$. No vertex outside $I\cup D_I$ can acquire an edge to an interior vertex while burning only $I$. Initially this holds by the path hypothesis. A pivot in $I$ can create edges only between its current neighbors, proving the invariant.

For each interval record a table $N_I(H)$, where $H$ is a symmetric binary matrix on $D_I$, including its diagonal. Its entry counts orders of $I$ that produce the cumulative update $H$ on the boundary. In the simulation keep all original edges incident to $I$, put auxiliary diagonal zero everywhere, and omit the original edges internal to $D_I$. The omitted edges have no effect on the updates because no vertex in $D_I$ burns. With the original boundary edges included, the output boundary block is the original block plus $H$. The empty interval has one order and update zero.

Fix $r\in I$ as the last burner, and let $L=[i,r-1]$ and $R=[r+1,j]$. Form a matrix $Q$ on $D_I\cup\{r\}$ with just the original off-diagonal edges from $r$ to $D_I$. For each pair of child updates $H_L,H_R$, extend them by zero to this larger boundary and set
$$
K=Q+H_L+H_R,\qquad
u=K_{D_I,r},\qquad
H=K[D_I]+uu^{\mathsf T}.
$$
The child boundaries are subsets of $D_I\cup\{r\}$. While $r$ survives, the two interiors have no edges between them, and a burn on either side cannot change an edge incident to an interior vertex on the other side. This follows inductively from the neighbor rule. The local orders therefore determine the two child updates independently, and they add even on entries shared by the two boundaries. The definition of $Q$ restores the original edges needed by the last pivot. Original edges internal to $D_I$ remain omitted. Burning $r$ now adds the indicated rank-one update.

Add
$$
\binom{|I|-1}{|L|}\,N_L(H_L)N_R(H_R)
$$
to $N_I(H)$ for each such pair and each $r$. The binomial coefficient counts all shuffles of the child orders before $r$. Every order has a unique last vertex, child orders and shuffle, which proves the recurrence by induction. At the root, sum the counts for which $C_{ab}+H_{ab}=1$ in $\mathbb F_2$ and divide by $m!$.

For several path components, compute each root table on $S$, add the updates in $\mathbb F_2$, and multiply counts with a multinomial coefficient for the interleavings. No pivot in a component ever has a neighbor in a different burner component. This gives the same shuffle argument with $S$ as a permanent common boundary. A triangle fan has rim path $v_0,\ldots,v_\ell$ and apex $a$ adjacent to every rim vertex, with successive triangles glued along apex–rim edges. Keeping $a$ and any one rim vertex leaves at most two burner paths. On the fan with $\ell=2$, keeping $a,v_0$ gives probability $1/2$. Burning $v_1$ first deletes $av_0$ and $av_2$ and creates $v_0v_2$. The resulting leaf $v_2$ leaves $av_0$ absent. Burning $v_2$ first deletes $av_1$, leaving $av_0$ intact through the second burn.

Each interval boundary contains at most four vertices and has at most $2^{10}$ symmetric update matrices. There are $O(m^2)$ intervals and $O(m^3)$ interval–last-vertex pairs. Counts have $O(m\log(m+1))$ bits. When only the probability is needed, the diagonal bits may be dropped everywhere.

### An individual diagonal and a circuit for all diagonals

Replace each table entry by a polynomial. In the recurrence multiply the contribution for last vertex $r$ by $z_{r,1+K_{rr}}$, with the subscript calculated in $\mathbb F_2$. With initial auxiliary diagonal zero, $K_{rr}$ records precisely the flips from the two child orders before the burn of $r$. The same reasoning at every interval counts all earlier flips that can affect the pivot for its own burners. In particular no earlier pivot outside a child interior can touch that interior while its boundary survives. The multiplication by $z_{r,1+K_{rr}}$ thus assigns the correct initial diagonal bit to the last pivot. By induction every order contributes the monomial $\prod_{r\in T}z_{r,d_r(\pi)}$ exactly once, with identical monomials added. For a disjoint union of paths the component shuffles preserve each component's forced diagonal.

Sum the root entries separately for terminal edge zero and one. The two polynomials have arithmetic circuits of size $O(m^3)$. Their coefficients give the exact joint counts. Evaluating $z_{r,b}=\mathbf 1_{b=d_r}$ gives the weight of one prescribed diagonal, split by terminal edge, within the same arithmetic bound. Evaluating all variables at one recovers the terminal-edge counts. An expanded coefficient list can be exponentially large. For example, take $k$ disjoint adjacent burner pairs. Each pair contributes a one at whichever endpoint burns first and a zero at the other, and the pairs' relative orders can be chosen independently, giving $2^k$ distinct diagonals with positive weight.

## A boundary summary that fails on edge-glued triangles

Use boundary $u,v$. In both sides start with triangle $uvx$. In side $P$, add triangle $vxy$, and in side $Q$, add triangle $uxy$. With both boundary vertices kept, each side yields $uv=0$ for order $xy$ and $uv=1$ for order $yx$. For $xy$, burning $x$ removes $uv$ and leaves $y$ with just one neighbor. For $yx$, burning $y$ removes the shared edge of the private triangle and leaves $x$ with just one neighbor. Thus even the order-indexed final boundary graph, with the same labeled private vertices, agrees.

Now glue the same triangle $uvb$ to either side, with $u,b$ kept and $v,x,y$ burned. The table gives the terminal edge by order.

| Order | $P$ | $Q$ |
|---|---:|---:|
| $vxy$ | 1 | 1 |
| $vyx$ | 1 | 1 |
| $xvy$ | 1 | 1 |
| $xyv$ | 1 | 1 |
| $yvx$ | 0 | 1 |
| $yxv$ | 0 | 0 |

For verification, if $v$ burns first it deletes $ub$ and creates $bx$ in both sides. In $P$ the remaining edges are $uy,bx,by$; burning either $x$ or $y$ first yields $ub$ by the end. In $Q$ the remaining edges are $uy,bx,xy$, the path from $u$ to $b$, whose internal burns shortcut the path. If $x$ burns first, $uv$ disappears and the remaining graph consists of $ub,vb$ with $y$ a leaf joined to $u$ in $P$ and to $v$ in $Q$. The edge $ub$ survives in both cases. If $y$ burns first, it deletes $vx$ in $P$ or $ux$ in $Q$, leaving triangle $uvb$ with $x$ a leaf at $u$ or $v$, respectively. Burning $x$ before $v$ leaves $ub$ to be deleted by $v$. Burning $v$ before $x$ deletes $ub$ in both, but only in $Q$ does it give $x$ both terminal neighbors, so the last burn restores the edge.

The probabilities are $2/3$ and $5/6$. Thus a rule whose complete input from a side is its private size and its final boundary-edge response for each private permutation cannot in general compose probabilities when a boundary endpoint is a burner. The differing order $yvx$ pinpoints the needed intermediate interaction. This example leaves open what richer summary can handle all 2-trees.

## Relation to pressing literature

- Cooper and Davis give the leading-principal-minor criterion and the unique coloring for a prescribed order (Theorem 7 and Proposition 9 in the linked version). Their Theorem 12 averages the full-length count over all colorings of a fixed graph and obtains $m!/2^m$. Equivalently, the weights in this note sum to $m!$ before averaging. The terminal observable weights these counts by a function of the Schur complement. [Cooper and Davis, *Successful Pressing Sequences for a Bicolored Graph and Binary Matrices*](https://arxiv.org/pdf/1502.07450)
- Bixby, Flint and Miklós prove connectivity of the successful-sequence edit graph for path inputs, with applications to the question of sampling successful orders. Connectivity concerns a fixed coloring and is a different statistic from an exact order count. A 2023 seminar report explicitly lists the complexity of counting successful pressing sequences on bicolored paths as a question. The diagonal specialization above gives an exact polynomial arithmetic algorithm for that path-counting formulation, where every vertex must be pressed. For a path with $m$ vertices, one may use two isolated terminals. The integer bit bound also gives polynomial bit complexity for the evaluation. [Bixby, Flint and Miklós, *Proving the Pressing Game Conjecture on Linear Graphs*](https://msp.org/involve/2016/9-1/involve-v9-n1-p03-p.pdf) · [Dagstuhl Seminar 23121 report, Section 4.8](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume13/issue03/23121/html/DagRep.13.3.49/DagRep.13.3.49.html)
- Cooper, Gartland and Whitlatch give a partition of full pressing sequences into families of linear extensions of instructional posets. They characterize when a single autonomous poset suffices and conjecture hardness of exact counting on general graphs. Cooper and Whitlatch separately characterize and enumerate uniquely pressable graphs. These are counting results and questions for prescribed colored inputs. The sources cited here establish the pressing ingredients and the historical path question, but do not establish priority for the interval recurrence or the terminal-edge observable. [Cooper, Gartland and Whitlatch, *A New Characterization of V-Posets*](https://arxiv.org/pdf/1810.07276) · [Cooper and Whitlatch, *Uniquely Pressable Graphs*](https://arxiv.org/abs/1706.07468)
