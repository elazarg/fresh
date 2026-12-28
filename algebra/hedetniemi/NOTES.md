# Which graphs satisfy Hedetniemi's formula with every partner?

For the **structural classification** see [CLASSIFICATION.md](CLASSIFICATION.md).
It gives an exact tree construction and an order test on neighborhood
covers, proves why bounded tests fail, and treats the induced subgraphs
of $KG(m,2)$ retaining its chromatic number.

All graphs here are finite, simple and undirected. Write $A\to B$ for a
graph homomorphism. In $G\times H$ two vertices are adjacent exactly when
their two coordinates are both adjacent in the respective factors.

Call $G$ **compatible** if $\chi(G\times H)=k$ whenever $\chi(H)\ge k$,
where $k=\chi(G)$. Write $q=k-1$. The empty graph and edgeless graphs
are immediate, so assume $k\ge2$.

## Main results

* **Exact test.** Section 1 replaces the infinitely many partners by a
  single finite graph made from $G$. Passing the test implies the formula
  for **all** partners, including those with smaller chromatic number.
* **Sufficient conditions.** Sections 2–4 give tests using sets joined by
  edges, vertex weights, joins, cliques, lists, and large subsets in
  different parts of a partition. They apply at unbounded chromatic number.
* **Necessary conditions.** Let $\Gamma_r(G)$ join endpoints of walks
  of exactly $r$ steps, including loops, with chromatic number infinite
  in the presence of a loop. Sections 5–6 prove that compatibility requires

$$
\begin{array}{ll}
\chi(\Gamma_7(G))>5 & (k=5),\\
\chi(\Gamma_5(G))>\lfloor (k-1)^2/4\rfloor & (k\ge6).
\end{array}
$$

* **How sharp are graph parameters?** At each $k\ge5$ there are compatible
  and incompatible $k$-chromatic graphs of arbitrarily large girth.
  Section 7 gives a random graph result with the conditioning specified.
  Section 8 gives verified examples at $k=5$ and $k=6$.

The exact test is classical. The proofs below give the details of the additional
criteria so they can be checked independently. No priority claim is intended.
The final section gives sources and identifies the external theorems used.

## 1. Exact characterization

For $1\le c<\chi(G)$ define $E_c(G)=K_c^G$. Its vertices are **all**
maps $f:V(G)\to[c]$. Two are adjacent if

$$
f(u)\ne g(v)\quad\text{for every ordered pair }(u,v)\text{ with }uv\in E(G).
$$

There are no loops since $G$ has no proper $c$-coloring. The constant
maps form a $c$-clique. The exponential adjunction says

$$
\chi(G\times H)\le c\quad\Longleftrightarrow\quad H\to E_c(G).
$$

Indeed, read a product coloring one column $f_h(u)$ at a time. Conversely,
evaluate the map assigned to $h$ at $u$.

**Theorem.** The following statements are equivalent.

1. $G$ is compatible.
2. $\chi(E_q(G))=q$.
3. One can select $s(f)\in\operatorname{im} f$ for every $q$-labeling $f$
   of $G$ so that if $s(f)=s(g)$ then **some** edge $uv$ has $f(u)=g(v)$.
4. $\chi(G\times H)=\min\{k,\chi(H)\}$ for every $H$.

**Proof.** If the exponential needs more than $q$ colors, it is itself a
counterpartner by evaluation. Otherwise every partner giving a $q$-colorable
product is $q$-colorable. Projection always supplies the upper bound.
Normalize the exponential coloring by permuting its colors so the constant
$i$ gets $i$. A function omitting $i$ is adjacent to that constant. This gives
3, and conversely 3 is a proper coloring.

For $c<q$, the maps taking values in $[c]$ induce $E_c(G)$ and are
adjacent to all $q-c$ extra constants. Thus 2 forces
$\chi(E_c(G))=c$ as well. Apply adjunction with $c=\chi(H)-1$ for
$2\le\chi(H)<k$. The cases $\chi(H)\le1$ are immediate. This proves 4,
which implies 1. $\square$

The word “some” in 3 matters. The common label on the edge can differ
from the label selected by $s$. Requiring it to equal the selected label
gives a useful sufficient test.

**Consequences.**

* Failure has a witness $H$ of order at most $q^{|V(G)|}$ with
  $\chi(H)=k$. Take an induced subgraph minimal under vertex deletion
  among those needing more than $q$ colors. Deleting one vertex decreases
  chromatic number by at most one.
* All bad partners with chromatic number at least $k$ are precisely the
  graphs of chromatic number at least $k$ mapping to $E_q(G)$.
  For the smallest product chromatic number possible against such partners,
  take the least $c<k$ with $\chi(E_c(G))\ge k$, or $k$ if there is none.
* If $F\to G$, $\chi(F)=\chi(G)$ and $F$ is compatible, then $G$ is
  compatible. Apply the homomorphism to the first coordinate. Dually,
  incompatibility pulls back at fixed chromatic number. In particular one
  can pass to the homomorphic core.
* Products of compatible graphs are compatible. Apply 4 twice using
  associativity. For a disjoint union it suffices that one component of
  maximum chromatic number be compatible.
* Every graph of chromatic number at most four is compatible, by
  El-Zahar and Sauer for four colors and elementary arguments below four.
  In particular the product of two graphs containing odd cycles contains
  an odd closed walk, by going around both cycles for a common odd multiple
  of their lengths.

### Compatibility need not come from any one component

Here is a construction at every $k\ge5$. Take any incompatible
$k$-chromatic graph $A$ and put $B=E_q(A)\times K_k$. Then
$\chi(B)=k$ by compatibility of $K_k$ (also immediate from the
repeated-label rule in Section 2), and $A\times B$ maps to $K_q$
by evaluation. Both $A$ and $B$ are incompatible.

Yet $A\sqcup B$ is compatible. Suppose otherwise, and restrict a bad
partner to a $k$-chromatic subgraph $H$. Then $A\times H\to K_q$,
so $H\to E_q(A)$. Also $H\to K_k$, hence $H\to B$. Combining this
map with the identity gives $H\to B\times H$, contradicting
$B\times H\to K_q$.

Connect all components of the union by bridges in a tree. This keeps the
chromatic number $k$ by permuting the colors of successive components.
Compatibility is preserved by containment. Every $k$-critical subgraph
is contained in one original component, since a graph minimal for
chromatic number $k\ge3$ is connected and has no bridge. All such
subgraphs are incompatible by the pullback property. Thus even a
**connected compatible graph need not contain a compatible
$k$-critical subgraph**.

## 2. Certificates made from sets and edges

Say two sets $A,B\subseteq V(G)$ **touch** if an edge has one end in
each set. This allows overlap. A set touches itself exactly when it contains
an edge.

**Set criterion.** Suppose a family $\mathcal F$ of subsets satisfies both
conditions below.

* Any two members touch, including a member paired with itself.
* Every partition into at most $q$ parts has a part containing a member.

Then $G$ is compatible. Select for $s(f)$ any label whose class contains a
member. Two maps with the same selection have a cross-edge bearing that
label, as required in Section 1.

In particular each of the following suffices.

1. **No induced $2K_2$.** Take all edges. Incident edges touch, and two
   disjoint edges with no cross-edge would induce $2K_2$. More generally
   take the edges of any $k$-chromatic subgraph whose edges pairwise touch
   in $G$. This includes $\omega(G)=k$ and all perfect graphs.
2. **Weights.** Put a probability measure $\mu$ on the vertices. If every
   two sets of mass at least $1/q$ touch, take all such sets. For uniform
   weight the cutoff is $\lceil |V(G)|/q\rceil$. Equivalently, every set
   $A$ of mass at least $1/q$ has $\mu(N(A))>1-1/q$, where $N(A)$ is the
   union of the open neighborhoods of its vertices.
3. **A complement test.** If $\alpha(G)\le2$, $|V(G)|>2q$, and the
   complement has no $K_{3,3}$ even as a noninduced subgraph, take all
   triples. Disjoint triples failing to touch give a $K_{3,3}$. If two
   nontouching triples share $z$, choose distinct $x,y$ from the respective
   triples other than $z$. Then $z,x,y$ are independent.

The weight test has a useful contrapositive. In an incompatible graph,
for **every** distribution of vertex mass there are two sets with no
edge between them each carrying at least $1/q$ of the mass.

### A spectral sufficient condition

For a connected $d$-regular graph with $d>0$, let $\lambda$ be the
largest absolute adjacency eigenvalue on the orthogonal complement of
the constant vectors. A directly computable sufficient condition is

$$
(q-1)\lambda<d .
$$

Indeed for subsets of densities $a,b$ the number of ordered edges from
one to the other, divided by $|V(G)|$, is at least
$dab-\lambda\sqrt{a(1-a)b(1-b)}$. Subtract the means from the two
indicator vectors and use Cauchy–Schwarz to obtain this bound. If both
densities are at least $1/q$, the square root is at most $(q-1)ab$.
The uniform weight test now applies. The same proof works for irregular
graphs with degrees as weights and the normalized adjacency matrix,
using threshold $1$ in place of $d$. In that form replace each indicator
by its product with the square root of the degree and project off the
vector of square roots of degrees.

### Joins

The join $F_1\vee\cdots\vee F_m$ adds every edge between distinct blocks.
Its chromatic number is $\sum_i\chi(F_i)$. We may take each block connected
by replacing it with a connected component of the same chromatic number
and using Section 1.

**Join theorem.** Each of the following kinds of join is compatible.

* All blocks have chromatic number at most three.
* One block has chromatic number four and all others are cliques.
  More generally the other blocks can each satisfy the set criterion
  of this section at their own threshold.

**Proof.** In a labeling $f$ select first any label occurring in two
blocks. Such a label cannot occur in a neighbor of $f$ in the exponential,
since every vertex sees one of its occurrences. For the remaining maps
write $P_i(f)$ for the palette on block $i$. For adjacent $f,g$ the
unions $P_i(f)\cup P_i(g)$ are pairwise disjoint over $i$.

In the first case next select the label of any constant block. It cannot
be selected on that same block by a neighbor if the block has an edge.
Ignore singleton blocks in this rule. A neighbor selecting it on a
different block is impossible. Among the maps still left there is no
adjacent pair. Indeed, on a connected 3-chromatic block two cross-proper
maps with joint palette of size at most two must both be constant. They
give a two-coloring of the bipartite double cover, which is connected
because the block is connected and nonbipartite. Each side must be
monochromatic. On a 2-chromatic block the joint palette needs at least
two colors, and on a singleton at least one. Summing would require
$k$ colors. Assign an arbitrary used label to each remaining map.
For the earlier constant-block rule, a neighbor cannot use the selected
color anywhere on that block because the connected block has no isolates.

In the second case write $F$ for the 4-chromatic block. In each other
block select a label containing a family member if available. This
selection is safe against another such selection by the touching
property and the disjointness across blocks. The surviving maps use at
least $\chi(F_i)$ colors on every other block. If one has a constant
restriction to $F$, select its value as above. For adjacent survivors,
the union on $F$ now has size at least three by the double cover argument,
and at most three by counting. Hence the palettes on every other block
coincide for the two maps and have size exactly $\chi(F_i)$. The three
remaining labels are therefore the same for both. For each possible
remaining triple fix a normalized 3-coloring of $E_3(F)$ using that
triple, which exists by El-Zahar and Sauer. Apply it on $F$. Maps with
fewer than three remaining labels have no neighbors among the survivors.
All selections on $F$ use labels on $F$, so cannot clash with earlier
selections in other blocks. $\square$

For example, the join of $m$ arbitrary odd cycles of length at least five
has $\chi=3m$ and $\omega=2m$. This gives an unbounded gap with compatibility.

## 3. A reduction using cliques and lists

Let $S$ consist of the vertices on $q$-cliques, and $R=V(G)\setminus S$.
For each proper $q$-coloring $d$ of $G[S]$ give $x\in R$ the list

$$
L_d(x)=[q]\setminus\{d(y):y\in N(x)\cap S\}.
$$

Let $D_d$ be the graph of maps $f$ on $R$ with $f(x)\in L_d(x)$, with
the same cross-inequality as the exponential, restricted to $G[R]$.

**Exact reduction.** $G$ is compatible iff $\chi(D_d)\le q$ for every $d$.
If there is no $d$, the test passes vacuously. Empty lists give an empty
graph. Each $D_d$ is loopless, since a loop would extend $d$ to a proper
$q$-coloring of $G$.

**Proof.** Take a connected $H$ of chromatic number greater than $q$,
as we may by restricting to a component. In a $q$-coloring of the
product, consider the columns on a particular $q$-clique. If every
column repeated a label there, selecting a repeated label would properly
color $H$, since two pairs in a clique touch. Thus some column is a
permutation. Every adjacent column agrees with it, as each position sees
all but one color. By connectivity the clique is constant across columns.
All vertices in $S$ are therefore fixed, giving $d$, and the remaining
columns give $H\to D_d$. Conversely a non-$q$-colorable $D_d$ supplies a
counterpartner by using $d$ and evaluation. $\square$

For a quick sufficient test it is enough that for every $d$ some component
$C$ of $G[R]$ has no proper coloring from its lists and satisfies **one**
of the following.

* $C$ is bipartite. Read its two sides in two adjacent columns of $H$,
  giving a proper list coloring, a contradiction.
* Every list on $C$ has size at most two. Take an odd cycle in $H$ and
  give each vertex its strict majority label on those columns. Two adjacent
  vertices cannot receive the same majority label, since one majority set
  meets a cyclic shift of the other.
* The union of the lists on $C$ has size at most three. For a nonempty
  union of size $r$, adjoin an $r$-clique with these colors and join each
  vertex of $C$ to the forbidden colors. The enlarged graph needs more
  than $r$ colors. Its product with $H$ has an $r$-coloring by the fixed
  clique and the columns on $C$, contradicting multiplicativity of $K_r$
  for $r\le3$. Empty lists already preclude a column.
* $C$ has a pairwise touching family as in Section 2 such that every
  list-respecting labeling contains a monochromatic member. Choose its
  label. This includes any $2K_2$-free $C$ with unsatisfiable lists.

There is always some unsatisfiable component when $d$ exists, since
otherwise the colorings together extend $d$. Thus it suffices, for
example, that **the vertices outside all $q$-cliques induce a bipartite
graph**. The case $R=\varnothing$ is the classical clique-cover result.
This argument also works with any smaller union of $q$-cliques as $S$.

## 4. Replacing vertices by sets

Let $X$ have chromatic number $k$. Suppose there are nonempty disjoint
sets $B_x\subseteq V(G)$ indexed by $x\in V(X)$ such that for each
$xy\in E(X)$ **every** subset of $B_x$ of size at least $|B_x|/q$
touches every subset of $B_y$ of size at least $|B_y|/q$.

Given any $c$-coloring of $G\times H$ with $c\le q$, at $(x,h)$ choose
a most frequent color in $B_x\times\{h\}$. Each selected cell has
size at least $|B_x|/q$. The touching assumption makes this a proper
$c$-coloring of $X\times H$. Thus if $\chi(G)=k$ and $X$ is compatible,
so is $G$. When $G\to X$ we obtain the stronger conclusion

$$
\chi(G\times H)=\chi(X\times H)\qquad\text{for every }H.
$$

Indeed the homomorphism gives one inequality, and if the other failed
the smaller value would be at most $q$. Taking $H=K_k$ also gives
$\chi(G)=k$ in this case, since $X\times K_k$ contains a copy of $X$
using a proper coloring of $X$.

**High girth.** Every finite $X$ has such a replacement $G\to X$ of
arbitrarily large girth. For desired girth $g\ge3$ start with $M$ vertices
in each part. Between parts for an edge of $X$ choose edges independently
with probability $D/M$, for a sufficiently large constant $D$.
The probability of any empty rectangle with sides of size at least
$M/(2q)$ is at most

$$
|E(X)|4^M\exp(-DM/(4q^2)).
$$

This tends to zero for $D>4q^2\log 4$. The expected number of cycles
shorter than $g$ is bounded independently of $M$, by summing
$(|V(X)|D)^j$ over $3\le j<g$. With positive probability the rectangle
condition holds and there are fewer than $M/2$ short cycles. Delete one
vertex from each. Each part retains at least $M/2$ vertices, so the
required condition holds, and the part map gives $G\to X$.

Applying this to $K_k$ and to the incompatible graphs of Sections 5–6
proves the assertion about both outcomes at arbitrarily large girth.
The construction preserves the entire function of $H$ simultaneously.

## 5. An obstruction from five-step walks

For an odd $r$, a coloring of $\Gamma_r(G)$ is a labeling where the
endpoints of every walk of length exactly $r$ have different labels.
Write $N^j(S)$ for the endpoints of walks of length **exactly** $j$
starting in $S$, with repetitions allowed. A set $S$ has no internal
walk of length $2j+1$ iff $N^j(S)$ is independent. Indeed such a walk
splits at its middle edge.

We work at any threshold $q$ with $\chi(G)>q$. Suppose that $E_q(G)$
has a normalized $q$-coloring $s$ as in Section 1. Say a label *wins*
on a map $f$ when it equals $s(f)$. Denote by $[i:A,j]$ the map equal
to $i$ on $A$ and $j$ elsewhere.

**Unique choice lemma.** If $N(Y)$ is independent, then for each fixed
omitted label $t$ there is at most one label $b$ that can win on any
map $f$ omitting $t$ with $f^{-1}(b)\subseteq Y$.

**Proof.** The map $[t:N(Y),b]$ is adjacent to such an $f$, since no edge
can run from $f^{-1}(b)$ to the complement of $N(Y)$. Thus if $b$ wins
on $f$, the binary map must get $t$. For two different labels $b$ the
two binary maps would be adjacent, since their only possible common
label $t$ occurs on an independent set. $\square$

Write $B_Y(t)$ for this possible label, completing the definition
arbitrarily with a label different from $t$ when none can win.
This is a function of $Y,t$, independent of the particular map under test.

**Theorem.** For $q\ge5$ and $\chi(G)>q$,

$$
\chi(\Gamma_5(G))\le\lfloor q^2/4\rfloor
\quad\Longrightarrow\quad \chi(E_q(G))>q .
$$

**Proof.** Put $p=\lceil q/2\rceil$, $r=q-p$ and $m=pr$.
Pad a coloring of $\Gamma_5(G)$ with empty classes to give
$S_1,\ldots,S_m$. For each $i$, apply the lemma to $Y_i=N(S_i)$,
since $N^2(S_i)$ is independent. Write $B_i=B_{Y_i}$.

Choose a uniform $p$-subset $P$ of the $q$ labels. Count the pairs
$(i,t)$ for which $t,B_i(t)\in P$. The expectation is

$$
mq\frac{p(p-1)}{q(q-1)}=\frac{mp(p-1)}{q-1}
>\max\{m,p(p-1)\}.
$$

Here $p(p-1)>q-1$ and $m>q-1$ for $q\ge5$. Fix a $P$ beating both
bounds. At least $p$ distinct indices contribute since each contributes
at most $p$ pairs. At least two distinct values of $t$ occur since a
single value contributes at most $m$ pairs. Select $p$ contributing
indices with one pair each so their chosen $t$'s are not all equal.
This is possible even if one index offers several choices, by first
choosing two different indices with different values.

Divide the $m$ indices into $p$ groups of size $r$ with one selected
index per group. Label the groups bijectively by $P$ so every group
avoids the $t$ of its selected index. Hall's condition holds, since each
group allows $p-1$ labels and altogether they allow all $p$.

Color the vertices by the labels of their groups, producing a map $f$.
Let $a=s(f)$, let $X$ be that group's union, and let $t$ be its
selected index's avoided label. In particular $a\ne t$ and $t\in P$.

Partition $N(X)$ among the $r$ sets $Y_i$ from that group, breaking
ties arbitrarily. Assign these parts the $r$ labels outside $P$
bijectively, avoiding $B_i(t)$ on each. This is possible since each
part forbids at most one label and the selected index forbids none of
these $r$ labels. Again this is Hall's condition. Use $a$ outside $N(X)$
to finish a map $g$.

The only possible common label of $f,g$ is $a$, and its two classes
have no cross-edge. Thus $f,g$ are adjacent and $s(g)\ne a$.
But $g$ omits $t$, and the lemma forbids every other label used on $g$.
This contradiction proves the theorem. $\square$

For the original question use $q=k-1$. The bound already covers every
$k\ge6$ graph admitting a $k$-coloring separating all five-step walks.

## 6. The four-label case

**Theorem.** If $\chi(G)>4$ and $\chi(\Gamma_7(G))\le5$, then
$\chi(E_4(G))>4$.

**Proof.** Assume a normalized coloring $s$ exists. Write the five
classes as $S_1,\ldots,S_5$. Each $N^3(S_i)$ is independent. Form
three blocks of classes, two pairs and a singleton. Label the blocks
injectively with three of the four labels. Call this map $f$, its winning
label $a$, its omitted label $t$, and the block labeled $a$ the set $X$.

The binary map $[t:N(X),a]$ is adjacent to $f$, hence must get $t$.
Consequently every map using only the two remaining labels $b,c$ on
$N^2(X)$ and $t$ outside must get $b$ or $c$. Indeed it is adjacent to
that binary map. This includes maps using just one of $b,c$ inside.

If $X$ is the singleton block, the last two one-label choices contradict
the unique choice lemma for $Y=N^2(X)$ with missing label $a$. Thus a
pair must win.

**Claim.** For a fixed pair $X=S_i\cup S_j$ and fixed winning label $a$
on it, at most one omitted label $t$ is possible, even as the other
blocks' labels vary.

Suppose instead there are two possible omissions $t,c$, and name the
fourth label $b$. Put $Y=N^2(S_i)$ and $Z=N^2(S_j)$. For omission $t$,
assign $b,c$ to $Y,Z\setminus Y$ in either order and $t$ elsewhere.
A label on one of the two parts must win. The only candidates, by the
lemma with missing label $a$, are $B_Y(a)$ and $B_Z(a)$ respectively.
To work for both orders these two candidates must coincide and lie in
$\{b,c\}$. Indeed, if they differ we can assign both parts a different
label from their candidate. The same argument for omission $c$ puts
their common value in $\{b,t\}$. It must therefore be $b$.

For each choice $(d,e)=(c,t)$ or $(t,c)$ consider three maps. The first
two are given in the table. The winner on $u$ follows from the two equal
candidates. The winner on $v$ follows from the binary map for omission $e$.

| Map | $Y$ | $Z\setminus Y$ | Outside $Y\cup Z$ | Forced winner |
|---|---|---|---|---|
| $u$ | $b$ | $d$ | $e$ | $b$ |
| $v$ | $d$ | $d$ | $e$ | $d$ |

The third map $w_d$ has label $a$ on $N(Y)$, $b$ on
$N(Z)\setminus N(Y)$, and $d$ elsewhere. It is adjacent to $u$,
since the $b$-class of $u$ sees only $N(Y)$, and its $d$-class sees
only $N(Z)$. It is adjacent to $v$ since the $d$-class of $v$ sees
only $N(Y)\cup N(Z)$. It must therefore get $a$.

Now $w_c$ and $w_t$ are adjacent. Their common $a$-class is independent
as a subset of $N^3(S_i)$ and their common $b$-class is independent
as a subset of $N^3(S_j)$. This contradicts both getting $a$, proving
the claim.

There are $4\cdot3\cdot2=24$ ways to label the three blocks.
For each of the two pairs and each of its four possible winning labels,
the claim allows at most one omitted label, hence at most two orders
of the other labels. At most $2\cdot4\cdot2=16$ assignments can have
a winner. All 24 must have a winner. $\square$

In particular, **every** optimal coloring of a compatible 5-chromatic
graph gives the same color to the two endpoints of some seven-step walk.

### A separate local obstruction

Here is a version that can also work in the presence of short odd cycles.
Suppose $V(G)$ is partitioned into $p$ sets $X_i$. For each $X_i$ let
$D_i=N^2(X_i)$, and let $A_i$ consist of vertices of $D_i$ with a neighbor
outside $D_i$. Suppose $G[D_i]$ has a proper coloring with $b_i$ colors
using only $a_i$ colors on $A_i$. If for every $i$

$$
q\ge a_i+\max\{b_i,p-1\}+2,
$$

then $\chi(E_q(G))>q$, assuming $\chi(G)>q$.

To see this, give the $p$ parts distinct labels and suppose label $i$
wins. Relabel the coloring of $D_i$ to avoid $i$ and enlarge its palette
to a set $P$ of size $\max\{b_i,p-1\}$ containing all the initial labels
except $i$. For each $t\ne i$ outside the boundary palette use the fixed
proper coloring on $D_i$ and $t$ elsewhere. These maps form a clique,
by properness inside and the exclusion at the boundary. When $t\notin P$,
$[t:N(X_i),i]$ is forced to get $t$ by the initial map, so the new map
cannot get $t$. Hence the whole clique uses only $P$, yet it has
$q-1-a_i>|P|$ members. This contradiction proves the obstruction.

## 7. Random graphs with specified conditioning

Here are two precise senses in which persistence is typical. The random
model and the relation between the threshold and the chromatic number
matter. Fix $q\ge2$, $k=q+1$, and let $G$ have distribution $G(n,D/n)$
with $D$ a sufficiently large fixed constant. We may additionally condition
on girth at least $g$, for any fixed $g$, or even for $g=g(n)$ with
$D^g=o(n)$.

**Fixed threshold.** Conditional on $\chi(G)>q$ and the girth condition,
the probability that $\chi(E_q(G))>q$ tends to zero. Indeed, let
$m=\lceil n/q\rceil$. For two sets of size $m$, even with overlap, at
least $m(m-1)/2$ distinct edges could join them. The probability some
pair fails to touch is at most

$$
\binom{n}{m}^2 e^{-Dm(m-1)/(2n)}
\le \exp\left(2m\log(eq)-Dm(m-1)/(2n)\right).
$$

This is exponentially small for $D>4q\log(eq)$. When all such pairs touch, the uniform
weight certificate applies at threshold $q$ and itself implies $\chi(G)>q$.
The girth condition costs at most a subexponential factor, as shown below.

**Actual compatibility.** Conditional on $\chi(G)=k$ and the same girth
condition, $G$ is compatible with probability tending to one. For example
it suffices that $D>8k^2q^2\log(4k)$.

Fix a balanced ordered partition into $k$ parts. Let $M$ be the number
of within-part pairs and $P_0=(1-D/n)^M$. With probability at least
$P_0\exp(-o(n))$ the graph respects this partition and meets the girth
condition. In any other ordered partition with part sizes $n_i$ the excess
number of within-part pairs is
$\frac12\sum_i(n_i-n/k)^2-O(k)$. If any part has size below $n/(2k)$,
the probability that this partition is proper is at most
$P_0\exp(-Dn/(8k^2)+o(n))$.

In a partition with all parts at least $n/(2k)$, failure of the condition
of Section 4 for $X=K_k$ requires an empty rectangle with both sides
of size at least $n/(2kq)$ in two different parts. The probability of
properness and such a failure is at most
$P_0 k^2 4^n\exp(-Dn/(4k^2q^2))$, by independence of within-part and
cross-part edges. Summing both bounds over at most $k^n$ partitions
costs $P_0\exp(-\Omega(n))$ for the stated $D$. The remaining graphs
respecting the balanced partition have chromatic number exactly $k$
and are compatible by Section 4. Any incompatible $k$-chromatic graph
must occur in the exceptional sum. Dividing by the lower bound on the
conditioning probability minus that sum proves the assertion.

For the girth estimate, absence of each specified cycle is a decreasing
event in independent edge variables. By Harris's inequality the probability
of avoiding all short cycles is at least the product of their individual
avoidance probabilities. To see the inequality, induct on the number of
variables. Conditional on the last variable, two decreasing event indicators
have nonnegative covariance by induction. Their conditional means are
both decreasing in that variable, so also have nonnegative covariance.
Iterate over the events, using that intersections remain decreasing.
For large $n$ the product of avoidance probabilities is at least
$\exp(-2\sum_{j=3}^{g-1}D^j)=\exp(-o(n))$, using $\log(1-x)\ge-2x$
for $0\le x\le1/2$. The same bound holds if within-part edges are forced
absent. This addresses a specified sparse model for the random graph
question in Zhu's survey, Question 6.4. It does not give a distribution-free
notion of a random graph of large girth.

## 8. Concrete counterexamples and verification

Use $W(s,k)$, whose vertices are $k$-tuples from $\{0,\ldots,s\}$
with exactly one zero and at least one entry equal to one. In every
coordinate, adjacent tuples differ by one or both equal $s$. Coloring
by the zero position separates walks of length $2s-1$, since an odd walk
in that coordinate returning to zero needs at least $2s+1$ steps.
The wide coloring theorem gives $\chi(W(s,k))=k$.
Consequently $W(4,5)$ is incompatible by Section 6, and $W(3,k)$
is incompatible for every $k\ge6$ by Section 5.

Run from the repository root with

    .venv/bin/python algebra/hedetniemi/check.py

The script constructs $G=W(4,5)$ with 875 vertices and 3,430 edges.
It builds a subgraph of $E_4(G)$ using the constants, five initial
assignments and the binary and ternary maps in Section 6. The five
assignments on the two pairs and the singleton use digits 0 through 3.
For 120 and 123 the missing colors differ, so each pair must win once.
The same holds for 310 and 312. Now 320 cannot have a winner by the
claim, since its missing color 1 differs from both missing colors in
each previous pair of assignments.

The program discards nonconstant vertices whenever the remaining graph
is still not 4-colorable. It obtains **104 vertices and 657 edges** in
$H$. The four constants are a clique and their labels can be fixed.
For every retained vertex the solver requires at least one chosen color.
For every edge the solver forbids a common chosen color. This encoding is
exact because any one of the chosen colors may be kept at each vertex.
The four-color instance is unsatisfiable. An independent backtracking
search repeats this check without Z3. It fixes the four constants, forces
single available colors and branches over all choices at the next vertex.
The script verifies a five-color assignment by removing one nonconstant
vertex, four-coloring the rest, and giving that vertex a fifth color. It checks
evaluation on all **4,507,020** edges of $G\times H$ using bit sets.
The lower bound four on the product follows from El-Zahar and Sauer.

For a second example it constructs $G=W(3,6)$ with 1,266 vertices and
9,375 edges. It uses a fixed grouping into three pairs, all injections
of these pairs into five labels, all assignments of distinct labels on
the two first neighborhoods of each pair and the outside (first set
takes priority), and binary maps on each second neighborhood. These
are a subfamily of the maps considered in Section 5. The general proof
allows the grouping to vary. Here Z3 verifies directly that the fixed
grouping suffices.

The same deletion rule and five-color unsatisfiability test give a
six-chromatic $H$ with **182 vertices and 1,744 edges**. The script
checks a six-color witness and a five-color product coloring on all
**32,700,000** edges. This establishes $4\le\chi(G\times H)\le5$.
The independent backtracking check is used only in the first example.

The functions `example(5)` and `example(6)` return both graphs as lists
of adjacency bit masks and, for each vertex of $H$, a tuple of masks
of vertices in $G$ specifying the product colors. The lower bounds
on $\chi(W(s,k))$ use the cited theorem, with no independent computation
of those bounds. No minimality claim is made.

## Literature and scope

* The term [persistence at a fixed threshold](https://doi.org/10.1002/jgt.3190160504)
  uses partners of exactly $q+1$ colors. Passing to a vertex-minimal
  obstruction proves the equivalence with the definition used here.
* [Zhu, A survey on Hedetniemi's conjecture](https://arxiv.org/pdf/2502.16078)
  gives the exponential adjunction in Proposition 3.2, El-Zahar and
  Sauer's theorem in Theorem 4.1, and the clique-cover case near Question
  6.5. Sections 5–6 above build on the neighborhood maps of Shitov, Zhu,
  Wrochna and Tardif discussed in Section 3 of that survey. The local
  obstruction uses the same clique argument as in the survey's Theorem 3.6.
* [Shitov's counterexamples](https://doi.org/10.4007/annals.2019.190.2.6)
  refuted the universal conjecture. Tardif's result for five colors
  is discussed in Zhu's Theorem 3.8. The explicit example above is a
  separate construction using the shorter walk criterion.
* [Gujgiczer and Simonyi, On multichromatic numbers of widely colorable
  graphs](https://arxiv.org/pdf/2102.03120), Proposition 1 and equation
  (1), give the universal graphs $W(s,k)$ and their chromatic numbers.
* The case of a bipartite subgraph induced outside the cliques also follows from
  the more general partner-dependent result in [Matsoha's thesis, Theorem
  30](https://repository.up.ac.za/server/api/core/bitstreams/29458006-fbbb-4fc0-a3d6-e124a7872498/content).

The individual sufficient tests in these notes are one-sided. For
necessary and sufficient structural tests, see the [tree and order
theorems](CLASSIFICATION.md).
