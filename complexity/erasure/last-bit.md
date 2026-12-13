# The extra bits in a reversible register

[ER4](noisy.md) gives the leading rate for a register that can be
queried at any time. Here take binary letters, ask for the latest
one and forbid erasure. Fix $0<p<1/2$. At each fixed prefix the
probability of a wrong answer must be at most $p$. The machine
draws a private initial state and subsequently uses deterministic
updates, injective for each letter. All state counts include the
seed and any garbage.

**ER5.** The minimum peak memory through time $n$ is

$$
n(1-h_2(p))+\Theta(\log n)\quad\text{bits}.
$$

In fact the terminal width alone costs at least
$n(1-h_2(p))+\tfrac12\log n-O_p(1)$ bits. The constants may depend on
$p$. Since each update is injective, the terminal width is the peak.

With a [free random program](quota.md), the lower bound is
attained up to an additive constant in bits. The question
about a private seed at the end of this note remains open.

## How many inputs fit behind a single state?

On a run define the error word $e_1\cdots e_n$ by comparing the
hypothetical readout at every tick to the input bit there. Given
the terminal state and the error word we can reconstruct the input
and initial state. Correct the last prediction with $e_n$, invert
the update for the recovered letter, and continue backwards.

Under uniform input and the machine's seed the expected error
count is at most $pn$. Fix one initial state with at most this
average. Put $w=\lfloor pn\rfloor$ and $s=w+2$. If $M$ terminal
states are available, summing positive shortfalls below $s$ gives

$$
2^n\le\sum_x(s-|e(x)|)_+
\le M\sum_{i<s}(s-i){n\choose i}
\le O_p(1) M {n\choose w}.
$$

The last estimate holds for large $n$ because starting at $w+1$
and moving down, successive binomial coefficients decrease at
least geometrically, and the first term is within a constant
factor of the one at $w$. Stirling's formula now gives the stated
lower bound. A simple entropy bound would lose the logarithmic term.

## Spending a fixed number of mistakes

The matching idea is to aim for a uniform error word of weight
$m=\lfloor pn\rfloor-1$ for sufficiently large $n$. Each tick then
has error probability $m/n\le p-1/n$. The errors are correlated.
After $t$ ticks with $r$ errors, each particular error prefix has
probability

$$
q_{t,r}=\frac{{n-t\choose m-r}}{{n\choose m}},
$$

with impossible binomial coefficients taken as zero. On a valid
prefix the next error bit $e$ has probability
$q_{t+1,r+e}/q_{t,r}$. This is sampling without replacement.

The following slot counts let us implement that plan, up to rare
failures, by reversible updates. Define real target sizes

$$
V_{t,r}=n^8(1+1/n)^t\,2^t q_{t,r}.
$$

Keep a layer for each $0\le r\le t$ with $V_{t,r}\ge n^4$.
Allocate $N_{t,r}=2\lceil V_{t,r}/2\rceil$ states there, half
predicting each bit. Initially use a fixed slot in layer zero.

For each time, layer and current bit $x$, use an independent random
rotation of equally spaced source slots as in
[ER4](noisy.md#layers-and-routing). Assign to error $e$ an arc of
length $\alpha=q_{t+1,r+e}/q_{t,r}$. Each slot gets that error
with the prescribed probability over the choice of table. At most
$\lceil\alpha N_{t,r}\rceil$ slots take that route. Send them
injectively into the slots predicting $x\mathbin{\mathrm{xor}}e$
in layer $r+e$ at the next tick.

* For a fixed letter, destination layer and prediction, the error
  and source layer are determined. There is no conflict between
  routes.
* When the destination layer is kept,
  $V_{t+1,r+e}/2=(1+1/n)\alpha V_{t,r}$. The extra space is at
  least $n^4/(2(n+1))$, enough to cover the fewer than three slots
  lost to rounding the source size and the split.
* If the destination is missing, use fresh failure slots, one per
  exiting source for each fixed letter. The two letters can reuse
  the same destinations. Carry forward old failures injectively in
  a separate group. Even a failed run is reversible.

For a fixed input, couple these random tables with the intended
sampling until the first omitted layer. The probability of ever
needing one is at most

$$
\sum_{t=0}^n\sum_{r:V_{t,r}<n^4}{t\choose r}q_{t,r}
\le\sum_{t=0}^n n^{-4}\sum_r 2^{-t}{t\choose r}
=(n+1)n^{-4}.
$$

Thus even counting every exit as an error, the error at each
request is below $p-1/(2n)$ for large $n$. Exactly as in
[ER4](noisy.md#from-random-tables-to-a-short-private-seed), a list
of $O(n^3)$ deterministic tables suffices to meet the worst-case
$p$ requirement using a uniform private index. That index is stored.

Finally, summing the target sizes at time $t$ gives

$$
\sum_{r=0}^t V_{t,r}
\le e\,n^8\,\frac{2^t\,2^{n-t}}{{n\choose m}}.
$$

Rounding adds at most $2(n+1)$ per layer of time. The failure slots
through time $n$ cost at most the sum of the ordinary widths through
time $n-1$. Including the table index therefore costs at most a
polynomial factor over $2^n/{n\choose m}$. Stirling's formula gives
the desired upper bound. $\square$

The construction makes no efficiency claim for generating the
tables. It leaves the **coefficient** of $\log n$ open. Is the
volume lower bound attainable up to a constant factor in width
with the online update and pointwise error requirements?
