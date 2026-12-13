# How many different questions must be available?

**DT66.** With a polynomial number of binary probes on **each**
device, a constant replacement factor is impossible even with
exact agreement on every standalone search cost. For infinitely
many source costs $t$ there is a joint equality test of cost

$$
       \Theta\left(t\sqrt{\frac{\log t}{\log\log t}}\right)
$$

after replacement. The menu sizes can even be bounded by
$t^{1+\delta}$ for any fixed $\delta>0$.

This is a partial answer to DT63. The construction enlarges the
unit of work. It does not preserve the quadratic growth rate
of [DT57](compact-lists.md).

## Exact dilation

Take a binary probe device and replace each possible probe by a
block of $p$ bits with parity equal to the original reply.
Use all compatible sharings, independently for different probes
conditional on the original private input. The elementary probes
now address single bits of blocks. For joint tasks perform this
operation also on every unchanged helper.

For **every** task on the original labels, the new optimal cost
is exactly $p$ times the old one. One direction reads complete
blocks. In the other direction simulate a new tree by returning
zeros in each block until its last distinct bit is asked. Then
purchase the original reply and use it for the last bit. Repeats
use their cached replies. Incomplete blocks always admit compatible
completions. Thus a run of cost $d$ requires at most
$\lfloor d/p\rfloor$ original probes. This works also for a
relation with several valid outputs.

The ratio of two costs is preserved, including ratio one.
The number of available probes on a device grows by just $p$.
The logarithm of the menu size therefore grows **additively**
while the optimal cost grows multiplicatively.

## Converting lengths to counts

For the [compact construction](compact-lists.md) at parameter
$N=2^n$, fix a sufficiently large constant integer $C$ so that
all three menus have at most $2^a$ entries for $a=C N^2 n$.
Take $p=2^{\lceil a/\delta\rceil}$. The new source cost
$t=\Theta(pN)$ is at least $p$. Each new menu has at most
$p2^a\le p^{1+\delta}\le t^{1+\delta}$ probes. The new target
cost is $\Theta(pN^2)=\Theta(tN)$. Since
$\log t=\Theta_\delta(N^2\log N)$, this gives the stated gap.
All private reply vectors can be stored literally with one bit
per probe.

One can vary the overhead continuously. For example take
$p=2^{2^a}$. Then there are at most $p\log_2 p$ probes per
device, and the ratio still tends to infinity, now at order
$\sqrt{\log\log t/\log\log\log t}$. With $O(t)$ probes per
device reading the two entire input vectors always gives an
$O(t)$ joint upper bound.

More generally, for any nondecreasing unbounded computable
integer function $h$ one can choose $p$ sufficiently large that
$h(p)\ge 2^a$. Thus even a bound $t\,h(t)$ on menu sizes allows
unbounded ratios along a sequence of costs. This last statement
does not give a uniform rate of divergence. It identifies the
linear threshold for the existence of a **constant** factor.

## DT63 remains open

A quadratic cost on B requires at least order $t^2$ available
probes in total on B and the helper, simply because repeated
queries can be cached. Can polynomially many probes achieve it?
Dilation alone loses a factor $p$ relative to the quadratic
target. The construction resolves a different threshold, between
bounded and unbounded loss.

[Checks](check_helpers.py) compare exact decision costs before
and after dilation, including adaptive partial reads.
