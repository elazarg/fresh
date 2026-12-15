# One shared row vector and a hidden order

**DT200.** In [DT78](many-devices.md), with exact agreement of
**every standalone search cost** and binary probes, simultaneous
replacement can require
$$
                  \Omega(t^3/\log t)
$$
for a single total Boolean answer of original cost $t$. This improves
the previous lower bound for DT164 by one logarithm. There is no
helper. The cost on a source device before a successful hit is just
four probes. Addresses have polynomial length, and there may be
exponentially many probes.

The difference is how the devices share their private choices. Each
contributes a single bit to one common vector. Given a label, the
first place this vector disagrees with the label has to produce a
hit. A replacement can plan many candidate vectors in advance.
A block of logarithmically many fresh coordinates can simultaneously
rule out every vector tried during a whole group of attempts.

[Checks](check_shared_vector.py) · [Exact transfer mechanism](exact-levels.md) · [Lists of visible columns](hidden-rows.md)

## A small family of orders

Take $n=2^p$ sufficiently large, $b=16p$, and
$h=\lfloor n/(4b)\rfloor$. Fix a family of at most $n^{34}$
subsets of $[n]$, each of size $b$, so that every subset of size
at least $n/2$ contains one of them. Indeed a uniform $b$-subset
lands inside such a set with probability at least $4^{-b}=n^{-32}$.
The probability that $n^{34}$ independent trials miss some such
set is at most $2^n\exp(-n^2)<1$. A successful family can be
found by finite search.

A label $y$ consists of a word $w\in\{0,1\}^n$, an ordered
sequence of $h$ disjoint blocks from the family, and a tag in
$[n^{20}]$. Order the coordinates by taking the blocks in
sequence, increasing within each, then the remaining coordinates
in increasing order. A label fits in
$L=n+34ph+20p=O(n)$ bits. For a vector $v\in\{0,1\}^n$ let
$f_y(v)$ be the first coordinate where $v$ differs from $w$
in this order. Set $f_y(w)=1$ so that every vector has an answer.

## Two devices at each coordinate

The task on $n$ independent devices is
$$
                      F=[y_1=\cdots=y_n].
$$
At device $j$ choose one private row bit $r$ and flags $H(v)$.
A hit is compulsory when
$$
                       v_j=r\quad\text{and}\quad f_{y_j}(v)=j.
$$
Any extra hits are allowed. This last freedom is important.
All promises are local to a single device. Every combination
of legal inputs is possible.

Put $m=n$, $P=8n$, $U=n^5$, and $D=n^8$. Each key of cost
$d$ is a private value among $d+1$ alternatives. A unit probe
can test any proposed value. Thus $d$ probes always suffice by
elimination. A gate requires supplying one or more specified
keys, returning zero on any wrong guess.

A has three keys $K,J,Z$ of costs $m,P,U$, respectively.

* A row read, a flag $H(v)$ or an equality test against a
  specified label costs two. With $K$ supplied the same probe
  costs one.
* With $K,J$ supplied, a unit probe reads one label bit ANDed
  with a specified flag $H(v)$.
* With $K,J,Z$ supplied, a unit probe reads any label bit.

B has a copy for every set $S$ of at most $2D$ vectors.
Each has its own independent legal row, flags and keys given
the true label. In that copy remove the two-cost probes and
allow flags, including those in conditional label reads, only
at vectors in $S$. Keep the one-cost gated probes.
Also keep a shared two-cost ungated equality test on B.
A simulates B probe for probe by using one A representation
in every copy. The list address takes $O(nD)$ bits.

A price of two is realized by a pair of private binary probes.
For a zero reply use $00$, and for one use $01$ or $10$,
independently per logical probe. Conversely any bit solver can
be simulated at logical prices by replying zero at the first
distinct position and paying for the answer at the second.
This leaves a legal pair for every eventual input.

## Exact standalone agreement

Work at logical prices. Fix any standalone search relation
on the label and an optimal A solver of depth $u$.
Reading all keys and then the label costs $m+P+U+L<D$,
so $u<D$.

In a simulation, delay each A key for its first $d$ charged
proposals by rejecting the proposed value and discarding it
if present. Freeze a surviving value after these proposals
with deterministic tie breaking. Check frozen keys first,
and if one is wrong give zero. Otherwise if a required key
is unfrozen, charge only the first such key and give zero.
A probe is effective when all required keys are frozen and
correctly supplied. Simulated key tests and ineffective
requests are free. The charges funding different keys are
disjoint.

If $u<P$, simulate arbitrary fixed row and all hits.
The last two services cannot be effective. Only equality tests
need a real answer. Direct equality tests pass through at cost
two, and effective gated equality tests use a real key bought
in any copy from its virtual savings.

Suppose $u\ge P$. For each possible row trace the solver with
all flags zero, all equality guesses negative and all label-bit
replies zero, using the simulated keys. Stop at a leaf or
just before the first effective direct label-bit read with
$K,J,Z$. Cap even impossible histories at $u$. Put in $S$
every vector mentioned by a flag or conditional read on either
trace. There are at most $2u<2D$.

Buy $K$ in this B copy. Use its actual row, true flags on $S$
and extra hits at **every** vector outside $S$. This is a
legal A choice. Use the virtual keys in the A simulation,
translating effective gated calls to the real keys, which can
be bought as needed. Until an equality succeeds, a visible
flag or conditional bit returns one, or backup becomes effective,
the path is one of the two traces. A successful equality
supplies the entire label. A visible one supplies a known hit,
so all later conditional label-bit calls outside $S$ can use
that hit. An effective backup permits direct label reads.
Thus every needed answer is available at unit cost or free.

If any effective gated request occurs, the simulated delay
already pays for $K$. The other keys are only bought when
funded too. Otherwise all real work after buying $K$ is at
most half the simulated cost, so $m+u/2\le u$. This proves
the reverse inequality for every search relation.

## The source and the lower bound

On A read the vector of all row bits and ask every device
for its flag at this very vector. Under equality the coordinate
$f_y(v)$ must hit. A hit lets us read a candidate label and
test it everywhere. This costs $O(n)$. Conversely on fewer
than $m$ probes use a fixed row and all hits, delay the keys
and reject equality guesses. Two fresh tags give opposite
answers. Thus $t=\Theta(n)$.

Against B answer fewer than $m h n/4$ probes. Reject every
label guess. Delay each $Z$ independently for the entire run
and each $K$ for its first $m$ proposals, including proposals
in gated probes. Use fixed $J$ values. A copy **activates**
when its $K$ delay is exhausted. There are fewer than $hn/4$
activations. After activation every visible flag will be zero
and all conditional reads will be blank.

Group activations into rounds of $n/4$, including a possible
short final round. Initially the ordered block prefix is empty.
At activation on device $j$ use row $w_j$ if that coordinate
already belongs to the prefix, and row zero otherwise. Freeze
this row permanently. When a round ends, consider all lists
activated during it. Append a fresh block avoiding both the
old prefix and every device activated in this round. At least
$n/2$ coordinates are available, so the public family supplies
one. Give the word on this block a pattern different from the
restriction of every vector on the round's lists. This is
possible since
$$
                  2^b=n^{16}> (n/4)\,2D.
$$
Finish any short round likewise. Complete the remaining blocks
by the same family property and fill the remaining bits arbitrarily.

For each activated list and each of its vectors $v$ the new
block guarantees $v\ne w$. If the device coordinate was already
in the prefix, its frozen row is $w_j$. A first disagreement at
$j$ is incompatible with $v_j$ equaling that row. If it was
outside the prefix, it was also excluded from the new block.
There is a disagreement strictly before it. In either case
the compulsory hit condition fails. This proves the legality of
**all** promised zero flags simultaneously, even under arbitrary
interleaving of probes.

Unactivated copies may take all hits with their surviving keys.
Set any hidden flags as required. Two tags avoiding every
equality guess yield a common label and then a change on one
device, with the same replies. Thus the replacement cost is
$\Omega(n^3/\log n)$.

The remaining gap to DT78 is a factor $O(\log t)$. The proof
uses a logarithmic block to defeat all the vectors named in a
round. Whether that expense is inherent in the model is open.

## DT201 · A matching algorithm for a variant

A small change gives a family whose replacement cost is exactly
$\Theta(n^3/\log n)$. This is an upper bound for these devices
only. The general upper bound in DT78 still differs by a logarithm.

Replace each block by a sequence of 24 disjoint subblocks of
$p=\log n$ coordinates each. Use $b=24p$ and $h=\lfloor n/(4b)\rfloor$.
All subblocks come from a public family of at most $n^4$ sets of size
$p$. Every subset of size at least $n/2$ contains one by the same
union bound, since a uniform trial succeeds with probability at
least $n^{-2}$. The order runs through the subblocks in sequence,
increasing inside each, then through the remaining coordinates in
increasing order. The description costs $24h\cdot4p=O(n)$ bits.

Allow a flag query at the original price to request the OR of flags
on any list of at most $n^5$ vectors. Likewise a conditional label
bit may use any such OR as its condition. A flag itself is a
singleton OR. B exposes a list $S$ of at most $2Dn^5$ vectors
chosen by the caller, permitting ORs on subsets of $S$.

The two traces still fit in this list. Simulate unlisted flags as
extra hits. An OR touching an unlisted vector is then known to be
one. By the time such an OR occurs, a previously observed positive
OR, a positive conditional bit, a successful equality test or a
backup read supplies any necessary label bits. In particular a
positive OR need not identify an individual hit, since that very
OR can serve as a condition. This proves the same exact standalone
agreement. In the lower bound pick the 24 subblocks successively,
avoiding every device activated in this round and all previously
used coordinates. At each choice at least $n/2$ positions remain.
Their combined $2^b=n^{24}$ patterns outnumber the at most
$(n/4)\,2Dn^5<n^{14}$ vectors on the round's lists. The argument
for the simultaneous completion is unchanged.

For the matching algorithm start with an arbitrary tentative word
$z$. At each pass let $V$ contain every vector obtained by freely
changing $z$ on any one public subblock or one of the fixed
consecutive chunks of length $p$ partitioning $[n]$ (the last
chunk can be shorter). There are at most $(n^4+n)2^p\le2n^5$
vectors. On each device take copy $V$, buy its key $K$, read
its row and ask for the ORs of a partition of $V$ into at most
two permitted lists. Any hit lets us finish by reading the label
using that OR and verifying it everywhere. If all replies miss,
replace $z$ by the vector of row replies.

Suppose equality holds. Each all-miss pass preserves agreement
with the correct word through the already learned initial
subblocks and extends it by the next one. Indeed if a new row
reply at an already learned coordinate differed from the word,
changing that coordinate alone from the old $z$ would trigger
a compulsory hit there. On the new subblock a vector in $V$
can match the correct word at all preceding coordinates and
disagree at the proposed coordinate with its new row value if
that row value is wrong. This again forces a hit. After the
named subblocks, apply the same argument to the remaining
positions in each consecutive chunk, leaving previously learned
coordinates alone. The caller need not know which subblock is
currently being learned.

Within $24h+\lceil n/p\rceil$ all-miss passes the word would be
correct. One further all-miss pass is impossible, since the
unchanged word and a flip of coordinate one both occur in $V$.
If row one equals the correct bit, the unchanged word forces a
hit there by $f_y(w)=1$. Otherwise the flip forces it. Thus after
this many unsuccessful attempts return zero. Each pass costs
$O(n^2)$ and the final verification $O(n)$.
