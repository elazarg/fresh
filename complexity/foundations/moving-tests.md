# What does it cost to change the test?

[Foundations](README.md) · [Fixed score queries](fixed-scores.md) · [Messages and travel](linear-penalty.md) · [Checks](check_moving_tests.py)

There are $n$ switches. Exactly four are involved in a hidden
graph. Is it two disjoint edges, or those same edges connected
by one additional edge to form a path? The display shows the
maximum number of disjoint edges among the switches currently
on.

One extra edge changes the **answer to the problem**. It can
leave the display unchanged for an entire experiment. We will
count switch flips, starting with every switch off, with a
reading available after each flip.

| Control of the experiment | Worst-case flips |
|---|---:|
| Fixed walk, deterministic exact decision | $\Theta(n\log n)$ |
| At most $b$ bits to direct the walk, deterministic exact decision | $\Theta(n+n\log n/2^b)$ |
| Unrestricted feedback, deterministic exact decision | $\Theta(n)$ |
| Fixed random walk distribution, error at most $1/3$ per graph | $\Theta(n)$ |

In particular, **$\log_2\log_2 n+O(1)$ bits** suffice to remove
the logarithmic penalty. Any linear bound with a fixed constant
requires $\log_2\log_2 n-O(1)$ bits. The lower bound is for a
binary decision with only polynomially many possible inputs.
It does not rely on having to report a large graph.

## FC72 · Which patterns are expensive to visit?

First forget the instrument. For disjoint sets $A,B$ of
prescribed constant sizes $a,b$, a test $D$ separates them
in order if $A\subseteq D$ and $B\cap D=\varnothing$.
We want one walk of subsets, flipping a name at each step,
that separates **every** such pair at some point.

**Theorem.** For fixed $a,b\ge1$ the minimum length is
$\Theta(n)$ when $\min(a,b)=1$, and $\Theta(n\log n)$
otherwise. In the latter case the lower bound still holds
if on every four names with a designated division into two
pairs we require only that **both pairs be split** at some
time, with either orientation allowed for each split.

Singletons or their complements can all be visited with a
linear walk, and every name must be turned on at least once.
In general $O_{a,b}(\log n)$ half-density random subsets
suffice by a union bound. Each prescribed separation occurs
with probability $2^{-a-b}$, and we can move between any
two sets in at most $n$ flips. For the lower bound it suffices
to treat two pairs. A requirement for larger fixed sets
implies the one on smaller sets by padding.

### A pair of pairs whose splits never coincide

Suppose the length is at most $n\log_2 n/32$. At least half
the names flip at most $h=\lfloor\log_2 n/16\rfloor$ times.
Choose disjoint left and right lists of $q=\lfloor n/4\rfloor$
such names on each side. For each cross pair $u,v$, record

* the state of $v$ at each flip of $u$,
* the state of $u$ at each flip of $v$.

Use zero padding to $h$ bits per list. The resulting color
has at most $2^{2h}\le n^{1/8}$ possibilities. One color
occurs on at least $q^2/n^{1/8}$ edges, so for large $n$
it contains a rectangle on two left and two right names.
Indeed, if no rectangle existed we would have
$\sum_v\binom{\deg v}{2}\le\binom q2$ on the right,
forcing $O(q^{3/2})$ edges by convexity.

Let the left names be $u,x$ and the right ones $v,y$.
Whenever either left name flips, the right names agree.
Whenever either right name flips, the left names agree.
Initially both pairs agree. There cannot be a first moment
at which both pairs are split. This proves the theorem.

This proof works for **the sum of the lengths** of a list
of walks each starting empty. Concatenate them, reversing
each to return to empty, for at most twice the total cost.

## FC73 · The price of directing a moving experiment

Write the two-edge graph as $ux,vy$. In the path case the
extra edge is $uv$. The names and their roles are unknown.
On the same names the matching sizes differ by exactly

$$
                  1_{\{u,v\}\subseteq D,\ \{x,y\}\cap D=\varnothing}.
$$

If either of the two old edges is available it already
matches a vertex needed by the new edge. A matching of
size two must use both old edges. Thus a fixed successful
experiment must achieve every ordered two-against-two
separation. This is only a necessary condition for deciding
between arbitrary inputs, so we give a separate upper bound.

Use the [completed-word convention](feedback-search.md#the-experiment-and-the-budget).
A reader sees the whole sequence of counts. A controller
chooses flips. We allow at most $2^b$ different completed
flip words, including stopping times, **on the two-edge
inputs alone**. This covers $b$ binary instructions with
no extra information in timing. The upper bound sends just
one message at a fixed time. Planning and computation are free.

**Lower bound.** For every choice of $u,x,v,y$ the walk
on the two-edge input must visit a separating test. Until
that happens the path input produces the same transcript
and the same actions. Thus the union of the possible
two-edge walks covers every required pattern. By FC72,
$2^b$ times the longest length is $\Omega(n\log n)$.
Independently, an all-zero transcript remains possible for
both cases as long as four untouched names remain. This
gives $\Omega(n)$ even with arbitrary feedback.

### The first two sweeps

Turn the switches on in a fixed order, then off in that
same order. Each sweep has exactly two unit changes of
matching size. Record the names where these occur.

For two disjoint edges the four recorded names are exactly
the four active names. On each edge the later name completes
it and the earlier name breaks it. For the path, every change
is still at an active name. Thus

* fewer than four distinct recorded names certifies a path,
* four distinct names identify the whole support in either case.

In the second case the reader may still lack the answer.
For instance, orders $x,u,v,y$ on both graphs give the same
changes at $u,y$ going up and $x,v$ going down.

### Sending a choice of tests

Prepare $L=O(\log n)$ colorings of the names with four
colors. Require that every four names have four different
colors under some coloring. Independent uniform choices work
since the success probability on any four is $4!/4^4$.
This is a standard perfect hash family. A finite search
suffices, or greedily cover a constant fraction of the
remaining quadruples using conditional expectations.

Partition the ordered list into at most $2^b$ batches
of at most $\lceil L/2^b\rceil$ colorings. After the two
sweeps, the reader knows which batch to request. If the
graph was already decided, request any batch.

For each requested coloring test all six unions of two
colors. The reader knows which coloring is injective on
the four active names and uses the results from it. For
that coloring each test is a pair query on the active
names. There are two positive pairs or three according
to the case. This proves the upper bound in the table.

The controller can direct a linear-length walk without
receiving the identities of the four active switches.
The message points to a collection of tests that works on
those switches. The same tests also work for many other
possible supports.

### Random walks fixed in advance

Choose a constant number of independent random colorings.
Run both sweeps and the tests for all those colorings with
no feedback. For each fixed graph the chance of having no
injective coloring is $(1-4!/4^4)^L$, below $1/3$ for
a suitable constant $L$. The reader can report inconclusive
in that event. Conversely, for a random relabeling of a
coupled two-edge and path input, a fixed walk of length
$T$ touches an active name with probability at most $4T/n$.
Average also over a random choice of walk. To err with
probability at most $1/3$ on each input requires the
transcripts to differ with probability at least $1/3$
in this coupling. Thus $T=\Omega(n)$.

## What if we have to move through the queries of FC63?

[FC63](fixed-scores.md#what-is-still-open) counts a query as
one regardless of how many names change. It remains open.
For the **movement** cost the deterministic fixed-walk answer
for the entire FC60 class at bounded weighted degree $d\ge2$
is $\Theta_d(n\log n)$ already. It includes the two graphs
above, and the upper bound uses
[the increment tests](fixed-scores.md#what-is-still-open).
Use the same $O_d(\log n)$ backgrounds for all names,
realizing every pattern on at most $4d+2$ names. For each
background visit it and toggle every absent name on and
back off. This supplies all the required increments because
the background can be required to omit the tested name too.
The cost is $O(n)$ flips per background.

## FC74 · When taking readings also costs something

Keep the four-name decision. Charge separately for flips
and for issuing readings. A completed schedule specifies
both the flips and when to read. Bound the number of
different schedules on two-edge inputs by $2^b$ as before.
The reader only sees requested readings. Use base-two logs. As elsewhere in this experiment,
we assume no additional communication through timing.

**Theorem.** With $O(n)$ flips and $O(\log n)$ readings,
the optimal deterministic feedback budget is

$$
                       2\log\log n+O(1).
$$

The additive constants in the lower bound may depend on
the two cost constants. Thus charging for readings doubles
the leading feedback requirement from FC73. The algorithm
still uses a single message at a fixed time.

### Two coarse sweeps and a choice of where to look closely

Partition the names into $g=\lceil\log n\rceil$ nearly equal
blocks. Run both sweeps, reading only at block boundaries.
Record the block of each unit change, with multiplicity
when a reading changes by two. This gives a multiset of
four blocks. On a two-edge graph it gives exactly the
distribution of the four active names among the blocks
by the argument for FC73. On a path it is just a guess.

Call a block repeated if its multiplicity is at least two.
There are at most two repeated blocks.

* With two, send their indices. There are no singleton
  occurrences left to handle.
* With one, send its index and the index of a coloring of
  the blocks injective on the singleton occurrences.
* With none, send just such a coloring index.

The last two options use the four-color family on $g$
objects from FC73, of size $O(\log(g+1))$. These choices
fit into $O(g^2)$ possible messages in all.

Color the names outside the repeated blocks by their block
colors, arbitrarily if there were two repeated blocks.
Color the names within the repeated blocks with a **separate**
palette of four colors. Try all $O(\log n)$ members of a
four-color perfect hash family on these names. For fewer
than four names simply use an injection. For each coloring
measure all unions of the at most eight colors.

This costs $O(\log n)$ readings. For the movement bound,
iterate over the constantly many choices of outside colors
**in the outer loop**. At each fixed outside setting, every
other change touches only the repeated blocks, of total
size $O(n/\log n)$. All the tests thus cost $O(n)$ flips.

For either hidden graph the full score is two and falls
below two upon removing a color exactly when that color
contains an active name. So we can verify whether four
distinct colors are occupied. If so, read the graph on
these four colors from their pair tests. If no coloring
works, report a path. The two-edge case guarantees success
for some coloring because its inferred multiplicities were
correct. No correctness assumption about the guess on a
path is needed.

### Why two regions must both receive attention

Suppose there are at most $L$ schedules of at most $Cn$
flips and $R\le C\log n$ readings each on the two-edge inputs.
It suffices to handle $L\le(\log n)^2$. Divide the names
in advance into two nearly equal halves. Consider a name
to be expensive on a schedule once it has flipped
$h=\lfloor c\log n\rfloor$ times for a sufficiently small
constant $c>0$ depending on $C$.

For each fixed schedule, at any prefix the bit histories
at the readings of names still below $h$ flips have at most

$$
                    \sum_{j=0}^{h}\binom Rj\le n^{1/3}
$$

possibilities for large $n$. A history starts from the off
setting and changes at most $h$ times. For the inequality
use the binomial bound $(eR/h)^h$ when $h\le R/2$, or
$2^R$ otherwise, taking $c$ small.

We need this count simultaneously at all prefixes. At a
given reading prefix count **all** names with that bit
history, whether already expensive or not. Mark a name
exceptional if its history has fewer than two representatives
in its own half at some prefix while still below $h$ flips.
Only the prefixes ending at readings matter, since history
does not change between them. Across both halves and all
schedules there are at most $2L(R+1)n^{1/3}=o(n)$ exceptions.
Every other name has a distinct twin in its half for any
prefix before it becomes expensive. The twin may depend
on the prefix.

Fix any two nonexceptional names $u,v$, one in each half.
**Some completed two-edge schedule must make both expensive.**
Here is an adversary proving this statement.

Initially supply the readings of two fictitious edges that
contribute whenever $u$ and $v$, respectively, are on.
Until one of the two becomes expensive, every prefix is
consistent with a real two-edge graph. At a reading, use a
twin for each name on the schedule prefix through that
reading. To justify the use of completed schedules, induct
from the empty prefix. Before the reading some real completion
exists, so the next command belongs to one of the counted
schedules. The twin guarantee on that schedule permits the
new reading. Only past readings have to match.

Just before the flip that makes the first name expensive,
say $u$, fix a twin $x$ for its history so far and use
the actual edge $ux$ thereafter. Keep $v$ fictitious.
The same induction applies until $v$ too becomes expensive.
At that flip fix a twin $y$ for $v$ and complete on the
real graph $ux,vy$. The two halves keep the four names
distinct.

The algorithm cannot have stopped while either name was
still fictitious. Choose its twin at termination. The
resulting real graph has a whole edge whose endpoints
agreed at every reading. Adding the joining edge gives
a path with all readings unchanged, by the indicator
formula of FC73. This would force an error. The induction
also cannot run indefinitely since every prefix extends
some bounded schedule.

There are $\Omega(n^2)$ choices for $u,v$. A single schedule
can make at most $Cn/h$ names expensive, covering at most
$(Cn/h)^2$ choices. Thus $L=\Omega((\log n)^2)$, as
required.

## How does the feedback requirement change between the endpoints?

With a linear flip budget we know the answers for logarithmically
many readings and for a reading after every flip. For an
intermediate budget $R$ the same counting argument, when
$R$ is polylogarithmic, allows $h$ of order
$\log n/\log(2+R/\log n)$. Can a controller achieve
$O(\log n+h^2)$ schedules throughout this regime? The two
lower bounds come from different requirements, visiting
enough patterns and resolving two separate pairs of names.
