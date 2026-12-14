# How to compute the next experiment in polynomial time

[Foundations](README.md) · [The count experiment](cascades.md) · [Decoder](count_decoder.py) · [Checks](check_efficient_counts.py)

The [linear query bound](cascades.md#fc47--linear-query-complexity-with-feedback)
searched through complete descriptions of the possible machines.
If choosing the next test takes more work than the computation
under study, that can seriously limit the meaning of the bound.

## FC51 · Linear queries with efficient decoding

**Theorem.** In the critical observer model on $n\ge8$ names,
a deterministic polynomial-time algorithm recovers the update
rule up to global reversal in $O(n)$ adaptive count queries,
each deleting at most $n-4$ names. This matches the information
lower bound. Fixing the queries in advance still costs
[$\Theta(n^4)$](cascades.md#fc48--the-cost-of-fixing-all-queries-in-advance).

The main step is to compute a partition on which many simultaneous
readings can safely be added. The counts themselves certify which
parts of the partition succeeded. A general result below gives
the algorithm.

**Reduction.** Recall the [circle description](cascades.md#the-rule-and-the-circle).
Each name occurs twice, as observer and as gap. An edge joins
each pair of adjacent positions. For a deletion set $D$ the
instrument reports $\rho(X\setminus D)$, the number of different
surviving opinions. Compute

$$
             H(D)=\rho(X\setminus D)+2|D|-n .
$$

This is the size of a maximum matching among the marked positions
in the circle. Indeed a run of $j$ marked positions contributes
$\lfloor j/2\rfloor$, by the odd-run formula of FC44. The two
positions of one name are never adjacent, and the neighbors of
any position have different names. There are exactly four edge
ends at each name.

Apply FC53 below with degree bound four. This gives all undirected
adjacencies with multiplicity. The [local triple and path tests](cascades.md#can-we-decode-efficiently)
then orient the single edges up to simultaneous reversal in
polynomial time and $O(n)$ further queries. In brief, examine
the constant-size neighborhood of each name to group its incoming
and outgoing edges up to exchange, propagate within the single
edges, then synchronize the choices across chains of reciprocal
pairs. With permission to suppress one extra observer while
retaining its column, one additional test resolves any ambiguity.

## FC53 · Recovering a graph from matching sizes on groups

Consider a finite simple graph on hidden vertices partitioned
into $n$ named groups. One query chooses any set of names and
returns the **maximum matching size** $H$ on all their vertices.
Assume the following.

* Edges join different groups.
* Each hidden vertex has at most one neighbor in any given group.
* The total number of edge ends at each name is known and at most
  a fixed $d\ge1$.

The target is the number $w_{ab}$ of edges between each two
names. These edges themselves form a matching. The internal
assignment of the edges to vertices is outside the target.

**Theorem.** These multiplicities can be learned deterministically
in polynomial time with $O_d(n)$ adaptive queries. For $n\ge8$
queries of size at most $n-4$ suffice. The algorithm only uses
the group degrees and the counts supplied by the oracle.

The source of difficulty is that $H$ can undercount edges.
For example, two edges meeting at a hidden vertex count only
once when queried together. We first find many names where
this loss cannot occur on their side of any of a specified
collection of cuts.

### 1. A small list of partitions

On $m$ unresolved names, construct $O_d(\log(m+1))$ colorings,
each with $L=8d^2$ colors, in which any two distinct names have
the same color on at most a fraction $\delta=1/(4d^2)$ of the
list. This code also supplies the tests in step 3.

Here is a deterministic construction for $m\ge2$. Start with
weight one on each pair. In each coloring double the weight of
every pair receiving the same color. A fresh coloring can increase
total weight by a factor at most $1+1/L$. Color names in order,
choosing a color with least total weight to earlier names of that
color. Each such cost is at most the average over colors. Thus
after $t$ rounds any pair has coincided at most

$$
           2\log_2 m+t\log_2(1+1/L)
$$

times, by bounding its weight by the total. Take
$t=4L\lceil\log_2 m\rceil$ and use $\log_2 e<1.5$.
One may stop earlier when the pairwise bound already holds.
All weights have polynomial bit length. A singleton needs
just one coloring.

### 2. A certificate that many names can be used in parallel

Maintain the set $U$ of $m$ unresolved names. We already know
the weights of every edge incident to a resolved name. Subtract
these to get the residual degrees $d_a$ inside $U$ and the
residual edge count $E=\sum_a d_a/2$. Ignore resolved names in
all queries during this stage.

Greedily partition $U$ into at most $d+1$ independent color
classes. A proposed class is independent exactly when its score
is zero. Split classes into pieces of size at most $\lfloor n/4\rfloor$
to respect the query cap, testing additions separately against
each piece if needed. This is a constant number of pieces and
costs $O_d(m)$ queries.

Refine this partition by each coloring in step 1 separately.
For each resulting partition $\mathcal P$ measure

$$
             W(\mathcal P)=\sum_{\{A,B\}\subseteq\mathcal P}H(A\cup B)
$$

over unordered pairs of different classes. Each candidate has
a bounded number of classes. Keep a partition of largest score.

**Why it scores well.** Every edge between names $a,b$ contributes
one whenever neither endpoint has another neighboring **name**
of the opposite color in the refined partition. Then the pair
of names is isolated in its two classes and all its parallel edges
fit in a matching together. There are at most $2(d-1)$ possible
color coincidences to avoid. Consequently

$$
          E-W(\mathcal P)\le 2(d-1)\delta E
$$

for the best partition, by averaging. The algorithm can find
it without learning the neighborhoods.

For every name $a$ in class $A$, measure

$$
             s_a=\sum_{B\ne A} H(\{a\}\cup B)
$$

over the other classes. Each summand counts the hidden vertices
of $a$ having a neighbor in $B$. Indeed those vertices can all be
matched at once since no vertex in $B$ has two neighbors in group
$a$. In particular $s_a\le d_a$, with equality precisely when
**each hidden vertex of $a$ has at most one neighbor per class**.
Call these names good. Any matching across $A,B$ uses at most
the measured number of vertices on each side. Thus

$$
      \sum_a(d_a-s_a)\le 2(E-W)\le
             4(d-1)\delta E \le (d-1)m/(2d).
$$

At least half of the names are good. The other names can wait.

### 3. Reading many tests from one sum

Fix a source class $A$, let $G$ be its good names, and take
another class $B$. For every $S\subseteq G$ and $Y\subseteq B$,

$$
               H(S\cup Y)=\sum_{b\in Y} H(S\cup\{b\}).
$$

Separate optimal matchings for the summands can be united.
No hidden vertex on the source side can serve two of the
summands, by the certificate in step 2. There are no edges
internal to either side. The reverse inequality follows by
splitting a matching.

Use as $S$ the intersections of $G$ with the color classes of
each coloring in step 1, one class at a time. For fixed $S$,
the sum queries of step 4 recover the entire vector of values
$H(S\cup\{b\})$ for $b\in B$. A zero excludes all names in $S$
as possible neighbors of $b$. Every nonneighbor $a\in G$ of $b$
is excluded somewhere, since at most $d$ true neighbors can
coincide with its color on a fraction at most $d\delta<1$ of
the list. A true neighbor is never excluded.

Finally ask the pair score for each surviving candidate edge
to get its exact weight. There are at most $dm$ such pairs.
Repeat over the bounded number of class pairs, then remove all
good names from $U$. This recovers *every* edge touching a
removed name, including edges to names still unresolved.

### 4. Decoding bounded integers with subset sums

Here we give the coin-weighing step explicitly. For $b$ hidden
entries in $\{0,\ldots,d\}$, their exact values can be recovered
in polynomial time from $O_d(b/\log_2(b+1))$ subset sums.
This is the classical detecting-matrix problem, see the
[literature comparison](../LITERATURE.md#experiments-and-computational-parts).

Use $2^r$ queries indexed by the Boolean cube on $r$ coordinates.
Assign each unknown entry to a distinct slot $(J,j)$, where $J$
is a nonempty set of coordinates and $j\ge0$ satisfies

$$
                      (d+1)^j\le 2^{|J|-1}.
$$

For this slot choose $(d+1)^j$ patterns on $J$ whose number
of zero bits is even. Include the entry in exactly the queries
matching one of its patterns. The resulting Boolean indicator,
viewed as a multilinear real polynomial, uses only variables in
$J$. Its coefficient on the product of **all** those variables
is $(d+1)^j$, by inclusion-exclusion.

Read the polynomial of the query sums on the cube by finite
differences. Process $J$ in decreasing size. After subtracting
entries already decoded on strict supersets, the coefficient
on $J$ is the integer with the assigned entries as its base
$d+1$ digits. Read off the digits and subtract their known
contributions. No two slots compete for the same digit.

There are $\Theta_d(r2^r)$ slots by summing over $J$. Choose
the least $r$ with enough slots. This gives the asserted number
of queries. All the displayed operations can be carried out on
explicit lists of polynomial size, using integers of polynomial
bit length.

### Total cost

There are $O_d(\log(m+1))$ choices of $S$ per class pair.
Even allowing a vector of length $m$ for each, step 4 therefore
takes $O_d(m)$ queries per pair. All the remaining work also
uses $O_d(m)$ queries in this stage. Each stage removes at least
half the names, so the total is $O_d(n)$. No random choice or
exhaustive search over hidden graphs is used. Constants can be
large. Direct singleton measurements are cheaper on small lists.

## What remains when the degrees are hidden?

**[FC57 and FC60 solve this problem](hidden-degrees.md).** We can
find the sources losing contributions without measuring their
degrees. The resulting algorithm works for a broader class of
subadditive measurements including matrix rank.

In the observer model every degree is four by the defining rule.
In the more general experiment FC53 used the residual degree
to certify $s_a=d_a$. The new argument splits both sides of a
measurement and looks for the contributions that reappear.
