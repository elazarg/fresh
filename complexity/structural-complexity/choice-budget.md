# What does it cost to postpone one choice?

Take a device with a hidden label $y$ among $q$ possibilities. Suppose
two implementations have the same optimal cost for **every** standalone
search relation on $y$. How much can one substitution cost when a
caller can consult independent inputs between probes?

The worst multiplicative loss is **$\Theta(q)$**, even with binary
probes. This answers the [question after DT47](commitment.md#the-next-comparison).
The upper bound is immediate from [DT45](exclusion.md). Exclusion
itself is a standalone relation, so $b(t)\le t$ there. We give a
matching example, price partial freedom to change the query, then
give a separate binary construction.

As in DT45, all devices are finite, inputs fixed, computation local
and free, costs deterministic and worst case. A search relation
may allow multiple outputs. The caller must always give a legal one.
Only $y$ and the independent external input determine legality.
Description length, address length and storage can be huge.

## DT111 · Sharing labels across rows

Put $k=\lfloor q/2\rfloor\ge3$. Rows are **all** $k$-element subsets
$S$ of $[q]$. Each row has $k$ possible tests, one per member, asking
whether that member is $y$. Unlike the square board in DT47, different
rows now use the same labels. Every set of fewer than $k$ labels
still has a whole row avoiding it.

* A has one hidden row. A unit query specifies a member per possible
  row and gets the row and the corresponding test result.
* B has a separate hidden row per **plan**. A plan fills some named
  slots with members, separately for each possible row. Repetitions
  are allowed. Start with a header slot and one ordered list of $k$
  other slots. For this plan ask for the header at cost one or any
  length-$t$ prefix at cost $t$, getting the row and those test
  results. The plan identity includes every entry, even those never
  requested. All requests to the same plan share a row.

All row assignments are possible at every $y$. Both devices also
offer $y$ for $q$ probes. A weighted request can equivalently use
that many unit additive shares of its reply, allowing every sharing,
as in [DT47](commitment.md). Answer zero up to the last distinct
share to recover the weighted lower bound. Here unit replies may
have a large alphabet.

**Standalone equality.** A simulates B by using its own row for
every plan and testing each slot separately. Conversely take an
A strategy of cost $0<t<q$. For each row trace its path with every
test missing. A label outside the row witnesses this path. Record
the distinct tested members in one list, padding to $\min(t,k)$.
Submit the resulting plan and read that prefix. A hit gives $y$,
so one can choose a legal output. On a miss use the A output
on the recorded path for the returned row. The endpoint costs
zero and $q$ are immediate.

**Joint task.** The independent input has a freely chosen member
$z_S\in S$ for every row, at integer cost $\lambda\ge1$ per lookup.
Output any row $S$ with $y\ne z_S$. A row avoiding $y$ always works.
For unit lookups, A costs exactly three and B exactly $k$.
A can learn its row, look up the member, then test it on that row.
On a hit give a row avoiding the identified label. B can test a
whole row in one prefix. The lower bounds follow below.

## DT112 · How many different tests can still be reached?

Allow more requests per plan. A request reads a fixed set of slots
and costs its cardinality. Keep the header and the full range of
prefixes of one list, called the core. Require the following.

1. The header and core slots are disjoint from each other and from
   all extra slots. Extra requests use only extra slots.
2. Each extra request contains a slot also readable on its own.
   There are no restrictions on overlap among the extra requests.

All slots are freely filled by the plan. The standalone proof still
applies. Count the number $C(u)$ of **distinct slots** in the union
of requests of cost at most $u$, including the header even at $u=0$.
For $0\le u<k$ the core gives $C(u+1)\ge C(u)+1$.
Put $h=\min\{u:C(u)\ge k\}$. The exact joint costs are

$$
 D_A=\min(k,\lambda+2),\qquad D_B=\min(k,\lambda+1+h).
$$

For B fill the slots affordable at $h$ to cover each row. Read the
header, look up the returned row and buy a request covering that
member if still needed. Alternatively buy the full core. A can also
test all $k$ members. For the A lower bound it suffices to prove
the B bound with $k$ extra singleton slots. One such fixed plan
can implement every A interaction by using the header for the
first request and the singletons for arbitrary later requests.

### Lower bound allowing arbitrary interleaving

Take a purported B budget $D<k$ with $D<\lambda+1+h$. Always report
misses and let $E$ collect all labels tested. Reserve a value of
$z_S$ on first encountering a row, by lookup or by plan. At most
one new reservation is made per request.

* On a lookup of a new row choose its value outside $E$.
* When first seeing a plan after cost $c$, give it a row disjoint
  from **all** reserved values. This is possible since $c<k$.
  In particular this row is new. Let its first request cost $t$.
  If a lookup of this row no longer fits, reserve any member.
  Otherwise put $u=D-c-t-\lambda$. Reserve a member avoiding $E$,
  the current tests and **all** tests of this plan affordable at
  cost at most $u$.

There is room for the last reservation. When $u=0$ at most $c+t<k$
members are forbidden. When $u\ge1$ the current request overlaps
the affordable union in at least one slot. The forbidden count is at most

$$
 c+t-1+C(u)\le C(D-1-\lambda)<k .
$$

This is why even expensive first requests or switching plans cannot
beat the bound. If the lookup occurs, every other request to its
plan must fit in $u$, wherever the lookup falls in the transcript.
Other plans chosen later avoid its reserved value. Thus every
**looked-up** value lies outside the final $E$. For all unqueried
rows choose values afresh outside $E$, possible since $|E|<k$.
For any proposed output row $R$, taking $y=z_R$ now preserves
every reply and defeats the output. All choices extend to fixed
legal inputs.

### Two prices for the same number of choices

With $W$ disjoint prefix lists including the core, $C(u)=1+Wu$.
Hence $h=\lceil(k-1)/W\rceil$. With $W=2^b$, each extra bit
selecting a list after lookup roughly halves that part of the work
until it reaches one probe. The caller has unlimited memory throughout.

Counting available requests at each price can be misleading.
Take two lists. Keep the core. For the second list either use
nested prefixes, or give every length $t$ the same head slot
and $t-1$ fresh slots private to that length. The counts and
prices of requests agree exactly. For $u\ge1$ the two unions have sizes

$$
                 1+2u,\qquad 2+u+u(u-1)/2 .
$$

At unit lookup cost the joint optima grow linearly and as a square
root, respectively. Which tests overlap across prices can matter
even when all standalone optima and the price lists agree.

## DT113 · The same linear loss with one bit per probe

The issue with encoding large replies in bits is early access. A
caller might read only enough to learn the row on dozens of plans
and choose which one to finish after the lookup. Here we can delay
learning **anything guaranteed** until nearly the entire plan has
been paid for, while still matching each standalone optimum exactly.

Use the same labels, rows and joint task. Set
$H=(2q+1)2^q$ and $m=2H$. These large scales simplify the coding.
We only claim an order bound in the label count $q$.

### The stable device

A exposes the $q$ membership bits of its hidden row $S$. For each
$a\in[q]$ it also has two binary blocks.

* An ordinary block of length $m$ has parity $[a\in S,\ y=a]$.
* A fallback block of length $km$ has parity $[y=a]$.

Every compatible bit pattern is allowed independently. Such a parity
test costs exactly its length in a deterministic strategy. One may
always answer zero until the last distinct bit, then use the logical
test, storing replies to repeats. Conversely reading a block suffices.

For a standalone algorithm, trace all paths on which every completed
parity test misses. Contract the tests, recording their ordered list
at each leaf of the remaining **row decision tree**. Remove repeats.
Terminate impossible histories within the original budget, even if
all misses would eventually be impossible. More explicitly, keep
the truncated tree of row questions on all-miss paths, stopping
also when the observations have no compatible input. Every row
has a leaf since the traversal uses that row and prescribed misses.
At each leaf the number of row queries plus the total length of the
recorded blocks is at most the original budget. A hit anywhere in
the list identifies $y$, which suffices for a standalone solution.
With no hit the original output at that leaf works.

### The device with independent plans

A plan is any such tree on distinct row bits along each path, with
an ordered list of distinct blocks at each leaf. Give each plan a
private row. Its cost parameter $T$ is the maximum over leaves of
the path length plus the sum of the listed block lengths there.
Omit plans with no tests anywhere. Then $T\ge m$.

Encode in **one binary string of length $T$** the leaf reached by
that row together with the first hit in its list, or a miss.
Each leaf gets consecutive, disjoint positive weights for its
possible messages. Put the miss first, then a hit on the **last**
test, then the remaining hits in any order. There are at most
$2^q$ leaves and $2q+1$ messages per leaf, so all weights are
at most $H$. Allow any string of the specified Hamming weight.
Rows and encodings are chosen independently per plan given $y$.
A B probe names any plan and any position in its string.

Reading one whole string implements the standalone strategy above.
If the tree had no listed tests, fixing any row already gives a
constant valid output. Hence B is at least as good on every
standalone task.

**Why a partial read cannot improve the standalone optimum.**
Simulate an arbitrary B algorithm on A. In each plan answer zero
until $T-H$ distinct positions have been read. At that point, follow
the row questions on A and perform every listed test **except the
last**. Use the same A row in all plans. If the list is nonempty
the cost so far for this plan is at most $T-m\le T-H$. An empty
list needs at most $q\le T-H$ row questions. Any hit lets the
simulator solve the standalone task immediately.

For the remaining $H$ positions, in order of first access, supply
the miss weight in ones followed by zeros, reserving the very last
position for a possible increment when there is a last test.
The miss weight is then at most $H-1$. Only if all positions
are requested perform that last test, bringing the cost to at
most $T$. On a hit solve the task. On a miss give the last zero.
With an empty list simply encode its sole weight. Every unfinished
plan can still be completed correctly whether or not the outstanding
test hits. Thus on termination the entire transcript is legal
at the actual $y$. This proves the reverse inequality, including
arbitrary jumps and interleaving. The simulator's early exit on a
hit uses the standalone hypothesis.

### The caller

Supply each $z_S$ as the Hamming weight of a separate $m$-bit
string, again allowing every encoding. A reads the row, the lookup
and one ordinary block for cost at most $q+2m$.

On B suppose the budget is below $k(m-H)$. Answer zero until a
plan reaches $T-H$ distinct reads or a lookup reaches $m-H$.
At that point activate it. Each activation costs at least $m-H$.
No plan containing a fallback anywhere can activate. For a plan
with maximum list size $r$, activation costs at least
$rm-H\ge r(m-H)$. Thus even counting **whole lists** at activation,
the total number of tests plus the number of activated lookups is
less than $k$.

As in DT112 choose a fresh row avoiding every reserved lookup value
for each activating plan. Add to $E$ the labels on that leaf's
list that belong to its row. These are the only possible hits, so
all prior reservations are safe. Reserve its lookup value outside $E$. For an activating lookup
use the reservation or choose a member outside $E$. Supply the
remaining bits of each activated string according to this lookup
or the leaf's miss weight. At most $H$ ones are needed, and $H$
positions are still free.

At termination all other lookup values can avoid $E$. Every
unactivated string can still represent any required message.
Choosing $y$ equal to the lookup value of the proposed output
row contradicts correctness. The ratio is at least
$k(m-H)/(q+2m)=\Omega(q)$, finishing the binary case.

[Checks](check_choice_budget.py) verify the counting inequalities,
all small reservation sets and the binary encoding at the boundary
between partial and complete reads. These are finite checks of
proof steps. The result leaves open what is possible with **short
addresses and small descriptions**. [DT118–121](compact-rows.md) remove the large blocks and the
large private storage, including the independent helper table.
Pruning the remaining plan menu cannot give short addresses
while preserving all standalone optima.

[Resource comparison](../RESOURCES.md) · [Another binary construction](private-paths.md)
