# Finding registers without naming the switches

[Theory and scope](README.md) · [Labelled controls](parts.md) · [Finite checks](check_deadlines.py)

**Follow-up.** [The full ambiguity test](shears.md) characterizes
the nonabelian case too. Which central periods can be used depends
on the stabilizer of a reference state in each register.
[Learning the registers](noisy-registers.md) gives a quantitative
tolerance for table errors and two decoders from allowed examples.

Suppose we are given a complete table of which transformations
a machine can perform by each deadline. The transformations act on
distinguishable states. Nobody tells us what a single button does,
or even how many buttons there are. A transformation in the table
could operate several registers simultaneously.

Can we tell which registers can be operated independently?

## The experiment

Let $X$ be a finite set of states. We are given nested sets $C_t$
of permutations of $X$ achievable in at most $t$ ticks, with idle
available, $C_0=\{1\}$ and $C_s C_t\subseteq C_{s+t}$. Suppose
$C_1$ generates the whole group $G$ of available moves, and $G$
acts transitively. Thus any state can be sent to any other, and
eventually $C_t=G$. The tables can allow operations taking several
ticks whose intermediate states are inaccessible at this interface.
We need not assume $C_t=C_1^t$.

An **independent split** is a Cartesian description of $X$ such
that at every deadline

* each move acts coordinate by coordinate, each output depending only
  on the corresponding input, and
* any combination of coordinate actions available by then can be
  executed together by that same deadline.

A register has at least two states. Identify descriptions differing
by the order of registers or by renaming the values of an individual
register. We want the finest splits on the **actual state set**.
Two descriptions may have the same numbers and sizes of registers
but group the states differently.

A quick test for the second requirement is to mix two available
moves, taking the first one's action on a proposed register and the
second one's action everywhere else. Every such mixture must appear
in the same table. Failure witnesses competition for some common
resource. For example, being able to flip either of two bits per
tick fails this test, even though the two flips commute.

## A symmetry that obstructs identification

Compute the following subgroup of the center of $G$.

$$
 K=\{z\in Z(G): z C_t=C_t\text{ for every }t\ge1\}.
$$

A move in $K$ can be added to **any** positive-time operation
without changing feasibility. We call it a common period. All the
data for this test are observable at the stipulated interface.

**Theorem.** If $K=\{1\}$ there is a unique finest independent split.
More precisely any two splits admit a common refinement. For bit
translations on at least two bits, the converse holds too.

The converse can fail on other groups. Allow every symmetry of a
square on its four vertices in one tick. The half-turn is a nontrivial
central period. Yet no split into two binary registers can realize
eight distinct coordinatewise actions, since there are at most four
pairs of binary permutations. The finest split is uniquely unsplit.

The one-tick generation condition matters. If the first tick permits
only idle, and the second permits every translation of two bits,
$K$ is trivial. Every basis still gives an independent split.

### Turning a state split into projections on moves

Fix a reference state and let $H$ be its stabilizer in $G$.
A split gives a direct product $G=\prod_i A_i$, where $A_i$ acts
on register $i$ alone. Indeed every group element eventually becomes
available, so the mixing test lets us retain any subset of its
coordinate actions. Write $P_i$ for the endomorphism keeping just
factor $i$. The projections preserve $H$ and each $C_t$.
Each $C_t$ is exactly the product of $C_t\cap A_i$.

Conversely, a direct product of subgroups with that product property
for $H$ and each $C_t$ yields a state split. The states are the cosets
$G/H$, by transitivity. Send $gH$ to the tuple of cosets
$P_i(g)(H\cap A_i)$ in the separate factors. This is well defined,
bijective, and intertwines the actions. The subgroup data therefore
recover the state coordinates up to the allowed renamings. A
nontrivial factor cannot act trivially because $G$ consists of
permutations of these states.

### Why different projections must commute

Let a second split have projections $Q_j$ and factors $B_j$.
Fix $i\ne k$ and take $b\in C_1\cap A_k$. We claim

$$
                            P_i Q_j(b)\in K.
$$

First, $Q_j(b)$ commutes with $A_i$. It commutes with $Q_j(A_i)$
because $b$ commutes with $A_i$, and with the other $B$ factors by
the direct product. Its $P_i$ projection is consequently central
in $A_i$ and hence in $G$.

Next, fix any positive $t$ and $a\in C_t\cap A_i$. Both $a$ and
$ab$ are available by $t$, by the first split and nesting. Apply
the second split's mixing test, taking just the $j$th component
from $ab$ and everything else from $a$. We obtain $aQ_j(b)$.
Project this back onto $A_i$. We have shown that

$$
               a P_i Q_j(b)\in C_t\cap A_i
               \quad\text{for every } a\in C_t\cap A_i .
$$

Right multiplication is injective on this finite set, so it
permutes the set. Using the product property of $C_t$ gives the
claim. Thus any interference between candidate decompositions
produces a symmetry of the deadline tables.

When $K$ is trivial, every such off-diagonal projection vanishes.
The sets $C_1\cap A_k=P_k(C_1)$ generate $A_k$. Hence each $Q_j$
preserves every $A_k$, so $Q_j P_i=P_i Q_j$ on $G$.

### Recovering the registers

The intersections $A_i\cap B_j$ give the desired common refinement.
Indeed, the commuting projections $P_i Q_j$ expand every move
uniquely into these components. For any $g\in C_t$, its components
lie in $C_t$. Arbitrary choices from $C_t\cap A_i\cap B_j$ can be
combined first across $j$ by the second split and then across $i$
by the first. The stabilizer also splits because the projections
preserve it. The coset construction now supplies the common state
coordinates. Discard trivial intersections and iterate over the
finitely many possible splits. This is an effective reconstruction
by search, with no efficiency claim. One need inspect deadlines
only through $|G|-1$ for a nontrivial group. A shortest word in
$C_1$ for any move cannot repeat a partial product.

## How many equally fine descriptions are there?

Suppose $G$ is an elementary abelian group of order $2^n$. This is
checkable without a preferred basis. Its transitive faithful action
is regular, since an element fixing the reference state commutes
with all moves and therefore fixes every state. Choose a reference
point and identify $X$ with the vector space $G$ over $\mathbb F_2$.
All splits in our definition come from direct sums of subspaces
by the preceding argument, even if one initially allows nonlinear
coordinate changes.

Let $k=\dim K$. The number of distinct splits that admit **no
further refinement** is

$$
          2^{k(n-k)}\frac{\prod_{j=0}^{k-1}(2^k-2^j)}{k!}.
$$

In particular for $n\ge2$ it is one precisely when $k=0$.

**Proof.** Each positive-time table is a union of full $K$-cosets.
The quotient tables on $G/K$ have no common nonzero period, since
any such period lifts to one of the original tables. They have a
unique finest split. The trivial quotient has the empty split.

In any independent split $K$ decomposes as the sum of its
intersections with the factors. This follows by taking the
translation periods of a Cartesian product one coordinate at a
time. Inside a factor any period subspace splits off along **any**
complement, because all its cosets in each positive-time table
are full. The zero-time table splits automatically. Therefore
in a fully refined split all of $K$ appears as one-dimensional
axes. The remaining factors span a complement to $K$ and give
exactly the finest split of the quotient. Conversely any such
complement carries that unique split, and any basis of $K$ gives
the axes. There are $2^{k(n-k)}$ complements, the graphs of linear
maps from one fixed complement into $K$. The remaining factor in
the formula counts unordered bases of $K$. These choices are
recoverable from each split, so none are counted twice.

### A prediction on the same four bits

Start with all translations of four bits. If all are possible in
one tick, the tables single out **840** equally fine decompositions
into four independent bits. Each one is a genuinely different
grouping of the same 16 states. If only one physical flip is
possible per tick, the unique finest split is a **single register**.
The mixing test fails for a split with two active factors, since
the sum of two distinct one-bit moves is unavailable.

Now allow up to one flip from each of two disjoint pairs per tick.
The one-tick table is a product of two sets of size three, each
with no period. The theorem recovers the two pairs as unique
independent registers. They cannot split further, by the same
mixing test. The eventual actions, states and observations agree
in all three experiments. Merely knowing which operations will
eventually be possible cannot distinguish them.

This differs from [the four named switches](parts.md), which asks
whether *each named button* can operate on a single register and
does not require simultaneous execution. Here we can reconstruct
an exact split even after the labels have been erased, provided
the deadline tables break the relevant symmetries.

### Scope and comparison

The usual [Krull–Remak–Schmidt theorem](https://www.ams.org/ert/2010-14-21/S1088-4165-2010-00380-5/S1088-4165-2010-00380-5.pdf#page=39)
concerns abstract group factors up to isomorphism and central changes.
We also require a specific action on the states and simultaneous
factorization of all deadline sets. In the binary one-tick case,
$C_1$ is the closed neighborhood of zero in its undirected Cayley
graph. Absence of one-tick periods is exactly distinctness of
closed neighborhoods. Compare [Hellmuth et al., Theorem 2.3](https://link.springer.com/content/pdf/10.1007/s11786-009-0073-y.pdf#page=4)
on unique coordinates of thin strong product graphs. Our question
keeps whole transformations and their simultaneous availability,
including on nonregular actions. The relation to existing product
decomposition results warrants further review.

[Finite checks](check_deadlines.py) enumerate small translation
tables and decompositions, and test the claim on nonabelian
permutation actions. The model presupposes observable state
transformations and exact parallel availability. An unknown
shared controller or an inaccessible intermediate state could
invalidate conclusions drawn from an incomplete table.
