# A register that starts with no random bits

If a computation needs randomness to begin, can an earlier part
of the same computation supply it?

**ER19.** Under the [uniform-past guarantee](source.md) with two
opposing drifts, the minimum log width of a fully deterministic
reversible register is between

$$
nc\qquad\text{and}\qquad nc+O(1+\log^* n)
$$

in nats. Here $\log^* n$ is the number of times one takes the
base-two logarithm to reach at most one. The initial state is
fixed. There are no coins, external programs chosen at random or
rereads. The input alphabet, query and error tolerance are as in
ER18. For three letters and quarter error this gives
$0.356726\ldots\,n+O(1+\log^* n)$ bits.

When all optimal drifts are zero the cost is $nc+\Theta(\log n)$
nats even with a deterministic start. Thus the [isolated four-letter
exception](equality.md#the-isolated-four-letter-exception) persists
without a random tape under this source assumption. Away from
that tolerance we have a sublogarithmic upper bound. The question
of constant overhead is still open there.

The register works on one stream. A short initial segment serves
two purposes. It answers its own queries and its final state
supplies the randomness needed to process a much longer segment.
We count that state even after moving on to the next segment.

## Sampling from the earlier state

Suppose $Y$ is available, each atom of its distribution has
mass at most $d$, and a target law $P$ satisfies
$\sum_i P_i^{1-\alpha}\le K$ for a fixed $0<\alpha<1$.
For sufficiently small $d$ there is a deterministic map $f$
such that the law $Q$ of $f(Y)$ satisfies

$$
\|Q-P\|_{\rm TV}\le K d^{\alpha/2}+\sqrt d,
\qquad Q_i\le 2P_i\quad\text{for every }i.
$$

Discard target atoms of mass below $\sqrt d$. They have total
mass at most $K d^{\alpha/2}$. Normalize the rest, then divide
the unit interval in those proportions. Lay out the source
atoms as consecutive intervals and send each atom to the target
interval containing its left endpoint. Each retained probability
differs from its normalized value by at most $d$, since cumulative
boundary errors lie between zero and $d$. There are at most
$1/\sqrt d$ retained atoms. For small $d$ the normalizing factor
plus $\sqrt d$ is below two, proving the pointwise claim too.

The pointwise bound matters. Total variation alone would control
the answers, but a large atom at the end could make the next
initialization expensive.

## Growing the stream

We build machines that also satisfy

$$
\max_y\Pr(S_n=y)\le e^{-cn/2}
$$

under independent uniform letters. For all horizons below a fixed
constant store the entire input, which has this property since
$c\le\ln m$. The constant is allowed to depend on the task.

For large $n$ take $s=\lceil D\ln n\rceil$ and $l=n-s$. Run the
recursively constructed machine on the first $s$ symbols, reaching
state $Y$. Its largest atom is at most $e^{-cs/2}$. Use the sampling
map above with target the initial distribution of the length-$l$
block in [ER18](source.md#a-strengthened-block-statement). Choose
$D$ large enough that the total variation error is below
$\eta/(A+l)^2$ for all sufficiently large $n$.

Retain $Y$ and start the new block at $f(Y)$. The embedding
$Y\mapsto(Y,f(Y))$ is injective and can be combined with the
first transition of the new block. All later transitions keep $Y$.
All old queries had the required accuracy when they were due.
The remaining letters are independent of $Y$, so for every fixed
later time, current letter and query, the error changes by at
most the initialization distance. ER18's margin pays for that
change.

The final distribution in the second register is bounded
coordinatewise by twice uniform. Indeed this holds relative to
the ideal distribution at initialization and is preserved by
each nonnegative transition matrix averaged over the next letter.
The terminal state we count is the **pair**. Each joint
atom $(y,i)$ has probability at most the marginal probability of
$i$, hence at most $2/M$ where $M\ge R e^{cl}$. For sufficiently
large $n$ this is at most $e^{-cn/2}$, closing the induction.
No uniformity conditional on a particular $y$ is needed.

## Space accounting

Write $W(n)$ for the peak width of this construction.
The product state uses at most

$$
W(n)\le W(s)(R+m)e^{c(n-s)}.
$$

Thus $\ln W(n)-nc$ increases by at most a constant when
extending from $s$ letters to $n$. The recursion depth is
$O(1+\log^* n)$. For instance, above a fixed threshold two
iterations of $x\mapsto\lceil D\ln x\rceil$ give a result
at most $\log_2 x$. The lower bound is the uniform-input
entropy bound of ER18. $\square$

## The zero-drift case

For this case the [centered lower bound](centered.md) applies as in
ER18. For the upper bound store the first $s=\lceil D\ln n\rceil$
letters exactly. They now give a uniform index in $m^s$ possibilities.
On the remaining $l=n-s$ letters use the [ER8 construction](flat.md)
with this index supplying its initial randomness.

To check the precision required, ER8 uses a polynomial list of
programs with an extra uniformly chosen exact tick. Before that
tick is added the error is at most $p+O((l-1)^{-2})$. Including
the exact tick gives at most $(1-1/l)(p+O((l-1)^{-2}))$, below
$p-p/(2l)$ for large $l$. The support size of the initial law
is polynomial in $l$. The interval construction above, directly
on the entire support, approximates it within that support size
divided by $m^s$. Take $D$ large enough to fit inside the margin.
Retaining the entire prefix costs $O(\log n)$ nats. Small horizons
can store everything. $\square$

## What the result leaves open

Can the overhead be bounded independently of $n$? A constant
is lost at each splice because the old state is carried as a
separate coordinate. Another possibility is to adjust the next
block directly to the distribution it inherits. In the original
[pointwise problem](three.md#the-remaining-question), fixing the
entire earlier word would remove this source of randomness.
