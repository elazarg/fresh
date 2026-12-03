# Independent spot-check

## D05

The sharp minimum is $2^{n-1}+1$ for $n\ge2$. The proposed normal
form is unique for $n\ge3$. At $n=2$ there are two normal forms,
depending on which of two inequivalent types of state is marked as
the start.

Treat the list as indexed occurrences in $F=\{1,\ldots,n\}$. A
proper subset has a unique endpoint $x_S$. For each coordinate $i$,
the involution $g_i$ interchanges $x_S$ and $x_{S\triangle\{i\}}$
if both subsets are proper. This uses order independence for the
larger subset with $i$ applied last. For $n\ge3$ a collision
$x_S=x_{S\triangle D}$ propagates under simultaneous toggles
through the cube with $F$ and $F\triangle D$ deleted. That
induced graph is connected. Split at a coordinate where the two
deleted vertices differ. Each half-cube loses one vertex and
remains connected, and at least one edge across the halves
survives since there were at least four disjoint such edges.
If $D$ has at least two elements, take
any possible last letter $i$. The two endpoints
$x_{F\setminus\{i\}}$ and $x_{(F\setminus\{i\})\triangle D}$
coincide. Applying $g_i$ to the latter gives $x_{F\triangle D}$,
because both sets used in this toggle are proper. Hence all full
orders end at the same point, a contradiction. Two distinct
singleton collapsed differences give a size-two collision by
comparing their singleton endpoints to $x_\varnothing$. Repeating
an identical move also gives a forbidden size-two collision, so
the result allows lists of arbitrary involutions including fixed
points without needing to assume distinctness in advance.

With no collision there are $2^n-1$ visited proper endpoints,
which is strictly more than the bound for $n\ge3$. If the only
collapsed direction is $e$, the proper-subset endpoints indexed
by subsets of $F\setminus\{e\}$ are distinct and form an ordinary
$(n-1)$-cube. Each ordinary involution stays on this cube and
flips its coordinate. The exceptional move $g_e$ fixes all
cube states other than possibly the top. A full order with
ordinary last move $i\ne e$ ends at the top, since its proper
prefix collides with $x_{F\setminus\{i,e\}}$. Criticality forces
$g_e$ to move the top to a fresh state, and involutivity swaps
these states. At equality there is a single such fresh state,
which the ordinary moves then fix. Conversely these moves
give order-independent proper prefixes and two full outcomes.
The complements used here are complements of the indexed
subsets in the full list $F$.

For $n=2$, two distinct transpositions on three states suffice
and are necessary at equality. On fewer states all involutions
commute. The relative order of two distinct transpositions
changes the outcome at each of the three possible starts.
Modulo renaming states and interchanging moves, a start at
their common moved state and one at an outer state are
inequivalent. For instance with $(a\,b)$ and $(b\,c)$ the
start $b$ has both moves changing it, while the cube-plus-spare
construction starts at $a$ with one move fixing it. If move
names are held fixed the two outer starts are distinct as
marked systems. No critical list exists for $n\le1$.

## D08

The forest-increment question has an immediate zero-delay
solution. Give each increment its own bit, consisting of any
bipartition of that deadline’s forest, with arbitrary choices
for isolated vertices. All edges first required at deadline
$t$ can be separated in bit $t$, and all older obligations
remain satisfied. The argument works for arbitrary bipartite
increments, independent of any cumulative colorability bound.
The five-secret seed illustrates a real conflict with a
nonbipartite increment, its second-round triangle.

## D04

Direct exhaustive rewriting verifies only two possible first
erasures. In zero-based indexing, erasing BCA at index 3 gives
AABCBC, whose only eventual terminal word is empty. Erasing
ACB at index 5 immediately gives the irreducible AABBCC.
Thus the terminal lengths are exactly 0 and 6 for the stated
word. This finite check does not address larger gaps.
