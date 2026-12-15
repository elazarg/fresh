# Exact standalone depths with a nearly cubic joint cost

[DT78](many-devices.md) · [Several deadlines](deadline-levels.md) · [Checks](check_exact_depths.py)

**DT163.** Use deterministic binary probes with free local work
and independent private representations as in [DT162](omitted-column.md).
Every standalone relation has exactly the same cost on A and B.
The total Boolean task has A cost $\Theta(k\log k)$ and B cost
$\Theta(k^3\log k)$. Probe addresses here have length $O(k\log^2 k)$.
Thus exact preservation still permits exponent three.

The difficulty is a caller who makes many cheap attempts
and needs the expensive answer only once. Reproducing the
worst-case price of a standalone attempt might seem to leave
no room for delaying its cheap outcomes. The replacement below
can inspect a list of possible future tests all at once.
That pays for a delay inside a standalone algorithm, where
the next tests can be predicted. The helper in the joint
problem can demand exactly the column omitted from a copy.

## Parameters and interface

Take $k=2^p\ge 8$, $R=k^9,C=k^{50}$ and $M=k^{12}$ tags. Use
the same labels, gates $G$, helper and task as DT162 with
$m=L=13p+k(1+59p)$ bits per label. Set $W=100p$.
In detail a label names an active bank, at most $k$ exceptional
rows with assigned columns, and a tag. At bank $j$ and row $r$,
$G_y(j,r,c)$ requires every column on an ordinary active row,
just the assigned column on an exceptional active row and
nothing in an inactive bank. The helper holds label $x$ and
columns $K_{jr}$ satisfying the requirement on its active bank.
It can read column bits, test tags and read label bits given
a matching tag, with zero on a wrong tag. Every tuple of legal
representations is allowed. The task is one bit

$$
 F=[\text{all tags equal the helper tag and }y_{a(x)}=x],
$$

where $a(x)$ is the active bank. On the devices replace the
entire interface by the following one. Keep direct unit tag
equality tests. A has a private row $r$ and flags
$h_c\ge G_y(j,r,c)$ as before. A allows direct row bits at unit cost and
direct flags for $W$ probes each. These weights mean independent
parity words with arbitrary bits subject to the prescribed parity.
An algorithm seeing the words can be simulated at weighted cost
by giving zero until the final distinct position, then buying the
answer. This works also when other probes reveal the same bit.

There is one private $m$-bit key. Read a key bit at unit cost.
Each of the following probes costs one and requires a supplied
key, returning zero on an incorrect guess.

* Test whether the tag belongs to a specified set of at most $m$ tags.
* Read any bit of the label conditional on a specified tag match,
  returning zero on mismatch.
* For any set $S$ of at most $m$ columns, read $\bigvee_{c\in S} h_c$,
  or read any label bit conditional on that OR, returning zero
  when the OR vanishes.

B has one independent such representation for each omitted column
$c_*$, all of the true label, with its own key. In a copy forbid
all column sets containing $c_*$ and remove the weighted direct
flag probes. Keep direct tag tests and unit row bits in each copy.
A answers all B probes
at unit cost by using the same key, row and flags in every copy.

## The reverse comparison

Consider an optimal weighted A solver of cost $u$.
We have $u\le M+2m<2M$ by guessing all tags and buying the
key and label. Simulate its first $m$ key-related probes
(including gated requests) for free using the binary delay of
[DT81](hidden-bank.md). Keep the larger side on a key bit, rule
out a guessed key and return zero on a gated call. Freeze a
surviving simulated key after $m$ such probes. Later translate
correct simulated key guesses to a real B copy's key.

Choose the copy before starting. For each possible row and tag
trace the solver with the simulated key, all flags zero and all
conditional label-bit replies zero, even for the true tag. Give
true tag-test and row replies. Cap fictitious histories at the
budget. Choose $c_*$ absent from every column set and direct flag
on all these traces. At most $R M u m < C$ columns were mentioned.

Whenever the copy is bought, use its actual row and flags, with
the omitted flag set to one. This extra hit is permitted.
A first deviation from the trace of that row and tag can only be
a one on a flag, an OR or a conditional label bit. This supplies a
**witness** for reading any label bit in one gated probe, either
a true tag or a set of columns with a true OR. Thus by the first
time the omitted column is needed, a witness is already known.
ORs involving that column return one, and conditional reads on
such ORs use the witness. Other gated queries can always be
answered directly. In particular a zero on a conditional bit need
not tell whether its condition held.

Pass direct tag tests and row probes through, using the selected
copy for row bits, until a weighted flag probe occurs or
the first $m$ key-related probes have been simulated. In the
latter case buy the B key for $m$ and follow the simulation
above. Those $m$ probes have already been saved. Weighted probes
now cost at most one each.

Suppose instead that the first weighted probe occurs after $q<m$
key-related probes. Let $v$ denote the remaining A budget
**after** charging this weighted probe. If $v<m-q$, no gate
can become informative. Keep the selected row with all flags
one, continue the delay and pass row and tag tests through. This is
legal for every actual label. Otherwise buy the B key and read the
row. The following lookahead uses the $W$ probes just charged.

If a successful direct tag test is already known, go to the
known-tag case below. Otherwise trace forward from the first
weighted probe, using the known row, failed direct tag tests,
zero flags and the simulated key delay. Stop at the earliest of

* a leaf or the $m$th cumulative key-related probe,
* $m$ direct tag tests or $m$ direct flags since this segment began,
* immediately before a direct test of the omitted flag.

All gated probes on the segment are still hidden. Ask for the
gated membership test on all listed tags, and the gated OR on
all listed flags. If either is positive, learn the tag by binary
search on the listed tags or by reading its $12p$ bits via the
positive OR. Reaching the omitted flag guarantees a positive
membership test. Indeed without an earlier successful direct
tag test this provisional path agrees with the zero-flag trace
for the actual tag, which never touches the omitted column.

**Known tag.** Restart at the first weighted probe, retaining
the previous simulated key history but now choosing every flag
to be a hit. Keep the same row. No earlier probe constrained the flags. All direct tag,
flag and row queries can be answered for free. After $m$
key-related probes every conditional payload bit is available
at unit cost via the known tag. Thus if $m-q$ further key
probes occur, their savings together with the earlier $q$ pay
for the B key. Otherwise there is no cost beyond startup,
which fits since $v\ge m-q$.

**Both batches negative.** The simulated segment is real on the
augmented copy. At $m$ accumulated key probes or $m$ direct tag
tests enough A probes have been saved to pay for the B key.
At $m$ direct flags the $m-1$ further weighted charges suffice
too. Continue ordinary simulation. At an earlier leaf the
remaining budget $v\ge m-q$ plus the $q$ already saved covers
the key even if some budget goes unused.

In all cases startup besides the B key costs at most
$9p+2+12p<W$, covering the row, two batch tests and learning
the tag. The first weighted charge pays for all of this.
This proves exact transfer.

## Joint costs

A reads each direct row and tests the helper column's direct
flag. On a hit buy the key and read the label via the singleton
OR. Verify tags, read the helper label and, after buying at most
one further key, the active label by its tag. The cost is
$O(k(W+p)+m)$.

Against fewer than $T=k^2m$ B probes, assign each copy on
first touch a fresh row in this bank whose helper entry has
never been queried or reserved. Reserve its omitted column
there immediately and answer all row probes truthfully.
Use column one on a first helper touch unless reserved.
Keep all helper replies consistent thereafter.
There is room since $2T<R$. Delay each copy's key independently
for its first $m$ key-related probes. Call it activated once
those $m$ probes have been made. On activated
copies answer according to the frozen key with all visible
flags zero. Give negative tag tests, membership and conditional
reads on all interfaces. Fewer than $k^2$ copies activate, so
some bank has fewer than $k$ activated copies. Make that bank
active with precisely the rows of its activated copies exceptional,
assigning the reserved columns there, and choose a fresh
tag avoiding all guessed tags, including batches. This is
possible since $k^2m^2+2<M$. Activated copies there can put
their sole hit at the omission. Unactivated copies keep every
previously assigned row and can use any legal flags with surviving
keys. Even ordinary rows are fine as no flag was exposed.
All other completions
and the opposite answer by changing one tag follow as in DT162.

These orders are tight for this example. Against fewer than
$m$ probes on A, use fixed rows, all hits, delayed keys, failed
tag guesses and constant helper entries. Two fresh tags allow
both outcomes with an ordinary active bank. On B, try $k+1$
different omissions per bank. Buy each key, read that row's
helper column, and test its singleton OR if visible, otherwise
any visible singleton. A hit lets us finish. With a positive
instance every miss in the active bank must have used an
exception whose assigned column is omitted. Distinct omissions
would need more than $k$ exceptions.

### Address length

The private data have polynomial size. A probe can specify
$m$ columns, each of $50p$ bits, and one $m$-bit key. This
gives $O(k\log^2 k)$ bits per address. [DT162](omitted-column.md)
uses $O(\log k)$ but permits small relative error in standalone
cost. [DT181](exact-levels.md) achieves both logarithmic
addresses and exact equality by guessing a small key one
candidate at a time and checking local projections of the
helper label.
