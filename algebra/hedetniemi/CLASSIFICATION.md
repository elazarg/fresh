# A structural classification of compatible graphs

Write $k=\chi(G)$ and $q=k-1$ for a finite simple undirected graph $G$.
Compatibility means that $\chi(G\times H)=k$ for every $H$ with
$\chi(H)\ge k$. Graphs with $k\le 1$ are immediate. More generally,
for a fixed positive integer $q$ call a nonempty graph **persistent at
$q$** if

$$
\chi(H)>q\quad\Longrightarrow\quad\chi(G\times H)>q
\qquad\text{for every finite }H.
$$

Thus the classification at $q=k-1$ answers the question by the projection
upper bound. Persistence itself forces $\chi(G)>q$, by using $H=K_{q+1}$.

The two characterizations below work at every threshold. Their statements
use no product, exponential graph, or quantification over partner graphs.

| Result | What to look for in $G$ |
|---|---|
| [Tree construction](#1-a-graph-construction) | A spanning subgraph obtained by connecting equal branches in a finite tree |
| [Order criterion](#2-an-order-criterion-using-only-neighborhoods) | $q$ linear orders of a family of covers computed from open neighborhoods |
| [Size bound](#3-a-strict-size-bound-at-fixed-q) | At fixed $q\ge2$ both can use $O_q(c_q^n)$ leaves or covers for some explicit $c_q<q$ |
| [Limits](#4-why-bounded-tests-cannot-replace-the-classification) | At $k\ge5$ no bounded set of local statistics or bounded-size test partners suffices |

These are unbounded structural descriptions. Searching for the orders
can still be expensive. The size bound concerns certificates and the
number of objects in the final comparison problem, not a polynomial-time
decision algorithm.

## 1. A graph construction

Fix $q$. Use the following recipe, on any finite set of vertex names.

1. Grow a finite rooted tree in which every internal node has $q$ children.
   Number the branches at each node $1,\ldots,q$. Write a vertex name at
   each internal node. A name may recur in different subtrees, but never
   twice on a single root-to-leaf path.
2. Give each leaf one of $q$ marks. A path **records** $(x,i)$ if it takes
   branch $i$ at a node named $x$. The mark need not equal a branch number
   on the path.
3. For **each** unordered pair of leaves with the same mark, **including
   a leaf paired with itself**, choose records $(x,i)$ on the first path
   and $(y,i)$ on the second with $x\ne y$. Insert the edge $xy$. Multiple
   choices may supply the same edge. Discard the construction if a required
   choice is impossible.
4. Add arbitrary extra vertices and edges.

**Tree theorem.** This recipe generates exactly the graphs persistent
at $q$. To generate precisely the compatible graphs of chromatic number
$q+1$, require in addition that the output admit a proper $(q+1)$-coloring.
Equivalently, choose $q+1$ independent parts in advance and insert only
edges between different parts.

For example, query just the $q+1$ vertices of a clique in a fixed order.
Mark a path by any branch number that occurs twice. Two paths with the
same mark each offer two different vertices carrying that number, so
an edge can always be chosen. The general rule permits different queries
in different branches and uses no prescribed clique.

**Soundness.** Suppose $G\times H$ has a proper coloring with $q$ colors.
For each $h\in V(H)$ descend the tree, taking at $x$ the branch colored
as $(x,h)$. Give $h$ the mark at the leaf reached. Adjacent vertices of
$H$ receiving the same mark would supply a monochromatic product edge
by step 3. Thus $\chi(H)\le q$. The self-pair rule also rules out a
proper $q$-coloring of $G$ itself.

### Which trees suffice?

For a path $P$ put $D_i(P)=\{x:(x,i)\text{ is recorded on }P\}$.
For $S\subseteq V(G)$ write $N(S)=\bigcup_{x\in S}N(x)$, using open
neighborhoods. Say a path is **complete for the test** if every unqueried
vertex $v$ has some $i$ with

$$
N(v)\subseteq N(D_i(P)).
\tag{1}
$$

A path can instead be **settled** if for every path $Q$ to a leaf of this
tree, including $P$ itself, some $D_i(P)$ has an edge to $D_i(Q)$.
A settled leaf accepts any mark.

**Completeness.** For a persistent $G$, *every* tree whose paths to leaves
are all complete for the test or settled can be marked to obey step 3
with edges of $G$. In particular a tree querying all the vertices always
works.

Discard settled leaves temporarily. Complete each remaining path $P$
to a labeling of $G$ by assigning each unqueried vertex a label as in
(1). This leaves the neighborhood union of each class unchanged. For
sets $A,B$ the existence of an edge between them depends only on
$N(A),N(B)$. Indeed, replacing $A$ by a set with the same neighborhood
preserves $N(A)\cap B\ne\varnothing$, and the same argument works on
the other side. Thus the completion creates no new possibilities for
step 3, even on a self-pair.

Make a graph $J$ on the remaining leaves by joining two when step 3
would be impossible for that pair. There are no offending self-pairs
since the completed labeling cannot properly $q$-color $G$. The completed
labels give a proper $q$-coloring of $G\times J$, by the definition of
its edges. Persistence implies $\chi(J)\le q$. Use such a coloring as
the marks, restore the settled leaves, and choose the guaranteed edges.
This proves the theorem. $\square$

This proof gives a negative certificate as well. If a tree satisfying
the path conditions cannot be marked, $J$ is a counterpartner. The tree
may be chosen before searching for any marks.

## 2. An order criterion using only neighborhoods

This version makes the object to be ordered canonical. For $A\subseteq V$
write

$$
A^*=V\setminus N(A),\qquad
\overline A=A^{**}=\{v:N(v)\subseteq N(A)\}.
$$

A **closed set** is one with $A=\overline A$. These are exactly the
intersections of the sets $V\setminus N(v)$, allowing the empty
intersection $V$. They are the shores of maximal pairs of sets with
no edge across. The two shores may overlap. Polarity $*$ reverses
inclusion, $A\subseteq A^{**}$, and $A^{***}=A^*$, all directly from
symmetry of adjacency. Closure leaves $N(A)$ unchanged.

Form the following family $\mathcal M$ from $G$.

* Take the **inclusion-minimal ordered covers** $A=(A_1,\ldots,A_q)$
  of $V$ by closed sets. Minimality is coordinatewise. A cover may
  overlap and may have unused coordinates equal to $\overline\varnothing$.
* Keep a cover only if its opposite $A^*=(A_1^*,\ldots,A_q^*)$ also
  covers $V$. Call these covers **live**.
* Let $\mathcal P=\mathcal M\cup\{A^*:A\in\mathcal M\}$, ordered by
  inclusion in all coordinates. Identify equal tuples.

**Order theorem.** $G$ is persistent at $q$ **if and only if** there are
$q$ linear orders of $\mathcal P$ extending inclusion, with the property

$$
\boxed{\quad\text{For every }A\in\mathcal M,
\text{ at least one order places }A^*\text{ strictly before }A.\quad}
\tag{2}
$$

The orders may repeat. An equality $A=A^*$ defeats (2), as does
$A\le A^*$. One need only test the specified comparisons, not all
incomparable pairs in the poset.

**Proof of sufficiency.** Suppose the product has a proper $q$-coloring.
Ignore isolated vertices of $H$. For a column at $h$ take its $q$ color
classes and close them. The result $B(h)$ is a cover. If $hh'$ is an
edge, no color class on one side has an edge to the same color class
on the other. Closure preserves this, so

$$
B(h)\le B(h')^*,\qquad B(h')\le B(h)^*.
$$

Shrink each $B(h)$ to any minimal closed cover $A(h)$ below it. Both
inequalities still hold, and a neighbor's cover proves $A(h)$ is live.
Color $h$ by an order witnessing (2). If an edge got the same order
at both ends, that order would have

$$
A(h)^* < A(h)\le A(h')^* < A(h')\le A(h)^*,
$$

an impossibility. Thus $H$ is $q$-colorable.

**Proof of necessity.** For any two covers $A,B\in\mathcal M$ consider
the relation $A\le B^*$. It is symmetric. If $A\le A^*$, each coordinate
is independent and the cover gives a proper $q$-coloring of $G$, impossible
under persistence. Thus the relation is the edge set of a simple graph
on $\mathcal M$. For each cover $A$ and vertex $v$ choose any coordinate
containing $v$. These choices properly $q$-color the product of $G$ with
that graph. Persistence therefore gives its covers marks in $[q]$ such
that no related pair shares a mark.

For each mark take the upward closure $U$ in $\mathcal P$ of the covers
with that mark. It contains no pair $X,X^*$, since covers $A\le X$ and
$B\le X^*$ with the same mark would satisfy $A\le B^*$. Order the
complement of $U$ first and $U$ last, extending inclusion within each
part. This extends inclusion everywhere because $U$ is upward closed.
Every cover with this mark appears after its opposite. The $q$ orders
satisfy (2). $\square$

In particular one can disprove persistence using only a **subfamily** of
live minimal covers that defeats (2). The positive direction requires the
whole family or a proof that the remaining comparisons can be met.

### Generating covers directly

For a closed cover $A$ put $P_i=A_i\setminus\bigcup_{j\ne i} A_j$.
It is minimal precisely when

$$
A_i=\overline{P_i}\qquad(1\le i\le q).
\tag{3}
$$

Any replacement in coordinate $i$ must contain its private part $P_i$,
and the displayed closure is the smallest closed replacement. Shrinking
one coordinate can only enlarge the other private parts. Thus a single
pass of these replacements suffices to minimize a cover. Non-bottom
coordinates of a minimal cover are distinct.

Let $n=|V|$ and let $b$ be the largest number of pairs $(x_i,y_i)$ with $x_i y_i$ an
edge and $x_i y_j$ a nonedge for $i\ne j$. This is the induced matching
number of the bipartite double cover. There are at most

$$
L=\sum_{j=0}^b\binom{n}{j}
$$

closed sets. Indeed, choose an inclusion-minimal $S$ generating a given
neighborhood union. Each $x\in S$ has a neighbor missed by all others
in $S$, so $|S|\le b$. Taking the opposite gives the bound. Consequently
for fixed $q,b$ there are only polynomially many order elements,
at most $2L^q$. This bounds the instance size, not the time to find the
orders.

### Incremental algorithm

The implementation does not have to generate all closed sets. Process
vertices in any order. At a prefix $T$ keep the minimal tuples of closed
sets covering $T$ whose opposite covers **all of $V$**. Start with
$q$ copies of $\overline\varnothing$.

When a new vertex $v$ is already covered, keep the tuple. Otherwise
try adding $v$ to one coordinate and closing that coordinate. Test
liveness and minimality using (3), replacing each private part by
$P_i\cap(T\cup\{v\})$. Keep one representative up to permutations of coordinates.

To see completeness, take a desired new tuple $B$ and shrink it to
a minimal cover $A$ of the previous prefix. Liveness is preserved by
shrinking. If $A$ covers $v$ then $A=B$. Otherwise take a coordinate
of $B$ containing $v$. The corresponding extension of $A$ is still
below $B$ and covers the new prefix, so must equal $B$. Permuting
coordinates commutes with every step. Restore the distinct coordinate
orders only at the end.

## 3. A strict size bound at fixed q

Let $n=|V(G)|$, $q\ge2$. Set

$$
\delta=\frac{q-1}{2q^{q-1}},\quad
D=(q+1)(2q-1),\quad c_q=q(1-\delta)^{1/D}<q.
$$

**Bound.** After pruning leaves and isolated vertices as described below,
the number of live minimal covers and the number of leaves needed in
Section 1 are each at most $(1-\delta)^{-1}c_q^n$. When $\chi(G)=q+1$,
failure therefore has a counterpartner of chromatic number $q+1$ of
at most this order. The bound improves the base $q$ from the usual
$q^n$ test, although the improvement in the worst-case base is small.

**Reduction.** We only need the nontrivial case $\chi(G)>q$. If
$N(v)\subseteq N(w)$ for distinct vertices, send $v$ to $w$ and fix
the others. This gives a homomorphism onto $G-v$, with the reverse map
given by inclusion. Both maps remain homomorphisms after taking a product
with any graph, so all product chromatic numbers are preserved. This
removes isolates and degree-one vertices whose neighbor has another
neighbor. An isolated edge component can map to any edge of another
component since $\chi(G)\ge3$. Iterate to achieve minimum degree two.
We use $n$ for the reduced order in the proof. The bound can only
increase if the original order is used instead.

**Packing disjoint blocks.** Initially every vertex is unused.

1. While any vertex $y$, used or unused, has $q$ unused neighbors,
   make a block of $q$ such neighbors, also including $y$ if still
   unused. Mark the block used. When this stops, every vertex has at
   most $q-1$ unused neighbors.
2. While possible choose an unused $v$ with all neighbors unused, such
   that for every $y\in N(v)$ there is another unused neighbor
   $z_y\ne v$ of $y$. Make a block of $v$ and the distinct $z_y$, and
   mark those vertices used. The block has size between two and $q$.

Write $W$ for the used vertices and $U$ for the unused ones at the end.
At most $(q-1)|W|$ vertices of $U$ have a neighbor in $W$. Every other
$v\in U$ has a neighbor $y\in U$ with no other unused neighbor, or
stage 2 could continue. Each such $y$ has a neighbor in $W$ by minimum
degree two, and can witness only one $v$. Therefore
$|U|\le 2(q-1)|W|$. With $s$ blocks we have $s\ge n/D$.

**Building a smaller tree.** Query the blocks in their construction order.

* In stage 1 query every vertex in the block. If all $q$ labels occur
  among the chosen neighbors of $y$, stop on this path. Any path reaching
  this block has a recorded value at $y$, since the center was queried
  here or earlier. This supplies an equal-label edge to the stopped
  path. A path that stopped earlier already supplies its own equal-label
  edge. Thus every early stop is settled, including on a self-pair.
* In stage 2 first query the distinct $z_y$. If their labels all equal
  $i$, skip $v$. Its entire neighborhood is in $N(D_i)$, as required
  by (1). In every other case query $v$.
* Query all remaining unused vertices on paths that have not stopped.

All leaves now meet the hypotheses of the completeness proof. This
construction uses only neighborhoods of $G$.

**Counting.** Write $a=1-\delta$. In a stage 2 block of size $d$,
the number of continuations is $q^d-q(q-1)\le q^d a$. In stage 1 a
fraction $\rho=q!/q^q$ of assignments stop. For a suffix with $m$
vertices left in the scheduled blocks and final unused vertices,
and $t$ blocks left, an upper bound on the number of leaves is

$$
q^m a^{\max(0,t-1)} .
$$

Induct backwards. With zero or one block the trivial bound suffices.
With at least two blocks, the inductive bound $B$ for the tail after
the next block is at least two, since each remaining block has size
at least two and $q^2a\ge2$. A stage 1 block contributes at most
$q^d((1-\rho)B+\rho)\le q^d aB$, since $\rho/2\ge\delta$.
Stage 2 gives the same bound directly. Using $s\ge n/D$ proves the
claimed estimate.

To count live minimal covers, pick any labeling subordinate to a given
one, choosing at each vertex a coordinate containing it. No stage 1
stop is possible since the opposite covers $V$. Every skipped vertex
can be assigned the common witness label while staying inside its
closed coordinate, by (1). Close the resulting color classes. The
tuple is below the given cover and hence equal to it by minimality.
This recovers each live minimal cover from a nonstopped leaf. In
particular the same tree construction gives an alternative enumeration
algorithm by closing the completed paths and filtering by (3) and
liveness.

If the order criterion fails with $\chi(G)>q$, the relation in the
necessity proof supplies a counterpartner on $\mathcal M$. Deleting
vertices while its chromatic number remains above $q$ gives chromatic
number exactly $q+1$. $\square$

**Bound for the incremental algorithm.** The same bound applies to
every prefix without choosing the vertex order. If $r$ vertices have
not yet been processed, at least $\max(0,s-r)$ blocks are completely
in the prefix. Label the prefix subordinate to any minimal live cover.
On each fully present stage 1 block, a rainbow among the $q$ neighbors
is forbidden by liveness. On a fully present stage 2 block, whenever
all witnesses have the same label, give the center that label too.
This is allowed by its closed coordinate, and the blocks are disjoint.
Closing the resulting prefix classes recovers the tuple by minimality.
The number of tuples is therefore at most

$$
q^{n-r} a^{\max(0,s-r)}\le q^n a^s\le c_q^n,
$$

since $qa\ge1$. Thus for fixed $q$ the cover enumeration itself can be
done in $\operatorname{poly}(n)c_q^n$ time after the stated pruning.
Forming all pair comparisons and solving the order constraints are
separate costs.

## 4. Why bounded tests cannot replace the classification

**Indistinguishability theorem.** Fix $k\ge5$ and a positive test size $t$.
There is an even $d=d(k,t)$ such that for arbitrarily large girth one
can find two connected $d$-regular graphs $G_+,G_-$ of the same order,
both $k$-chromatic, with the following properties.

* $G_+$ is compatible and $G_-$ is incompatible.
* For **every** graph $F$ on at most $t$ vertices, they have the same
  number of induced copies of $F$ and the same number of copies as a
  subgraph. They agree on both homomorphism tests $F\to G_\pm$ and
  $G_\pm\to F$.
* For every such $F$ both products have chromatic number
  $\min\{k,\chi(F)\}$.

Thus the smallest counterpartner has unbounded order even at a fixed
chromatic number. No characterization using just the listed bounded
tests, even together with order and degree, can be exact. The claim
does not rule out a different efficient global invariant.

### Step 1. Bad graphs of unbounded chromatic number at one threshold

We need connected graphs $A$ of arbitrarily high chromatic number for
which some $H$ satisfies $\chi(H)>q$ and $\chi(A\times H)\le q$,
with $q=k-1$ fixed. This follows from Tardif's wide-coloring construction
as presented in [Zhu's survey, Theorem 3.8](https://arxiv.org/pdf/2502.16078).
Here is the short argument so the parameters are explicit.

Take $m=2^r>q$ and the graph $W(2r+3,m)$ defined in
[the previous notes](NOTES.md#8-concrete-counterexamples-and-verification).
It has chromatic number $m$ by [the wide coloring theorem, equation
(1)](https://arxiv.org/pdf/2102.03120). Take a connected component $A$
of chromatic number $m$. Its zero-position classes $S_i$ have independent
$N^{2r+2}(S_i)$, using exact walk neighborhoods.

Suppose persistence at $q$. Use the normalized selection rule of
[Section 1 of the previous notes](NOTES.md#1-exact-characterization),
which applies whenever $\chi(A)>q$ and $A$ is persistent at $q$.
Say a set $S$ can win if the map with label $a$ on $S$ and $b$ outside,
for some $a\ne b$, is assigned $a$. The whole vertex set can win.

If $S=T\cup U$ can win, then at least one of $N^2(T),N^2(U)$ can win.
Indeed, use fresh labels $c,d$ on $N(T)$ and $N(U)\setminus N(T)$,
and $a$ outside $N(S)$. This map is cross-proper with the winning one,
so it gets $c$ or $d$. If it gets $c$, then the map with $b$ on $N^2(T)$
and $c$ elsewhere is cross-proper with it and must get $b$. The case of
$d$ uses $N^2(U)$ in the same way.

No $S$ with $N^2(S)$ independent can win. Otherwise, for each fresh
$t\in\{c,d\}$ the map with $t$ on $N(S)$ and $a$ outside must get $t$,
and then the map with $b$ on $N^2(S)$ and $t$ outside must get $b$.
The latter two maps are cross-proper, a contradiction. Splitting the
$m$ classes into equal halves repeatedly now gives a winning $N^{2r}(S_i)$
after $r$ steps, which is impossible. This supplies the required $H$.

### Step 2. Conceal failure from all small targets and partners

Choose $A$ as above with $\chi(A)>\max\{t,q\}^{kt}$.
Start from $X_+=K_k$ and $X_-=K_k\times A$. Both are connected.
For the latter graph, any walk in $A$ between given endpoints can be
lengthened by backtracking until its length is at least two. In $K_k$
all such lengths are possible between any two vertices.

For any graph $B$, a homomorphism
$A\times Z\to B$ yields $Z\to B$ provided $|V(B)|^{|V(Z)|}<\chi(A)$.
Indeed, label each $a$ by its whole map on $Z$. Some adjacent $a,a'$
receive the same map, which then preserves all edges of $Z$. The reverse
implication follows by projection.

Apply this with $Z=K_k$ and $B=K_q$ to see $\chi(X_-)=k$, and with
$B=F$ to see that $X_-\to F$ iff $K_k\to F$ for all the small targets.
Apply it to $Z=K_k\times F$ and $B=K_c$ for $1\le c\le q$ to see that
$X_-\times F$ and $K_k\times F$ have equal chromatic number. Empty
graphs are immediate. Finally $X_-$ is incompatible since it projects
to $A$ and the same $H$ still gives a $q$-colorable product. $K_k$ is
compatible by the tree theorem.

### Step 3. Impose large girth with a degree bound independent of girth

For each connected $X=X_\pm$ use the construction of
[Section 4 of the previous notes](NOTES.md#4-replacing-vertices-by-sets)
with $p=\max\{q,t\}$ in place of the frequency denominator $q$.
We detail the two extra requirements here. Start with $M$ vertices per
part, and crossing probability $D/M$ on each allowed pair of parts.
Take $D>4p^2\log 4$. With probability tending to one there is no
empty rectangle of side sizes at least $M/(2p)$ across an edge of $X$.
For fixed desired girth $g\ge3$ the expected number of short cycles
is bounded independently of $M$. The expected sum of degrees is
$2|E(X)|DM$. Hence for a fixed $L>32|E(X)|D$ the expected number of
vertices of degree above $L$ is less than $M/16$. By Markov's inequality,
for sufficiently large $M$ one can simultaneously have the rectangle
property, fewer than $M/4$ short cycles, and fewer than $M/4$ such
high-degree vertices. Delete those vertices and one vertex per short
cycle. The degree bound $L$ did not depend on $g$.

Connect the components in a chain with fresh paths, each projecting
onto a positive-length walk between its endpoint images in $X$.
Every edge added this way is a bridge. This gives a connected graph $Y$
mapping to $X$, of girth at least $g$ and maximum degree at most $L+2$.
Each original part retains at least $M/2$ vertices. The most frequent
value on each part takes any map $Y\to F$ to a map $X\to F$ for
$|V(F)|\le t$. Likewise a product coloring with at most $q$ colors gives
one on $X$ times the same partner by taking most frequent colors in
each column. The reverse directions follow by projection to $X$.
Thus $Y$ retains the chromatic number and every product chromatic number
of $X$, as well as all the small-target tests.

### Step 4. Regularize and equalize the orders

Here is an elementary lifting argument. For either $Y$ take the same
even $d$ strictly above both degree bounds. Make $\deg_Y(v)$ copies of
each vertex $v$, with one marked. For each edge $uv$ make $d$ edges
between the two fibers, one between the marked copies. Arrange the rest
so each copy has degree $d$, allowing parallel edges at this step.
This is possible by distributing the remaining incidences at each fiber
independently and pairing them across each base edge. The marked copy
requires $d-\deg_Y(v)$ more incidences and the other copies require $d$
each, totaling $(d-1)\deg_Y(v)$ as needed. Designate just the original
one edge per base edge as marked.

Orient the additional edges arbitrarily. Give each a distinct formal
generator, its reverse the inverse, and every marked edge the identity.
Use a finite group in which no nonempty reduced word of length less
than $g$ in the generators is the identity. For completeness, on the
finite set of reduced words of length at most $g$, right multiplication
by each generator followed by reduction is a partial bijection when
restricted to outputs still in the set. Extend it to a permutation.
The finite group generated by these permutations works, since starting
from the empty word the indicated short words act exactly by concatenation
and reduction. Use the convention of actions on the right.

Replace each vertex $v$ of the multigraph by $(v,h)$ for group elements
$h$, and an oriented edge labeled $z$ by edges $(v,h)(w,hz)$. This
preserves degrees and keeps a marked copy of $Y$ at each group element.
A cycle of length less than $g$ in the lift, including a possible
two-edge cycle from parallel edges, would project to a closed walk
without immediate reversals. It cannot consist only of marked edges
by girth of $Y$. Removing marked steps leaves a nonempty reduced word.
Indeed any first cancellation would require traversal of the very same
additional edge in reverse after either zero steps or a closed walk of
marked edges shorter than $g$ without immediate reversals. Both are
impossible. The word cannot return to the starting group element, a
contradiction. The lift is therefore simple with girth at least $g$.

Keep the connected component containing one marked copy of $Y$. This
$d$-regular graph maps back to $Y$ by forgetting the group and fiber
coordinates, and contains $Y$. All required tests are preserved.

Finally such a component can be multiplied in order by any positive
integer $s$. Choose an edge outside the retained copy of $Y$ and form
$s$ sheets, lifting that edge with a cyclic shift by one sheet, all
others within a sheet. Every edge of a connected even-regular graph
is on a cycle, since a one-edge cut contradicts the degree sum on
one side. Thus deleting the shifted edge leaves each sheet connected
and the shift joins all sheets. This cover preserves the marked copy
and projection and cannot decrease girth. Taking a common multiple of
the two orders gives the required $G_+,G_-$.

### Step 5. Count the small subgraphs

Choose $g>2t+1$. The balls of radius $t$ in the two graphs are all
identical rooted regular tree balls. For a connected $F$ of order at
most $t$, fix the image of a root. Its whole image under a homomorphism
lies in that ball. Since the orders are equal, the homomorphism counts
are equal. For disconnected $F$ multiply the component counts.
Sorting homomorphisms by the partition into equal-image classes gives
equal injective counts by induction on order, since every nontrivial
identification uses a smaller quotient. Quotients with a loop contribute
zero. Inclusion-exclusion over the missing edges gives equal induced
counts. Dividing by the automorphism count of $F$ gives the corresponding
unlabeled copy counts. This finishes the proof. $\square$

## 5. A family with a short structural test

The following application gives a direct classification of the deletions
that preserve both the chromatic number and compatibility of $KG(m,2)$.
The vertices of this Kneser graph are pairs from an $m$-element set and
two pairs are adjacent when disjoint.

**Theorem.** Suppose $m\ge5$. Delete any collection of vertices, viewed
as the edges of a graph $D$ on the ground set. Write $F=K_m-E(D)$
and let $G$ be the disjointness graph of the surviving edges, namely
the complement of the line graph of $F$. The following are equivalent.

1. $D$ is a disjoint union of paths, isolated vertices and cycles of
   length at least five.
2. $\chi(G)=m-2$.
3. $\chi(G)=m-2$ and $G$ is compatible.

In particular every $KG(m,2)$ and every induced subgraph retaining its
chromatic number is compatible. Deleting a cycle of length $m$ gives the
stable Kneser graph $SG(m,2)$. For deletions lowering the chromatic
number one can still use Section 2 with the new threshold.

**Proof.** Cover the edges of $F$ by stars at $m-3$ vertices and the
triangle on the remaining three, omitting any missing edges. Each such
family is independent in $G$, so $\chi(G)\le m-2$.

If $D$ contains a triangle, the $m-3$ stars outside it suffice. If some
vertex of $D$ has at least three neighbors, on these four vertices the
surviving edges fit in one triangle, so $m-4$ outside stars and one
color suffice. If $D$ contains a four-cycle, add a fifth vertex. On
those five vertices the surviving edges fit in two triangles formed
from the diagonals and the fifth vertex. This uses at most $m-3$ colors
including the outside stars. Thus 2 implies 1.

Assume 1. Apply the [touching-family criterion](NOTES.md#2-certificates-made-from-sets-and-edges)
with $q=m-3$. Use the following sets of surviving edges.

* Every family of at least four edges containing two disjoint edges.
* Every family of three edges containing two disjoint edges, except
  when the three are supported on four vertices inducing at least
  five edges of $F$.

To check touching, suppose two included families $A,B$ were cross-intersecting,
meaning every edge of $A$ meets every edge of $B$. A disjoint pair in
$A$ restricts $B$ to the four edges of the complete bipartite graph
between those two pairs. If $B$ has all four, only the original two
pairs meet them all, contradicting $|A|\ge3$. By symmetry both families
therefore have three edges. Each is a three-edge path on the same four
vertices. At most one edge can belong to both, since only the middle
edge of a path meets all three of its edges. The four vertices then
support at least five edges of $F$, contrary to the second rule.

Suppose now some labeling with $m-3$ labels avoids the displayed families.
Every label class of size at least four must be a star, since a pairwise
intersecting family of distinct pairs either has a common element or is
a triangle. Delete the distinct centers of all classes with a common
element, ignoring empty classes. If $r$ ground vertices remain,
$r\ge3$ and at most $r-3$ labels remain on their edges. Each class has
at most three edges. There are at least $\binom r2-r$ surviving edges
since $\Delta(D)\le2$. This exceeds $3(r-3)$ for $r\ge7$.

For smaller $r$ we check all possibilities where the edge count fits.

* For $r=3$ there is an edge since $D$ has no triangle, but no label.
* For $r=4$ the only possibility is that the missing edges form a
  three-edge path. The surviving three form a path too, which is included.
* For $r=5$ the missing edges must form a five-cycle or a spanning path.
  Every four vertices then have at least two missing edges. A surviving
  class of three cannot be a star or contain two disjoint edges. It
  must be a triangle. The complement of a five-cycle has none, while
  the complement of a spanning path has only one. The former needs at
  least one such class to cover five edges with two labels, and the
  latter needs two to cover six.
* For $r=6$ the missing edges must form a six-cycle. Again every four
  vertices lack at least two edges, so three triangles would have to
  partition the nine surviving edges. Each degree in their union would
  be even, whereas the complement of the cycle is 3-regular.

In these small cases a three-edge class remaining after the deletions
was already a full class of size three, since all larger classes were
removed. Thus the test for stars and for included triples is valid.
This proves that every labeling contains a member. By the touching
criterion $G$ is persistent at $m-3$, which proves 3. $\square$

## 6. Implementation and reproducibility

From the repository root run

    .venv/bin/python algebra/hedetniemi/test_classification.py
    .venv/bin/python algebra/hedetniemi/check.py

For individual graphs the input to `classify` is a simple undirected
NetworkX graph. For example,

```python
import networkx as nx
from algebra.hedetniemi.classify import classify, adjacency_masks, order_test

G = nx.complement(nx.cycle_graph(9))
print(classify(G))                         # (5, True)
test = order_test(adjacency_masks(G), 4)
print(len(test.covers), len(test.orders))  # 76 4
```

The general solver in [classify.py](classify.py) enumerates by prefixes
and implements (2) with one upward set per order. It requires an upward
set to avoid opposite pairs and every minimal cover to lie in some
upward set. These are exactly the conditions in the necessity proof.
Conversely each order yields such an upward set of elements lying after
their opposite. Z3 finds the sets. Sorting first by membership and then
by the sum of the coordinate sizes gives explicit orders, which the
program verifies. A bit index computes strict inclusions by intersecting
the lists of elements containing each required vertex in each coordinate.
The function `classify` removes vertices outside the 2-core after
computing the chromatic number and handling the elementary cases.
The lower-level `order_test` works directly on the supplied graph.

| Graph | All four-label maps | Live minimal ordered covers | Elements to order |
|---|---:|---:|---:|
| $K_5$ | 1,024 | 4 | 8 |
| Complement of $C_9$ | 262,144 | 76 | 152 |
| Mycielskian of $K_4$ | 262,144 | 16 | 32 |
| Line graph of $K_5$ | 1,048,576 | 244 | 488 |
| $KG(7,2)$ | 4,398,046,511,104 | 2,524 | 5,048 |
| Complete five-partite graph with five vertices per part | 1,125,899,906,842,624 | 4 | 8 |

For each of the 52 nonempty graphs up to isomorphism on at most five
vertices and each $q=1,2,3$, the tests compare the prefix method, direct
closed-set enumeration and brute-force labelings. They check inclusion
indexing and the resulting decision. For these low thresholds the answer
must agree with $\chi(G)>q$ by El-Zahar and Sauer and the elementary
lower cases. The listed larger examples pass at $q=4$. For the deletion
theorem, an independent set-cover computation checks the chromatic
condition for all 1,234 deletion graphs up to isomorphism with five
through seven ground vertices. Exactly 40 retain chromatic number $m-2$.

For the two incompatible graphs in [the previous notes](NOTES.md#8-concrete-counterexamples-and-verification),
the program closes and minimizes just the maps in the known witnesses.
The resulting subfamilies of 104 and 182 distinct live covers already
defeat (2), respectively at $q=4$ and $q=5$. No enumeration of all
covers of the 875- or 1,266-vertex examples is asserted.

The proofs here give structural characterizations, with no claim of
historical priority. The exponential adjunction in the previous notes
remains a useful classical benchmark. In particular, a graph of
inconsistent pairs can be formed from the minimal covers, so the order
criterion compresses the same obstruction. It need not make every
large input computationally tractable.
