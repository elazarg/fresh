# How many deadlines does a caller need?

[DT78](many-devices.md) · [Exact search costs](exact-depths.md) · [Checks](check_deadline_levels.py)

A deadline specifies **when a particular answer must be available**.
A search test can have many valid answers for the same input.
Giving every answer the same deadline tests ordinary worst-case
cost. Two deadlines test whether one strategy can promise some
answers early while retaining the option of working longer on others.

## DT170 · The sharp exponent with a bounded number of deadlines

Use the deterministic model of [DT78](many-devices.md). Each
device has a private representation of a label. The devices and
an unchanged helper can be combined in every possible way.
Probes have binary replies and unit cost, with free local work
and finite but unrestricted probe menus.

Fix $q\ge1$. For every device and every standalone search
relation, assign a positive integer deadline to each permitted
output, using at most $q$ distinct values. Suppose that whenever
A has a strategy always returning a valid output by its deadline,
B has one meeting those deadlines multiplied by $K\ge1$.
The strategy can depend on the entire test.

**Theorem.** For a joint task with a unique output and source
depth $t\ge1$, simultaneous replacement costs at most

$$
                      O(Kt^{2+1/q}).
$$

For every fixed $q$ this exponent is necessary even for a
total Boolean task. There are families with $K=2$, unit transfer
in the reverse direction, and

$$
 D_B(F)=\Omega_q\left(\frac{t^{2+1/q}}{(\log t)^{1+1/q}}\right).
$$

The exponent still holds with $K=1+o(1)$, losing one additional
logarithm in this lower bound.

| Distinct deadlines available in each test | Sharp exponent under bounded-factor transfer |
|---|---|
| 1 | 3, even with [exact standalone equality](exact-depths.md) |
| 2 | $5/2$ |
| 3 | $7/3$ |
| Any fixed $q$ | $2+1/q$ |
| $\lceil\log_2(2t)\rceil$ | 2 |

The last row uses the uniform upper bound and the [quadratic
example](private-paths.md) respecting individual deadlines.
[DT181](exact-levels.md) now attains every fixed-$q$ exponent
with exact preservation and logarithmic probe addresses.
[DT177](deadline-threshold.md) settles the growth rate of $q$
needed for a quadratic guarantee under bounded stretch.
[DT184](exact-threshold.md) gives the same threshold under
exact agreement. [DT183](hidden-rows.md) shows the sharp
exponent persists even for a randomized joint caller when
the standalone tests are deterministic.

### What two deadlines miss

Take $k^2$ devices in $k$ groups of $k$. Ignoring a common
logarithmic factor, the caller makes $k^2$ attempts costing
one each, promotes at most one success per group for a second
test costing $k$ each, then spends $k^2$ on one final check.
All three stages fit in order $k^2$ probes.

A standalone test that needs the last stage has at most one
earlier deadline left. The replacement can charge either $k$
for entering the first stage or $k^2$ for entering the second,
choosing whichever jump is invisible to that test. The hard
part is allowing the joint caller to choose freely between
these options on every device. A second-stage delay affects
$k$ times as many possible active leaves but costs $k$ times
as much. This balance is the counting argument behind the
lower bound of order $k^5$ up to logarithms.

### Upper bound by rounding

The timing proof of DT78 uses only deadlines $s\in[1,t]$, the
actual positive stopping depths of a local strategy. Round each
up to the first covering value among $\lceil t^{j/q}\rceil$,
$1\le j\le q$. This is at most $2t^{1/q}s$. Thus every test in
that proof transfers with stretch $2Kt^{1/q}$. Its bound
$O(Kt^{1/q}t\log(2M))$ for $M$ source leaves proves the claim
since $M\le2^t$.

A matching caller must exploit many scales in one run. Repeating
an example with two prices would leave both visible to a test
with two deadlines.

### A tournament of representatives

Let $k=2^p$ tend to infinity, $n=k^q$, and $w_i=p k^i$ for
$0\le i\le q$. Take a complete $k$-ary tree of height $q$,
with one device at each leaf. Leaves have height zero. Use
$R=C=n^{10}$ rows and columns, a cutoff $U=n^6$ and $n^{20}$
possible tags. Take $b=1$ or $b=p$. We will obtain stretch
$K=1+1/b$ and target lower bound $T=n^2kp/b$.
For fixed $q$ and large $k$ we have $2bT<U$, $2T<R$, $U<C$,
and $TU+T+2<n^{20}$.

A label $y$ names a leaf, a tag and at most $n$ exceptional
pairs $(v,r)$, each with an assigned column. The nodes $v$
lie on the path from that leaf up to but excluding the root.
Call this path active. At an active node all columns are
mandatory at an ordinary row and just the assigned column
is mandatory at an exceptional row. Inactive nodes have no
requirements. Sorted padded labels take $L=O_q(np)<U$ bits.

The helper holds a label $x$ and a column $K_{vr}$ at every
nonroot node and row, mandatory when $v$ is active for $x$.
It permits individual column bits and full-label equality
tests. On every device both versions permit full-label equality
tests. The answer required is $[x=y_1=\cdots=y_n]$.
Tags supply many labels with the same mandatory positions.

A key of length $d$ permits reading individual key bits, or
naming a key and requesting one specified protected bit.
Wrong guesses return zero. The first $d$ probes to this
interface can hide the whole protected table. Retain the
larger half of possible keys on a bit query, or reject the
supplied key and remove it. Before each such query at least
two choices remain. Freeze any survivor thereafter. See
[DT81](hidden-bank.md).

### A, the original device

At a leaf take its nonroot ancestors, including itself,
$v_0,\ldots,v_{q-1}$. At each height $i<q$ independently
choose a row $r_i$ and flags $h_i(c)$ including every mandatory
hit there for the device's label. Extra hits are allowed.
An independent $w_i$-bit key protects

* each bit of $r_i$,
* for any specified columns $c_0,\ldots,c_i$, the bit
  $\prod_{j=0}^i h_j(c_j)$.

A final $w_q$-bit key protects individual label bits, each
ANDed with the full product through $q-1$ at specified columns.
These and the common probes are the entire interface. The
product prevents bypassing a miss by jumping to a higher node.

Process the nodes from the leaves up. At each leaf try its
own device. At each higher nonroot node try **one** passing
representative from any child if one exists. Buy the current
key and row, consult $K$ there, and test the product extending
the representative's successful column list. Pass it up on
success. At the root any survivor gives the entire label via
the final key. Compare it with all devices and the helper.
With no survivor answer zero.

If all labels equal $x$, the active leaf passes. Its parent
receives a candidate. Even a different child's representative
will pass there, since this node is active for **every**
device's label and the helper column is mandatory. Induction
gives a candidate at the root. This proves correctness despite
arbitrary extra hits.

There are $n/k^i$ nodes at height $i$, each costing $O_q(w_i)$,
including row and column bits. The final step costs $O_q(np)$.
Thus $t=O_q(np)$. Conversely delay the final keys,
choose fixed rows with all flags one and constant helper
entries, and reject full-label guesses for fewer than $w_q$
probes. Fresh tags permit either answer with no exceptions.
Hence $t=\Theta_q(np)$.

### B, the replacement

For every binary A probe tree with no repeated probe on a path
and every $i<q$, B provides a separate table as in [DT56](private-paths.md).
Each internal node has a bit. Following these bits from the root
must give a path realized by some A representation of the true
label. Off that path the bits are arbitrary. Different tables
are independent given the label. There are finitely many such
trees since the probe menu is finite. Repeated probes can
always be removed from a solver without hurting any deadline.

Number the probes on a path starting at one. At depths through
$w_i$ the bits at **all** nodes are individually readable.
Positions $w_i+1$ through $U$ share a new key of length
$w_{i+1}/b$. All positions beyond $U$ share a separate key
of length $T$. Both keys are private to this table. Each
protected probe requires just its region's key. The caller
can jump directly to any node, even very deep in the tree.

A simulates B at unit cost by taking all new keys zero and
putting the reply to the indicated A probe at every node, using
the actual A input throughout. This respects all deadlines.

For the forward direction fix a successful A tree with at most
$q$ deadline values. If all are at most $w_q$, simulate fixed
rows, all hits, fixed lower keys and the delay strategy for
the final key. Pass equality tests through.
This gives a legal path for the true label at its original cost.

Otherwise one deadline exceeds $w_q$. At least one of the $q$
disjoint intervals

$$
                      (w_i,w_{i+1}],\qquad 0\le i<q
$$

contains no deadline. Follow that index's table for the A tree
and buy each key only if its region is reached. On paths
ending by $w_i$ the cost is unchanged. For a path ending in
the middle region the deadline $d$ must exceed $w_{i+1}$, so
the overhead is $w_{i+1}/b\le d/b$. A path reaching the last
region has $d>U$, so both keys together cost at most $2T<d/b$.
This proves the transfer even with very late deadlines.

### An adversary against every interleaving

Consider fewer than $T$ B probes. Reject full-label guesses
and use column one on the first touch of a helper entry unless
it was reserved. Delay each last-region key independently. None
can be exhausted, so arbitrarily deep queries will never
constrain that part of any table. Keep all answers consistent.

For each touched table of index $i$, fix the path through the
first $w_i$ positions or up to its earlier leaf. Use the
following provisional A replies.

* At heights below $i$ use row one, all hits and fixed keys.
* At heights $i$ and higher, including the final key, use
  the key delay. Reject label guesses.

All delays last through this prefix. Fill the other shallow
nodes with zeros. These replies can be served in any order.
Delay the middle key independently. After $w_{i+1}/b$
probes to that key or its region **activate** the table and
freeze a key.
A table without deeper nodes may omit the key.

On activation choose a fresh row at this device's node $v_i$,
whose helper entry is neither touched nor reserved. Complete
the A path up to a leaf or position $U$. Freeze surviving simulated
level keys, keeping all earlier replies. Use all misses at
height $i$, all hits elsewhere, fixed other rows consistent
with the prefix and negative label guesses. Every product
from height $i$ on is zero. Record all columns in position $i$ of **any** product
or conditional bit request on this path. Reserve the helper
entry at the fresh row to a column outside the list. At most
$U<C$ columns were named. Fill middle off-path bits with zeros.
No earlier table probe constrained these bits. At most $T$
rows were touched by helper probes and at most $T$ selected
by activations.

Let $a_v$ count activations choosing a row at node $v$. Each
costs $w_{i(v)+1}/b$ probes to its own key, where $i(v)$ is
the node's height. A uniform leaf's path contains $v$ with
probability $k^{i(v)}/n$. Its expected number of reservations is

$$
 \sum_v a_v k^{i(v)}/n
   =\frac{\sum_v a_v w_{i(v)+1}/b}{nkp/b}
   <\frac{T}{nkp/b}=n .
$$

Pick a leaf with fewer than $n$ reservations on its path.
Make this leaf active for $x$ with precisely those exceptions
and their reserved columns. The helper is legal. Choose a
tag avoiding all guesses in the actual run and in every
touched table's traced path, including provisional prefixes.
At most $T+TU$ guesses matter.

Use $x$ everywhere. At each activated table whose selected
node is active, put the mandatory hit at the reserved column.
No path reply changes. All remaining levels admit all hits.
Unactivated tables admit all hits throughout with surviving
keys and their provisional prefix. Extend any unfinished path
using a legal A input. Untouched tables are free. Changing
one device to a second fresh tag permits the opposite answer
with exactly the same transcript, by completing private choices
anew. Thus $D_B(F)\ge T$. Substituting $t=\Theta_q(np)$
and $k=n^{1/q}$ yields the claimed bounds for both $b$.

### What separates adjacent tests

A test using $q$ deadlines leaves one price interval available
for the extra delay, unless its entire result can already be
simulated without any table. The caller exploits all intervals
in one computation. These devices therefore cannot transfer all
tests with $q+1$ deadline values at any bounded stretch.
Applying the upper bound at $q+1$ to the family with $b=1$ forces
stretch at least

$$
            \Omega_q(t^{1/(q(q+1))}/(\log t)^{1+1/q}).
$$

The table menu can be enormous. No efficient compilation
algorithm follows. [DT181](exact-levels.md) gives both exact
deadline preservation and logarithmic probe addresses using
a different construction.

## DT176 · When can one guarantee quadratic cost?

The difference between a sharp **exponent** and a uniform
quadratic bound matters when $q$ grows. For any constant
$0<c<1/2$, even testing

$$
                \left\lfloor c\frac{\log t}{\log\log t}\right\rfloor
$$

distinct deadlines per problem can leave $D_B(F)/t^2$ unbounded.
All logs here are binary. This holds with stretch tending to one.
In contrast any fixed positive multiple of $\log t$ deadlines
suffices by the rounding bound at bounded stretch.

To see this, keep the family above with $b=p$ and allow $q$
to grow. The estimates are uniform. There are fewer than $2n$
nodes and $\log n=pq$. A label uses $O(n\log n)$ bits and the
parameter inequalities follow from $k\le n$ and $p\le\log n$.
The source spends at most $O(n\log n)$ on all row and helper
bits combined. Summing key lengths over the $q$ nonroot
heights gives exactly $qnp=n\log n$ if every node is tried.
The final step also costs $O(n\log n)$. Consequently

$$
     pn\le t\le C_0 n\log n,\qquad
     \frac{D_B(F)}{t^2}\ge\frac{k}{C_0^2(pq)^2}
$$

for an absolute constant $C_0$.
Choose $c<\alpha<1/2$ and $q=\lfloor 2^{\alpha p}\rfloor$.
The ratio diverges since $k=2^p$. Meanwhile
$\log t=(1+o(1))pq$ and $\log\log t=(\alpha+o(1))p$,
so the number of tested deadlines in the display is eventually
below $q$. All those tests transfer by the preceding construction.

### Is the extra logarithm needed?

[DT177](deadline-threshold.md) shows that no fixed multiple
of $\log t/\log\log t$ suffices. By skipping intervals and
compressing the constraints on the active position it obtains
a superquadratic ratio for every $q=o(\log t)$.
