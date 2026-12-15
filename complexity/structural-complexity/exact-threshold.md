# The logarithmic threshold survives exact agreement

[Bounded stretch](deadline-threshold.md) · [Exact prices](exact-levels.md) · [Private paths](private-paths.md) · [Checks](check_exact_threshold.py)

**DT184.** In the finite deterministic binary model of DT170,
even requiring **identical feasibility** for all standalone search
relations with at most $q$ distinct positive integer output deadlines,
any $q=q(t)=o(\log t)$ permits a total Boolean task with
$D_A(F)=t$ and $D_B(F)/t^2\to\infty$. The examples exist at every
sufficiently large integer $t$. DT170 gives the converse quadratic
guarantee for $q\ge c\log t$ with fixed $c>0$.

Prices that decrease at each stage allow a replacement to pay exactly
for a delayed start. But a late discount can expose many earlier
flag tests cheaply. The labels below permit different rows to have
different densities. A large discount requires a correspondingly large
initial payment. Use it to pay for a sparser row where one prescribed
hit costs more and many prescribed misses cost less.

We use unrestricted finite probe menus and free local computation.
The construction does not give the short addresses of DT181.

## Parameters and public tables

All logs are binary. Take $q\ge1$, $k=2^p\ge16$, $n=k^q$,
and an integer $2^q\log n\le s\le n^2$. Set
$$
 A_0=1024,\quad T=\lfloor n^2 k s^2/p\rfloor,\quad
 U=n^8,\quad R=C=n^{14}.
$$
Thus $T\le n^7$. Constants below are absolute for large $n$.

Use $n$ devices indexed by $a=1,\ldots,n$. At height $i<q$,
the interval starting at $a$ covers the next $k^i$ positions
including $a$, clipped at $n$. A label names a position, an index
of $8ns$ bits and a tag in $[n^{30}]$. The index specifies a public
binary matrix with $R$ rows and $C$ columns for every $(a,i)$.
Rows are identified by $(a,i,r)$. Every row contains a one.
At an interval containing the named position, called active, its
ones are mandatory hits. Elsewhere nothing is mandatory.

The public matrices can realize the following prescriptions.
Require $D_0$ rows to be all ones. In each of some other distinct
rows $e$ prescribe one specified one and $Z_e$ specified zeros
disjoint from it. Choose an integer $\ell_e\in[0,q-1]$ for each.
One index suffices whenever
$$
         D_0/k+\sum_e (p+\ell_e+Z_e/(k2^{\ell_e}))\le ns.       \tag{1}
$$

Indeed sample independently for each index and row. Use all ones
with probability $1-1/k$. Otherwise choose $\ell$ with probability
at least $2^{-\ell-1}$ for each $0\le\ell<q$ (put the tail at
$q-1$), and use independent ones of probability $1/(k2^\ell)$.
Replace empty rows by all ones. A specified row $e$ succeeds with
probability at least
$2^{-2p-2\ell_e-1}(1-1/(k2^{\ell_e}))^{Z_e}$.
The repair does not affect this event. As $-\log(1-z)\le3z$
for $0\le z\le1/2$, any prescription satisfying (1) succeeds
with probability at least $2^{-3ns}$ per index. Failure for
every index has probability at most $\exp(-2^{5ns})$. There are
only $2^{\mathrm{poly}(n)}$ prescriptions. Fix a successful collection.

## A and the helper

The helper holds label $x$ and a column for each row, mandatory
whenever required by $x$. Use a separate binary block of threshold
$A_0 s k^i$ per column entry at height $i$. As in [DT53](gates.md),
a threshold-$d$ block encodes at most $d$ payload bits in $8d$
binary coordinates. All coordinates recover the payload. Under
uniform encoding of a fixed payload any $d-1$ coordinates are
independent fair bits. In particular any such assignments extend
to every payload. One construction uses a binary $d$ by $8d$
syndrome matrix with all nonzero row combinations of weight at
least $d$. Different blocks have independent choices. Helper
coordinates and full-label equality tests cost one.

A device at $a$ with label $y$ independently chooses one row at
each height and flags $h_i(c)$ containing all mandatory hits there
for $y$. Extra hits are allowed. Use the prices
$$
 P_i=8 A_0 s k^i\ (0\le i\le q),\qquad
 m_i=A_0 s k^{i+1}\ (0\le i<q),\qquad
 W_j=2^{q-1-j}\ (-1\le j<q).
$$
There is a numbered key of cost $m_i$ at each height and a
backup key of cost $U$. A key of cost $m$ has $m+1$ possible
values. One may test a proposed value for one probe. A gate at
tier $j$ requires supplying every numbered key through $j$,
none for $-1$. Wrong guesses return zero. The following are
the ordinary data accessible at price $W_j$.

* Any row bit or full-label equality test.
* At height $i$ with $j\ge i-1$, any coordinate of the block
  storing $h_i(c)$, of threshold $d_i=2P_i/W_{i-1}$.
* At tier $q-1$, any coordinate of a block for a full tuple
  $(c_0,\ldots,c_{q-1})$, with threshold $d_q=2P_q$. It stores
  the label if all indicated flags are one, and a blank otherwise.

Round $d_i$ up to an integer if necessary. Use **one** block
per height-column pair, shared across tiers, and separate blocks
per full tuple. The label length $L=8ns+31\log n$ fits in $d_q$.
A backup probe supplies all numbered keys and the backup key
and requests any one Boolean predicate of the label for unit cost.

As in DT181 any positive integer price means a separate binary
word per logical probe, all zero for zero, and a single one at
an arbitrary independent position for one. Full reading suffices.
Conversely give zeros until the final distinct position and pay
the logical price there. We can work with logical prices throughout.

The joint task is equality of the helper and all device labels.
Starting at $a=1$, try heights in order on that device.
Read the row, the helper column and its flag using the first
available tier $i-1$, buying the needed keys by elimination.
A failure at $i$ skips to $a+k^i$. A full success supplies a
label by reading the tuple block. Verify it everywhere. If the
start passes $n$ return zero. Under equality no failed interval
can contain the named position.

Work through a failure at $i$ costs $O(P_i)$, since the
row bits cost $O(2^q\log n)=O(s)$ each time and the other
costs grow geometrically. Total advance is below $2n$.
A success and verification cost $O(ns)$. Conversely for fewer
than $P_q$ probes use fixed rows, all hits, a fixed index and
position with legal helper entries, hidden backup keys, zero
tuple coordinates and failed guesses. Two fresh tags permit
both outcomes. Thus $D_A(F)=\Theta(ns)$.

## B and exact deadlines

A cost-$m$ key can hide its first $m$ tests or dependent requests
by rejecting the proposed values and then freezing any survivor.
Use deterministic tie breaking. Simulate A keys virtually.
On a request with a wrong frozen key give zero. Otherwise
charge one still-unfrozen required key if there is one, rejecting
its guess. Only a request with every required key frozen and
correct is **effective**. Simulated key tests and ineffective
requests require no observations. Each frozen key has been paid
for by disjoint simulated probes.

We need only A trees of weighted depth at most $D=n^{10}$.
Indeed learning the label by backup costs $H=U+\sum_i m_i+L$.
Sort the at most $q$ deadlines, prepending zero. At the first gap
of at least $H$, stop before a probe would cross its smaller
endpoint. Learn the label and choose any output of a legal
continuation for it. All reachable continuations meet deadlines
at least the larger endpoint. In either case, including no such
gap, the depth is at most $qH<D$.

For each such A tree and each $i<q$, B has its own independent
table given the true label. It has its own physical keys of all
the above costs. Run the virtual key rule in the tree. At each
effective ordinary data node store one bit. Following these bits
from the root must agree with the ordinary data of one legal A
input of the true label, through a leaf or just before the first
effective backup probe. Off-path bits are arbitrary. Whether a
node needs a bit is determined by its address and the virtual
rule. Branches inconsistent with that rule may be pruned.

A node requesting ordinary tier $r$ can be read with the table's
physical keys at any tier $j\ge r$ for $W_j$. If completing that
A probe reaches cumulative cost $P_i$ or more, also require
$j\ge i$. Any node may be addressed directly. Each table also
allows physical key tests and the backup predicate interface.
B additionally allows ordinary equality tests at each tier
through a separate set of numbered keys.

A simulates B at unit stretch. Use the actual keys for every
physical copy and the correct ordinary A data even off path.
The higher tier offered on B is also available on A, since
the same coordinates are shared. The virtual key choices along
each realized path are compatible with one A input because
ordinary data are independent of keys.

Conversely, if all deadlines are below $P_q$, use fixed rows,
all hits with fixed flag encodings, and zero tuple coordinates.
The tuple blocks remain below threshold and backup is impossible.
Pass effective equality tests through at their price, buying
real keys from the virtual savings.

Otherwise some $[P_i,P_{i+1})$ contains no deadline. Follow
the corresponding table. Before reaching $P_i$ use the original
prices. At the first step reaching or crossing $P_i$, buy all
physical keys through $i$, and use tier $i$ for earlier data
whenever cheaper. Other keys are purchased as needed from their
virtual savings. At an effective backup, all keys are funded.
For each label choose a canonical continuation of the observed
A history compatible with that label whenever possible. Each
subsequent reply is a predicate of the label, available by backup
for one probe. This continues a legal path at the original prices
or less, even if many deadlines are present.

If any effective A request requires the keys through $i$, all
purchases are thus funded. Otherwise after crossing $P_i$ all
ordinary effective data have earlier tiers and cost at most
half price. A path reaching the crossing has deadline
$d\ge P_{i+1}=8m_i$. Its cost is at most
$P_i+2m_i+d/2\le d$. Shorter paths need no extra payment.
This proves exact agreement.

## Keeping a short part of a private path

Consider a deterministic B algorithm of cost less than $T$.
Reject equality guesses. Delay the physical keys independently
with the rule above, charging backup requests to the backup
key first so they never succeed. Answer helper blocks by zeros
until their threshold of distinct probes, then commit to the
reserved column or column one and complete consistently.
Call this a paid lookup.

On first touching a table of index $i$ at device $a$, choose
a fresh row at $(a,i)$ avoiding reservations and paid lookups.
There is room since $2T<R$. Use row one at other heights.
Provisionally put all flags zero at height $i$ and all others
one. Use independent uniform encodings for height-$i$ flags
and all final tuple blocks, and fixed encodings elsewhere.
Trace the whole provisional path up to a leaf or the first
effective backup. Reserve a helper column at the fresh row
outside every height-$i$ column in its flag and tuple probes.
This is possible since $D<C$. Use the same provisional data
even off the path. In particular only coordinate replies for
height $i$ or final tuples depend on this table's random seed.

For each table retain the shortest path segment deciding the
status of every node queried with correct physical keys.
For each such address keep its common prefix with the path
plus the next path reply, which is either the requested reply
or a turn away. Take the longest such segment. Empty is allowed.
All off-path replies remain free. Call a block heavy if the
segment reads at least its threshold of distinct coordinates
on effective virtual requests. Count only height-$i$ flag
and final tuple blocks. Denote this count by $Z$.

**Local prefix bound.** Some provisional run simultaneously
satisfies
$$
                   Z\le 128(r+\log n)/d_i                 \tag{2}
$$
in every touched table, where $r$ counts the actual correct-key
B queries to this table's height-$i$ flag or final tuple bits.

To prove it, give independent random tapes to tables in order
of first touch. Fix one such ordinal and all other tapes.
The identity of its table, if reached, is then fixed before
its own tape is used. Guess its reserved column ($C$ choices),
$r$ and the string of these $r$ binary replies. This determines
the entire external interaction, including requests to other
tables. The other tables' reservations use their own tapes.
No information from the chosen tape can enter by any other
route. Pad impossible histories within the budget as needed.

Guess one of at most $T$ queries responsible for the longest
segment. If (2) fails, follow its address to the first node
where the initial segment would contain
$h=\lfloor128(r+\log n)/d_i\rfloor+1$ heavy blocks.
If none exists the event is impossible. Otherwise the actual
path has to match every preceding turn of this address.
In each of those blocks at least $d_i-1$ distinct coordinates
are prescribed before the final turn, as $d_q\ge d_i$.
Their joint probability is at most $2^{-h(d_i-1)}$ by the
independent block encodings. This bound does **not** condition
on the guessed transcript or reserved column being correct.
Taking a union bound over ordinals, addresses, columns and
reply strings gives at most
$$
               T^2 C\sum_{r=0}^T 2^r 2^{-64(r+\log n)}<1.
$$
Fix such a run.

## Paying for a low density

Call a table activated if its physical key $i$ exhausted its
delay. In an unactivated table all correctly read nodes complete
before $P_i$. On such a prefix even the virtual key $i$ cannot
be exhausted, since $m_i>P_i$. Thus all effective height-$i$
flags there cost $W_{i-1}$ per coordinate and none is heavy.
Final tuple data cannot be effective there. All hits are legal
after completing the lighter blocks.

For an activated table let $P$ be the probes spent on it and
$j$ the maximum of $i$ and all tiers at which a node was read
with correct physical keys. Put $\ell=j-i$. Then
$$
 P\ge m_j=k^\ell m_i,\qquad r\le P/W_j.
$$
Each heavy block requires one zero at the selected height,
counting a tuple by its height-$i$ column. Repeated columns
only reduce the number of constraints. The reserved column
is different from every one of them. Using (2),
$d_i\ge2P_i/W_{i-1}$, $W_{i-1}=2^{\ell+1} W_j$,
and $W_j\log n\le s\le P$, we get
$$
      Z/(k2^\ell)\le256P/(kP_i)=32P/m_i,\qquad
      p+\ell\le pP/m_i .
$$
Hence the row costs at most $33pP/m_i$ in (1).

Pick a uniform tentative named position. Interval $(a,i)$ is
active with probability at most $k^i/n=m_i/(A_0 s n k)$.
At each active activated row impose the preceding prescription.
Require all ones at each other paid active helper row. Each
paid lookup costs at least $A_0 s k^i$. Thus the expected
left side of (1) is at most
$$
           \frac{(33p+1)T}{A_0s n k}<ns.
$$
Choose a position and an index that work. Complete all helper
entries respecting reservations where required. For any unpaid
unactivated reservation not required by the prescription, the
helper block is still below threshold and can use any mandatory
column. Avoid all label guesses in the external run and traced
paths by choosing two fresh tags, possible since
$T+TD<n^{30}-2$.

Use the first label everywhere. In an activated table take
height-$i$ flags to be the mandatory hits, empty if inactive.
All heavy blocks retain their provisional payloads. All lighter
blocks can change while preserving every retained coordinate.
Complete remaining paths with legal data. A second tag on one
device gives the opposite answer without changing any observed
bit. Hence $D_B(F)\ge T$.

## Every sufficiently large budget

Let $C_0$ be an absolute integer upper bound on $D_A(F)/(ns)$.
For given $q=q(t)=o(\log t)$ take
$$
 p=\left\lfloor\frac{\log(t/(4C_0\,2^q\log t))}{q}\right\rfloor,
 \quad n=2^{pq},\quad s=\lfloor t/(C_0 n)\rfloor.
$$
Then $p\to\infty$, $\log n=(1-o(1))\log t$,
$2^q\log n\le s\le n^2$ and $ns=\Theta(t)$.
Pad to exact depth $t$ by XOR with independent helper parity
as in DT177. The ratio to $t^2$ is at least a constant times
$k/p\to\infty$. No device test changes.
