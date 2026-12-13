# How much work can one spare bit save?

**An exponential factor in the largest update circuit, even for total
functions and even if the extra bit is determined by the useful state.**
There are two different ways this can happen.

| Use of the spare bit | Best peak with $s$ bits | Peak achievable with $s+1$ bits |
|---|---|---|
| [Remember a command and do its work later](delay.md) | $\Theta(2^s)$ | At most three gates |
| [Compute a property of the useful state early and cache it](cache.md) | $\Theta(2^s/s)$ | $O(s)$ gates |

Each row is a family of tasks for sufficiently large $s$. The lower
bounds allow **every encoding at every position**, even if the
machine has unlimited work everywhere outside a short interval.
All input positions affect the answer. Both families have a one-bit
answer and minimum persistent memory exactly $s$ bits.

The first construction keeps two histories apart when the future
would let us merge them. [An entropy bound](retention.md) shows that
cheap machines are forced to do this for a long time. The second
construction never distinguishes histories having identical futures.
Its extra bit is a deterministic function of the minimal state.

The [general removal theorem](removal.md) makes both effects sharp.
Given $r$ spare wires and at most $D$ extra reachable names beyond
one per residual, the worst additive cost of eliminating the slack is
$$
                   \Theta\left( r2^s/s + D\right)
$$
for $1\le r\le s$ and $0\le D\le 2^s$.

## The model and the limit of the claim

Read a fixed-length binary word in order. Each position has its own
Boolean circuit. Its inputs are the current state and one fresh bit,
and its outputs are the next state. Only the state crosses to the
next position. A gate computes any Boolean function of two bits.
Constants, wires, permutations of wires and fan-out are free. Gates
inside an update are unrestricted in number, and their intermediate
values die at its end. The cost is the **maximum gate count of any
one update**, including the final answer. A bit budget bounds the
number of persistent wires at every cut. Memory may change its
interpretation from one position to the next.

For a prefix, its *residual* is the function it leaves on the remaining
input bits. Two distinct residuals need distinct states. Conversely
the next residual is a function of the old residual and the new bit,
since all continuations are legal. Thus names for the residuals alone
suffice if gate cost is ignored. See [the earlier argument](../what-crosses-the-cut/architecture.tex).

The exponential is in **persistent bits**. We use exponentially long
streams, with a free public position and a long nonuniform program.
The results concern peak work per input symbol. They imply neither
an exponential reduction in total work nor a lower bound for a
succinct explicit function on short inputs. The hard data are a
permutation or a Boolean table chosen by counting. Almost every
choice works. The algorithms with slack have time to spread that
table's computation over many positions. Both claims would change
meaning if the program description had to fit in the state.

## How to force an expensive step despite arbitrary encodings

A single hard-looking permutation between two layers is weak evidence.
A machine could name the states of the second layer in the order
that makes the transition the identity. Our constructions use a few
alternative commands at the **same** layers. Following the all-zero
path gives a reference bijection. Comparing a different path with
that bijection reveals the command up to a common change of names.
The number of remaining possible changes of names can be bounded.

Two estimates used below follow directly from the gate model.
Write $N=2^s$ and take all logarithms to base two.

* An update on $s$ bits with at most $g$ gates has a description of
  at most
  $4g+(2g+s)\lceil\log(s+g+3)\rceil$ bits. Pad to $g$ gates, list
  each truth table with two source indices, then list output indices.
  In particular $g\le N$ costs $O((g+s)s)$ description bits.
* Every $s$-input Boolean function costs $O(N/s)$ gates. To see
  this, choose $k$ with $s/4<2^k\le s/2$. Compute all indicators
  on the first $s-k$ variables by growing a binary tree. This takes
  $O(2^{s-k})$ gates. Precompute all Boolean functions of the last
  $k$ variables from their truth tables with $O(2^{2^k}2^k)$ gates.
  For each prefix use its indicator to select the right function,
  then OR the terms. The total is $O(N/s)$. Thus $O(N)$ gates
  suffice for $s$ outputs, also with one extra input.

The first row attains the largest possible order of peak gate count
for an $s$-bit machine. The second row gives a different explanation
of why a minimal sufficient state may be an expensive one to maintain.

## A concrete scale

With $s=16$, for all but at most a $2^{-64}$ fraction of the even
permutations in the first family, at least one command needs at
least **2,030 gates** at minimal memory. With 17 bits three suffice,
given enough parity inputs for the reversible program.
[Shende et al.](https://arxiv.org/abs/quant-ph/0207001) give the
finite existence theorem. For all but at most a $2^{-64}$ fraction
of the tables in the second family, at least one command needs
**675 gates** with 16 bits.

These are counting bounds. The [script](check.py) inserts the given
gate code length into the two proofs, using $M!\ge(M/4)^M$ for
$M=N/2$ and $4^{N/4}(N/4)!\le N^{N/4}$. The tiny examples it
executes are checks of the constructions. No particular permutation
of 32,768 elements is certified as hard.

## RU5 · How short can the input be?

There is a [conditional answer for just $2s+1$ input bits](witness.md).
With a spare bit a machine can wait to verify a certificate. The
minimal machine must merge equivalent histories immediately, and
**comparing its states** predicts the certified bit without seeing
the certificate. This yields an exponential separation if a
polynomial-size permutation requires exponential-size circuits to
invert. The short-stream gate separation without an assumption remains open.

## RU6–RU9 · A spare bit for just one tick

Suppose all but one tick have to run at minimum memory. How much
can relaxing that one restriction buy?

* [Ordinary gates](short.md). If a superpolynomial separation exists
  on any polynomial-length total stream, one exists with just this
  single exception. Efficient removal for every such stream is
  equivalent to polynomial-size circuits for satisfiability together
  with efficient numbering of every easy-to-recognize set occupying
  half the space. [Unused capacity](slack.md) changes the second
  requirement.
* [Read-only table probes](probes.md). A row contains one marked
  entry. The input will supply a column. The larger machine waits
  and probes that cell. The smaller machine has to decide, before
  the column arrives, whether two histories agree at every column.
  The resulting peak cost grows exponentially in memory even when
  substantial advice about the table is free. This is unconditional
  in the probe model.
* [Optimal table search](search.md). Finishing the shortest remaining
  row first optimizes every discovery threshold on the uniform
  distribution. The probability of getting all hidden bits right
  determines the worst-case preprocessing cost to within a logarithmic
  term for the whole-vector task.

## RU10–RU16 · Which resources can be pooled?

* [Preprocessing](advice.md). With $d$ advice bits missing from a
  vector of length $2^n$, the optimal number of table probes per
  input tick is $\Theta(1+d/n)$. The coefficient at a single probe
  per tick is still open.
* [Separate searches](local.md) and [shared budgets](pooled.md).
  Search the same table with the same total number of reads.
  Allowing unused reads to pass from one row to the next changes
  the leading rate of the probability of complete success.
* [Numbering](oracle-numbering.md). With access to membership tests
  rather than the source circuit, exact numbering requires a growing
  number of alternating quantifier blocks. The cost depends on how
  many names can stay vacant. RU10 is open for visible circuits.

[Long-stream checks](check.py) · [Short-stream checks](check_short.py) · [Probe and numbering checks](check_local.py) · [Complexity guide](../README.md) · [Register](../../research/README.md)
