# How often must a computation get a chance to stabilize?

Use the [two independent jobs of ER30](order.md). On a bit tick
report that bit with error at most $p$, where $0<p<1/2$ is fixed.
On a trit tick answer whether the letter equals a named one at
quarter error. Require the guarantee at **each fixed prefix and
request**. A free random program chooses the initial state,
updates and readouts. Each update is invertible given the letter,
time and program. The public schedule and horizon are known.

Let $K(t)$ be the number of trits through bit $t$. For $n$ bits,
$k$ trits and minimum peak width $M$, measure the excess in nats

$$
D=\ln M-nc-kd,\qquad
c=\ln2+p\ln p+(1-p)\ln(1-p),
$$

with $d$ the [three-letter rate](three.md#two-optimal-sheet-sizes).
Define $F(t)=\sqrt{t\ln\ln(e^e+t)}$.

**ER34 and ER36.** There are constants $0<a<A<\infty$ depending
only on the tasks.

* If $K(t)\ge A F(t)$ from a fixed time on, then $D=O(1)$.
  In particular $K(t)=\lfloor t^{3/4}\rfloor$ suffices.
* If $K(t)\le a F(t)$ from a fixed time on, then
  $D=\Omega(\sqrt{\ln n})$.

The starting time must be uniform over the family of schedules.
No regular spacing is required. This identifies the transition
scale up to constant factors for schedules that follow these
envelopes. [ER39](coefficient.md) gives an explicit necessary coefficient.
At quarter error a coefficient below 21.640936365 forces at least
order $\ln\ln n$ excess. For regular supply the [upper bound](sharp.md) now matches
that coefficient strictly above it, and [equality](endpoint.md)
still costs divergent excess. The lower bound also holds with a charged seed.

**Why the extra iterated logarithm?** At each doubling of the
trit count the register has a fresh chance to run into trouble.
The relevant tail probability is exponentially small in the ratio
of squared trit count to duration. When that ratio is proportional
to the logarithm of the scale index, summability becomes possible.

## A scale sum for arbitrary schedules

**ER37.** For $n\ge1$ and $z>0$ put

$$
S_z=\sum_{i=0}^{\lfloor\log_4 n\rfloor}
  \exp\left(-z\,\frac{K(4^i)^2}{4^i}\right).
$$

There are fixed positive constants $B>b$ and $C$ such that

$$
C^{-1} S_B-C\le D\le C(1+S_b).
\tag{1}
$$

The constants **inside** the exponentials may differ. In
particular (1) need not give matching orders on a given schedule.

The lower bound follows directly from
[ER32](squares.md#a-lower-bound-from-several-scales).
Its radius is $R_*+8C_0 K(4^i)/2^i$. Squaring costs only a
constant and a constant multiple of $K(4^i)^2/4^i$.
For large $i$ excluded by the radius cutoff, the latter ratio
is at least a constant times $4^i$. Restoring all these terms
costs a bounded sum.

**Deducing the threshold.** If $K(t)\ge A F(t)$ then beyond
a fixed initial segment the summands of $S_b$ are
$O((i+1)^{-bA^2})$. Take $bA^2>1$. Conversely if
$K(t)\le a F(t)$, those of $S_B$ are at least a constant
times $(i+1)^{-Ba^2}$. Take $Ba^2\le1/2$ and sum. This proves
the stated conclusions of ER34 and ER36 once we establish the
upper bound.

For example a schedule with
$K(t)=\lfloor\sqrt t\,(\ln\ln(e^e+t))^\theta\rfloor$ for
all large $t$ has bounded excess when $\theta>1/2$. For
$0<\theta<1/2$ its excess exceeds $(\ln n)^{1-\epsilon}$
eventually for **every** fixed $\epsilon>0$, yet is
$o(\ln n)$. Both statements follow by comparison of the
summands with powers of $i$.

## Upper bound

We need three constructions.

* A separate block of $u$ trits followed by $v$ bits costs
  excess at most $C+[\ln(\sqrt v/(1+u))]_+$ for $v\ge1$
  by [ER30](order.md). An all-trit block has bounded excess
  by [ER15](transport.md).
* Many consecutive scales can share one register. The
  [single-register lemma](bridge.md) uses epochs labelled by
  successive powers of two $m=m_0,2m_0,\ldots$. Each contains
  $m/4$ trits and any number of bits in any order. The last can
  contain fewer trits. For epoch length $N_m$, bounded excess
  suffices for the entire job whenever
  $\sum_m e^{-\lambda m^2/(m+N_m)}\le\delta$.
  We may increase the fixed starting power $m_0$ so the sum
  over all epochs with just $m/4$ trits and no bits is below
  $\delta/2$.
* Independent registers assigned disjoint subsequences can be
  run in parallel. Update the appropriate register on each tick.
  Excesses add when taking their product, including all garbage.

The issue is how to allocate earlier trits when a new job starts.
We describe the allocation explicitly.

### Epochs in the real schedule

Group ticks by the cumulative trit count just after each tick.
At scale $m=2^j\ge m_0$ use counts $m,\ldots,2m-1$. Include
every such scale reached, even if it has no bits. Only the
last can have fewer than $m$ trits. Counts below $m_0$ form
an initial segment. Let $t_j$ be the **cumulative** bit count
through the end of scale $j$. Call a scale sparse if
$t_j>\sigma m^2$, for a small fixed $\sigma>0$.

At each scale put the first $m/4$ of its trits, or as many
as are present, in the pool for that scale's own use. In a
complete scale reserve a disjoint $m/2$ trits for the possible
start of a new job at the **next** scale. Thus a job starting
at $m$ can use $m/4$ reserved trits strictly before it.
For a start at $m_0$ reserve that many from the initial segment
if $m_0$ is reached. All other trits and unused allocations
will run as one separate trit job.

### Runs of sparse scales

For a maximal consecutive run $j,\ldots,l$ of sparse scales,
assign all its bits and $2^j/4$ reserved preceding trits to
one block. If the run is followed by another scale then
$t_l\le t_{l+1}\le\sigma 4^{l+1}$. ER30 charges $O(1+l-j)$
excess. The same estimate holds for a terminal run except for
an additional $O(1+[\log_4 n-l]_+)$, using $t_l=n$.
When the first scale exists and is nonsparse, its cumulative
count bounds the number of initial bits by $\sigma m_0^2$.
Store those initial bits exactly. If the first scale is sparse, simply include those
bits with the first sparse run and **omit** its reserved trits.
This changes the estimate by at most a constant since $m_0$
is fixed. If no scale is reached, use the standalone bit
construction with excess $O(1+\ln n)$.

All these costs are $O(1+S_b)$ for any fixed $b>0$.
Indeed fix an integer $q>0$ with $4^{-q}\le\sigma$.
Each sparse scale $j\ge q$ supplies a distinct index $i=j-q$
with $4^i\le t_j$ and $K(4^i)<2^{j+1}$. Its term is bounded
below by a fixed positive constant. In a terminal sparse run,
every further bit index $i>l$ through $\lfloor\log_4 n\rfloor$
also contributes a positive constant since $k<2^{l+1}$.
If no scale is reached then $k<m_0$, giving the same reasoning
for the standalone cost.

### Runs of the other scales

For every remaining scale take all its bits and its own trit
pool, in schedule order. Write $N_m$ for this subsequence
length. Its charge is

$$
x_j=\exp(-\lambda m^2/(m+N_m)).
$$

Since $N_m\le m/4+t_j\le m/4+\sigma m^2$, choose $\sigma$
small and $m_0$ large enough that $x_j\le\delta/4$.
Split each consecutive run greedily into jobs of total charge
at most $\delta/2$, starting a new job when adding a scale
would exceed this. Every job except the last in a run has
charge greater than $\delta/4$.

For a job beginning at $m$, fill in all smaller epochs of the
single-register lemma using just the reserved preceding trits.
They need $(m-m_0)/4$ in total, within the $m/4$ available.
Their summed charge is below $\delta/2$. The lemma applies to
the resulting job. All nonfinal real epochs have their full
pool and no reserved trit is used twice. Thus the remaining
cost is at most a constant times the number of runs plus
$O(\sum x_j)$. The number of runs is at most one plus the
number of sparse scales.

Finally $\sum x_j=O(1+S_b)$ for sufficiently small $b$.
When $t_j<m$ the charges are $O(e^{-c_0 m})$ and sum to a
constant. Otherwise group scales by $i=\lfloor\log_4 t_j\rfloor$.
Then

$$
x_j\le e^{-c_1\,4^{j-i}},\qquad
4^{j-i}\ge1/\sigma,\qquad K(4^i)<2^{j+1}.
$$

For each nonempty group let $j_*$ be its least index. Since
$4^{j-i}$ grows geometrically, the sum over this group is at
most $C e^{-c_1\,4^{j_*-i}}$. This is bounded by a constant
times the $i$th summand of $S_b$ when $b\le c_1/4$.
Summation proves (1). $\square$

## What remains open

[ER38](sharp.md) and [ER40](endpoint.md) locate the exact threshold
for regular supply, including the endpoint. [ER41–43](integral.md) give
the order at equality and on regular perturbations. For general irregular schedules the two
exponents in (1) may still give different predictions.
