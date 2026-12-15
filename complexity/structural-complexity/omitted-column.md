# Almost identical search costs with short probe addresses

[The cubic upper bound](many-devices.md) · [First separation](hidden-bank.md) · [Checks](check_omitted_column.py)

The [first counterexample](hidden-bank.md) gives a replacement
device one private table for every short algorithm. Is that
enormous collection responsible for the change of exponent?

**One copy per omitted column suffices.** A standalone strategy
can choose the omission before asking anything. A computation
using an independent helper can require exactly the column
missing from its copy. Even with polynomially many binary probes,
simultaneous replacement can cost almost the cube of the original
depth on a unique Boolean task.

## DT162 · The cubic exponent with logarithmic addresses

Use the deterministic model of [DT78](many-devices.md).
There are $k$ independent devices, each with an observable
interface of unit binary probes and a hidden semantic label.
Private representations may differ between the two versions.
Every product of legal private inputs and a legal helper input
is allowed. Local computation and probe descriptions are free.
Let $k=2^p\ge8$ and take $b=1$ or $b=p$.

**Theorem.** With $O(\log k)$ bits per probe address, for
every device $j$ and **every** standalone search relation $Q$
on its label,

$$
       D_{A_j}(Q)\le D_{B_j}(Q)\le (1+1/b)D_{A_j}(Q).
$$

A single total Boolean function of the labels and helper has

$$
             D_A(F)=\Theta(b k\log k),\qquad
             D_B(F)=\Theta(k^3\log k).
$$

All devices can be changed at once. Taking $b=p$ makes the
relative overhead tend uniformly to zero. With $b=1$ the
gap is $\Theta(t^3/\log^2 t)$ in terms of the source cost $t$.
Together with DT78 this fixes the exponent at three, versus
two when deadlines transfer. The result counts worst-case
deterministic probes. It assumes neither unrestricted raw
bit access to the private input nor a uniform time bound
on constructing the strategies.

### A word that permits many initial zero replies

Use
$$
 R=k^9,\quad C=k^{18},\quad L=13p+k(1+27p),\quad
 U=k^7,\quad D=9bL.
$$
In particular $L<k^4$, $D<U$, $RU<C$ and $k^2L+k^2+1<R$.

For each delay $d\in\{L,D,U\}$ there is a representation
of any $L$-bit payload by a binary word of length $d+4L$.
Every word used decodes uniquely. Any set of at most $d$
positions may be fixed to zero before deciding on the payload.
One probe reads any requested position. Reading the whole
word always suffices.

The public decoding data can have polynomial size. Write
$n=d+4L$ and choose $n$ independent uniform binary matrices
$M_i$ of size $L$ by $n$. The first one of a nonblank
word selects $i$. Apply $M_i$ to just the later coordinates
of the word, setting the preceding coordinates and bit $i$
to zero. Reserve all zeros as a blank word.

For any fixed $4L$ positions left free, use the first $2L$
as possible selectors and the last $2L$ as data. A fixed
selector fails to have rank $L$ on the data with probability
at most $2^{-L}$, by a union bound over the nonzero row
combinations. The probability of failure for any free set
is at most
$$
                    n^{4L} 2^{-2L^2}<1,
$$
since $\log_2 n<L/2$. Fix successful matrices. We can now
choose a selector of full rank, set its bit and solve for
the data by linear elimination. This gives polynomial-time
encoding and decoding with polynomial nonuniform data. The
matrices themselves can be found by finite search. No efficient
uniform construction is assumed.

This is an instance of coding with stuck-at-zero positions.
See [Gabizon and Shaltiel on defective memory](https://www.cs.haifa.ac.il/~ronen/online_papers/defects_full.pdf)
for the broader coding problem. The role of those positions
here is to defer a commitment to the hidden label or row
while answering adaptive probes.

### Labels and the unchanged helper

A label consists of a bank $a\in[k]$, at most $k$ exceptional
rows in $[R]$ with one assigned column in $[C]$ per such row,
and a tag in $[k^{12}]$. Use $L$ bits by sorting, padding and
adding presence bits. Put $G_y(j,r,c)=1$ exactly if bank $j$
is active for label $y$ (that is, $j=a$), and the row is
ordinary or $c$ is its assigned column.

The helper holds label $x$ and columns $K_{jr}$, constrained
only by $G_x(a(x),r,K_{a(x)r})=1$ for each row of its active
bank. Its column entries are readable by individual bits.
Each device $j$ holds a label $y_j$. On each device and on
the helper one may test for a specified tag, or request any
one bit of the label by supplying the tag, getting zero on
a wrong guess. A common global interface on each device also
lets one read an encoding of its label with delay $U$.

The task is
$$
 F=1\quad\Longleftrightarrow\quad
 \text{all device tags equal the helper tag and }y_{a(x)}=x .
$$

Knowing **any one** true device tag lets the caller finish
in $k+1+2L$ probes. Check all tags, then read the helper label
and the label at its active bank. Thus cheap verification uses
short addresses even though the full labels are long.

### The two interfaces

On A, in addition to the common interface, a private input
chooses a row $r$ and flags $h_c\ge G_{y_j}(j,r,c)$ for all
columns. Extra hits are allowed. One may read

* the bits of $r$ directly, or bits of a private encoding of
  the same $r$ with delay $L$ (pad the payload to length $L$),
* each flag,
* each bit of a separate word for that column. The word
  encodes $y_j$ with delay $D$ on a hit and is blank on a miss.

On B there is a copy for each possible omitted column $c_*$.
Independently in each copy choose legal A row, flag and word
data with the true label. Only the **encoded** row is readable.
All flags and column words are readable except those at $c_*$.
The shared label and global interface are unchanged.

There are only polynomially many available binary probes.
Each names a bounded number of banks, columns, bits, rows or
tags, all from polynomial ranges. No address names a decision
tree. Even the private data per input can be given by a polynomial
number of bits. The fixed code is part of the public model.

### Every standalone task

A can answer each B probe with one probe. Use the same A
row, encoded row, flags and column words in all copies.
This is one legal B input, so it proves the first inequality.

For the converse, fix an A solver of depth $u$ for any relation.

* If $u\ge U$, read the global encoded label on B at cost
  $U+4L\le(1+1/b)u$ and compute any legal answer.
* If $u<D$, simulate a fixed row and representation, all flags
  one and zero answers on every delayed label word. Pass the
  tag probes through to B. For the actual label this transcript
  can be completed, since extra hits are legal and no word
  was probed more than its delay.
* Suppose $D\le u<U$. For **each** possible row trace the A
  solver with that row, a fixed canonical encoding of it,
  all flags zero, all column words blank, zero global word
  replies and unsuccessful tag guesses. Trace at most $u$
  steps even on fictitious histories, completing the tree
  arbitrarily there. Together these paths mention fewer than
  $Ru+1\le RU$ columns. Here a probe of a column word also
  mentions its column. Since $RU<C$, choose a single omitted
  column outside this union.

In the last case read the B copy's encoded row in $5L$ probes.
Use the decoded row and its canonical representation in the
simulation. Give zero replies on the delayed global word.
A successful tag guess allows reading the actual label and
finishing directly. For a conditional label-bit call, first
test the supplied tag instead of requesting the bit. On a
miss the reply would be zero. On a match buy the label.

On the first mention of a column, read its flag in the
copy, even if the original probe asked for a word bit.
A miss costs one probe and permits simulating that column's
blank word. Repeated mentions need no extra information.
Up to the first hit or successful tag guess, the trajectory
is exactly the traced one. In particular the omitted column
is never needed on this part of the run.

If the first hit is at step $i$ and $u-i\ge D$, read the
entire hit word for $D+4L$ more probes and finish from the
label. Otherwise at most $D$ simulated steps remain **including**
step $i$. Declare this and all previously untouched columns
hits, including the omitted one. Reply zero on their word
probes, and answer tag and conditional bit probes truthfully
using B. Keep old misses unchanged. All word replies admit
completions for the actual label. This is one legal A path,
since a previous miss came from this very row and an extra
hit is always allowed.

The total in every middle case is at most
$u+5L+4L\le(1+1/b)u$. For a successful tag guess the extra
$L$ bits fit too. This proves the comparison, including
relations with many permissible answers.

### A joint algorithm and its cost

On A, visit the banks in order. Read the direct row, obtain
the helper column for it and test the corresponding flag.
On the first hit read the word and finish using the tag.
If no hit occurs, output zero. When $F=1$ the active bank
forces a hit. This costs $O(kp+D+L)=O(D)$.

For a lower bound on A, give every bank row one and every
flag one, use fixed row encodings, answer zero on every label
word and reject tag guesses. Give the helper column one
throughout. For fewer than $D$ probes both a common label
with no exceptions and a version changing one tag are possible,
by choosing fresh tags and completing the words. Thus the
source cost is $\Theta(D)$.

### Why the replacement needs so many probes

Consider fewer than $T=k^2L<U$ probes on B. Reject all tag
guesses and answer zero on the delayed global words. In every
copy answer zero on **all** queried flags and column words.
This includes queries made before reading the row.

For an encoded row answer zero for its first $L$ probes.
At the $L$th probe of that row activate the copy. There
are fewer than $k^2$ activations. On activation choose a
fresh row in this bank with no helper entry yet queried or
reserved. Fix an encoding of that row consistent with all
earlier zero replies. Reserve its helper column to be exactly
this copy's omitted column. All future row replies use that
encoding. On a helper entry's first touch use column one
unless it has already been reserved, and answer consistently
thereafter. The row count gives enough fresh entries.

After the transcript pick a bank with fewer than $k$ activations.
Make this the active bank of $x$. Make each reserved row
there exceptional with its reserved column. **One additional
exception** is available. Choose another fresh row there
and assign it a column never mentioned by any flag or
column-word probe, possible since $C>T$. Reserve the helper
entry accordingly. This extra row resolves all the copies
whose flags were queried without buying the row.

Choose a tag missed by all guesses. Use $x$ on all devices.
Activated copies of the active bank can have their sole
mandatory hit at the omitted column. In every unactivated
copy of that bank use the extra row. Its mandatory hit was
never probed, whether or not omitted there. The delayed
row codes allow that choice. In inactive banks every flag
may be zero. The delayed global words can all be completed.
Changing one device tag to another unguessed value now gives
the opposite answer with the very same replies, after
rechoosing its unexposed word data. Thus $D_B(F)\ge T$.

For the reverse bound, on each bank try $k+1$ distinct omissions.
Read the encoded row and the helper entry in each. When the
helper column is present try that flag. If omitted try any
other flag. A hit lets us finish. With $F=1$, in the active
bank every miss must use an exceptional row whose assigned
column is omitted. Distinct omissions would require $k+1$
different exceptions. Hence this algorithm is correct and
costs $O(k^2L+D)=O(k^2L)$.

### What exact equality might change

**Yes, the exponent survives exact equality.** [DT163](exact-depths.md)
uses longer addresses and pays its startup cost by looking
ahead at possible probes in a standalone run. The present
simulation spends up to $9L$ extra probes on a long strategy.
The relative expense tends to zero with $b=p$, but the
absolute expense grows. Compare [DT79](branch-search.md)
for exact agreement with a relation as joint task.
