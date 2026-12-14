# A bound on the size of compatibility tests

[Foundations](README.md) · [Pair update and two-answer test](shared-outputs.md) · [Checks](check_bounded_obstructions.py)

**Update.** [FC71](seven-answers.md) reduces the sufficient
number of answers per test from the bound here to **seven**.

A machine promises to erase exponentially many inputs for each
requested answer and then keep that answer readable forever.
How many users must try it together to discover an incompatibility?

For two possible disjoint representations per answer there is
a **finite bound**. The main point is geometric. If thirteen
users stand in a line, each sharing an object with the next and
with nobody farther along, they cannot all run at full speed.
Even unlimited extra objects cannot help the middle users.

## FC62 · A finite bound for two pairs per answer

Use exactly the [FC58 experiment](shared-outputs.md#experiment).
An object $x$ has a distinct row $R_x$ of at most three names.
At state $[u:v]$ identify $u,v$ in all rows, dropping repetitions.
Exactly one pair of objects must acquire equal rows, producing
the next state. The input states of each answer must converge
to a common state at time $T$ and display the answer from then
on. Each answer is displayed at exactly two disjoint pairs.
The four names in these pairs form its support.

Full speed means simultaneous capacity $\Omega(3^{T/3})$ for
each answer for all sufficiently large $T$. Rows are chosen
once per apparatus. Arbitrarily many additional names are free.
For a subrequest keep just the prescribed displays of the
selected answers. Other readings are irrelevant before the deadline.

**Theorem.** A finite request has full speed if every subrequest
of at most

$$
                  1+8(7^{11}-1)/6=2\,636\,435\,657
$$

answers has full speed. Necessity holds by restriction.
The number is a coarse graph bound. We do not know the smallest
one. The [unbounded examples in FC59](shared-outputs.md#fc59--pairwise-tests-and-arbitrarily-large-obstructions)
allow one answer more than two representations.

### What a long chain would force

Draw the intersection graph on answers, joining two when their
supports meet. Suppose all fibers have full speed. Then for
large $T$ we have the following consequences of
[FC58](shared-outputs.md#what-has-to-be-present-in-a-fast-apparatus).

1. Two supports meet in at most one name. Each answer alternates
   between its two display pairs. Draw these pairs as **edges
   on names**. Call the two edges of one answer partners.
2. On an edge the endpoint rows agree outside the partner edge
   and each hits the partner. At least one edge per answer must
   have a route in from outside the cycle. The rows at such an
   entrance are $\{d,p\}$ and $\{d,p,c\}$ for partner $[c:d]$.
   Its only possible extra predecessor is $[c:p]$.
3. At most three display edges meet at a name. Their partners
   are disjoint by item 1 and the row must hit them all.

For **any** reverse step we will use the following test. The
rows at the current pair must exchange one name for another
or one must contain the other with one extra name. In an
exchange the preceding pair consists of the two exchanged
names. In an inclusion it consists of the extra name and
one common name. This is just equality after identification.
We can overestimate the possible past by ignoring other
collisions, while still requiring distinct original rows.

Take an induced path of thirteen answers. Thus successive
answers share one name and all other supports are disjoint.
Work just with these answers. The two intersections of any
internal answer are at distinct names. Either they occur on
different display edges or they occur on the same edge.

Group the display edges into connected components on names.
The main components $C_0,\ldots,C_m$ run along the path,
with one answer linking each two successive components by
partner edges. Each internal $C_i$ contains the two display
edges linking it to its neighbors. It may also have edges
between these two, each partnered to a separate isolated
edge off the line.

To see this decomposition, start at the first intersection.
An internal answer with both intersections on the same edge
continues that component, leaving its other edge isolated.
An answer with intersections on different edges ends the
component and begins the next one. The two end answers each
supply a link to a one-edge end component.

The partners of all edges in a main component are disjoint.
Every row of the component must hit **every** such partner.
Indeed, membership in one partner is unchanged across all
the other edges, and the two rows at its own edge hit it.
In particular there are at most three edges per component.
Each internal component has two or three edges, and all
its rows hit both neighboring components.

### Two kinds of internal component

Classify an internal component according to its rows.

* **A** has every row contained in the union of its two
  neighbors. It consists of two edges meeting at a name.
* **B** has an entry outside those neighbors. Every row then
  has size three, with one entry in each neighbor and one
  outside. Indeed with three edges the third partner must
  be hit. With two edges the outside entry is common along
  both. No edge in B can be an entrance.

Consequently consecutive internal components cannot both be
B. There are $m$ links and at most $\lceil(m-1)/2\rceil$
additional answers, one per three-edge component. Thirteen
answers require $m\ge9$.

We will rule out an entrance supplying an unbounded fiber
at **any** $C_i$ with $4\le i\le m-4$. The link between
$C_4$ and $C_5$ will then be impossible. Below write $j$
for the component $C_{i+j}$, so the central component is
0 and all components $-3,\ldots,3$ are internal.

### Reverse steps cannot run down the line

An entrance at 0 requires type A. Its extra predecessor has
one name in $-1$, one in $1$. Indeed the smaller row must hit
both neighboring partners, leaving no choice for the location
of $p$ in the entrance formula.

Here are the needed rules for reverse steps on pairs of
names in distinct internal components.

| Locations of the two names | Types | Possible locations one tick earlier |
|---|---|---|
| $j-1,j+1$ | A, A | $j-2,j+2$ |
| $j-1,j+1$ | A, B | $j-2,j+2$ or $j,j+2$ |
| $u,v$ with $v-u\ge4$ | At least one A | None |
| $u,v$ with $v-u\ge4$ | B, B | One neighbor of $u$ and one neighbor of $v$ |

Reflection gives the B, A row. To verify the first line,
the two compulsory far entries cannot be common. They must
be exchanged. In the second line B's far entry must again
be lost. Since B has three entries, at least two must be
common, leaving its far entry paired with a name in A's
row. At distance at least four the neighboring components
on the two sides are disjoint. A row of type A and the
opposite row share at most one entry, and if both are A
they share none. This forbids a reverse step. Two B rows
would have to use both spare entries to match compulsory
entries on the opposite side, leaving a compulsory entry
on each side for exchange.

If both neighbors of 0 are A, step back to $-2,2$.
Further progress requires both of these to be B. Their
neighbors, all internal, must then be A. The only way to
continue after the next step is to return to $-1,1$.
All these predecessors stay within seven components.

If $-1$ is A and $1$ is B, then $2$ is A. Going back to
$-2,2$ ends the route. Going to $0,2$ forces $-1,3$,
which ends it too. Reflection handles the other order.

### The two spare entries cannot serve both answers

It remains possible that $-1$ and $1$ are both B. Then
**both** links out of 0 need entrances at 0. Label its
edges $[z:l],[z:r]$. The row of $z$ must be the smaller
row at both entrances. If larger it would be larger at
both, requiring both endpoints of both disjoint partner
edges. Thus for some labeling of those partners the rows
are

$$
     R_z=\{x,y\},\quad R_l=\{x,y,X\},\quad R_r=\{x,y,Y\}
$$

with $[x:X]$ in $-1$ and $[y:Y]$ in $1$. The extra
predecessors are $[X:y]$ and $[x:Y]$.

In the left component $R_x,R_X$ have the same two entries
outside 0 and use $z,l$ in opposite order for the third.
In the right component $R_y,R_Y$ have the same two entries
outside 0 and use $z,r$ in opposite order. The two sets
of outside entries **cannot be equal**. Otherwise the two
rows using $z$ would coincide. Hence to share two entries,
a row from the left and a row from the right must both
use $z$. At most one of the two extra predecessors has
any predecessor itself.

This completes the obstruction. In the first cases all
possible inputs through the given entrance lie among at
most $7\cdot4$ names, apart from the cycle states themselves.
In the last case one link has only a bounded past. Cycling
for extra ticks cannot increase the number of distinct
starting states past these bounds. The central link cannot
have full speed. The argument also rules out simultaneous
superquadratic growth along a subsequence of deadlines.

### From paths to a universal test

By item 3 each answer meets at most eight others. Every
shortest path is induced, so a compatible connected component
of answers has diameter at most eleven. Counting vertices
in successive distance layers gives the stated bound.

Suppose every subrequest up to the bound passes. Then the
pair and triple-contact restrictions hold globally. For
the contact restriction it suffices to test any four answers
using the same name together. An induced thirteen-answer
path is also excluded. Hence each connected component fits
inside the test and has a full-speed apparatus.

Use disjoint copies, renaming auxiliary objects and keeping
the prescribed supports. Empty rows can be removed as a
source of accidental cross-component equalities. An empty
row never participates in a collision. Replace it by
$\{s\}$ for fresh $s,t$ with rows $\{t\},\{s,t\}$.
Neither fresh name is ever identified on the old runs.
Now rows of different components stay nonempty on disjoint
names. This gives a single apparatus at every sufficiently
large common deadline. There are only finitely many components,
so the least of their positive speed constants suffices.

## How small can a complete test be?

Three answers can be necessary by FC59. Can one characterize
compatible connected requests directly, or at least determine
the largest **minimal** incompatible request? Excluding long
paths gives a finite bound on witnesses. It does not supply
a decision procedure for full speed on a given small request
with arbitrarily many auxiliary objects.
