# Exact deadlines with logarithmic probe addresses

[The hierarchy](deadline-levels.md) · [One deadline](exact-depths.md) · [Checks](check_exact_levels.py)

**DT181.** In the deterministic model of [DT170](deadline-levels.md),
for every fixed $q\ge1$, there are pairs of devices agreeing **exactly**
on the feasibility of every standalone search relation with at most
$q$ distinct output deadlines. Yet a unique total Boolean task takes

$$
 t=\Theta_q(k^q\log k),\qquad D_B(F)=\Omega_q(k^{2q+1}\log k).
$$

Thus the exponent $2+1/q$ survives with stretch one. Probe addresses
take $O_q(\log k)$ bits. There are only polynomially many binary probes
and the private representations have polynomial length.

This answers DT174 and DT175. In [DT182](random-omissions.md)
the same example loses a factor $n=k^q$ in cost when the
caller has private randomness and can retry a conflicting
choice of copy. [DT177](deadline-threshold.md) treats the
growth of $q$ under bounded stretch.

The replacement can choose which stage to delay. Once it starts paying
for the delay, it also gets a cheaper way to read all earlier data.
An early ending can threaten the budget only inside the chosen gap
between deadlines.

## Give each device its part of the answer

Take a complete $k$-ary tree of height $q$ with $n=k^q$ leaves,
$k=2^p$ sufficiently large for fixed $q$. Put one device at each
leaf. For leaf $j$, the heights $s=0,\ldots,q-1$ refer to its
nonroot ancestors, starting at the leaf itself. Take
$$
 R=n^{10},\qquad C=n^{64q},\qquad M=n^{20}
$$
rows, columns and tags. Given a named leaf $a$, call $(j,s)$
active when $j$ and $a$ share their height-$s$ ancestor.

A helper label $x$ names a leaf $a$, a tag and at most $n$ exceptional
triples $(j,s,r)$, each for an active pair with an assigned column.
On an active pair every column is mandatory at an ordinary row.
Only the assigned column is mandatory at an exceptional row.
Nothing is mandatory on an inactive pair.

The local label $y_j$ of device $j$ has the same format restricted
to this $j$, using its own named leaf and tag. Write $x|_j$ for
the corresponding projection. The unique answer is
$$
                         F=[\forall j,\ y_j=x|_j].
$$
Use sorted lists with an explicit count. The sum of the lengths
of the $n$ target projections is $O_q(np)$ because every exception
belongs to just one projection. An individual device label may be
long. Each bit has an index in a fixed padded word, with the count
in a fixed header.

The helper holds $x$ and a column $K_{jsr}$ per triple, mandatory
whenever required for $x$. It permits individual column bits, tag
equality tests, and individual bits of $x$ given a matching tag,
returning zero otherwise. All cost one. Each legal helper combines
with every tuple of legal private device inputs.

## Devices and prices

On device $j$ choose a row $r_s$ at each height and a support $H_s$
of hit columns containing the mandatory columns for $y_j$ there.
**Restrict** $H_s$ to the empty set, any singleton, or all columns.
Write $h_s(c)=[c\in H_s]$.

The device also holds private keys of costs
$$
 m_i=p k^{i+1}\quad(0\le i<q),\qquad P_q,\qquad
 P_s=8p k^s\quad(0\le s\le q).
$$
There are $q$ numbered keys and one final key of cost $P_q$.
A key of cost $d$ is a private value among $d+1$ possibilities.
A unit probe tests a proposed value. There are no bit probes
of the value itself. The key can always be learned in $d$
tests by elimination. For its first $d$ tests or gated
requests an adversary can discard each proposed value
and answer zero, retaining at least one possibility.

Gate $i$ requires supplying all numbered keys through $i$.
Gate $-1$ requires none. Wrong guesses return zero.
A offers the following probes.

* At gate $i=-1,\ldots,q-1$ the price $W_i=2^{q-1-i}$ buys
  any row bit, a tag test, or one flag $h_s(c)$ with $s\le i$.
  At this same price it also buys the tag-conditional data below.
* The **primary** flag $h_s(c)$ is available at gate $s-1$
  for price $P_s$.
* At gate $q-1$ with the additional final key, one unit buys
  one specified tag bit ANDed with $\prod_s h_s(c_s)$ for
  any specified tuple of columns.

**Tag-conditional data.** On a correct proposed tag one can
read a label bit. One can also request a flag at any height or
a product of one flag per height, evaluated using the following
hypothetical supports. Supply at most two witness columns per
height. Use the smallest allowed support containing the mandatory
columns at the actual row and these witnesses. Two distinct
columns force the full support. These probes depend only on
the label and rows, never on the private supports. On an
incorrect tag all return zero.

B provides a separate copy for each pair $(i,c_*)$ of a height
and an omitted column. Copies have independent rows, supports and
keys given the label. Remove the primary flag at height $i$
entirely. Forbid all remaining private flag probes at height $i$
using $c_*$, including products using that column there. The
tag-conditional probes are unchanged. A answers B at the original
costs by using one representation throughout. This gives one
direction of exact transfer.

All prices are realized exactly by one binary word per logical
probe. For a zero reply the word is all zeros. For a one reply
the word has a single one in an arbitrary independent position.
Reading it in full suffices. Conversely a bit solver can receive
zeros until the last distinct position, when its simulator pays
the logical price and puts the reply there. This preserves every
deadline. For fixed $q$ a probe specifies only a bounded number
of polynomial-range indices, key guesses, columns and bit positions.
Even listing all private words costs polynomial space.

## The joint bounds

Use the tournament of DT170. At every nonroot node of height $s$
try one passing representative, buying all prior numbered keys,
reading the row and helper column and asking the primary flag.
A leaf tries its own device. A success passes up with its column
recorded and the same device as representative. At the root one
survivor supplies a tag by the full product probes. Verify the
helper tag and all device tags. Read $x$ and check each projection
against the corresponding local label, reading its header first
and rejecting any wrong count before reading the list. With no
survivor return zero.

If $F=1$, the active path always has a passing representative,
including when a sibling supplies it. The chosen representative
shares this ancestor with $a$, so its local mandatory columns
match the helper. Each height-$s$ node costs $O_q(pk^s)$.
The final step, including all projection checks, costs $O_q(np)$.
Conversely fewer than $P_q$ probes permit delaying all final
keys, fixed rows, all hits, constant helper entries and failed
tag guesses. Two fresh tags allow opposite answers with no
exceptions.

On B consider fewer than $T=n^2kp$ probes. On first touching
any copy $(i,c_*)$ on device $j$, assign a fresh height-$i$
row for $(j,i)$ whose helper entry is neither reserved nor
queried. Reserve $c_*$ there. Use other rows one, all other
heights all hits, and answer row probes consistently. The
helper uses column one by default. There is room since $2T<R$.
Reject tag guesses, including all tag-conditional requests.
For each copy delay key $i$ for its first $m_i$ key tests or
dependent probes, then activate the copy. Other keys may be fixed.
After activation use a surviving key with all visible flags at
height $i$ zero. Work at the logical prices here. A shorter
binary strategy would also yield a weighted one by the word
simulation above.

Each activation costs at least $m_i$. A random named leaf
makes $(j,i)$ active with probability $k^i/n=m_i/(nkp)$.
Some choice therefore makes fewer than $T/(nkp)=n$ activations
active. Use exactly their reserved triples as exceptions.
At an active pair an activated copy may put its only hit at the
omission, and elsewhere the selected height may be empty.
An unactivated copy can use all hits, since its selected flags
were hidden. All representations are legal. Two tags avoiding
every guess let us use $x|_j$ everywhere and then change just
one device's tag without changing any reply.
This proves the lower bound.

## Preparing an arbitrary standalone test

Take a successful weighted A solver. We may assume depth
$D<n^{22}$. It costs at most $H=O_q(n^{20})$ to learn the
label by guessing all tags then reading the local label
through gate $-1$. Sort the deadlines, including an initial
zero. At the first consecutive gap of size at least $H$, cut
just before any probe that would pass the smaller endpoint.
Every reachable continuation there returns an output with
deadline at least the larger endpoint. Read the label and
choose an output of a legal continuation for that label.
If there is no such gap the last deadline is already below $qH$.
In either case the depth is at most $qH<n^{22}$.

Simulate every A key by its deterministic delay, freezing
a surviving value after the requisite number of probes, with
fixed tie breaking. On a probe requiring several keys, if a
frozen key is wrong return zero. Otherwise if any required key
is still unfrozen, charge just one such key by rejecting its
guess. Only when all are frozen and correct is a probe
**effective**. Simulated key tests and ineffective replies
cost nothing. Buy a real B key when needed to pass through an
effective request, translating the supplied keys. Each frozen
key has a disjoint set of simulated probes covering its cost.

If all deadlines are below $P_q$, use all hits on any B
copy's actual rows. The final key cannot be exhausted.
Effective private flags are known and all row, tag and
tag-conditional probes pass through at their own gate
and price. Their replies agree with the all-hit choice since
the hypothetical supports ignore the private ones. Each
needed real key is funded by its simulated delay.

Otherwise there is an empty interval $[P_i,P_{i+1})$ among
the $q$ possibilities. Choose this height $i$.

## Why one omission suffices

For each tuple of rows trace the solver with failed tag tests,
zero tag-conditional replies and zero conditional tag bits.
For each height specify the position of the first affirmative
private flag reply, if any, and whether its support is all
columns or just that first hit. This determines all private
flag replies on the trace, even if the choices are provisional.
Truncate impossible histories at the budget. Choose $c_*$
outside all height-$i$ private columns on these traces, including
full product probes. There are at most
$$
                 R^q(2D+1)^q D<C
$$
such mentions. Use copy $(i,c_*)$.

Follow the solver on that copy. Until a successful tag test,
a positive tag-conditional reply or a positive conditional tag
bit, the real trajectory is on a trace. A positive conditional
tag bit gives a visible hit at height $i$. Since its support
is a singleton or full, the omitted flag now equals the flag
at **any other visible column distinct from that hit**. Substitute
such a column everywhere, including products.

If a tag test or tag-conditional probe succeeds first, the
tag is known. Replace each support by the smallest allowed
one containing its mandatory columns and all previous affirmative
private flag replies at that height. Two observed distinct
hits suffice to record a full support. These new supports are
subsets of the old ones and preserve all previous replies,
including zero conditional tag bits. Simulate future private
flags by tag-conditional probes with these witnesses, passing
through any original tag-conditional probes unchanged. A
conditional tag bit now requires at most one product probe
since the tag is known and $W_{q-1}=1$. Thus every simulated
data probe still costs at most its original price.

## Paying exactly

Before the first step whose completion reaches $P_i$, use the
original prices. No primary flag at height $i$ can yet have been
used. Starting with that step, buy all numbered keys through
$i$, and handle lower data at gate $i$ whenever cheaper.
An effective primary at height $i$ is now available too.
Any path reaching this step has deadline $d\ge P_{i+1}=8m_i$.

If any effective probe requires the numbered keys through $i$,
the disjoint saved probes fund all those keys. All other keys
are bought only when funded. Each remaining simulated probe
costs at most its original price, so the deadline holds.

Otherwise the only effective probes after startup are data
at earlier gates, including primaries through $i$. Every one
now costs at most half its original price, since
$W_i=W_{i-1}/2$ and $P_0\ge2W_{-1}$ for large $k$.
All other probes cost nothing to simulate. The total cost is at most
$$
             P_i+\sum_{j=0}^i m_j+d/2
             \le P_i+2m_i+d/2\le d
$$
for $k\ge 8$. This works even when no further probe is made.
