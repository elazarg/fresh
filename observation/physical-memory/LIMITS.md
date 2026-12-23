# What no-signalling and relay counts tell us

Two qualifications to [the ladder](LADDER.md). The first is an exact
statement for a scheduled register problem. The second concerns which
quantity the hardware experiment estimates.

## Optional calls with known deadlines

Fix finitely many possible read and write slots, their locations,
invocation events and response deadlines. Each slot may be absent
independently. Each write supplies a private value at invocation.
The addresses and operation kinds are known. A read must be answered
at its deadline. Assume arbitrary classical data can be delivered
between causally connected input and output events, including a
presence flag. No bandwidth or computation cost is charged.

Use ordinary linearizability in a specified time coordinate, so one
slot must precede another whenever its end is strictly before the
other's start. Slots on a thread are separated and respect program
order. Take positive-length windows, with overlapping slots free to
be ordered either way. Require a correct result with certainty for
every choice of present slots and inputs.

**Criterion.** For every write that ends before a same-register read
starts, the write input must be able to signal to the read output.
This is necessary even with arbitrary no-signalling resources. It
is sufficient classically, even with multiple writers, many registers,
and overlap between different requests.

**Necessity.** Keep just the pair. The read must reproduce the write's
private value. Two different values give disjoint required answers.
If the input cannot signal to the output, their marginal answer laws
must coincide, a contradiction.

**Sufficiency.** Place each write at its end and each read at its start,
with reads before writes at ties and fixed ordering of writes at ties.
Use this order restricted to the slots that occur. At its deadline
each reader can learn the presence and values of every write to its
address preceding it in this order. Return the last such value, or
the initial one. The same order works across all registers.

The read receives information up to its deadline even though it is
placed earlier in the witness order. This is allowed by ordinary
linearizability. For slots spaced by an arbitrarily small gap, the
two-call necessity gives the familiar bound that write latency plus
read latency must cover the propagation time. This argument assumes
the windows are known. It says nothing about throughput advantages,
unknown online schedules, or protocols that choose their own completion
times based on intermediate messages.

## A partial order instead of a time coordinate

For a different specification, let a fixed partial order $P$ on slots
be the only required ordering, restricted to present slots. Assume
writes of each register form a chain in $P$. This includes one writer
per register. Use distinct possible version tags so a reader can be
forced to distinguish the versions.

Add $r\to w$ for each same-register write whose input cannot signal
to the read output. A classical solution exists exactly when this
augmented graph is acyclic. A no-signalling solution gives the same
criterion.

For necessity consider a run with all slots present and distinct
tags. If an invisible write $w$ preceded $r$ in a legal serialization,
the answer would be the tag of $w$ or of a later write $v$ in the
chain. With physical causality of inputs along the write chain, all
these later writes are invisible too. Each invisible tag has marginal
probability zero, by omitting that slot while leaving the others
unchanged. Thus every successful serialization must obey all the
added edges. For sufficiency take one topological order and restrict it
to the present slots. Every preceding same-register write can signal
to its reader, so the same last-write rule applies.

Here the input events on each write chain must themselves be causally
ordered. A merely administrative ordering of spatially isolated writers
does not justify the invisibility step. Unordered writers under a general
partial order remain outside this argument. A relational specification
such as the magic square also lies outside it.

## What the relay benchmark measures

The [C benchmark](relay_sb.c) already records three nested counts.
Let $C$ mean that all relay reads get 1, $E$ that the initial thread
reads 0, and $S$ that the last thread reads 0 from the initial write's
location. For a uniformly selected trial,

$$
P(\text{weak})=P(C)\,P(E\mid C)\,P(S\mid C,E)
$$

whenever the denominators are nonzero. The raw weak count divided by
all trials measures the product. The last factor alone is estimated by
the weak count divided by the number of completed relays with an early
first read. The published summary in the ladder omits this denominator.

Even in a one-place model, let $V$ be the time until the initial write
becomes visible and $T$ the time from that write to the final sample,
both on the effective read clock. In that model the last factor is

$$
P(V>T\mid C,E)
=\int P(V>t\mid T=t,C,E)\,dP(t\mid C,E).
$$

Replacing this by a tail at a single average relay duration can fail
even under independence. For example, keep $V=3$ and let $T$ be
equally likely to be 1 or 4, always completing the relay and passing
the early-read condition. The weak rate is $1/2$, but $P(V>E[T])=1$.
Changing how often the relay completes can also change the raw rate
with no change to the conditional visibility law.

A comparison would need the three counts, a distribution of measured
durations, and a separately calibrated delay experiment with comparable
conditioning. A zero count at one gap establishes no hard upper bound.
The code rounds trial counts down to a multiple of 8,192, so the exact
denominator is the printed round count. Pinning success and the duration
of the spin loop also need to be measured for a timing claim. No new
hardware rates are inferred here.
