# A cheaper answer can lose on a task made only of answers

**DT31.** Take independent copies of the [eight-sign device](unattained.md).
A stores eight signs with exactly one minority. Its answer is the majority.
B stores the answer once and a blank once, in either order. Only individual
positions can be probed. For one sign B wins, $3/2$ probes against $9/4$.
For every deterministic client B is at least as cheap.

Now allow private randomness and require zero error. Take **any total
search relation on the answer signs alone**. There is no external data,
no promise on the vector of signs, and no probe spanning two devices.
Write $R_A,R_B$ for the two optimal worst-case expected query counts.
Then

$$
 \boxed{\displaystyle
 \sup_{k,C:\ R_A(C)>0}\frac{R_B(C)}{R_A(C)}=\frac98.}
$$

No finite task reaches the supremum. Some finite task already has
$R_B>R_A$, answering [the intrinsic comparison](intrinsic.md#dt31--the-intrinsic-comparison).
Consequently the maximum additive advantage $G_k$ grows as $\Theta(k)$
by repeating that task. The implied lower constant can be extremely small.

**What is the noisy sign good for?** A leaf that has read a single
position cannot use that reply as evidence of either answer. But a
string of such replies can tell the algorithm **where to look for
evidence**. We make that distinction measurable. Nearly all the work
goes into choosing an address. On the hard inputs the final proof
is just one bit at that address, encoded as a parity.

## Strict upper bound

Use the [DT21 simulation](unattained.md#upper-bound-and-the-cost-of-approaching-it)
independently on each coordinate. Let $V$ be the virtual source cost,
$T$ the number of touched coordinates and $N$ the number touched at least
twice, caching repeats. A first request costs the simulator $9/8$ in
expectation. With probability $3/4$ it buys the sign and replies truthfully
twice. Otherwise it replies with a fair sign followed by its opposite,
buying the answer only on a third request. This gives the exact law
of a uniform minority position for each sign. Past the first request,
continuing costs the simulator at least $1/2$ less than the source in
expectation conditional on continuing. In the unpaid branch a second
request is free, and a third costs $3/2$ for those two requests together.

Conditioning on the other simulators' tapes as in [DT30](intrinsic.md),
the replacement's expected cost on each input is at most

$$
 \mathbb E[V+T/8-N/2]\ \le\ 9R_A/8-5/8.
$$

Indeed $V\ge T+N$, and $N\ge1$ on every run of a nontrivial task.
Otherwise the leaf would be consistent with every answer vector,
giving a constant solution. This proves strictness.

## A total task with two kinds of evidence

Use bits for signs. Choose $n=2^b$, an integer $1\le m<n$ and a
positive integer $W$. Use $n$ answer bits for a guide $y$. For each
$r\in\{0,1\}^n$ use a separate record of further answer bits.
Each logical bit of a record is the XOR of $W$ fresh answer bits.
Every underlying answer bit, including every share, uses its own
copy of the same device.

A record contains one acceptance bit and a complete binary tree over
the $n$ guide positions. Each internal node stores a $(b+1)$-bit
unsigned integer. Thus the total number of devices is

$$
 k=n+2^n W(1+(n-1)(b+1)).
$$

An output names an address $r$ and gives either of the following.

* **Acceptance.** The acceptance bit at $r$ is one.
* **A broken claim.** The bit is zero, and the output specifies
  a failing path in this record, as defined below.

A rejection claims at least $m$ disagreements between $r$ and $y$.
Start with demand $m$ at the root. At an internal node with demand
$u>0$, its field $v$ sends $v$ units left and $u-v$ right.
If $v>u$ the path fails here. Otherwise follow either child with
positive demand. At a leaf the path fails if the demand exceeds one
or the corresponding bits of $r,y$ agree. A path must obey every
earlier split. A leaf with demand one and an actual disagreement
is a sound endpoint and gives no solution.

These rules define a finite relation on **all** bit strings.
In particular at $r=y$ any rejection has a failing path. The trees
may be arbitrary and need not agree with one another. Their role
is to make a false claim locally refutable.

## Source upper bound

Read a uniformly random position of each guide device independently
and take the resulting string as $r$. On every fixed input its distance
$D$ from $y$ has law $\operatorname{Bin}(n,1/8)$. Read the acceptance
bit exactly. On rejection walk down the tree, choosing a child in
proportion to its demand. Check the guide bit exactly if needed.

A sound endpoint receives probability exactly $1/m$ by telescoping.
There are at most $D$ such endpoints. Thus for $D<m$ a single walk
finds a failure with probability at least $1-D/m$, even if some
fields are malformed.

Try at most $t$ independent walks. On exhaustion learn all of $y$
exactly and use address $y$, where one walk always suffices on
rejection. This makes the procedure zero error even in the far tail.
Any answer bit costs at most three probes by majority. Define

$$
 H=3(Wb(b+1)+1),\qquad
 p=\Pr(D>d_0),\qquad s=\frac{m-d_0}{m}
$$

for $n/8<d_0<m$. One walk costs at most $H$. Conditional on
$D\le d_0$, the expected number of walks is at most $1/s$ and
the chance of exhaustion at most $(1-s)^t$. Hence

$$
 R_A \le n+3W+H(1/s+tp)
       +(3n+3W+H)(p+(1-s)^t). \tag{1}
$$

No expected-cost claim assumes random device rows. The only
randomness used in this estimate is the algorithm's own.

## How much can the records leak?

Use a distribution on perfectly legal inputs. Take the guide uniform.
Accept exactly the addresses at distance less than $m$. For every
other address choose the first $m$ disagreeing positions, and fill the
tree with their actual left-subtree counts. Use zeros at accepting
addresses. Choose each parity sharing independently and uniformly
subject to its value. Every solution now has distance less than $m$.

First consider unit queries directly to the underlying answer bits.
A deterministic or randomized algorithm may choose its record reads
adaptively, interleave them with guide reads, and use the **locations**
of successful records in any way it wants.

In each parity block the first $W-1$ distinct reads are independent
fair noise, and the last reveals the logical bit. Generate the noise
as needed. This gives the distribution of a fixed uniform sharing.
Fix the noise tapes and algorithm coins. What remains is a binary
tree with $q$ guide questions and $h$ completed logical bits along
a given leaf, costing at least $q+Wh$ underlying reads. Suppress
repeats and steps with fixed replies. One can keep forced binary
branches with their unused outcome pruned.

At a leaf outputting $r$, the $q$ guide replies specify a subcube
of uniform mass $2^{-q}$. Ignore all restrictions from the record
bits **except** that a correct output must have fewer than $m$
errors. On this whole subcube the other $n-q$ bits are fair.
If $Z$ counts disagreements there, then for every $\theta>0$

$$
 \Pr(\text{leaf})
 \le 2^{-q}\Pr(Z<m)
 \le 2^{-q}\exp\left(\theta(2m-n+q)+n\theta^2/2\right).
$$

The last bound uses the exponential moment of $n-q-2Z$,
$(\cosh\theta)^{n-q}\le\exp(n\theta^2/2)$, obtained by comparing
power series. This use of the **whole** subcube avoids assuming
that unseen guide bits stay independent after reading advice.

Take $\theta=1/W$. Multiply by
$\exp((n-2m-n/(2W)-q-Wh)/W)$. Each term is now at most
$2^{-q}e^{-h}\le2^{-q-h}$. These weights sum to at most one over
leaves by binary tree counting. Convexity of the exponential gives

$$
 \mathbb E[q+Wh]\ \ge\ n-2m-\frac{n}{2W}. \tag{2}
$$

The proof even allows arbitrary binary advice about $y$ at cost
$W$ per bit. It accounts for how the algorithm selects the address.

Finally sample independent uniform blank placements in the B devices.
A direct-bit algorithm can simulate B by generating the placements
itself and buying a bit only upon a hit. The expected B bill is at
least $3/2$ times the expected number of distinct hit coordinates
by the [stopping bound](erasures.md#the-stopping-calculation). For
each coordinate fix all the signs, other placements and coins before
applying that bound. Combining with (2),

$$
 R_B\ \ge\ \tfrac32\left(n-2m-\frac{n}{2W}\right). \tag{3}
$$

## Parameters and scope

Take $W=\lceil n^{1/3}\rceil$, $d_0=\lceil n/8+n^{2/3}\rceil$,
$m=d_0+\lceil n^{2/3}\rceil$ and $t=\lceil b/s\rceil$ for large
$n$. By the variance of $D$, $p=O(n^{-1/3})$, and
$(1-s)^t\le e^{-b}$. Equations (1) and (3) give

$$
 R_A\le n+O(n^{2/3}\log^2 n),\qquad
 R_B\ge 9n/8-O(n^{2/3}).
$$

Together with the upper bound this proves the theorem. $\square$

For a finite example take $b=26$, $W=16$, $m=17n/128$,
$d_0=33n/256$, $t=34b$. The [checker](check_noisy_address.py)
uses rational arithmetic, $p\le(7n/64)/(d_0-n/8)^2$ and
$(1-s)^t\le 2^{-b}$. It gives $R_A<68{,}279{,}371$ and
$R_B\ge70{,}778{,}880$. It also exhausts count trees through four leaves,
including malformed ones, and optimizes adaptive information
purchase on small guides.

**The cost measure matters.** This family has an exponentially
large array of devices. The task is specified by a short rule,
but its input is huge. Computation of addresses, local arithmetic
and private randomness are free. The result concerns total search,
with many possible legal answers. It leaves open whether a single
uniquely determined output bit can exhibit the reversal
at eight positions. [DT38](boolean-barriers.md) excludes several
classes. [DT40](defect-search.md) gives a total Boolean example
at nine positions.

[DT32–33](experiment-ratio.md) give the general ratio formula
under symmetry and show why the one-minority family first
reverses at length seven.
