# When can one device replace another?

**DT10.** There is an exact finite test, even when a caller can
switch between devices as often as it wants. The test also gives
the largest extra number of queries any caller can require.

Ask the original device's questions one at a time. The replacement
has to commit to each reply before learning which question comes
next. Its replies may be invented, provided they remain jointly
possible for the correct underlying answer. Count how far its
query bill ever runs ahead of the original bill.

**The least possible maximum excess is exactly the worst cost
of substitution.** One fixed computation with a separate binary
input can expose the entire excess, even if the replacement may
redesign the algorithm from scratch.

## Model

A device $A$ has a finite nonempty input domain $X_A$, an
answer map $f_A:X_A\to Y$ onto a finite set and a finite menu
of unit probes with arbitrary finite replies. Assume the probes
suffice to determine the answer. Device $B$ can have different
inputs and probes, with the same answer set.

A client has an independent input $z$ with a finite menu of
probes. Independence means every pair of inputs is legal.
The client must produce any $o$ satisfying a specified relation
$R(y,z,o)$, where $y$ is the device answer. It can alternate
arbitrarily between the two menus. A probe concerns just one
input. Take finite, solvable clients and charge the least
worst-case number of probes among exact deterministic algorithms.
Denote it by $D_A(C)$ or $D_B(C)$. The client may be a search
problem with several valid answers. The [test below](#a-single-client-for-every-replacement)
uses that freedom.

Define the **extra cost** of replacing $A$ by $B$ by

$$
\Delta(A,B)=\sup_C\{D_B(C)-D_A(C)\}.
$$

A constant client gives zero. There are no distributional or
computability oracles. The menus and truth tables are finite,
and arbitrary local calculation is free.

## A finite game of commitments

Keep sets $U\subseteq X_A$ and $V\subseteq X_B$ of still
possible inputs, initially the entire domains. Write $Y_A(U)$
and $Y_B(V)$ for their answer sets. Start with $k$ units of
credit.

1. The caller chooses any probe of $A$ that splits $U$. Add
   one unit of credit. The caller may instead stop.
2. The simulator may spend credit to probe $B$, retaining
   the resulting nonempty part of $V$. It must handle every
   possible reply. It then declares a reply to the original
   probe and retains the corresponding part of $U$.
3. At every commitment require
   $Y_B(V)\subseteq Y_A(U)$ and nonnegative remaining credit.

The caller sees the declared replies and may change course
after each. The simulator knows the current request, not
future ones. Repeated or otherwise forced questions can
always be answered for free. Both sides need only make strict
splits. Every path is finite. A simulator can always pay to
find the whole answer on B and choose a compatible A input,
so $|Q_B|$ credits suffice for menu $Q_B$.

Let $d(A,B)$ be the least winning initial credit. Then

$$
\boxed{\Delta(A,B)=d(A,B).}
$$

Thus two devices have equal cost in every client exactly when
both directions of simulation succeed with zero initial credit.
[DT13](boolean-test.md) shows that even a single Boolean test
per direction suffices for this comparison. [DT14 and DT15](replacement-cost.md)
give examples and a composition law. [DT18](unrestricted.md)
converts the transcript client into a Boolean test on a full
external binary cube. [DT16](short-test.md) keeps its length
polynomial by compressing the transcript first. For randomized
callers see [DT19](private-coins.md).

### Why the game suffices

Run any client algorithm for A, using the simulator whenever
it probes A. Forward every external probe unchanged. A forced
A reply needs no simulation. After $j$ simulated requests
the total paid on B is at most $j+k$. At every prefix, for
the actual B input there exists an A input of the same answer
consistent with **all** the replies so far. It can be paired
with the actual external input. Thus the simulated execution
follows a legal path, including at termination, and gives a
valid output. Hence $\Delta\le d$.

### Computing the number

Let $d(U,V)$ be infinity if answer inclusion fails. Otherwise
for a pending splitting probe $q$ on $U$ put

$$
H_q(U,V)=\min\left\{
 \min_{r} d(U_{q=r},V),\
 1+\min_{p}\max_s H_q(U,V_{p=s})
 \right\}.
$$

Here $r$ ranges over possible replies on A, $p$ over splitting
probes on B, and $s$ over their possible replies. Empty minima
are infinite. The first term commits immediately, the second
buys one more observation. At a request boundary use

$$
d(U,V)=\max\left(\{0\}\cup\{H_q(U,V)-1:q\text{ splits }U\}\right).
$$

Each recursive descent after picking a pending probe reduces
one of the sets. The equations follow by induction on their
total size. Credit left unused on a cheap reply can pay for
later probes. Requiring each individual reply to cost at most
one would be a stronger test.

This gives a finite algorithm without searching over clients.
With explicit tables it uses polynomial space by depth-first
evaluation, or at most $(1+|Q_A|)2^{|X_A|+|X_B|}$ cached
entries. The recurrence can also return winning moves or
countermoves. The [executable version](check_online.py) returns
the cost. From this directory try the following in Python.

```python
from check_online import Device, replacement_cost

a = Device((0, 1), ((1, (0, 1)),))
b = Device((0, 1), ((5, (0, 1)),))
assert replacement_cost(a, b) == 4
assert replacement_cost(b, a) == 0
```

Each probe is a pair of its price and its reply table. For
positive integer prices the recurrence subtracts the requested
probe's price and charges the price of each purchased probe.
Equivalently implement a price-$c$ probe with $c$ shares
summing to the reply modulo its arity. Allow all shares
consistent with each reply, independently per probe. The
zero-until-last argument below applies unchanged.

## A single client for every replacement

The converse needs to turn an adaptive challenge into **one
ordinary static input**. A list of future questions would let
the algorithm read ahead. Instead the address of the next
instruction will depend on the reply the simulator commits to.

Let $m=|Q_A|$. Choose a nonnegative threshold $p$ and set
$W=m+p+1$. We construct a client $C_{A,p}$ independent of B.
It will satisfy

$$
\min\{\Delta(A,B),p+1\}=
\min\{D_B(C_{A,p})-D_A(C_{A,p}),p+1\}.
\tag{1}
$$

In particular $p=0$ tests **all** zero-overhead replacements
of a fixed A. For the exact extra cost against a particular B
one can take $p=|Q_B|$.

### The external input

There are $m+1$ layers of instructions. The first layer has
one entry. Each later layer has entries addressed by a pair
$(e,r)$, where $e$ is a bit and $r$ is a reply index or a
special blank. Index each probe's replies from one through
its arity. Use the maximum arity $a$ for the address space,
taking $a=0$ for an empty menu.

Each entry is a word of $b=1+\lceil\log_2(m+1)\rceil$ bits.
One bit is the routing bit $e$. The rest encode a request
in $Q_A$ or STOP, with unused codes treated as STOP. Reading
a bit costs $W$. There are also $m$ ordinary bits costing one
each. All bits are free to vary independently.

Weighted reads are shorthand for unit binary probes. Replace
each bit of price $W$ by the parity of $W$ unconstrained bits.
Read them all for the upper bound. For the reverse reduction,
simulate any unit algorithm by answering zero on the first
$W-1$ distinct positions of a block and reading the logical
bit only on the last position. Cache repeats. These replies
always admit an underlying string of the specified parity,
including when the block is left incomplete. The simulation
only saves cost. The external part of this client therefore
needs at most

$$
W b(1+2m(a+1))+m
$$

individually readable binary coordinates. Only the immediately
preceding reply and routing bit enter an address. Listing all
possible histories would waste exponential space.

### What counts as a correct output

Return a path through the layers, reporting the complete word
at each visited entry. Start at the unique first entry with
$U=X_A$. When an instruction requests a probe splitting $U$,
give a possible reply $r$ and restrict $U$ accordingly.
STOP or a nonsplitting request ends the active part. From
that point onward give the blank reply at every layer, still
reporting the words. The next address is always $(e,r)$ from
the current layer. After at most $m$ real replies the next
layer necessarily ends the active part.

If $j$ real replies were given, also return the first $m-j$
ordinary bits. Require that the final $U$ contain some input
with answer $y$. This is a finite, effective check on the
candidate output, $y$ and the external string. It does not
consult the device's hidden input.

Put $P=(m+1)bW$ and $T=P+m$. A can answer faithfully along
the path, for cost $T$. Every valid computation must read
every bit of every reported word. Changing an unread bit
while keeping the output fixed would invalidate it. Likewise
the ordinary bits it must report must be read. An immediate
STOP forces $T$ even without charging any A probes. Therefore
$D_A(C_{A,p})=T$.

### Why a fast algorithm must commit online

Suppose B can solve this client within $T+k$ for $0\le k\le p$.
Use the weighted implementation above and remove repeated
reads. Every run pays at least $P$ for reported words.
An extra bit of an unreported word would cost $W>m+k$.
Consequently every external word it touches is on the final path.

Two consequences hold on every history.

* The first word touched must be the root. More generally the
  first access to a new layer must be to the next layer, after
  reading the routing bit at its predecessor. Otherwise set
  the unread routing bit of the preceding layer opposite to
  the guessed address. If that layer has not been touched,
  set all its routing bits that way. No output path could then
  use the touched word. All these completions are legal because
  the external bits are independent.
* The first access to a word at the next layer irrevocably
  selects the preceding reply index. There can be only one
  visited entry at that layer. Even if some bits of earlier
  words are still unread, the actual words may be fixed in
  full at their first access.

Extract a simulator by running this B algorithm. Give ordinary
bits value zero. When it first touches the current layer, fix
its word to the caller's request with routing bit zero. Supply
the bits only as read. If the caller stops, use STOP. When
the algorithm first addresses the next layer, take the address's
reply index as the simulator's commitment, **before** supplying
any information from that layer. This defines a causal strategy.
An algorithm cannot finish without touching all layers.

The commitment preserves answer inclusion. Otherwise some
remaining B input would have an answer outside the selected
A set. With that input no completion of this fixed prefix of
the output path could satisfy the final check. There is no way
to abandon the path without exceeding the budget.

Finally after $j$ commitments, just before giving the next
instruction, it is still possible to set it to STOP. This
completion forces $P+m-j$ external cost. The B probes already
spent therefore number at most $j+k$. The simulator never
overdraws its credit. This includes the last commitment, which
is why there is an extra layer. Thus $d(A,B)\le k$ whenever
the witness has excess at most $k\le p$. Combined with the
upper bound this proves (1) and the theorem. $\square$
