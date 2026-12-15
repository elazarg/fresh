# How much does replacing a long computation cost?

[The one-probe comparison](balanced-cells.md) · [Product limits](many-answers.md) · [Checks](check_long_computations.py)

A simulator that usually gets one call right can ruin a long
calculation. Amplifying every call to error $O(1/t)$ before
making $t$ calls is sufficient. How can we tell whether **any**
overhead from amplification is necessary?

## DT195 · One aggregate test determines the limiting cost

Consider any family of finite pairs of deterministic binary
probe menus $(A,B)$ on the same names. The caller can have
arbitrarily many independent slots, each using any pair, and
can revisit them in any order. Every tuple of names is legal.
There are no private representations here. Coins are private,
local computation free. Suppose each $A$ probe is determined
by the complete $B$ reply vector on its slot. Define

$$
             a=\sup_{(A,B),\,f\in A} R_0^B(f),
$$

where $R_0^B(f)$ is the least worst-input **mean** cost of
an always correct randomized implementation. The supremum
can be infinite.

For $0<\varepsilon<1/2$, take the supremum of the optimal
replacement cost of any task computable by a deterministic
$A$ caller of depth at most $t$. Allow worst-input error
$\varepsilon$ for the replacement. Divide by $t$ and take
the limit. The resulting rates are

| Task | Hard cap | Worst-input mean |
|---|---:|---:|
| One Boolean answer | $a$ | $(1-2\varepsilon)a$ |
| Arbitrary finite output | $a$ | $(1-\varepsilon)a$ |

Just the parity of $t$ calls to the **same** probe on
different slots already gives the entire first row. In
particular, testing the linear cost of these parities
characterizes linear-cost simulation of all deterministic
adaptive computations in this model.

**Lower bounds.** Fix one pair and probe first. Apply DT193
to parity or the vector of all answers and then take the
supremum. This order gives the lower limits even if $a$ is
infinite. No convergence uniform in the inner task is used.

**Upper bounds.** Suppose $a<\infty$. For a fixed tuple, the
sequence of actual calls of the source is fixed. Run independent
exact implementations. Coins from each call are discarded
before the next. This gives mean at most $at$. To get the
claimed means with error, with probability $2\varepsilon$
answer by a fair coin for a Boolean task, or with probability
$\varepsilon$ give an arbitrary answer for a general task,
using the exact simulation otherwise.

For a sharp cap we need uniform control even over very long
local tails. Restart any unfinished implementation with fresh
coins after $L>a$ probes. On every fixed local input, each
attempt needs mean at most $a$ and fails to finish with
probability at most $a/L$. The new mean is at most
$a/(1-a/L)$, and its second moment is $O(L^2)$ uniformly
for $L\ge2a+1$ by domination by $L$ times a geometric variable.
Restarts preserve the correct answer. Independence on the fixed
tuple gives variance $O(t L^2)$ for the total cost. Taking
$L=\lceil t^{1/4}\rceil$ for large $t$ and adding $t^{7/8}$
to the mean bound makes overflow probability $o(1)$ by
Chebyshev. Truncation gives a finite capped tree on every
input. This proves the claimed rate without any bound on
the sizes of the menus.

## Tiny entropy discrepancies can still conceal a growing rate

Here is a total, explicit example on a Boolean cube. There
is one additional probe $f$. All optimal Shannon scores at
all priors and depths differ by exponentially little in the
address length. Even one randomized call has vanishing error.
The limiting replacement rate nevertheless diverges.

Take $r=2^j$ large and $L=r^6$. There are $r$ raw bits with
parity $f$ and $r$ addresses $z_1,\ldots,z_r$ in $[L]$,
with repetitions allowed. Encode each address bit as the
parity of its own group of $r$ raw bits. All

$$
                       d=r+r^2\log_2 L
$$

raw bits are unrestricted. Menu $B$ reads each of them and,
for each $i\in[L]$, offers

$$
                g_i=f\oplus [i\in\{z_1,\ldots,z_r\}].
$$

Menu $A$ adds $f$. Close both under complementation and include
constants. The address length $m$ is $\log_2 L+O(1)$.

A uniform $g_i$ has worst-input error at most $p=r/L$.
Each deterministic $A$ tree can cache its first $f$ reply.
Replace all uses of $f$ with the same $g_i$. Under any prior
some fixed $i$ then changes the reached leaf with probability
at most $p$. For depth $h\le d$, the entropy difference is
at most $h_2(p)+ph$ by conditioning on whether the leaf changed
and using at most $2^h$ leaf slots. Prune repeats or pad paths
as necessary. At $h\ge d$ both menus attain full input entropy.
Thus the discrepancy at every prior and depth is

$$
           O(r^{-3}\log r)=O(m\,2^{-m/2}).
$$

Yet $R_0^B(f)=r$. With fewer than $r$ probes, the individual
raw-bit observations still leave every parity free. For
either proposed sign of $f$ one can place addresses at every
queried $g_i$ that disagrees with that sign and place any
remaining addresses at unqueried positions. Every reached
leaf at that depth permits both answers. Reading the $r$
bits of $f$ suffices.

### A finite scale for the separation

For $t=L^r$, even bounded-error randomized computation of
the one-bit XOR on $t$ slots costs

$$
           \Theta(tr)=\Theta(t\log t/\log\log t)
$$

under a hard cap. Take uniform independent raw bits.
On a fixed local transcript of $s<r/2$ queries, conditioning
on the raw observations alone leaves $f$ fair and the
addresses independent uniform. To match the observed $g_i$
for either sign, specify the first $b\le s$ addresses to be
the disagreeing indices in increasing order and make the
rest avoid every queried index. This conditional event has
probability at least

$$
                L^{-b}(1-s/L)^r\ge L^{-s}/2.
$$

Thus after conditioning on all local replies each sign has
probability at least $L^{-s}/4$. Adapting the next index
does not add constraints on a fixed path.

At cap $tr/4$, at least half the slots have $s<r/2$ on each
transcript. The posterior sign biases multiply, giving XOR
correlation at most

$$
           (1-L^{-r/2}/2)^{t/2}\le e^{-\sqrt t/4}.
$$

Averaging over coins proves the lower bound. Truncation with
a fair fallback also gives order $tr$ for the mean at any
fixed error below half. In contrast, reusing the **same slot**
would permit caching after the very first exact answer.

This gives a limitation on [DT188](balanced-cells.md). Even
much closer Shannon scores can force a large cost when many
independent replies all have to be reliable. For the class
of computations considered here the stable price is the
mean cost of always being correct.
