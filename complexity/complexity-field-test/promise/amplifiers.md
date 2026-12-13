# Buying time with extra states

**TM7.** In the [agreeing comparison experiment](comparisons.md)
let $r_w(N)$ be the minimum number of pairs for error $1/3$
with $w$ states and fresh private coins. For $w\ge4$,

$$
\ln r_w(N)\le C\big(\ln(2N)+w N^{1/(w-2)}\big)
$$

with a universal constant $C$. Four states suffice for
$\exp(O(\sqrt N))$ pairs. Taking $w=\lceil\ln N\rceil+4$
gives polynomial time. By the [private repetition bound](repetition.md)
the number of **bits** needed for polynomial time therefore
has order $\log\log N$.

The construction has two stages. First use a one-bit machine
to obtain a deliberately small advantage on a group of
comparisons. Then amplify that advantage by a tree of tests
on disjoint groups. Each additional level of the tree needs
just one more state. This uses the familiar alternating
AND/OR idea from the coin problem (see [Steinberger, section
3 on the coin bounds](https://doi.org/10.1109/CCC.2013.33)).
Here the weak machine must itself process arbitrary changing
pairs and the leaves need not have identical laws.

## A cheap weak decision

For $0<\delta\le1/8$, a width-two machine achieves success
at least $1/2+\delta$ in $O(N\exp(CN\delta))$ pairs. Use the
[fixed rules in TM5](comparisons.md#matching-the-growth-limit)
for $p=1/2-\delta$ and start at probability $1/2$.
For clarity, pad $N$ to $2m$ and put $R=(1-p)/p$. The
guaranteed decrement per pair at the target bound, and at
every looser symmetric bound by monotonicity and contraction,
is at least

$$
\frac{p}{4R}\left(2\sum_{j=0}^{m-1}R^{2j}\right)^{-1}
\ge c N^{-1} e^{-C N\delta}.
$$

This follows from $\ln R\le C\delta$. Stop after a fixed
number of pairs sufficing to reach the target. Start a new
weak decision with independent coins each time.

## The tree

Let $k=w-3\ge1$. Choose $L\ge 32$ and
$\delta=(8/L)^k/2\le1/8$. Use the weak decisions as leaf bits with
reference probability $q_0=1/2$. At each of $k$ levels use
a NOR gate (one if all inputs are zero), with reference update

$$
m_i=\lceil L/q_i\rceil,\qquad q_{i+1}=(1-q_i)^{m_i}.
$$

Here $i=0,\ldots,k-1$. Since $q_i\le1/2$, all new
references lie in $[e^{-2(L+1)},e^{-L}]$.
Use a final OR of $\lceil1/q_k\rceil$ outputs. Complement
the final answer when needed to undo the parity of the NOR
levels.

To verify the gain, suppose all child probabilities lie on
the same side of $q$ and differ from it by at least $x$ in
absolute log ratio. For a fixed legal word the children are
independent, since they use disjoint random choices.
The output probability is on the opposite side of the new
reference and its absolute log ratio is at least

$$
m q(1-e^{-x})\ge (L/2)\min(x,1).
$$

Indeed each log failure probability changes by at least the
absolute change in child probability, and all changes have
the same sign. The conclusion extends to probabilities zero
and one by limits. Starting with log distance at least $\delta$,
the last distance is at least two. Indeed either the distance
reaches one before the last level and the next level supplies
at least $L/2$, or the full gain gives
$(L/2)^k\delta=4^k/2\ge2$.

If the final child probabilities are below $q_k e^{-2}$ the
OR returns one with probability at most $2e^{-2}<1/3$. If above
$q_k e^2$ it returns zero with probability at most $\exp(-e^2)<1/3$.
The same non-strict estimates hold at the endpoints.

## Implementation

For a gate, reserve one state that skips the remaining children
after a one has been found. In the remaining states evaluate
the next child, restarting independently at each child boundary.
The public position gives every boundary. At each gate's end
the result can be fed directly to its parent by the transition
ending that gate. A path skipping a whole gate still uses just
its parent's reserved state. Equivalently boundary-only
stochastic maps can be composed with the neighboring symbol
matrices. Thus two states for the leaf plus $k+1$ reserved
states suffice. No stack of child answers is stored.

All fan-ins are bounded by $\exp(C L)$, so the log number of
pairs is at most $C(\ln(2N)+N\delta+(k+1)L)$.
Choose $L=32N^{1/(k+1)}$. Then $N\delta\le N^{1/(k+1)}$,
giving the stated bound. $\square$

## The remaining gap

The [ordered lower bound](ordered.md) has exponent $2/(w^2-2)$,
while this construction has $1/(w-2)$. For three states the binary
machine still gives the best upper bound established here.
Can three states already beat $\exp(\Theta(N))$?
