# What can a table of counts tell us about a computation?

[Foundations](README.md) · [Other restricted tests](coalitions.md) · [Finite checks](check_cascades.py)

Suppose every observer is also something observed. Removing a
name therefore deletes a row and a column together. After any
such intervention a counter tells us how many distinct opinions
remain. Can we use it to predict who will disappear next?

The companion manuscript *The Last Difference* (`alien`, pages
2–4) gives the circle representation, a way to exchange rows and
columns preserving every count, and examples of very different
futures. We recall those arguments and ask the converse.

**The counts miss at most one bit of the dynamics.** They always
determine the rule up to the exchange. One test that can omit a
row on its own resolves the last bit. There is a catch. For a
guarantee over systems of size $n\ge8$, some count queries must
be allowed to remove **all but four** names. We also price an
alternative experiment where each test can suppress extra rows.

The bigger surprise is the cost of learning everything these
counts can reveal. For the same family of tests, the same allowed
deletion sizes and the same goal of recovering the rule up to
exchange, we get the following bounds.

| Choice of tests | Worst-case count queries | Computation |
|---|---:|---|
| All fixed before any answers | $\Theta(n^4)$ | Polynomial time suffices |
| Later tests may depend on answers | $\Theta(n)$ | [Polynomial time also suffices](efficient-counts.md) |

A hard pair disagrees on just **four of the $2^n$ tests**.
Earlier answers can still guide the choice of a distinguishing
test without identifying which rule is present. This is also what gives
[feedback its value in a search](feedback-search.md).

## The rule and the circle

There are $n\ge3$ names. Each observer $a$ divides the names into
two unlabelled bins, described by a binary row $b_a$ up to
complement. On live set $S$ observer $a\in S$ is identified by
which pairs in $S$ it puts together. Write $\rho(S)$ for the
number of distinct such observers. Delete **all** members of each
repeated class simultaneously, then repeat with the survivors.

Initially all observers are distinct. Assume **criticality**,
meaning the external deletion of any one name $k$ makes at least
two other observers agree. We want the next-set function for
**every** starting set. This determines the entire dynamics.

For each $k$ choose two witnesses $u,v$. The original row classes
in the binary vector space modulo the all-ones vector satisfy
$[b_u]+[b_v]=[e_k]$. On the $n$ observers draw edge $uv$ with
label $k$. Some cycle exists. Its edge vectors sum to zero, which
requires every label since no proper nonempty set of coordinate
vectors sums to a constant. Thus we have a single simple cycle
through all names. The difference of two row classes is given
by the labels on either arc between them. This proves uniqueness
of the witness pair. Conversely any cycle with every label used
once and no label on an edge incident to its namesake works.
Flip the named bit across each edge. Returning with the row
complemented is allowed.

Write the cycle as a circular word alternating **observer** and
**gap**, each name appearing once in each role. Two live observers
agree if one connecting arc contains no live gap. Thus classes
are the runs of observers after removing both occurrences of every
absent name. Interchanging the roles preserves $\rho(S)$ since
the numbers of observer and gap runs coincide. Call this the dual.

Draw arrows from each gap name to the two observers it touches.
This directed graph gives all future updates by the circle rule.
It can itself be read off from those updates, since a single
deletion of $k$ loses precisely its two targets on the next round.
The dual reverses all arrows. A common change of the initial row
can alter the comparisons themselves and is irrelevant to this
reconstruction.

## FC44 · Every ambiguity in the counts is a global reversal

**Theorem.** Two critical systems on the same labels have equal
counts for every $S$ exactly when their arrow graphs coincide or
are reversals of one another.

**Measuring runs.** Write $D=X\setminus S$ for the external
deletions with $S\ne\varnothing$. Mark both occurrences of every
member of $D$ in the original alternating word. The number of
odd-length marked runs is

$$
                     o(D)=2(|S|-\rho(S)).
$$

An odd number of removed symbols makes equal roles adjacent in
the shortened word. There are $2|S|$ adjacencies there, of which
$2\rho(S)$ change role.

A pair $D=\{i,j\}$ thus gives the number $2-o(D)/2$ of arrows
between the two names. Indeed each arrow is an adjacency on the
four marked positions, and two arrows make two disjoint pairs.
All reciprocal pairs are already oriented. Call the other
occupied pairs **single edges**.

### First recover the direction within each connected set of single edges

Compare two solutions. Color each single edge by whether its
direction changed or stayed the same. At every vertex the changed
edges have equal in- and out-degrees in the first solution, as do
the unchanged ones. A vertex $x$ seeing both colors must therefore
have four distinct neighbors, two of each color, one incoming
and one outgoing of each color.

Take two such neighbors $y,z$ of opposite colors at $x$. On
$D=\{x,y,z\}$ the two incidences at $x$ are on the same occurrence
in one solution and on different occurrences in the other.
The following list counts all six marked positions by run length.
Here $n\ge5$ because $x$ has four neighbors.

| Arrows between $y,z$ | Same occurrence at $x$ | Different occurrences at $x$ |
|---|---|---|
| None | $3,1,1,1$ | $2,2,1,1$ |
| Reciprocal | $5,1$ | $4,2$ |

In the second row the reciprocal pair matches the two copies of
$y$ with the two copies of $z$ in opposite roles. If both attach
to one copy of $x$, the two matching edges extend the path at
both ends. Otherwise one matching edge joins the two paths.
In either row the odd counts differ. Therefore $yz$ is single.

A triangle of single edges gives runs $2,2,2$ for a directed cycle
and $4,1,1$ for a transitive triangle. Equality of counts forces
the same type in both solutions. Two edges of this triangle have
one color and the third has the other. At the common end of the
two equally colored edges both must enter or both must leave.
Otherwise those edges give a directed path, and reversing the
third edge changes the triangle type. Reversing two edges has
the same effect on type as reversing their complement.

There are four opposite-color choices for $y,z$. Each must have
one of $y,z$ as that common end. A neighbor can serve only once,
since its edge to $x$ can share its direction there with only one
other edge. Thus all four neighbors must serve once. Each then has
a same-color pair both entering or both leaving, so by balance
all its edges have that color. But a single edge between neighbors
of opposite colors cannot have both colors. This contradiction
excludes every mixed vertex.

### Then compare the directions across reciprocal paths

If both colors still occur, take a shortest path of reciprocal
pairs between vertices $x,y$ belonging to opposite colors. Such
a path exists by connectivity, following a route between single
edges and taking a change of color. Its internal vertices have
no single edges. Each endpoint has two single neighbors and
one reciprocal neighbor. Pick single neighbors $a$ of $x$ and
$b$ of $y$ with no edge between $a,b$. The two single components
are disjoint and each candidate has at most one reciprocal neighbor,
so such a choice exists.

Mark the path and $a,b$. The path alone consists of two parallel
strings in the alternating word, one per occurrence of its first
name. A reciprocal pair connects opposite roles across each step.
The two single edges extend these strings either at opposite ends
of the **same** string or on **different** strings. The unused
copies of $a,b$ are isolated, and no other adjacencies are possible.
The unchosen neighbors ensure at least two unmarked names.

If the path has $p$ names, the run sizes are therefore either
$p+2,p,1,1$ or $p+1,p+1,1,1$. Reversing exactly one terminal edge
switches the two cases, changing the odd count by two. Thus all
single edges have one color globally. This proves the converse.
The argument also covers the case of no single edges, when the
system is its own dual.

**One bit can control extinction.** In the nine-name example
from *The Last Difference*, take observers in order $0,\ldots,8$
and gaps immediately after them in order $3,4,5,0,7,2,8,6,1$.
After removing 0 the successive losses are $(3,4),(1,2),(5,6),(7,8)$.
The dual loses only $(1,3)$ and stops. All 512 counts agree.
To choose the correct graph when the two differ, remove one
name $k$ whose targets differ and suppress one additional observer
belonging to exactly one target pair, keeping its column. Just
one of the two worlds still has a duplicate. This is a single
binary test after the count table is given.

## FC45 · The sharp size of a simultaneous intervention

**Theorem.** For $n\ge8$ the least deletion cap guaranteeing
recovery up to duality is $n-4$. At most $O(n^2)$ count queries
suffice if computation is free.

For the upper bound only the reciprocal path step needs attention.
Write $p$ for the number of names on the shortest path including
its ends. We need $p+2\le n-4$. If the ends are adjacent this
holds. Otherwise remove the $p-2$ internal names from consideration.
At least eight names remain. Indeed the two single components
each have size at least three by balance. For any component of
size three, its single edges form a triangle. Both vertices
other than the terminal need reciprocal neighbors. These neighbors
cannot be in the same triangle, among the path's internal vertices
whose incidences are full, or in the opposite component by
shortest choice. Each extra vertex can serve at most two requests.
Thus every triangle among the two components requires at least one
extra vertex in total, proving the claim.

Query all pairs and the triples centered on a vertex with two
neighbors. There are at most six such triples per vertex after
the pair data. From each endpoint of a reciprocal path with two
single neighbors, follow that path until the next such endpoint.
There are at most linearly many paths, and at most four choices
of terminal neighbors per path. Query these sets within the cap.
Any two solutions to this list pass the whole proof of FC44.
Even exhaustive reconstruction now works. We have only bounded
the number of queries.

**Sharpness.** Write $n=8+r$. Use disjoint four-name blocks

$$
        A=(0,2,1,3,2,1,3,0),\qquad B=A+4
$$

where addition is entrywise. Let $Z$ list the $r$ remaining names
once each, and use a bar for reversal of a word. Compare

$$
             A\,Z\,B\,\overline Z
        \qquad\text{and}\qquad
             \overline A\,Z\,B\,\overline Z .
$$

Both are legal. Each name appears in opposite roles and identical
names never touch. Reversing the even block $A$ interchanges roles
inside it. Single arrows inside $A$ reverse and those inside $B$
do not. Hence these graphs are neither identical nor dual.

If any name of $Z$ survives, its two occurrences separate $A$ from
$B$. Reversing the entire interval between these two occurrences
through $A$ merely reverses $A$ since the surrounding pieces of
$Z$ mirror one another. This preserves all marked run lengths.
If 0 survives it likewise separates the interior of $A$. If 4
survives use the same argument on $B$ and reverse the entire circle,
which preserves runs. Finally a change is impossible unless an
interior name in **each** block is marked, by the same reversal
symmetry. A distinguishing test therefore needs all $r$ intervening
names, both terminals and at least two more names. That is $n-4$.
The reciprocal path test attains it.

## FC46 · What if the experiment separates observers from objects?

Suppose the only available query deletes one name $k$ in both
roles and suppresses at most $s$ further rows while retaining
their columns, $1\le s\le n-1$. It returns the distinct count
before automatic deletions. We are given no simultaneous count
table here.

**Theorem.** The worst-case number of adaptive queries for
deterministic exact recovery of the update rule is

$$
            \Theta(n^2/s+n\log n).
$$

Each test of a set of rows tells us whether that set hits at
least one of the two targets of $k$. Only this pair can have
coalesced. Find one target by testing batches of size at most $s$
and bisecting a positive batch. Exclude that target from all
further pools and repeat for the other. Across $n$ names this
costs at most $2n(\lceil(n-1)/s\rceil+\lceil\log_2 s\rceil)$.

For a lower bound count possible rules. There are $(n-1)!/2$
unoriented cycles and at least $(n-2)!/2$ legal gap assignments
per cycle for $n\ge4$. Fill gaps in order down to four remaining.
With $j$ left there are at least $j-2$ choices. The last four
have a matching since each gap and each unused label has at least
two allowed partners. Any three gaps see all four labels. The
arrows recover both choices, and the update rule recovers the
arrows. Thus binary replies cost at least $2n\log_2 n-O(n)$
tests. With unrestricted pools the leading coefficient is sharp.

For singletons, never repeat a test. A path through the decision
tree has at most $2n$ positive replies. At depth at most $T$ this
permits at most $\sum_{i=0}^{2n}\binom Ti$ leaves, by padding
stopped paths with zeros. For large $n$ the preceding bound gives
$T\ge 2n$. The sum is at most $(eT/(2n))^{2n}$, by weighting the
binomial expansion by $(2n/T)^i$. Comparing to the factorial
count forces $T=\Omega(n^2)$. Simulate any size-$s$ pool with
at most $s$ singleton queries to get the other lower bound.

## FC47 · Linear query complexity with feedback

**Theorem.** For $n\ge8$, $\Theta(n)$ simultaneous counts suffice
and are necessary for deterministic exact recovery up to duality.
This holds even with the optimal deletion cap $n-4$. The decoder
in the proof may take exponential or greater time.

The lower bound follows from FC46's count of possible rules,
dividing by at most two for duality. Each count has at most $n+1$
values. To see why the upper bound is possible, write

$$
                  H(D)=\rho(X\setminus D)+2|D|-n .
$$

This is $|D|-o(D)/2$, the sum of the floors of half the marked
run lengths. In particular it is the maximum number of disjoint
adjacencies on the marked occurrences. It adds across sets of
names with no edges between them. On a singleton it vanishes.
On a pair it is precisely the edge multiplicity. On larger sets
it need not count edges. The next argument needs only these
local facts.

### A general reconstruction lemma

Consider a known finite family of at most $\exp(O(n\log n))$
integer score functions on subsets of $n$ names. Each comes with
a loopless undirected graph with positive integer edge weights,
bounded maximum number of neighbors and **known** weighted degree
at each name, common to the family. Scores are zero on the empty
set and singletons, give the weight on pairs (zero off the graph),
and add across disjoint sets with no cross edge. Then $O(n)$
adaptive score queries determine the weighted graph. Queries may
be limited to sets of size at most $n-4$.

**Approximation.** Take two candidates differing on $m$ pairs,
including differences of multiplicity. In the union graph one can
pick $\Omega(m)$ differing pairs whose closed neighborhoods are
mutually disjoint. After picking a pair discard all pairs with
an endpoint within distance two of either endpoint. Bounded degree
makes this a constant cost per pick.

Include each name independently with probability $1/2$. First
expose all choices except the chosen endpoints. Each pair has
a constant probability of having all its external neighbors
absent. These events are independent. Except with probability
$O(1/m)$, at least a constant fraction succeed, by the variance
bound. Now expose the unsuccessful pairs. Each successful pair
contributes independently to the score difference, giving a
nonzero coefficient times a Bernoulli variable of parameter $1/4$.
All other contributions are fixed.

The largest atom of this sum is $O(1/\sqrt m)$. Keep a
constant fraction of coefficients of the same sign, conditioning
on the rest. Subsets yielding any one sum form an antichain,
since nested distinct subsets have different sums. A random
permutation's chain of prefixes meets that antichain at most
once. Thus the sum over sizes of the fractions occupied in each
layer is at most one. Weight by the binomial layer probabilities
to bound the atom by the largest binomial probability, which is
$O(1/\sqrt m)$ by Stirling's formula.

Consequently when $m\ge\sqrt n$, a random query gives equal scores
with probability at most $O(n^{-1/4})$. Conditioning on the size
cap changes the bound by at most a constant for large $n$.
A union bound over all pairs of candidates gives a fixed list
of $Cn$ allowed queries separating all such pairs, for a large
enough constant $C$. Exhaustive search finds a list and a candidate
consistent with its answers. The candidate has fewer than $\sqrt n$
wrong pair weights.

**Repair.** Query every edge of the candidate, at linear cost.
Collect the endpoints of discrepancies. Any true edge missing
from the candidate must have **both** ends in this set. Otherwise
the candidate edges at a missed endpoint already account for its
whole known weighted degree. Fewer than $2\sqrt n$ names are
suspect, so reading all their pairs is also linear. This proves
the lemma. Small $n\ge8$ can use all pairs directly.

**Application.** There are at most $(n!)^2$ labelled circles.
The undirected graph has weighted degree four everywhere. Apply
the lemma to $H$, then use the linear number of local triple and
reciprocal path queries in FC45. This even gives a bounded number
of rounds. The extra row test of FC44 can then identify the
actual dynamics when needed.

## FC48 · The cost of fixing all queries in advance

For recovery up to duality, $\Omega(n^4)$ nonadaptive queries
are necessary **even without a deletion cap**. There is a
matching nonadaptive $O(n^4)$ upper bound respecting the sharp cap $n-4$.

**Lower bounds.** Uniformly relabel the two-block example of FC45.
Any distinguishing live set lies among the six interior names.
At most two names survive per block by the proof of FC45.
At least two must survive per block as well. With just one,
the two occurrences of that name have opposite roles. Reversing
the block swaps the roles and reverses the order, preserving the
shortened role sequence exactly. Apply global reversal for the
other block. Thus **only four-name live sets** can distinguish
the pair. In each block only the pairs in positions corresponding
to $\{1,2\}$ and $\{1,3\}$ work. Writing the two roles as 0 and
1, these give $1001$ and $0110$ up to exchanging roles. Reversing
the block and swapping roles interchanges these patterns, while
the pattern $1100$ of $\{2,3\}$ stays fixed. With a sensitive pair
in both blocks, both junctions change from equal to unequal roles
or vice versa, changing the number of observer runs by one.
Hence just four of the $2^n$ tests work. Each fixed test succeeds on a random relabeling with
probability at most $4/\binom n4$. Summing over a separating list
gives the lower bound. The same argument works for random lists required
to succeed with probability at least $2/3$ on every input, since
a list missing the difference cannot be right on both inputs
with the same random choices.

**Upper bound.** Fix an arbitrary numerical circular order of
the labels, independent of the unknown word. Ask the following.

* All pair and triple deletions.
* All tests leaving four names live.
* All tests leaving five names live with at least two of them
  at distance at most six in the numerical order.

This costs $O(n^4)$ since one close pair has only $O(n)$ choices.
As in FC44 the only remaining possible disagreement is across
a shortest reciprocal path. Take its endpoints $x,y$ and terminal
neighbors $a,b$ as there. Mark the two path strings with their
attachments to $a,b$. Consider the four positions immediately
outside these strings, two on each side. At the $x$ end these
are the unused single neighbor of $x$ and the next name beyond
the attached occurrence of $a$. Likewise at $y$.

These boundary names are the same in **both** solutions. All
single arrows at $a$ have the same reversal status, so the other
incidence paired with the edge to $x$ stays the same as a name,
even when that incidence belongs to a reciprocal pair. The same
holds at $b$. No boundary name belongs to the path or to $\{a,b\}$
by the choice of terminal neighbors. Call the set of boundary
names $F$.

**Four distinct names.** At one end the two boundary positions
have the **same role**. They are respectively one and two steps
from the two opposite occurrences of that terminal. The two ends
have matching roles in one solution and opposite roles in the
other, because exactly one terminal edge reverses and the path
length is fixed.

Look at the shortened word on $F\cup\{x\}$. Each copy of $x$ is
between its string's two boundary symbols. In the opposite case,
deleting both copies of $x$ leaves the number of role changes
unchanged. No further restriction can increase that number.
Consequently **no** four-name subset of these five can give a
larger count than $F$.

In the matching case call the common boundary role 1. The two
strings now read $101$ and $111$ in some directions, with $x$
in the middle of each. The other four symbols all have role 0
and lie in at most two blocks outside these strings. Deleting
$x$ lowers the count by one. Instead delete one of the two names
flanking the middle of $111$. Its 1 can be removed without losing
the run. Choose the name whose 0 belongs to a block of length
at least two, possible since at most one of the four outside
zeros is alone. Deleting this name keeps the full count. Thus
**some** four-name test gives more than $F$, a contradiction.

**Fewer than four names.** Pad $F$ to four with live names
outside the path and $a,b$, possible by FC45. Choose the padding
so that one new name is numerically close to a path name $t$.
Indeed, after skipping $F$ and $a,b$ in the numerical circle,
some consecutive pair crosses from the path to the available
padding pool. At most five names were skipped. The second test
adds $t$ to the four live names, so it is on our list.

The first test isolates the two marked strings including their
attached terminal symbols. Their odd count differs by two between
solutions, as in FC44. The second test cuts both strings at $t$,
leaving two pieces on each side with one attachment per side.
Their lengths as a multiset are independent of which string
had each attachment. Empty pieces are allowed. Other marked runs
are unaffected within each solution. Thus subtracting the two
odd counts exposes the original difference, completing the proof.

## Can we decode efficiently?

**Yes.** [FC51 and FC53](efficient-counts.md) now attain the
linear query bound in polynomial time. The proof below describes
the simpler starting point and the orientation step used by
the efficient algorithm.

The linear-query result selects from a family of full descriptions.
For the graph alone, a simple alternative greedily colors
the vertices with five colors in linear queries. A proposed color class is independent
exactly when its score is zero. Within another color class, test
subsets together with a chosen vertex to locate its neighbors by
binary search. Checking the pair weights gives the graph in
$O(n\log n)$ queries. Use color classes subdivided into pieces of
size at most $n-5$ to respect the cap. **During coloring**, test
against each such piece separately. This yields polynomial time as well.

Indeed at each vertex enumerate orientations of all single edges
touching that vertex or its neighbors. There are at most twenty
edges. Require balance at the vertex and those neighbors and check
the triple counts centered there. These counts can be computed
locally by drawing the two occurrences per name and joining each
marked gap to its marked observer neighbors. The mixed-vertex
contradiction of FC44 used only these constraints. Consequently
the grouping of incidences at the center is unique up to reversal.
Propagate directions from one edge in each single component.
Each short enough reciprocal path joining different components
then gives their relative choice by the two odd counts in FC44.
These comparisons connect all the components, since otherwise
the shortest crossing between parts would fit the cap by FC45.
For the fixed list in FC48 use the four- or five-name comparisons
in place of the direct path tests. For four boundary names, the
relative reversal is given by whether a larger count occurs on
another four-name subset. With fewer boundary names use the
difference of odd counts. Thus the fixed list also admits
polynomial-time decoding.
