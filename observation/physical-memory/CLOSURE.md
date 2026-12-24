# When can motion be explained by stationary delays?

**At rest we add delays. In motion we compose functions. Programs
see only the order.** How many independent flashes does it take to
tell these apart? [One, two, or no finite test](#how-many-flashes-show-motion).

A clock change preserves every outcome. **A limit of clock changes can
lose outcomes.** This distinction gives a single comparison theorem for
stationary spaces, moving observers and horizons. It also separates two
meanings of detecting motion.

Here is an example in a flat spatial line. Two observers are at rest
and a third oscillates. For every $n$, one stationary arrangement on
a line gives **exactly the same yes and no answers to every program of
at most $n$ operations**. Yet no finite stationary table even allows
all the outcomes of the moving observers. The distinction is between
choosing a table for each size bound and choosing it once for all sizes.
There is an exact way to bridge the gap. Use one table of delays with
successively smaller scales, each used only to break ties at the
preceding scales. [Theorem 4](#how-many-delay-scales) counts the
scales needed. Even on a spatial line there is no universal bound.

## Comparing worlds

Use [HORIZONS](HORIZONS.md#setting). Each thread and each bit occupies
one line throughout a finite program. Placements and issue times are
existential, several parts may share a line, and the data are just
the returned values. Write $X\preceq Y$ when every outcome possible
in $X$ is possible in $Y$. This is one direction of comparison.

Give each line a clock ranging over $\mathbb R$ by an increasing
change of coordinates. The arrival function $\alpha_{ij}(s)$ is
continuous into $\mathbb R\cup\{+\infty\}$, with $+\infty$ for no
arrival. It is increasing until it becomes infinite. An ordered list
of $k$ lines gives a $k$ by $k$ array of such functions. Allow
repetitions. Changing the clocks acts by

$$
\alpha_{ij}\longmapsto h_j\circ\alpha_{ij}\circ h_i^{-1},
$$

where each $h_i$ is an increasing homeomorphism fixing the infinite
end. Even copies of the same line can use separate coordinates.
To take limits, compare the outputs after applying $\arctan$ (including
$\arctan(+\infty)=\pi/2$), uniformly on each compact input interval.

**Theorem 1.** The following are equivalent.

1. $X\preceq Y$.
2. Every outcome in $X$ for the following restricted class of programs
   also occurs in $Y$. Each bit starts at zero, is written once with
   1, is read at most twice, and is never read by its writer.
3. For every finite list of lines in $X$, its array of arrival maps
   is a limit of arrays from $Y$ after changes of clocks.

In 3 the chosen lines in $Y$ may change along the sequence.
If $Y$ is finite, a subsequence uses one fixed choice. Equality of
outcomes means **mutual** approximation. Equivalently, the closed
sets of arrays, including clock changes, agree at every arity.

**Proof.** The implication 1 to 2 is immediate. The helper construction
of [HORIZONS, Theorem 1](HORIZONS.md#statements) uses exactly the
restricted tests in 2. Hence every finite strict pattern of $X$
occurs in $Y$. This explains why the extra power of many writers,
version tags and forwarding is unnecessary for **comparing worlds**.
It can still affect the complexity of an individual test.

For 2 to 3, fix an input window and an accuracy. On each input clock
choose a finite mesh, including the endpoints, fine enough that every
outgoing compressed function varies by less than the accuracy on
each mesh interval. Use continuity and finiteness. For each mesh
input and each other clock bracket the true arrival by two finite
marks whose compressed values are within the accuracy of it. For an
infinite arrival use just a lower mark sufficiently high. Require the
input to miss the lower mark and reach the upper one. Use **one
chain per listed line** carrying all its inputs and output marks
in order. Coincident marks on one chain may be merged.

Copy this pattern into $Y$. On each chosen line change coordinates
to put its copied marks at their original readings. Linear interpolation
with increasing tails suffices. The new maps are accurate at the mesh
points. Monotonicity bounds the error between them by twice the accuracy.
Diagonals are identities. Increase the windows and decrease the errors
to obtain 3.

For 3 to 1, any strict finite pattern on the chosen lines survives
sufficiently good approximation at its event times. This also works for
a missed signal with infinite arrival, since the tested receiving time
is finite. [HORIZONS, Theorem 2](HORIZONS.md#proofs) transfers the
outcomes. For the statement about closed sets, changing coordinates
by a fixed tuple of homeomorphisms respects convergence. $\square$

### What the closure removes

* On a single line pair with every signal arriving, an echo may have
  a fixed point where the observers meet. A nontrivial stationary
  echo has none. Nevertheless [the two-line theorem](PATTERNS.md#proofs)
  makes their outcomes identical if the observers ever separate.
  This gives mutual approximation without exact conjugacy.
* If every signal arrives, set the other clocks by flashes from
  line 0. The array is then determined by the $(k-1)^2$
  [echoes](ECHOES.md#statements) on line 0. Item 3 becomes simultaneous
  approximation of that tuple after **one common conjugacy**.
  Indeed composition and inversion of increasing homeomorphisms are
  continuous for local uniform convergence to homeomorphisms. For
  inverses, bracket any inverse value by two nearby inputs and then
  use monotonicity on a mesh. This reduction assumes both worlds have
  full arrival maps.
* For stationary spaces [COMPLETE, Theorem 4](COMPLETE.md#statements)
  identifies the same preorder with inclusion of the closed sets of
  rescaled finite delay tables modulo clock offsets. It uses the
  smaller freedom of scale and offsets because all maps are translations.
  With horizons, the array formulation keeps comparisons at the ends
  of observation intervals as well.

## Which finite families look stationary?

For the rest of this note take **finitely many lines with every
arrival map an increasing bijection**. A stationary table means any
finite table of nonnegative directed delays satisfying the triangle
inequality, watched for all time. It need not be Euclidean or symmetric.

Set the clocks by flashes from line 0. Write $g_{ij}$ for the new
arrival maps. Then $g_{0i}=1$ (the identity), $g_{ij}\ge 1$ by the
relay inequality, and $g_{ik}\le g_{jk}g_{ij}$. Products act from
right to left. Write $E_i$ for the echo via $i$ and $E_{ij}$ for
the echo via $i$ then $j$, both starting and ending on line 0.
Let $\Gamma$ be the group generated by the $g_{ij}$, including
inverses. The echoes generate the same group since $g_{i0}=E_i$
and $g_{ij}=E_j^{-1}E_{ij}$ for distinct nonzero indices.
Order the maps pointwise. Write $g>1$ for $g(s)\ge s$ everywhere
with strict inequality **somewhere**.

**Theorem 2.** The following conditions are equivalent.

1. For every possible finite outcome there exists a stationary table
   on which that outcome is possible.
2. For each $n$ there is one stationary table on the same number of
   lines giving exactly the same verdicts, including impossibilities,
   for all programs of at most $n$ operations.
3. The echoes commute and every two elements of $\Gamma$ are
   comparable pointwise.

Thus there are two ways motion can force a finite outcome impossible
at rest. Composing two echoes in opposite orders can give different
answers. Or the relative order of two products can reverse between
moments. In the commuting case both products can be taken to use
only forward echoes, by multiplying away inverse factors. Checking
only the generators for crossings would miss comparisons of repetitions.

**Theorem 3.** Under these conditions, a single finite stationary
table allowing every possible outcome exists exactly when the order
is **Archimedean**,

$$
g,h>1\ \Longrightarrow\ g^m>h\text{ for some positive integer }m.
$$

When such a table exists, one can choose a table giving exactly the
same verdicts at all sizes. Allowing an infinite stationary space
does not enlarge the class with **equal** verdicts. Neither theorem
requires the physical world lines to be individually named by the tester.

### Why the conditions are necessary

In Theorem 2, condition 1 transfers every finite pattern to *some*
stationary table by the program of the pattern. The mesh proof above
therefore approximates the entire finite family by stationary tables
with clock changes, allowing the table to vary. Normalize each such
array by line 0. The resulting maps are translations in a common
coordinate, conjugated by one homeomorphism. They commute and any
two words in them are comparable everywhere. Commutation persists
in the limit. A crossing at two specified arguments would persist
in the approximants, which is impossible. This proves 1 to 3.

If one fixed finite table suffices, pass to a subsequence with fixed
placements. Each word now has a fixed real translation length before
the common conjugacy. Strict displacement at any single input of
the limit forces that sign for the length. If $1<g$ and $g^m<h$
for all $m$, the lengths would satisfy $0<mL_g<L_h$ for every $m$.
That proves necessity in Theorem 3 for finite targets.

For equality there is a way to bound the size of the target. In a
world of $k$ lines, at most $k$ events can pairwise miss each other
in both directions. This is itself a pattern. In a stationary space,
identify points at zero round trip. Their incident delays agree by
the triangle inequality. Any finite set of remaining points supports
one such event per point. Indeed, the zero-delay arrows between
distinct points are acyclic, as a directed cycle would give zero
round trips. Choose times decreasing along those arrows and close
enough together for every positive delay to exceed the time span.
Thus a stationary space with the same outcomes has at most $k$
points after identification. This argument uses both directions of
comparison.

### A cycle test in the ordered group

Fix a placement of a pattern. Each bound can be written
$g(x_u)<x_v$. A miss reverses the edge and uses the inverse map.
Program order uses the identity. Under condition 3 of Theorem 2
the exact test is

> The product on every simple directed cycle is below the identity
> in the pointwise group order.

Necessity follows by following the bounds from the first event
back to itself. For sufficiency, the finitely many cycle products
are totally ordered. Choose $t$ where their largest product is
strictly below $t$, or any $t$ if there are no cycles. Each cycle
then strictly decreases every point of the orbit $\Gamma t$, by
commutation.

At vertex $v$ take the maximum of the values obtained by starting
at $t$ at **any** vertex and following a simple path to $v$, including
the empty path. A repeated vertex can only decrease the result since
a cycle can be removed. Thus these maxima satisfy all bounds weakly.
Edges tight at the maxima form a directed acyclic graph, since a tight
cycle would fix an orbit point. Choose common small positive slack $\eta$ on
its edges. In topological order replace each value by the maximum
of its old value and the already updated incoming tight bounds plus
$\eta$. At $\eta=0$ nothing changes. Continuity and finiteness keep
all previously slack edges strict for small positive $\eta$. $\square$

### Replacing group elements by real delays

Write the commuting group additively. It is generated by finitely
many elements and torsion-free, hence isomorphic to $\mathbb Z^r$.
Any finite list of positive elements can be sent to positive real
numbers by a homomorphism to $\mathbb R$. Indeed the origin is not
in the convex hull of their integer vectors. Otherwise a rational
convex combination would suffice (solve on a minimal affinely
independent subset), giving a positive integer sum equal to zero.
Dot product with the nearest point of the hull to the origin is
strictly positive on the list. For an empty list use zero.

Preserve the signs of all $g_{ij}$, of all relay differences
$g_{jk}+g_{ij}-g_{ik}$, and of the simple cycle sums for every
pattern and placement under consideration. Use the negatives of
negative elements in the list. Zero stays zero. The real images of
$g_{ij}$ are a valid stationary table. Its cycle verdicts agree in
both directions by the cycle test. There are only finitely many
patterns of bounded size up to renaming. A program of $n$ operations
needs at most $2n$ events in the pattern of [PATTERNS, Lemma 7](PATTERNS.md#proofs),
one per operation and at most one separator per operation. Thus a
single table works through $n$. This proves 3 to 2, and 2 to 1 is
immediate.

For an Archimedean order use a single order embedding into the
additive reals by [Hölder's theorem](https://www.math.uni-konstanz.de/algebra/WS0910/Notes27.pdf).
Explicitly, for a positive unit $u$ send $g$ to the supremum of
$m/n$ with $n>0$ and $mu\le ng$. The Archimedean condition gives
finite values and positive values for positive elements. Bracketing
$ng$ between consecutive integer multiples of $u$ with error at
most one unit proves additivity by taking $n$ to infinity. The
trivial group uses the zero table. This proves Theorem 3.

**Symmetric delays.** For both theorems one can demand symmetry
by adding exactly the identities $E_{ij}=E_{ji}$ for every pair
away from line 0. These identities hold for symmetric tables and
persist in limits. Conversely, after mapping to reals the offset
$E_i/2$ at each line (zero at the base) makes the entry $i\to j$
equal to $E_{ij}-(E_i+E_j)/2$ for nonbase distinct lines. The two
directions agree and are nonnegative by the round-trip inequality.

## How many flashes show motion?

Keep the finitely many lines and bijective arrival maps of Theorem 2.
Here **show motion** means rule out *every constant table of directed
delays*. A rotating apparatus with constant travel times counts as
stationary in this question. Testing symmetry, Euclidean geometry or
curvature asks different questions.

One **flash** starts at one event of a chosen observer. Copies follow
any finite list of finite relay routes back to that observer, with
immediate forwarding. The evidence consists of strict comparisons of
return times. For two flashes keep the same roles and compare routes
within each flash. We need no comparison across the two launches.
The flash count concerns this evidence. It does not count operations
in the program that tests it.

**Corollary of Theorems 2 and 3.** Read down to the first applicable row.

| Echo maps on one observer's clock | Least evidence against stationary delays | Example |
|---|---|---|
| Two echoes fail to commute | One flash | Swap the order of two trips |
| Echoes commute, but two routes reverse order | Two flashes | Period-one oscillation below |
| The commuting group is pointwise totally ordered but non-Archimedean | No finite experiment. An unbounded family rules out every fixed finite table | [A positive infinitesimal](#one-moving-line-that-needs-an-infinitesimal) |
| The order is Archimedean as well | One stationary table has all the same finite program verdicts | Two observers that ever separate |

These are successive tests. The conditions need not be independent.
For instance, a total pointwise order is invariant under multiplication
on either side, and [Hölder's theorem](https://www.unige.ch/math/download_file/view/110/366)
already forces an Archimedean totally ordered group to commute.

**One flash.** If echoes $P,Q$ fail to commute, choose $s$ with
$Q(P(s))\ne P(Q(s))$. At rest both orders add the same two delays.
The strict comparison refutes every stationary table.

**Why one cannot suffice in row 2.** Suppose the echoes commute. Fix
the sending time $s$ and identify $g,h\in\Gamma$ when $g(s)=h(s)$.
This is the quotient by the subgroup fixing $s$. Order its elements
by their values at $s$. This order is total and translation invariant,
since composing on the left preserves order and all maps commute.
In particular every comparison repeats with the same sign at every
$k(s)$ for $k\in\Gamma$. Relaunching at a return cannot supply the
reversal.

The normalized arrivals $g_{ij}$ in this quotient still obey
nonnegativity and the relay inequalities. Use the finite list argument
in [Replacing group elements by real delays](#replacing-group-elements-by-real-delays)
on the quotient, keeping these inequalities and all requested route
comparisons. It gives a real stationary table matching the entire
finite observation, even its ties. This also works for a different
sender since every closed route in the normalized clocks is a product
of the same $g_{ij}$.

**Two flashes.** Incomparability gives two group words with opposite
strict comparisons at $s$ and $t$. By commutativity multiply both by
the same word to cancel every inverse. The two resulting forward
routes switch places, which no pair of constant delays can do.
For either of the first two rows one can turn the evidence into a
program. Insert a separating event between the two returns, witness
the earlier path by reaches and the later by misses, and put all
visits to a given line on one chain. Use the actual local orders,
perturbing within strict gaps. [PATTERNS](PATTERNS.md#statements)
then forces the comparisons even when the tester cannot name the lines.

**Unbounded routes.** In row 3, write $1<g$ and $g^m<h$ for every
$m\ge1$. Choose $s$ with $g(s)>s$. At this *one* launch,

$$
s<g(s),\qquad g^m(s)<g^{m+1}(s)\le h(s)\quad(m\ge1).
$$

Clear inverses in each comparison as above. Explicitly, write
$g=UV^{-1}$ and $h=RS^{-1}$ with forward words. Ask at $s$ for
$V(s)<U(s)$ and $(U^m S)(s)<(V^m R)(s)$. A common final echo on
both sides can remove an empty route. At rest the common terms
cancel, so $L_g$ is the delay of $U$ minus that of $V$, and likewise
for $L_h$. Each finite prefix has a stationary explanation by
Theorem 2. A single finite table
covering all prefixes would reuse one placement of the observer roles
for arbitrarily large $N$. Its signed route lengths would then satisfy
$0<mL_g<L_h$ for every $m$. So even in row 3 one launch suffices
**if the route budget is unbounded**. This is a family of finite tests.
It makes no assumption about executing an infinite program.

Finiteness of the proposed table matters for this last positive
evidence. The whole stationary real line can host all the different
placements needed by the periodic example. To exclude *equal verdicts*
for such an infinite target use impossible outcomes too, as in the
mutual-miss argument of Theorem 3.

### One oscillator, two different rows

In null coordinates use $A$ at $v=u$, $B$ at $v=u+1$ and $C$ at
$u=Q_T(v)$ on the other side. The round trips from $A$ are

$$
P(s)=s+1,\qquad Q_T(s)=s+1+\tfrac1{10}\sin(2\pi s/T).
$$

For $T=1,2$ the derivative stays positive and $Q_T(s)>s$.
[Try the two periods in the illustrated introduction](explainer/index.html#echoes).
At $T=2$ the flash at $1/2$ returns at $2.4$ via $B$ then $C$
and $2.6$ via $C$ then $B$. This is row 1.

At $T=1$, $Q_1(s+1)=Q_1(s)+1$. Thus the two echoes commute and
generate all the others, since $A$ lies between $B$ and $C$.
At $1/4$ the return via $B$ comes first. At $3/4$ the return via
$C$ comes first. This is row 2. The finite-route restriction matters
here too. At $s=1/4$, $P^m(s)<Q_1^m(s)<P^{m+1}(s)$ for every
$m\ge1$, since $P^{-1}Q_1$ advances $s$ but stays below $1/2$ under
iteration. An infinite list of routes already defeats any fixed
pair of real delays at this one launch.

Here is the [eight-operation test](FORWARD.md#eight-operations-with-two-fixed-locations)
on this same oscillator. Both threads sit on $A$, cell $x$ on $B$
and cell $y$ on $C$. Times exhibit a schedule and are hidden from
the program.

| Writer time | Operation | Reader time | Operation |
|---|---|---|---|
| 0.25 | write 1 to y | 1.30 | read 1 from x |
| 0.27 | write 1 to x | 1.32 | read 0 from y |
| 0.73 | write 2 to x | 1.68 | read 2 from y |
| 0.75 | write 2 to y | 1.70 | read 1 from x |

The first pair of writes reaches the reader via $x$ then $y$ at
1.27 and 1.35. The second reaches it via $y$ then $x$ at 1.65 and
1.73. Each round forces the later write to win, in opposite directions.
The [one-flash construction](NETWORKS.md) for two noncommuting round
trips uses 20 operations. The two costs measure different things.

Finally, [distinguishing two moving triples](ECHOES.md#two-flashes-see-more-than-one)
is a different problem. Both triples there are in row 1. For $0<x<1$,
$QP(x)=3+f(x)<3+f^k(x)=PQ(x)$ in both. One flash proves motion
in either, while comparing returns across flashes distinguishes them.

## One moving line that needs an infinitesimal

In null coordinates $u=t-x,\ v=t+x$ let $A$ have $v=u$, $B$ have
$v=u+1$, and put $C$ on the other side of $A$ with $u=Q(v)$. Set

$$
P(s)=s+1,\qquad Q=P F,\qquad F(k+r)=k+f(r)
\quad(k\in\mathbb Z,\ 0\le r\le 1),
$$

where $f$ is linear between $(0,0),(1/2,3/4),(1,1)$. These are
timelike lines. $C$ moves back and forth at speeds at most $1/3$.
The two echoes at $A$ are $P,Q$ and the longer loops are their
products. The map $F$ commutes with $P$ and fixes every integer.
It moves every noninteger forward inside the same unit interval.

Every group element is $P^a F^b$. Its sign is that of $(a,b)$
in lexicographic order. In particular

$$
1<F,\qquad F^m<P\quad\text{for every }m\ge 1.
$$

Theorem 2 applies and Theorem 3 rules out any one finite stationary
explanation. In fact use two static round trips $1$ and
$1+\varepsilon$ on opposite sides of $A$. In the normalized clocks
each arrival is the identity, $P$, or $Q$. A simple cycle for a
program of at most $n$ operations has at most $2n$ edges, so its
value $(a,b)$ satisfies $|b|\le 2n$. Replacing it by
$a+b\varepsilon$ preserves every sign for $0<\varepsilon<1/(2n)$.
This proves the opening claim.

The ordinary limit table at $\varepsilon=0$ loses the strict
comparison $Q>P$. Even without names one can see the difference.
Use the two [round-trip tests](COMPLETE.md#the-construction) for
$r_{AB}<r_{AC}<2r_{AB}$ on the same three threads, in succession
with fresh bits. These 26 operations pass for every $0<\varepsilon<1$,
so also in the moving example by taking $\varepsilon$ sufficiently
small. In the limit table, the only positive round trips are 1 and 2,
and no assignment passes. The limit of **verdicts** retains the
strict difference. A positive difference smaller than every tested fraction
of a round trip has operational meaning even though no positive
real difference can satisfy all those comparisons at once.

## How many delay scales?

Suppose the conditions of Theorem 2 hold. A difference of delays can be
positive and still be smaller than every positive fraction of some
other delay. In the example, representing $P$ by $(1,0)$ and $Q$ by
$(1,1)$ keeps this fact exactly. Add coordinates as usual and compare
at the **first** coordinate that differs. This is lexicographic order.
The table is shorthand for a family of ordinary tables with a precise
rule for deciding each finite test.

Write the group $\Gamma$ additively. Two positive elements are in the
same **Archimedean class** if each is bounded by an integer multiple
of the other. Write $a\ll b$ if $ma<b$ for every positive integer $m$.
Distinct classes are ordered by $\ll$. There are finitely many since
representatives of distinct classes are rationally independent. In
any proposed integer relation the term from the largest class dominates
the sum of all smaller ones.

**Theorem 4.** For a nontrivial group, the number $r$ of these classes
is the least number of real coordinates per delay in a single finite
lexicographic table giving the same outcomes. It is also the minimum
for a finite table merely allowing all those outcomes, even with extra
sites. In particular $r\le (k-1)^2$ for $k$ observers, by the number
of echoes. The trivial case uses the ordinary zero table.

**Meaning of a vector delay.** For a table in $\mathbb R^d$ ordered
lexicographically, replace every entry $v$ by

$$
L_\varepsilon(v)=v_1+\varepsilon v_2+\cdots+\varepsilon^{d-1}v_d .
$$

An outcome counts if it occurs for all sufficiently small positive
$\varepsilon$. Each nonzero vector has the sign of its first nonzero
entry under this substitution for sufficiently small $\varepsilon$.
The table therefore satisfies nonnegativity and the triangle rules
eventually. Each finite pattern has an eventual verdict, given by
the lexicographic signs of its cycle sums, since there are finitely
many placements and simple cycles. The same is true for programs by
the finite pattern translation. No single threshold for all programs
is assumed.

**Upper bound.** The [Hahn embedding theorem](https://www.fvkuhlmann.de/bookch3.pdf)
embeds the ordered group in lexicographic $\mathbb R^r$. Here is the
finite argument. For each class take the subgroup of elements of that
class or smaller in absolute value, including zero, and quotient by
the subgroup strictly below it. These are nested convex subgroups
and the quotient is Archimedean. Embed it in the reals as in Theorem 3.
Compose with the quotient map and extend the resulting homomorphism
to all of $\Gamma$ by rational linear extension on its rational span.
Use these coordinates from largest class to smallest. For any nonzero
element the earlier coordinates vanish and its own coordinate gives
the right sign. Apply this embedding to $g_{ij}$ and use the cycle test.

**Lower bound.** Choose words for representatives
$0<a_1\ll a_2\ll\cdots\ll a_r$. Suppose a fixed vector table covers
all outcomes. For each successive mesh in Theorem 1 take the program
of its pattern. Realize it on the proposed table specialized at some
$0<\varepsilon_n<1/n$. This is possible by the meaning of a vector
delay. As in Theorem 3 pass to a subsequence with fixed assignments
of the $k$ chains. After normalization, each chosen word acts before
the common clock change by a translation $L_{\varepsilon_n}(v_i)$
for a **fixed** vector $v_i$, since its route and sites are fixed.
Strict displacement somewhere in the limit forces the corresponding
eventual sign. Thus $v_i>0$ and $m v_i<v_{i+1}$ for every positive
integer $m$, using the word for $a_{i+1}-ma_i$ for each fixed $m$.
The first nonzero coordinates of the $v_i$ must all be different.
This proves the lower bound without assuming named sites. $\square$

### Arbitrarily many scales on one spatial line

Realize the lexicographic group $\mathbb Z^r$ by increasing maps of
one real clock. For $r=1$ use integer translations. Recursively let
the first coordinate translate by whole units, and let the remaining
coordinates act inside **every** open unit interval by a rescaled
copy of the preceding action. Concretely, use
$h(t)=(1+t/(1+|t|))/2$ to put the preceding real line inside $(0,1)$.
For $k$ integral and $0<x<1$ set

$$
T_{(a,b)}(k+x)=k+a+h(T_b(h^{-1}(x))),\qquad T_{(a,b)}(k)=k+a .
$$

The inner action fixes the endpoints by continuity and commutes with
integer translations. The recursive action is faithful and preserves
the group order pointwise. A leading positive translation advances
every input, and a positive inner motion advances some and retreats none.

Put observer 0 at $v=u$ in null coordinates. With $e_i$ the coordinate
vectors, take $r$ more observers on $v=P_i(u)$ where

$$
P_1=T_{e_1},\qquad P_i=T_{i e_1+e_i}\quad(2\le i\le r).
$$

The graphs are strictly ordered and timelike. In fact the maps and
their inverses are Lipschitz for each fixed word. Inductively the
inner map moves its argument by a bounded amount, so the ratio of
$h'$ at the new and old arguments stays bounded above and away from
zero, since $h'(t)=1/(2(1+|t|)^2)$. By the chain rule almost
everywhere on compact subintervals this bounds the slopes of the
conjugated map and its inverse. The bounds on each unit interval
extend across endpoints.

With clock $u$, the first possible arrival from $i$ to $j$ is
$\max(u,P_j^{-1}P_i(u))$, taking $P_0$ to be the identity. The order
of the graphs makes this always one of the two maps. Hence every
arrival belongs to the group, and the echoes $P_i$ generate all of
it. Theorem 4 gives exactly $r$ scales. Even the equivalent stationary
tables can be taken on a line, at half the indicated round trips.
The count measures how delays compare under repetition. It is distinct
from the number of null coordinates needed to describe causality.

## What is new and what is not

- Walker (1959) shows for particles on a line, with others arbitrarily near the
  observer, that commuting echoes become constant delays on one clock. Theorems 2 and 3
  are about finitely many parts, where commuting is not enough. Hölder's theorem is
  classical.
- Theorems 1 to 4 and the table of flashes were not found in a search. For Theorem 1 it
  was brief. [PRIOR](PRIOR.md) lists the nearest work.
- No person has read the proofs.

## Checks

Run `.venv/bin/python -B observation/physical-memory/closure_check.py`.
The [checker](closure_check.py) bounds the uniform error of five
clock changes, compares 240 lexicographic feasibility results with
real difference constraints and replays the positive schedules. It
tests 600 compositions and arrivals in the example with one to six
scales.
For the sine example it numerically compares 1,023 routes at each of
five phases with stationary delays. The eight-operation schedule at
the extrema and its refutation for constant delays use exact arithmetic.
It replays the 26-operation comparison, refutes all 27 placements
in the limit and constructs [the two-flash counterexample](ECHOES.md#two-flashes-see-more-than-one).
It also checks examples of [a meeting with a horizon](HORIZONS.md#a-pair-that-meets)
and [a directed triangle](COMPLETE.md#what-follows).
Limits and unbounded quantifiers are handled in the proofs.
