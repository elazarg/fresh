# Seven answers suffice to test sharing

[Foundations](README.md) · [Original bound](bounded-obstructions.md) · [Checks](check_seven_answers.py)

The first finite bound on compatibility was 2,636,435,657.
It counted all users inside a graph of bounded diameter.
We can reduce that bound to **seven** by changing graphs.
Group together display pairs that physically share names.
An answer now connects the two groups on which it is displayed.
Any group with three connections has to spend every contact
on maintaining them.

## FC71 · Every compatible connected request has at most six answers

Use the [three-contact experiment](shared-outputs.md#experiment)
with two prescribed disjoint pairs per answer. We say a request
is connected when its answers are connected by shared names.

**Theorem.** A connected request with simultaneous full speed
has at most six answers. Consequently full speed for every
subrequest of at most seven answers suffices for the whole
request. The smallest sufficient number is between three
and seven.

We use the following facts from [FC58](shared-outputs.md#fc58--two-answers-with-two-pairs-apiece).
Assume simultaneous full speed and take $T$ large.

1. Supports of distinct answers intersect in at most one
   name. The two display pairs of an answer alternate on a
   cycle. Draw the pairs as edges on names, calling the two
   edges of one answer partners. Across a display edge the
   two rows agree outside its partner and both hit that partner.
2. Each answer needs a way into its cycle with an unbounded
   past. In particular, it needs an entrance with rows
   $\{d,p\},\{d,p,c\}$ for partner $[c:d]$. Only $[c:p]$
   can enter there from outside. An edge with two three-entry
   rows cannot be an entrance. For any pair to have a
   predecessor its rows must differ by a single exchange
   or a single insertion.
3. In any subrequest of at least two answers the rows of its
   display names must together mention at least **three names
   outside its supports**. Otherwise put the supports and
   all those outside names into $V$. Only the outside names
   may have rows not contained in $V$. The [two-row lemma](shared-outputs.md#a-bound-for-two-unfinished-rows)
   then bounds all but one fiber by a quadratic in $T$.

All contradictions below either give an absolute bound on
some past or invoke that quadratic bound. They hold even
when the rows change with $T$.

### Three intersections at three different names

Three answers cannot meet pairwise at three distinct names.
To prove this restrict to those three answers. Call an
answer split if its two intersections lie on different display
edges. A useful rule is that in a connected group of edges
with disjoint partners, **every row hits every partner**.
Membership in any one partner propagates unchanged along all
other edges.

* With no splits, the display triangle is impossible by
  [FC59](shared-outputs.md#fc59--pairwise-tests-and-arbitrarily-large-obstructions).
  Its row differences sum to zero but have disjoint supports.
* With one split, a path of four edges has four disjoint
  partners. The two outer edges are partners of one another.
  This needs four contacts.
* With three splits, there are three two-edge groups.
  In each, the partners are disjoint. Their two mandatory
  hits leave at most one common outside name. Such a name
  would force every row to have size three, precluding
  entrances there. At least two groups must have entrances
  to serve all three answers. This violates fact 3.
* With two splits there is a three-edge path, a two-edge
  path and one isolated edge. The middle of the longer path
  is partnered to the isolated edge. Its two outer partners
  are the shorter path. Every row of the longer path hits
  the isolated edge and the shorter path, by propagation
  of membership in each of these two sets. Every row of
  the shorter path hits both outer edges. Thus each path
  contributes at most one common outside name and none if
  it has an entrance. The isolated edge contributes at most
  two and at most one if an entrance.

  One of the two paths needs an entrance. To reach three
  outside names, the isolated edge must have two and cannot
  be an entrance. The middle edge must therefore be an
  entrance. The shorter path must have one outside name,
  so both outer edges of the longer path must also be
  entrances. This is impossible. The larger row of the
  middle entrance has both names of the isolated edge.
  It is incident to an outer edge and would also have to
  be the larger row of that entrance, containing both names
  of its disjoint partner.

### How large can one group of names be?

Call a connected component of the graph of display edges a
group. Any connected three edges of this graph have disjoint
partners. For incident edges this follows from fact 1. In
a path of three edges the two end edges cannot be partners
of one another, since the middle answer would meet their
answer twice. Intersection of their partners would give the
forbidden three intersections. Thus every row in a group
of at least three edges has size three. Indeed every edge
lies in a connected triple, and the three compulsory hits
fill each row.

We will use [the two-entrance obstruction](bounded-obstructions.md#the-two-spare-entries-cannot-serve-both-answers).
Here is its exact scope. Suppose a group consists of two
edges $[z:l],[z:r]$. At each partner edge both rows have
size three and contain exactly one name from this group.
This is impossible. Both entrances are forced at the group.
The partner rows on the left have common entries outside
the group and use $z,l$ in opposite order, those on the
right use $z,r$. Their two common outside sets cannot be
equal since the rows using $z$ would coincide. Hence only
the two rows using $z$ can share the two entries necessary
for a predecessor. The two extra arrivals use disjoint
choices of partner endpoints. At most one can have a past.

Now take a group with at least three edges. None of its
partners can be in any group of at least three edges, since
neither edge of such an answer could be an entrance. If two
of its partners intersected, they would form a two-edge group
by themselves. At either original edge the rows hit the two
other partners of a connected triple, in addition to their
own partner. These other partners lie outside the two-edge
group. Thus both original edges use exactly one entry there,
contradicting the two-entrance obstruction. All partners of
the large group are therefore disjoint. The propagation rule
limits its size to **three edges**.

### Answers as links between groups

Form a graph $J$ on groups with one link per answer. It has
no loops. Two disjoint partners could only be together on
a three-edge path and its middle answer would meet their
answer twice. Nor are there parallel links. Two groups of
size two would give two shared names. At a group of size
three we just proved disjointness of its partners, which
prevents two links to a size-two group, and two size-three
groups cannot be adjacent. Thus $J$ is simple and each
degree equals the number of display edges in the group.

Classify internal vertices of $J$ as follows.

* A degree-two vertex is **A** if all its rows are contained
  in the names of its two neighbors. Each row hits both.
* Every other internal vertex is **B**. At degree two all
  rows have one entry in each neighbor and one common entry
  outside them. At degree three all rows have one entry
  in each neighbor. All these rows have size three.

Two B vertices cannot be adjacent. They cannot have a common
degree-two neighbor either, by the two-entrance obstruction.
In particular on a path B, A, internal vertex, that third
vertex must be A.

Consider a segment $P,Q,R$ with $P$ of type B, $Q,R$ of
type A. The $P,Q$ link needs an entrance at $Q$. Its extra
predecessor has one name in $P$, one in $R$. To have any
past, their rows must share two entries since the first has
size three. The first has just one entry in $Q$. Hence it
must also hit the **other neighbor of $R$**.

If $P$ has degree three this forces that other neighbor to
be another neighbor of $P$. It is a degree-two A vertex,
since it cannot be B, is adjacent to $P$, and already has
two neighbors. We have a closed four-cycle. Thus each branch
at a degree-three vertex either ends at a leaf within two
links or returns around such a four-cycle using two of the
branches. The entire connected component has at most six
links.

A component with no degree-three vertex is a path or a cycle.
A triangle of degree-two vertices gives the forbidden three
intersections. On a cycle of length at least five every B
vertex must use its spare entry in the group three positions
along the cycle by the preceding observation. There are no
outside entries. On a four-cycle there is room for at most
one B, giving at most one outside entry. Both cases violate
fact 3.

### Seven links on a path

A longer path contains a seven-answer subrequest of this
form. The end groups in the subrequest are single display
edges. Number the groups from 0 through 7. Every internal
B uses its spare entry **inside** the path. Indeed in at
least one direction there are three more groups, so the
preceding observation applies. By fact 3 both end groups
must therefore have an outside entry, since either alone
can contribute at most two. Both rows at an end contain
that entry as well as a hit in the neighboring group.

In particular a pair between 0 and an internal A vertex
at distance at least three has no predecessor. The row at
0 has at least two entries outside the A row. The same
holds at 7.

The central link $3,4$ needs an entrance. By reflection
suppose it is at 3, of type A. Its extra predecessor is
between 2 and 4. Use the [reverse step table](bounded-obstructions.md#reverse-steps-cannot-run-down-the-line).
For clarity the cases are as follows.

* If 2 and 4 are A, their compulsory far entries must be
  exchanged. The preceding pair is between 1 and 5. At
  distance four both must be B to continue. Their rows
  hit groups $0,2,4$ and $4,6,2$ respectively by the
  spare-entry rule. Thus the next preceding pair must be
  between 0 and 6. Vertex 6 is A since 5 is B. This stops
  the route by the end observation.
* If 2 is A and 4 is B, then 5 is A. The predecessor
  locations for the pair between 2 and 4 are $1,5$ or
  $3,5$. The former stops at distance four with one A.
  The latter forces $2,6$, which stops for the same reason.
* If 2 is B and 4 is A, then 1 is A. The possibilities
  are $1,5$ or $1,3$. The former stops immediately. The
  latter forces $0,4$, which stops by the end observation.
* Both cannot be B by the two-entrance obstruction.

Thus the central link has only a bounded past through this
entrance. Reflection covers its other possible entrance.
This excludes the path and proves the six-answer bound.

### Why seven answers per test suffice

Any larger connected request contains a connected subrequest
on seven answers, by growing a connected set one answer
at a time. If every subrequest of size at most seven passes,
each component must itself pass. Combine disjoint components
as in [FC62](bounded-obstructions.md#from-paths-to-a-universal-test).
The triangle example gives the lower bound of three.

The six-answer bound is a necessary condition. This argument
does not construct a compatible six-answer example or decide
the exact size of the largest minimal obstruction.
