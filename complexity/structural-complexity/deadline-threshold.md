# A quadratic guarantee needs logarithmically many deadlines

[The fixed-deadline hierarchy](deadline-levels.md) · [Weighting conflicts](many-devices.md) · [Checks](check_deadline_threshold.py)

**DT177 is resolved.** A search test can require some outcomes
early while allowing longer for others. Let it use at most $q$
distinct deadlines. To guarantee a quadratic cost after many
independent substitutions, the number of prices for time must
grow as $\log t$, where $t$ is the original probe budget. This
holds even if the percentage delay allowed in the tests tends
to zero along the hard examples.

The [previous construction](deadline-levels.md) paid for every
height of a tree. It also wrote down every exceptional row
separately. Both expenses matter here. The caller below skips
an interval of candidates whenever a test fails. A short label
selects one of a fixed collection of tables to meet many
constraints at once.

## DT177 · The threshold

Keep the deterministic binary model of [DT170](deadline-levels.md).
Every legal private representation of every device combines with
every other and the helper. The caller needs a unique answer.
Local work and probe descriptions are free. Every standalone
search relation on an individual label transfers from A to B
with stretch $K$ for **every assignment of at most $q$ distinct
positive integer output deadlines**. This means that the existence
of a successful A strategy implies the existence of a B strategy
returning each answer by $K$ times its assigned deadline.

All logarithms below are binary. Write $t$ for the source depth.

* If $q\ge c\log t$ for any fixed $c>0$ and $K$ is bounded,
  the replacement depth is $O_c(Kt^2)$, by DT170.
* For **any** integer $q=q(t)\ge1$ with $q=o(\log t)$, there
  are examples at every sufficiently large $t$ with
  $D_B(F)/t^2\to\infty$. They have a single total Boolean answer,
  unit stretch from B back to A and $K=1+o(1)$ from A to B.

In particular no constant multiple of $\log t/\log\log t$
suffices. The second assertion concerns bounds deduced from
bounded stretch. For fixed $q$, [DT181](exact-levels.md)
also attains the sharp exponent with exactly preserved
deadlines and logarithmic addresses.

### A quantitative family

Take integers $p,q\ge1$, $k=2^p$, $n=k^q$, and any integer
$s$ with $\log n\le s\le n^2$. For a power of two $1\le b\le k$
we obtain, with absolute constants for all large $n$,

$$
 t=\Theta(ns),\qquad K=1+3/b,\qquad
 D_B(F)\ge T=\left\lfloor\frac{n^2 k s^2}{bp}\right\rfloor .
$$

Thus the ratio to $t^2$ is at least of order $k/(b\log k)$.
The parameter $b$ lets us trade some of that ratio for
closer agreement. We return to the choice of parameters below.

### How to encode many promises about a table

Use $n$ devices, at starting positions $j=1,\ldots,n$.
For $0\le i<q$ the interval at $(j,i)$ consists of the
$k^i$ positions starting at $j$, clipped at $n$. A label
specifies a position $a$, an index of $8ns$ bits and a tag
in $[n^{30}]$. Call $(j,i)$ active when its interval contains $a$.
The index selects a public collection of binary matrices,
one matrix per $(j,i)$, with $R=C=n^{14}$ rows and columns.
Every row contains a one. At an active interval its ones
are mandatory hits. At other intervals nothing is mandatory.

We can choose the public data so that the following prescription
always has a solution. Specify

* $D$ distinct rows to have all ones,
* $E$ other distinct rows with one prescribed one per row
  and $Z$ prescribed zeros in total, disjoint from the ones.

Rows are identified by $(j,i,r)$. A single index satisfies
every requirement if

$$
                  pE+(D+Z)/k\le ns.                 \tag{1}
$$

For each index and each row independently, use all ones with
probability $1-1/k$. Otherwise choose each cell independently
one with probability $1/k$, replacing an empty row by all ones.
A fixed prescription has probability at least
$k^{-2E}(1-1/k)^{D+Z}\ge 2^{-3ns}$ of being realized,
since $-\log(1-1/k)\le3/k$. Empty-row repair cannot spoil
the event used for the bound. The chance that all indices
fail is at most $\exp(-2^{5ns})$. There are at most
$2^{\mathrm{poly}(n)}$ prescriptions, so the union bound works.
Fix such public data. Finite search suffices. This extends
[DT52](gates.md) by using two different row densities.

### The probes on A and the helper

Use prices $w_i=128s k^i$, including $w_q=128sn$. The whole
label fits in $w_q$ bits for large $n$. Use the binary blocks of
[DT53](gates.md#dt53--binary-replies). A block of threshold $d$
stores up to $d$ bits in $8d$ probes. Any assignment to fewer
than $d$ positions extends to every payload, and all $8d$
positions recover it. Briefly, take a $d$ by $8d$ binary matrix
whose nonzero row combinations have weight at least $d$, and
allow all words with the required syndrome. Such a matrix exists
by the random matrix bound in DT53. Each block has independent
encoding choices conditional on its payload.

The helper holds a label $x$ and one column $K_{jir}$ per row.
At intervals active for $x$ this must be a one in its selected
matrix. Each entry uses a block of threshold $w_i$. Full-label
equality guesses cost one bit on the helper and on each device.
The required answer is $[x=y_1=\cdots=y_n]$.

On device $j$ with label $y_j$, choose at each $i<q$ a row
$r_i$ and flags $h_i(c)$ including all mandatory hits on that
row for $y_j$. Arbitrary extra hits are allowed. In addition
to guesses, A supplies the following independent blocks.

* At height $i<q$ a block of threshold $2w_i$ contains $r_i$.
* For each column tuple $(c_0,\ldots,c_i)$ a block of threshold
  $2w_i$ contains $\prod_{l=0}^i h_l(c_l)$.
* For each full tuple of $q$ columns a block of threshold
  $2w_q$ contains the label if the full product is one,
  and a blank otherwise.

A block address can name any tuple directly. The product
ensures that a miss at one height suffices to hide all
higher answers on that chain. It is important that different
tuples use different blocks even when their payloads agree.

### The caller skips exactly what a failure excludes

Start at $j=1$. Try the heights on device $j$ in increasing
order. Read the row and the corresponding helper entry, then
test the product extending the successful columns so far.
If it fails at height $i$, advance the starting position by
$k^i$ and begin again on the new device. On passing all
heights, read the label using the successful tuple and verify
it everywhere by equality guesses. If the starting position
passes $n$, return zero.

Under equality, a first failure at height $i$ implies that
the position named by $x$ is outside that interval. Earlier
products on this device succeeded, and the current helper
column would be mandatory inside the interval. Thus no
failure can skip the named position. This proves correctness.

The cost through the failure is at most a constant times
$w_i$, since the prices increase geometrically. The total
advance is less than $2n$ including any final overshoot.
A complete success costs $O(ns)$ as well. In the reverse
direction, for fewer than $w_q$ probes use all hits, fixed
rows, a fixed named position and index, and any legal helper
columns for that choice.
Keep the final payloads hidden and reject guesses. Two fresh
tags permit opposite answers. Hence $t=\Theta(ns)$ uniformly.

### Replacement tables with a price for jumping ahead

For each A probe tree with no repeated probe along a path
and each $i<q$, B provides an independent table. This is a
finite menu. A bit is stored at every internal node. Following
the bits from the root must give a path realizable on some
A representation of the true label. Off that path anything
is allowed. All tables may choose different witnesses.
This is the [private path rule of DT56](private-paths.md).
B also keeps full-label equality guesses.

Each node bit is accessible at its own address. Number probes
starting at one. Protect regions of the table independently.

| Probe numbers | Length of key |
|---|---|
| Through $w_i$ | Free access |
| $(w_i,w_{i+1}]$ | $w_{i+1}/b$ |
| $(u,2u]$ for $u=w_{i+1},2w_{i+1},4w_{i+1},\ldots$ | $u/b$ |

A node testing a label off the selected path is still just
a table bit. It need not equal the true result of that test.
Only nonempty regions are needed. A length-$d$ key permits
probing one key bit or asking for any one bit in its region
with a guessed key, returning zero on a wrong guess. The
first $d$ probes to this interface can hide every protected
bit. On a key-bit request keep the larger half of possible
keys. Reject each guess and remove it. At least two choices
remain before each of the $d$ probes. Freeze any survivor
afterwards.

A can simulate B at unit cost by setting every key to zero
and using its own answers at every table node. Conversely
consider any A solver with at most $q$ deadline values.
Repeated probes can be eliminated. If all deadlines are at
most $w_q$, simulate fixed rows with all hits and fixed block
encodings except for the final blocks. These can answer zero
throughout since their thresholds exceed $w_q$. Pass equality
guesses through. The transcript admits completion at the true
label.

Otherwise one deadline exceeds $w_q$, leaving some interval
$(w_i,w_{i+1}]$ with no deadline. Follow the corresponding
table, reading each key only on entering its region. Paths
ending by $w_i$ pay nothing extra. Any later answer has
deadline $d>w_{i+1}$, so the first key costs at most $d/b$.
The geometrically growing keys sum to less than $2d/b$ on
that path. Thus all deadlines transfer with stretch $1+3/b$.

### Why arbitrary jumps still cost enough

Consider a B computation with fewer than $T$ probes. Reject
full-label guesses. For each helper block give zeros until
its $w_i$th distinct probe, then commit to the reserved
column if any and column one otherwise, respecting earlier
replies. Call this a paid lookup. Delay each region key by
the rule above.

Trace the shallow part of each touched table, through probe
$w_i$ or an earlier leaf. At heights below $i$ use fixed
rows and all hits. At heights $i$ and above answer all
block probes zero. Reject equality guesses. Every block at
height at least $i$ is still below its threshold. Set the
other shallow nodes to zero.

When any region of the table exhausts its delay, **activate**
the table once. Choose a fresh row at $(j,i)$, avoiding
earlier reservations and paid helper lookups. This is possible
since $2T<R$. Trace a provisional path far enough for any
possible future query that could get past a key, through
$2bT$ probes or an earlier leaf. Use the fresh row, keep
earlier replies and continue rejecting guesses. Put all flags
at height $i$ to zero and all others to one. Thus all products
at or above $i$ vanish and all final payloads are blank.
Use consistent block encodings with these values. The earlier
zero probes admit this completion. Fill off-path nodes with
zeros. Reserve a helper column at this row avoiding the
height-$i$ column in every relevant tuple on the traced path.
This is possible since $2bT<C$. The reservation respects any
partial helper block. On reaching other regions use the same
provisional table.

At the end let $P$ be the total number of probes spent on
a particular activated table. We have $P\ge w_{i+1}/b$.
Moreover only its first $2bP$ levels need to be retained.
Every region actually unlocked ends by this depth, even if
queried before earlier regions. Keep the provisional path
up to this bound or its end. An earlier off-path query in
an unlocked region remains off that path. Every region still
within its delay can use a key rejecting all supplied guesses,
so the rest of the path can be completed later.

In the retained segment prescribe zeros at height $i$ only
for tuples whose blocks reached their thresholds there.
There are at most $bP/w_i$ such columns. Each relevant block
has threshold at least $2w_i$ and distinct blocks use separate
probes. All lighter blocks can change payload while retaining
the observed path replies. This is why merely jumping into
a tree with many earlier column tests does not force us to
pay for every one of them in the label.

### Counting the constraints on a single position

Choose a uniform tentative position $a$. An interval at
height $i$ is active with probability at most $k^i/n$.
For active intervals impose these requirements on the public
matrices.

* At each activated table's fresh row prescribe a one at the
  reserved column and the zeros just counted.
* At any paid helper row without a reservation require all
  ones. No such paid row can later be reserved.

Let $E,Z,D$ be the counts in (1). The activations at height
$i$ cost at least $128s k^{i+1}/b$ each. For the zeros use
the bound $bP/(128s k^i)$ per table and sum its actual $P$.
Paid helper lookups cost $128s k^i$ each. Hence

$$
 \mathbb E E\le \frac{bT}{128snk},\qquad
 \mathbb E Z\le \frac{bT}{128sn},\qquad
 \mathbb E D\le \frac{T}{128sn}.
$$

It follows that
$\mathbb E[pE+(D+Z)/k]\le ns(1+2/p)/128<ns$.
Choose a position satisfying (1) and a corresponding index.
Unpaid helper entries can be completed by any mandatory
column where necessary, respecting all reserved values.
Choose two tags avoiding every guess in the run and every
traced prefix. At most $T+2bT^2<n^{30}-2$ guesses matter.

Set every label equal to the first resulting label. In an
activated table set the flags at height $i$ to their mandatory
values, keeping all other flags one. Each heavy product through
height $i$ still vanishes if it includes that height. Its
column was prescribed zero when active and no hit is required
when inactive. The same holds for final payloads. Complete the
lighter blocks, then the rest of the path. Unactivated tables
can use all hits since only their shallow prefixes constrain
them. Changing one device to the second tag permits the other
answer with exactly the same replies. This proves $D_B(F)\ge T$.

### Choosing the parameters for an arbitrary budget

Let $t$ now be a desired integer depth and $q=o(\log t)$.
The source bound above is at most $C_0 ns$ for an absolute
integer $C_0$. Take

$$
 p=\left\lfloor\frac{\log(t/(4 C_0\log t))}{q}\right\rfloor,
 \quad n=2^{pq},\qquad
 s=\left\lfloor t/(C_0 n)\right\rfloor.
$$

Then $p\to\infty$, $\log n=(1-o(1))\log t$,
$\log n\le s\le n^2$ and $ns=\Theta(t)$. Take the largest
power of two $b\le\sqrt k$. The deadline stretch tends to
one, while the ratio to $t^2$ is at least of order
$\sqrt k/\log k\to\infty$. For a constant stretch take
$b=1$ instead and obtain order at least $k/\log k$.

If the source optimum is below $t$, XOR the target with the
parity of $t-D_A(F)$ new independent helper bits, readable
individually. This adds exactly that many probes to each
optimum. Every path reads them all, and fixing them leaves
a solver for the old task after deleting those probes.
No change to any standalone device is needed.

### What the threshold leaves open

[DT184](exact-threshold.md) closes the gap for exact preservation
when $q$ grows. Varying the row densities compensates for a
discount on earlier data. The resulting menus are large.
Can the exact threshold be attained with logarithmic addresses?

The upper bound uses the worst error from rounding individual
deadlines. The lower bound spends about $\log k$ bits of
label information per activated table affecting the chosen
position. Can either expense be reduced? For one deadline
the gap in [DT164](many-devices.md#how-close-to-cubic) remains.
This is a statement about probe counts. The public tables,
the number of private paths and the descriptions of probes
are allowed to be very large.
