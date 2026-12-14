# A linear standalone guarantee can lead to nearly cubic depth

**DT81.** In the model of [DT78](many-devices.md), even with
binary probes, a total Boolean function and a common helper, there
are $k$ independent devices with
$$
 D_{A_j}(Q)\le D_{B_j}(Q)\le 2D_{A_j}(Q)
$$
for **every** standalone search relation $Q$ on that device's
label, yet
$$
 D_A(F)=O(k\log k),\qquad D_B(F)=\Omega(k^3\log k).
$$
This rules out every universal exponent below three. In particular
the quadratic bound for timed transfer fails for ordinary transfer.
The source's expensive branch can occur at most once across all
devices. A standalone guarantee allows each replacement to charge
for that branch even on a cheap miss.

[DT162](omitted-column.md) obtains both exponents with
logarithmic addresses and polynomial-size private inputs.
It changes the final test and the way a replacement chooses
a private row.

[Finite checks](check_hidden_bank.py) · [Private transcripts](private-paths.md) · [Deadlines](branch-search.md)

## A binary delay

A private key of $d$ bits can protect any binary table. One probe
reads one key bit or supplies a guessed key and address. The latter
returns the addressed bit for the correct key and zero otherwise.
For the first $d$ probes to this copy an adversary can hide the
whole table. Keep a set of possible keys, retaining the larger half
on a bit probe and removing the guessed key on a table probe while
answering zero. Before each of these probes at least two keys
remain and each probe retains at least half. Freeze any survivor
afterwards. All previous answers are valid for any table. This
argument permits arbitrary interleaving of different copies.

## Inputs

Take $k=2^p\ge8$, $R=C=k^9$, $U=k^7$. Each label $y$ specifies

* one active bank $a\in[k]$,
* at most $k$ exceptional rows in $[R]$, each assigned a single
  column in $[C]$,
* a tag in $[k^{12}]$.

Encode this in $L=13p+k(1+18p)$ bits using padded sorted pairs.
We have $L<k^4$. Write $G_y(j,r,c)=1$ exactly when bank $j$ is
active and either row $r$ is ordinary or $c$ is its assigned column.

The helper holds a label $x$ and a column $K_{jr}$ for every bank
and row. On the active bank of $x$ these columns must satisfy
$G_x(a,r,K_{ar})=1$ for every $r$. Other entries are free.
Probes read individual bits of entries or test $[x=v]$ for a
specified label. Device $j$ holds label $y_j$. All helper inputs
combine with all device inputs. Compute the single bit
$$
                 F=[x=y_1=\cdots=y_k].
$$

## Devices

Both versions of each device offer label tests $[y_j=v]$ and a
direct copy of the label protected by a $U$-bit key.

**A.** A private row also specifies $r\in[R]$ and bits
$h_c\ge G_{y_j}(j,r,c)$ for all columns. Arbitrary extra hits are
allowed. Probes read bits of $r$ or individual $h_c$. A separate
$L$-bit key protects a table with word $y_j$ at each hit column
and the all-zero word elsewhere.

**B.** For **each** binary probe tree on A of depth strictly less
than $U$, include an independently keyed table with key length $L$.
Its addresses are the internal nodes. One private choice of an A
input of the true label determines a path. On that path the table
stores the replies. Off the path any bits are allowed. Different
trees can use different A inputs. These devices are finite, however
large. Probe addresses and local calculation are free.

## Standalone equivalence up to two

A simulates B at unit cost. Set all tree keys to zero and fill
every node with the answer to its probe on the actual A input.
This gives legal paths simultaneously. Use A's own direct copy
for B's direct copy.

Conversely let an A solver have depth $u$. If $u\ge U$, B reads
its direct copy for $U+L\le 2u$ probes and computes any valid
answer. If $L\le u<U$, B buys the key to that solver's table and
follows its path for at most $L+u\le 2u$ probes. If $u<L$, B
simulates row $1$, all flags one, and the binary delay strategy
for both protected tables. It passes only label tests through to
the actual device. For every actual label these answers extend to
a legal A input. This also covers zero probes.

## The joint source algorithm

For each bank $j$ in turn read $r$ and the corresponding helper
entry $K_{jr}$, then test that column's flag. At the first hit,
read the protected word in $2L$ probes and compare this candidate
with the helper and every other device by label tests. If every
bank missed, return zero. Equality would have forced a hit at
the active bank. Total cost is at most
$k(18p+1)+2L+k$.

## The joint lower bound

Answer any attempted B computation of length less than $T=k^2L$.
All direct label tests are negative. Direct copies stay hidden as
$T<U$. Delay every tree table separately. Call it activated when
its $L$th probe has been answered, even if the algorithm never
uses it again. There are fewer than $k^2$ activations.

Answer helper entry probes consistently with column $1$ on first
touch unless that entry was already reserved. At each activation
in bank $j$ perform the following construction.

1. Pick a fresh row $r$ in that bank whose helper entry has
   never been touched or reserved. This is possible since
   $T+k^2<R$.
2. Trace the **entire** indexed A tree along one provisional
   path. Use row $r$, all flags zero, negative label tests and
   blank hit words with key zero. Apply the binary delay to the
   A direct copy along this path, possible since depth is below
   $U$. Store the resulting path bits with zero off path.
3. Reserve $K_{jr}$ to be a column outside every flag or hit-word
   column addressed on that path. Fewer than $U<C$ were addressed.
   Use this value for all later helper probes to that entry.

Subsequent queries to this table use its frozen key and stored
bits. No coherence between paths in distinct tables is required.

After the run some bank $j_*$ has fewer than $k$ activated tables.
Take $x$ active there, with precisely the reserved rows of that
bank exceptional, each assigned its reserved column. The helper
is legal. Choose two different tags avoiding all label guesses
both in the run and in the traced paths. There were fewer than
$T+k^2U<k^{12}-2$ such guesses. Call the resulting labels $x,x'$.

With either label on any device, every activated table is legal.
On inactive banks every flag may be zero. On the active bank the
one mandatory hit on its chosen row lies outside the traced
columns, so setting that flag to one changes no traced answer.
The simulated direct copies admit surviving keys. Untouched or
partially accessed tables can use any valid path with a surviving
key. Thus the very same transcript permits all labels equal to
$x$, and also one device changed to $x'$. No leaf can decide the
answer before $T$ probes.

## Even vanishing relative overhead

Keep every parameter except the B tree key length, now
$m=\lfloor L/p\rfloor$. The standalone costs agree within factor
$1+1/p$ **uniformly over all relations**. For $L\le u<U$ use
$u+m\le (1+1/p)u$. For $u\ge U$ use $U+L\le (1+1/p)u$.
The other simulations are unchanged. The lower bound now holds
with $T=k^2m=\Omega(k^3)$ because the activation count is still
strictly below $k^2$. Thus even ratios tending to one permit every
fixed exponent below three to fail.

## Scope

This combines the private paths of [DT56](private-paths.md) with
the timing issue in [DT79](branch-search.md). It separates
ordinary from timed transfer on a unique joint output without
requiring a promise between devices. It uses huge finite probe
alphabets with binary replies and charges no description cost.
It leaves the logarithmic gap to [DT78](many-devices.md) open.
