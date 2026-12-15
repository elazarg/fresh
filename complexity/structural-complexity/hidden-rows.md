# Can private randomness always save an exponent?

[Exact transfer](exact-levels.md) · [When retries help](random-omissions.md) · [Checks](check_hidden_rows.py)

## DT183 · The randomized exponent under deterministic tests

**No.** Fix $q\ge1$. Suppose every deterministic standalone
search test with at most $q$ distinct output deadlines transfers
within a constant factor. For a unique joint answer of
deterministic source depth $t$, the sharp replacement exponent is

$$
                              2+1/q
$$

even if the caller can use private randomness with error $1/3$
on each input. This holds also for zero error at worst-input
expected cost. The lower bound has **exact agreement** of the
deterministic deadline tests in both directions and one total
Boolean output. We use binary probes with free local calculation,
independent devices, an unchanged helper and all products of
legal private inputs, as in [DT170](deadline-levels.md).
That result gives the deterministic upper bound.

The distinction from [DT182](random-omissions.md) is in the
choice of copy. There one column is missing. A uniform choice
usually avoids the conflict. Here a copy exposes only a list
of columns. A standalone strategy can predict a sufficient
list. An outside caller needs a column supplied by the helper
**after** the row is selected. The copies can reuse the first
unsolved row on a hidden list, even against a caller that knows
the whole probability law. All private data are fixed before
the coins are drawn.

| For $k=2^p$ and $n=k^q$ devices | Deterministic | Zero-error expected | Bounded-error depth |
|---|---|---|---|
| A | $\Theta_q(np)$ | $\Theta_q(np)$ | $\Theta_q(np)$ |
| B | $\Theta_q(n^2kp)$ | $\Theta_q(n^2kp)$ | $\Theta_q(n^2kp)$ |

Equivalently the replacement lower bound is of order at least
$t^{2+1/q}/(\log t)^{1+1/q}$ for fixed $q$. The caller can
touch arbitrary copies in any order. The list addresses have
polynomial **length** in $t$. The number of possible probes
can be exponential in a polynomial. This leaves the case of
logarithmic addresses open.

### A common label and many ways to read it

Use the tree of DT170, with $n$ leaves and height $q$, for
sufficiently large $k$. There is one device per leaf. Use

$$
 R=n^{10},\qquad C=n^{64q},\qquad B_0=n^{48q},\qquad U=n^6.
$$

A label names a leaf, one of $n^{20}$ tags, and at most $n$
exceptional pairs $(v,r)$ with assigned columns in $[C]$.
Here $v$ is on the named leaf's path to, but excluding, the
root, and $r\in[R]$. Call these path nodes active. Every
column is mandatory on an ordinary row of an active node,
only the assigned one at an exception, and none at inactive
nodes. The label has a fixed padded encoding of $L=O_q(np)$
bits. The helper holds a label $x$ and a column $K_{vr}$ per
node and row, mandatory at active nodes. It permits reading
column bits and testing full-label equality, each for one
probe. The goal is $[x=y_1=\cdots=y_n]$.

At device $j$ let $v_s$ denote its ancestor at height $s$,
including the leaf itself at height zero. Under label $y_j$
choose a row $r_s$ and a hit set $H_s$ at each $v_s$. The
set must contain all mandatory columns there under $y_j$.
As in [DT181](exact-levels.md), the only allowed shapes are
empty, singleton or full. Write $h_s(c)=[c\in H_s]$.

A private key of cost $d$ is a value in $[d+1]$. One probe
can test a proposed value. A data probe can require several
specified keys and returns zero on any mismatch. Define
$$
 P_s=8pk^s\ (0\le s\le q),\qquad m_i=pk^{i+1}\ (0\le i<q),
 \qquad W_i=2^{q-1-i}\ (-1\le i<q).
$$

On A, gate $i$ requires all numbered keys through $i$, of
respective costs $m_0,\ldots,m_i$. Gate $-1$ requires none.
Use the following probes.

* At gate $i$, price $W_i$ buys a full-label equality test,
  or a row bit or single flag at any height $s\le i$.
* Each height $s<q$ also has a primary key of cost $P_s$.
  At gate $s-1$ with this key, price $W_{s-1}$ buys a row
  bit or single flag at height $s$.
* A final key of cost $P_q$, together with gate $q-1$,
  permits a unit probe for a specified label bit ANDed with
  $\prod_s h_s(c_s)$ for any given column tuple.
* A backup key of cost $U$, together with the final key and
  gate $q-1$, permits individual label bits at unit price.
  It also permits the following unit queries. Supply at most
  two witness columns at each height. Use the smallest allowed
  hit set containing these witnesses and the mandatory columns
  at the actual row. Ask for one flag or one conditional
  label bit using those hypothetical sets. These probes do
  not depend on the actual hit sets.

B has a copy for each $(i,S)$, $0\le i<q$, $S\subseteq[C]$,
$2\le |S|\le B_0$. Copies can choose their private data
independently given the label. In this copy remove the height-$i$
primary row and flag probes. Allow private flag and product
queries only when any column named at height $i$ belongs to
$S$. Backup probes are unchanged. Access to the row at height
$i$ now requires gate $i$ or higher.

Realize a price $w$ by an independent binary word with all
zeros for zero, and one single one at an arbitrary position for
one. A weighted solver reads the whole word. In the converse
simulation put zero until the last distinct position, then pay
for the weighted answer. This preserves every deadline.
For randomized lower bounds we will work directly with bits,
fixing the position of each one in advance.

### Why every standalone deadline test transfers exactly

A answers all B questions at their original prices using the
same A input in every copy. We prove the other direction on
weighted trees, following DT181 with a set of visible columns
in place of a single omission.

**Cutoff.** A can learn the label by backup at cost
$H=U+P_q+\sum_i m_i+L$. Sort the at most $q$ deadlines with
an initial zero. At the first gap of size at least $H$, cut
before a probe that would go past the smaller endpoint.
Every continuation there has a deadline at least the larger
endpoint. Learn the label and finish on any legal continuation
at that label, which exists for every actual input reaching
the cut. Without such a gap all deadlines are below $qH$.
Thus the solver can have depth $D\le qH<n^8$.

**Simulated keys.** On the first $d$ proposed values charged
to a key of cost $d$, reject the proposal, eliminate it if
present, and finally freeze any survivor with fixed tie breaking.
On a data probe check frozen keys first. For any mismatch
return zero. Otherwise if there is an unfrozen required key,
charge the proposal to just one such key and answer zero.
An effective data request is one with all required keys
frozen and correctly supplied. Simulated key tests cost nothing
and neither do ineffective requests. Every frozen key has
$d$ disjoint saved probes. When passing through effective
requests buy the necessary actual keys by elimination,
translating correct guesses. No B primary key is needed at
a height where we use a higher gate.

If all deadlines are below $P_q$, simulate row one and all
hits. Final and backup requests cannot be effective. Only
equality tests need actual data. Pass these through on any
copy using the funded keys. Otherwise there is a deadline
at least $P_q$, so one of the $q$ intervals $[P_i,P_{i+1})$
is empty. Use this $i$.

**A sufficient list.** For every row tuple trace the solver,
rejecting all label guesses, returning zero conditional label
bits and stopping before the first effective backup request.
The private flag replies can be specified by the first
affirmative reply position at each height, if any, and a
choice of full set or singleton at that position. The queried
column fixes the singleton. Use the same simulated key policy
and cap even impossible traces at $D$.

Collect every column named at height $i$ in any private flag
or product query on these traces. There are at most
$$
                   R^q(2D+1)^q D < B_0
$$
such mentions. Enlarge to at least two columns if necessary.
Select this copy $(i,S)$ and use its actual private rows
and hit sets in the simulation.

Until an equality test succeeds, a conditional bit returns one,
or a backup request is effective, this is a traced path.
A successful equality test supplies the label and allows
finishing on any compatible representation for free.
A positive conditional bit supplies a visible hit $c$ at
height $i$. Thereafter any column outside $S$ has the same
private flag as any fixed member of $S$ different from $c$,
by the allowed shapes. Substitute that member even in
conditional products.

If backup is reached first, shrink every private set to the
smallest allowed one containing all mandatory columns and
all previously observed affirmative flags there. Two distinct
hits already force a full set. This preserves every earlier
private reply. In particular shrinking preserves zero conditional
bits. Use the corresponding witness lists in the hypothetical
backup probes to simulate every future effective private flag
and conditional label bit at unit cost. Original backup
requests pass through unchanged. The label, rows and their
mandatory columns were never changed.

**Exact accounting.** Before the first step bringing the
simulated cost to at least $P_i$, buy real keys only when
funded and use original prices. No removed primary probe
can yet be effective, since its key costs $P_i$. Starting
with that step buy all numbered keys through $i$ if still
needed, and use gate $i$ for earlier data whenever cheaper.
In particular it supplies both missing primary services.
If this step occurs, the output deadline $d$ is at least
$P_{i+1}=8m_i$.

If any effective request required all numbered keys through
$i$, the disjoint saved probes cover these keys too. Data
cost no more than their simulated prices. Otherwise every
effective request after startup is at a gate strictly below
$i$, including any primary at height at most $i$. Use gate
$i$ at at most half that price. Simulated key work and
ineffective requests remain free. The total cost is bounded by
$$
             P_i+\sum_{j=0}^i m_j+d/2
               \le P_i+2m_i+d/2\le d
$$
for $k\ge8$. Earlier termination without startup already fits.
This proves exact transfer.

### Two deterministic algorithms

Use the DT170 tournament. At each leaf try that device.
At every higher nonroot node take one passing representative
from any child, if one exists. On A buy the prior numbered
keys and the current primary key. Read the current row and
helper column there, then test the corresponding flag.
On success pass this representative and its list of successful
columns upwards. A root survivor yields a full label by the
conditional bits. Test equality everywhere. Without a survivor
answer zero. Under equality every node on the active path
passes, even using a representative from a sibling, because
the requirement is on the shared node. This costs $O_q(np)$.

On B use only copies with index zero. At a leaf maintain a
list $S$ initially containing two columns. Read the row
through gate zero, read the helper entry and test that
column if visible, otherwise any visible column. A hit
promotes this copy and the **actual** hit column. On a miss
at an invisible helper column add that column to $S$ for
the next attempt. On a miss at a visible helper column stop
trying this leaf. At most $n+1$ attempts per leaf suffice.
Under equality at the active leaf each miss requires a new
exception with an assigned column outside the current list.
There are at most $n$ exceptions. Higher primaries are intact,
and all promoted columns are visible. The remaining tournament
is unchanged. This costs $O_q(n^2kp)$.

### A fixed distribution against randomized callers

We now choose **whole inputs before any probes**. Correlation
in this lower-bound distribution is allowed since every
combination of legal inputs must be handled.

1. Independently for every nonroot node $v$ choose an ordered
   sample $E_v$ of $\ell=\lfloor n/q\rfloor$ distinct uniform
   rows out of $R$. Choose all helper entries independently
   uniform in $[C]$, independently of these lists.
2. Choose a uniform named leaf $a$. The helper label $x$
   has as its exceptions exactly the rows of $E_v$ at nodes
   on the active path, assigning each its helper column.
   There are at most $q\ell\le n$ exceptions. Choose two uniform
   distinct tags. Use the first for $x$. Use either the first
   or the second on **all** devices according to a fair bit,
   keeping the rest of the label identical to $x$.
3. For every B copy $(i,S)$ let $v$ be the device's ancestor
   at height $i$. Take as its height-$i$ row the first $r$
   in $E_v$ with $K_{vr}\notin S$, or the first list row if
   there is none. At an active $v$ its hit set is precisely
   the singleton $\{K_{vr}\}$. At inactive $v$ take the
   empty set. Other heights have fixed rows and full hit sets.
4. Give every copy an independent uniform numbered key $i$
   and an independent uniform backup key. Other keys can be
   fixed. Put the single one in the last position of each
   positive word.

Thus at active nodes the selected height has no visible hits
unless the list $S$ covers **all** hidden helper entries there.
The same row list is used by every copy selecting a given
node. Trying many copies may therefore be much less useful
than getting past successive entries of this list.

### What the caller can learn

Fix a deterministic algorithm with budget $u\le T=n^2kp$.
Complete any undefined histories arbitrarily within this budget.
Run a provisional experiment with the same keys, helper
entries and row selection rule, empty hit sets at all selected
heights, failed label guesses and zero backup data. Every
conditional product is zero. This run is independent of the
named leaf and the two tags. The probability of naming either
tag is at most $2u/n^{20}$.

Call a copy activated on the first correct proposal for
its numbered key $i$, including direct tests and guesses
inside any bit probe, even if another key was wrong or the bit
was zero. A probe addresses at most one copy. Without
activation neither the row at this height nor a private flag
there can be read. We can ignore all runs correctly guessing
any backup key. Their total probability is at most $2u/(U+1)$.

For clarity, the [guessing bound](random-omissions.md) used
twice here says that the probability of ever proposing the
correct one of $d+1$ uniform values is at most $2\mathbb E N/(d+1)$
for $N$ proposals. Fix everything else and consider the path
rejecting them all. If it tries $z$ distinct values the success
probability is $z/(d+1)$, and the expected number of proposals
even up to first success is at least $z/2$. Each bit probe
proposes at most one value of a selected numbered key and
at most one of a backup key. Thus, with $A_v$ the number of
activations selecting $v$, independence from $a$ gives

$$
 \mathbb E\sum_{v\ {\rm active}} A_v
  \le\sum_{\rm copies}\frac{k^i}{n}
         \frac{2\mathbb E N_{\rm copy}}{m_i+1}
  \le\frac{2u}{nkp}.
$$

In particular the probability that any active node has at
least $\ell$ activations is at most $2u/(\ell nkp)$.

### Why one activation usually reaches at most one new row

Expose the independent random variables of the provisional
experiment only as needed. At each node keep the prefix of
its row list already exposed in this analysis, with the
corresponding **whole** helper columns. Also expose the
whole column on any direct helper touch. The caller still
receives just the requested bits.

When a copy activates, try its set $S$ against the exposed
prefix for that node. If some entry is outside $S$, the
chosen row is already determined. Otherwise, if the list is
not exhausted, expose its next row. Count an exceptional
event if that row has already been touched directly or if
its helper column belongs to $S$. Until the first such
event, the next row is uniform among at least $R-\ell$
remaining rows. At most $u$ helper entries have been touched.
If the row is fresh, its column is independently uniform
and $|S|\le B_0$. The probability of any exceptional event
is at most

$$
                   u\left(\frac{u}{R-\ell}+\frac{B_0}{C}\right).
$$

This is exposure of previously sampled lists. The untouched
suffix stays uniform because every earlier selection stopped
on its first outside column. An exhausted list can always
be processed from its exposed entries. No conditioning on
the final transcript or on which nodes are active is used.

Outside the exceptional event, one activation can expose
at most one new row. Before $\ell$ activations at an active
node, every activated copy there has selected a column
outside its own set. Its private flags therefore agree with
the provisional experiment on every available address.
Unactivated copies can differ only behind an unguessed key.
Together the two possible answers have identical transcripts
except with probability at most

$$
 \frac{2u}{n^{20}}+\frac{2u}{U+1}+
 \frac{2u}{\ell nkp}+
 u\left(\frac{u}{R-\ell}+\frac{B_0}{C}\right).
$$

For $u=\lfloor T/(100q)\rfloor$ this is less than $1/3$
for all sufficiently large $k$. Even after averaging over
private coins, success on the fair bit is below $2/3$.
Thus bounded-error depth is $\Omega_q(T)$.

On A use the same tag comparison, fixed rows, all hits and
no exceptions. Take independent uniform final keys. Until
a correct final key or tag guess, both answers give identical
replies. At depth $u$ the probability of either event is at
most $2u/(P_q+1)+2u/n^{20}$, proving the A lower bound.
Stopping a zero-error algorithm after three times its worst
expected cost gives the expected-cost lower bounds as well.

## DT189 · How much private memory do the lists require?

The same lower bound holds with **polynomial private descriptions**
and polynomial time to evaluate a named probe, for fixed $q$.
The devices still allow exponentially many probe addresses.
Here is a restriction of the private input sets that avoids
storing a table the size of the menu.

An A input already has a short description. Apart from full-label
equality tests all logical addresses have polynomially many
possibilities for fixed $q$. Among equality probes only the true
label can have a positive answer, with polynomially many gate
choices. Store positions only for positive words. The helper
also has polynomial size.

Allow two forms of B input.

* Answer all copies using the same A input, with exactly the same
  positions in the corresponding words. This keeps every diagonal
  simulation legal.
* Store local lists $E_v$ and columns $K_{vr}$ as in steps 1–3 of
  the distribution, consistent with the exceptions of the local
  label. The entries are part of this device, with no condition
  involving the actual helper or other devices. Compute the rows
  and flags of each copy by step 3, with fixed positions and other
  keys as in step 4. Generate its selected and backup keys as follows.

Use distinct field elements for all the copy names $(i,S)$ of a
device in a field of size $2^b$. A padded sorted encoding gives
$b=O_q(B_0\log C)$ bits, also enough for any key. Fix a polynomial
basis and its irreducible polynomial as public data. For each of
the two kinds of key store $T$ coefficients over the field.
Evaluate the polynomial of degree below $T$ at the copy's name.
For a key of cost $d$ use the first $\lfloor\log_2(d+1)\rfloor$
bits of this value as an index into the key space.

Uniform independent coefficients give independent uniform field
values on any $T$ different names by interpolation. This is the
classical [polynomial construction of bounded independence](https://people.seas.harvard.edu/~salil/pseudorandomness/pseudorandomness-published-Dec12.pdf#page=75).
Sample the two polynomials independently on each device. Compare
with fully independent keys in those same truncated ranges.
For a fixed deterministic tree of depth at most $T$, each fixed
path mentions at most $T$ copies per device. The event that the
path is followed depends only on the keys at those names once
all non-key data are fixed. Its probability is identical in
the two experiments, even when the next name depends on all
earlier answers. With fully independent truncated keys the
guessing estimate is at most $4\mathbb E N/(d+1)$, since each
range has more than half the original size. Doubling the two
key bounds still leaves the exceptional probability below $1/3$
at the stated budget.

All the earlier upper bounds continue to apply to the restricted
inputs. In particular each standalone simulation from A to B
uses just one legal copy. This restriction is per device and
leaves their product unrestricted. The memory and probe-evaluation
claims are nonuniform in the size parameter. The separation
concerns **probe cost**, with the caller's local calculation free.

## DT190 · What if addresses have logarithmic length?

The helper columns and the two probe menus have different
roles. Every standalone test has a short execution, even
though the *description* of the permitted column set can
be long. With logarithmic addresses, is the randomized
replacement exponent still $2+1/q$? [DT182](random-omissions.md)
gives $1+1/q$ as a lower bound in that regime.
The theorem here compares deterministic standalone tests with
randomized joint computation. Requiring transfer of randomized
standalone strategies is a different hypothesis.
