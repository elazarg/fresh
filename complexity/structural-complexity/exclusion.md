# What can a polynomial caller safely forget?

**DT45.** Let a device have $q$ possible answers in $Y$. An
outside computation can ask questions of that device, consult
other independent inputs, and come back arbitrarily often.
It may ask for **any valid solution** of a relation. Use
deterministic exact worst-case probe cost, free local work,
and unit probes as in [DT10](online.md).

For a subset $S\subseteq Y$ of at least two answers, define
$e_A(S)$ as the minimum worst-case cost of this task on A:

> Name a member of $S$ that is not the answer.

All inputs are still legal, including answers outside $S$.
Set $e_A(S)=\infty$ on singletons. These numbers are often
much cheaper than identifying the answer.

Let $b(t)$ be the maximum of $e_B(S)$ over $S$ with
$e_A(S)\le t$, or zero for an empty maximum. Then **every**
client of cost $t$ on A has cost on B at most

$$
                    t+(q-1)b(t).
$$

This bound also holds with $t$ just an upper bound. If any
number of independent copies are substituted, the bound becomes
$t+t(q-1)b(t)$. A source algorithm touches at most $t$ copies.

## Proof by ruling out answers

Suppose the remaining B inputs have answer set $V$. Initially
$V=Y$. If $e_A(V)\le t$, run an optimal B exclusion algorithm
for $V$ and intersect the surviving B inputs with its transcript.
The output rules out at least one member. After at most $q-1$
such operations, costing at most $b(t)$ each, we have a set
$V$ with $e_A(V)>t$.

Here is the important step. Even without knowing which member
of $V$ is true, we can now answer **any adaptive sequence of
$t$ source probes** while keeping every member of $V$ possible
on A. To see it, consider the finite game where the interrogator
wins by making some member impossible. A winning strategy in
$t$ steps is exactly an A decision tree of depth at most $t$
whose every leaf can name an excluded member. Conversely if
there is no such tree, for each next question some possible
reply leaves no winning tree in the remaining steps. Otherwise
attach the winning subtrees to this question. Choose such a
reply each time. This also works with an arbitrary set of
possible source rows left by earlier replies.

Run the source client with these replies. Its transcript has
a compatible source input at the actual answer, even if other
inputs determined which requests arrived. Thus its output works.
For multiple copies prepare $V$ on the first touch of each and
run separate reply strategies. Independence gives a simultaneous
completion. $\square$

The factor $q-1$ can be necessary. A reveals the answer in one
probe. B offers only equality probes. Every nonsingleton set has
exclusion cost one on both devices, yet returning the answer
takes $q-1$ probes on B. In this example one can remove the
additive $t$ in the single-device bound by charging only the
source's external reads.

## An exact criterion for polynomial budgets

Index finite devices by $n$ and suppose $q(n)$ is polynomially
bounded. Then the following are equivalent.

1. For every polynomial source budget $p(n)$, $b_n(p(n))$ has
   a polynomial bound.
2. Every polynomial-query family of search tasks on the answer
   alone remains polynomial after replacement.
3. The same holds under arbitrary interleaving with independent
   external inputs and arbitrary numbers of independent copies.

The proof above gives 1 to 3. For 2 to 1, take a maximizing
exclusion task separately at each size, using a constant task
where the maximum is empty. Thus every difference at this
resolution has a witness that does not need an external input.
This is a statement about families of query costs. The maximizers
and the reply strategies need not be found efficiently.

The number of subsets can be exponential in $q$. This criterion
places a bound on execution cost, with no algorithmic efficiency
claim about comparing the devices.

## DT46 · The answer changes for single-valued tasks

For a unique output, replace the exclusion tests by all Boolean
functions $f:Y\to\{0,1\}$. Define $b_{\rm bit}(t)$ analogously.
The same one-copy and many-copy bounds hold with $b_{\rm bit}$,
and so does the polynomial criterion for single-valued clients.

Fix a coordinate, including one that has not been touched yet.
Any two members of its answer alphabet that the target distinguishes
for **some** fixed setting of all other inputs can be separated
by a Boolean function of this answer costing at most $t$ on A.
Freeze those other inputs, simulate their probes for free, and
test whether the client's result equals the first of the two
different values. This works for arbitrary finite output alphabets.

Partition $Y$ by agreement in the final result at every setting
of the other inputs. While the remaining B possibilities cross
classes, run a separating Boolean test on B. At most $q-1$
tests suffice. Now choose any representative from the surviving
class and a fixed A row at that answer. Supply all its replies
for free. Changing one coordinate within its class preserves
the final result for every setting, hence so does changing
several in succession. Again do this only at first touch.

[DT6](partial-return.md) shows why Boolean tests fail for search.
Set its word length to $2^n$. Every fixed function of the trit
has the same cost on both menus. Returning an excluded trit
takes one probe on one and $2^n-1$ on the other. By the present
theorem both menus nevertheless agree on polynomial feasibility
for **all single-valued clients**, even with independent helpers
and repeated calls.

## What is being measured?

Parameter $n$ can be an address length for a large read-only
memory. The exponential costs above are in $n$, not the length
of an explicit truth table. No ordinary time-class separation
follows. The positive theorems make precise what restrictions on
the interface justify transferring a polynomial upper bound.

The [large-alphabet construction](commitment.md) breaks even
the implication from 2 to 3 for search. It also explains why
using fixed-output tests in place of exclusion tests can conceal
the difference.

[Finite checks](check_exclusion.py) test the elimination game and
both bounds on small probe tables.

## DT49 · A complete test with no alphabet bound

A replacement algorithm need not answer a caller in real time.
It might try several paths through the caller and keep just one.
Here is a test that prices this freedom and characterizes polynomial
substitution for one device with **any** independent auxiliary input.

For a source A and an integer $t\ge1$, make a complete tree of
depth $t$ with one edge per possible reply index, including a
blank. Each internal node has an independent external label,
readable in one probe. It names an A question or a blank step.
Return a path from the root to depth $t$, including the labels
of its internal nodes. A genuine step follows a possible reply
to that question. A blank follows its blank edge. Require that
**one A row** with the true answer explain all the genuine steps.
All labels at all nodes are fixed input data. The algorithm can
inspect them in any order, including at nodes outside its final
path. Write $u_{A,B}(t)$ for the optimal cost on B.

On A the test costs at most $2t$. For the worst replacement cost
$G(t)$ among clients with source cost at most $t$, we have

$$
               u_{A,B}(t)\le G(2t),\qquad
               G(t)\le t(1+u_{A,B}(t)).
$$

For the second inequality take an optimal source algorithm for a
client. Its external input induces the label tree as follows.
Starting from the root, supply answers to the external probes and
stop at the next device request. This is the root label. At any
address, replay from the start using the reply indices in that
address for earlier device requests. Supply blanks after termination
and on impossible histories. Truncate at the original cost bound.
Each label can be generated with at most $t$ real external reads,
regardless of which labels were requested before it. For each fixed
external input the entire tree is well-defined independently of
the actual device row.

Use the B algorithm for the test. Replay its successful path once,
spending at most $t$ more external reads to recover the client's
original output. Consistency with one A row guarantees correctness.
This proves the inequalities.

Consequently preserving polynomial query budgets for every
interleaved client is equivalent to polynomial bounds on $u(p(n))$
for every polynomial $p$. As before one can test several independent
replacements by treating their product as the device. The test
permits enormous storage for labels and arbitrary finite alphabets.
It classifies **probe costs** and makes no claim about the time to
construct the optimal test algorithm.

This differs from the [exact additive test](online.md). There
the construction made the first stray read unaffordable to force
commitment. Here a polynomial number of false starts is entirely
legitimate. On a fixed small answer alphabet the exclusion argument
shows how to avoid them all.
