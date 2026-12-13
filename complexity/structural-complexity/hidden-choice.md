# What if the helper's blocks share a hidden choice?

[Composition question](helper-cube.md#remaining-question) · [Independent blocks](patches.md) · [Checks](check_hidden_choice.py)

**DT73.** In the deterministic binary [DT60 model](helper-size.md),
let $t\ge1$ be the cost of a joint computation on device A and
an independent helper. The required output is unique, with any
finite range. Assume the replacement B has polynomial address
length and polynomially transfers all standalone Boolean tasks
of polynomial A cost, uniformly in $t$.

Partition the helper probes into any number of blocks. Suppose
the set of legal reply words is

$$
           Z=\bigcup_{h\in H}\prod_j Z_{hj},
       \qquad |H|\le2^s,\qquad |Z_{hj}|\le2^r
$$

with $r,s$ polynomial in $t$. Then the joint computation also
transfers at polynomial cost. Each $Z_{hj}$ is an arbitrary set
of binary words on block $j$. There is **no probe for $h$** in
the hypothesis. Blocks can have exponentially many probes.
The products can overlap, and only the partition must stay the
same across choices. Projecting to probes used by the source
preserves this description.

[DT69](patches.md) treated one product. A union changes how we
can simulate an experiment. Revealing a choice to the simulator
could make the computation cheaper. Overwriting a single block
could make all the other blocks illegal. Instead we will arrange
experiments so that they disagree rarely at each probe, even if
they use different choices everywhere.

For example, take $2^t$ arrays, each with one marked position
among $2^t$ groups of $2^t$ slots. The group containing the mark
must be the same for all arrays. It takes at least $2^t$
individual cell probes in the worst case to discover the group.
After fewer all-zero replies, each array still has an untested
position in each group. Yet the theorem applies. This example
illustrates the cost of identifying the choice, without asserting
that it separates the earlier sufficient conditions.

## A finite alternative for one block

We have a weighted list of records $i$ of total mass one.
Each permits a nonempty subset $U_i$ of a common set of at most
$2^R$ reply words on one block. We may probe an actual word in
their union. Fix $0<\epsilon<1$. Either we can find

* a base string $z_*$ and a random legal completion $X_i\in U_i$
  for each record, with
  $\Pr[X_i(q)\ne z_*(q)]\le\epsilon$ for each probe $q$,
  averaging over the record and the completion,

or a deterministic adaptive experiment of
$O((R+1)^2/\epsilon)$ probes discards mass at least
$\epsilon/2$ on every path. Discard a record if its set has
no word compatible with the answers.

To prove this, start with the union of all words as candidates.
Take coordinate majorities of the current candidates for $z_*$,
breaking ties arbitrarily. Test the first alternative on the
**original** sets and masses, even after narrowing the candidate
list. If feasible, keep this solution. Otherwise finite minimax
gives a distribution $\pi$ on probes for which

$$
   \sum_i w_i \min_{x\in U_i}
          \Pr_{q\sim\pi}[x(q)\ne z_*(q)]>\epsilon .
$$

Indeed one player's pure actions choose a word for every record,
the other player's actions are probes, and the payoff is
the weighted disagreement. A mixture of choices gives exactly
the required marginals.

Draw $k=\lceil2(R+1)/\epsilon\rceil$ probes independently from
$\pi$. With positive probability every original word having
disagreement at least $\epsilon/2$ is caught, since
$2^R e^{-k\epsilon/2}<1$. Fix such a list. Records whose minimum
disagreement reaches $\epsilon/2$ have total mass greater than
$\epsilon/2$. If all answers match the base, discard these records.
Otherwise stop on the first mismatch and keep all candidates
consistent with the observed answers. At most half remain, because
the base was their coordinate majority at the start of the list.

There are at most $R$ mismatches for integer $R$ and a nonempty
candidate list. Formally, look for a feasible base **before**
making any real queries. If none exists the experiment works
down every branch. Only probe cost is charged, and all choices
can be found by finite search or rational linear programming.

## From blocks to an entire caller

Keep the projected leaves of the source tree. Refine each leaf
into one record per choice $h$ compatible with its helper tests.
Its set of device labels $S_i$ and output color are unchanged.
In block $j$, $U_{ij}$ consists of the words in $Z_{hj}$ satisfying
those leaf tests and the current helper transcript. Retain records
only when all these sets are nonempty and $S_i$ meets the labels
still possible on B. At least one record covers the actual input.
Stop when the surviving colors agree.

Use [DT69's split and parameters](patches.md#buying-information-from-either-side).
Divide colors into two sides of mass one half, uniform on records
within each side. Use $R=r+s$ since each block's union has at most
$2^{r+s}$ words. Put $\epsilon=1/(mt)$ where $m$ is the polynomial
sample size of DT69. First check the finite alternative on every
block. If any block requires an experiment, run it and start a
new round with the reduced records.

Otherwise concatenate the base strings. To draw a random experiment
choose one record, **keeping its choice fixed across all blocks**,
then draw its conditional completions in all blocks. Their product
is a legal helper input satisfying the record. Each probe disagrees
with the base with probability at most $\epsilon$. In particular
every set of at most $2t$ base replies has a common legal witness
by the union bound. That is enough to make the source frozen at
the base a well-defined function of its label, by
[DT64](helper-size.md#agreement-on-a-fictitious-input).

Draw $m$ independent experiments this way. The two
[sampling bounds of DT69](patches.md#why-b-must-eliminate-many-records)
apply unchanged. A fixed base path is hit with probability at
most $t\epsilon=1/m$ per draw. For the transcript bound only the
drawn record matters. Fix a sample list for which

1. at most $k=4(t+1)$ samples disagree on any one base path, and
2. every B transcript of length at most $b$ compatible on the
   label side with mass at least $1/4$ on either side of the
   split meets more than $k$ samples from that side.

Use [DT67](helper-cube.md#dt67--standalone-bits-already-suffice)
to transfer the base answer and all sampled answers. It takes
$t(1+k)$ probes on A to compute this vector, and at most $b$
on B to read its sparse encoding one Boolean function at a time.
All B labels consistent with these replies alone have the same
vector. On the side opposite the base output, each compatible
sample forces a different entry from the base because its helper
word realizes its record and a private A representation witnesses
the label. Thus fewer than $1/4$ of the original mass remains on
that side.

Either kind of round discards at least $\epsilon/2$ of total
mass. There are at most $2^{t+s}$ records initially. By the
[different-color pair count](patches.md#termination-and-limits)
the number of rounds is $O((t+s)/\epsilon)$, so the probe cost is

$$
        O\left(\frac{t+s}{\epsilon}
          \left(b+\frac{(1+r+s)^2}{\epsilon}\right)\right).
$$

## The boundary of the argument

One can replace the per-choice bound by a bound on the number
of distinct projected words in the union on each block. Only
that union enters the halving argument. The choice count controls
the logarithm of the record count.

## A union rule with no common partition

**DT74.** Suppose $Z$ is covered by $K$ subpromises on each
of which the task already has a B solver of depth at most $v$.
There is a solver on their union costing at most $Kv+t$.
No probes revealing membership in the subpromises are required.

Run all solvers on the actual inputs, completing unreachable
branches arbitrarily within their depth bounds. Keep one B
label consistent with the entire B transcript. Run the source
on any private A representation of that label and the actual
helper, at cost at most $t$.

Indeed at least one solver was valid on the actual helper.
Pair **any** B representation consistent with the transcript
with that same helper. This reproduces the valid solver's path,
so all remaining labels have the same required output there.
The last source run therefore gives the correct result. This
uses independence and uniqueness. No choice among the solvers'
possibly contradictory answers has to be justified.

In particular polynomially many different partitions can be
handled by grouping choices by partition and applying DT73
within each group. The number of choices within a group can
still be exponential.

## Next question

If exponentially many hidden choices also determine **which
probes share a block**, can one avoid paying for every partition?
Even a collection of perfect matchings on the same probe set
allows many partitions into pairs. A test case is a union of
$2^t$ products in which each matching edge requires its two
bits to agree or to disagree according to that choice. Each
individual product is affine, but the union need not be.

[DT76–77](path-tests.md) give a partial answer based on testing
the outputs on all completions. [DT75](matching-barrier.md) shows
why the single-base method can fail.
