# How much of the past must a machine erase?

Imagine a register that always holds the last bit you sent it. You may
stop at any time. Each new bit replaces the previous one. The register
has two states.

Now require that **given the new state and the bit you just sent, you
can recover the old state**. After $t$ bits the register needs $2^t$
states. Read the last bit, undo one step, and repeat. The ability to
answer one question now lets you reconstruct the entire input.

**[Why save a bit the display never needs again?](correlated-streams.md)**
On correlated streams a later return of that bit can account for
its loss. Linear sources admit an exact interval packing rule.
With [one nonlinear return](one-dependency.md), a spare bit
suffices exactly for a specified class of Boolean functions.

**[Can the best memories at different times coexist?](compatible-cuts.md)**
At the least possible total loss, the answer changes between
one and two extra letters available only to an auditor. With
a [small positive allowance](spending-loss.md), optimizing
one tick can make the next arbitrarily expensive even when
every string has positive probability.

**[What if we double the allowed loss?](advance-answers.md)**
Then the later memory is bounded in terms of its separate
optimum. For $s$ intervening bits and a long enough audit,
the worst leading multiplier in bits is $2^s$.

**[What does it mean to return borrowed memory?](../what-is-returned.md)**
A single record of the past can [prevent a fast local shift](one-record.md)
even when the entire memory still looks uniformly random.

**[What if the machine can read again?](offline-returns.md)**
For a single final Boolean answer, choosing any fixed schedule
beforehand, the exact clean read count is the number of essential
variables plus a minimum vertex cover. The same note considers
terminal garbage, randomized clean answers and adaptive addresses.
[ER163–164](offline-returns.md#er163--when-does-adaptive-addressing-save-reads)
bound adaptive clean reads by twice local certificate size minus
sensitivity and give an error-tolerant example.

**[Can two computations share one garbage bit?](two-orders.md)**
Even when the second task is just the first with renamed inputs,
one pair shares the bit and another needs linear space together.
[ER189–191](explicit-orders.md) give explicit hard orders.
Keeping one bit saves half the second pass with linear workspace.
For typical orders, a fixed schedule with sublinear workspace
needs nearly two passes. [ER192–195](visit-counts.md)
save half of the second pass for every pair by adapting the
read addresses. Exact computation uses square-root working
space with overwrites. Reversible computation with error
uses logarithmic working space.
[ER198–200](sparse-cuts.md) give a lower bound of four
thirds of a pass for typical pairs, even on adaptive programs
with constant advantage. Below five thirds the counts of
visits must have linear entropy in each list separately.
[ER201–203](marked-visits.md) make three halves optimal
if one designated read per address can be recovered by
a sublinear-memory observer. An exact program at the
four-thirds limit would have to hide which observed
addresses occur elsewhere.

**Which tasks share this cost?** [ER99–101](regular-classes.md)
classify every regular language by exact reversible memory and
the number of mistakes needed to guess earlier states.
[ER102–106](random-classes.md) compare one requested answer with
a guarantee for every prefix on a run. [Run the classifier](../GENERAL.md#run-the-classifier).

[ER108–109](progress.md) show how an unreliable register can certify
progress over an entire run. In the four-state example a single
counter replaces three.

[ER111–112](delays.md) count the changes that force a logarithm of
storage. [ER113–115](group-layers.md) handle recurring output changes
by maintaining a group element between changes of level.

[ER117–118](forks.md) refute the conjecture that delay height alone
suffices. Two different previous reports can prevent a merger even
when the current answers coincide. In [ER119–120](fork-products.md),
combining copies makes amplification costly. The leading coefficient
of $\log_2 n$ changes with the required probability of success.
[ER121–123](fractional.md) give a fractional coefficient of $5/2$ at
the first threshold.
[ER124](top-jump.md) gives $g+1/2$ at the highest interior threshold
of every product of $g\ge2$ copies.

[ER125–128](all-jumps.md) give every reduced denominator at fixed
error. Four copies at success $11/16$ cost $\tfrac{11}3\log_2 n+O(1)$
bits. [ER129](reliability-window.md) treats success targets that
change with the horizon. [ER131–133](no-horizon.md) keep the fixed
thresholds on binary inputs with no advance notice of the deadline.
[Explore the thresholds](jumps.html) offline.

[ER135–138](reuse.md) separate the number of reports per run from
the number of runs that must succeed together. The [weighted path
formula](reuse-paths.md) composes by multiplication on independent
alphabets. [ER141](shared-seed.md) separates replay from fresh starts
even on two streams. [ER139–140](seed-algebra.md) ask a different
question about randomness. How short can the index of the program be?
[ER143–145](continuation-cuts.md) compare many continuations of a
single history with replay on incompatible histories. The two-run
comparison characterizes stability under amplification when
individual answers cost bounded space.

[ER147–150](mistake-refresh.md) solve two runs in every order.
[ER151–154](prediction-trees.md) give a finite test for stability
on languages built from prediction trees. Two 34-state monitors
agree on every numerical invariant in the general classifier but
disagree on stability. [ER155–157](three-runs.md) test how much
independent changes of order can cost on three runs.

What if the initial state has only one known bit, with all
the rest uniformly random? [ER63–67](one-clean-bit.md) show
that the extra bits help even if they stay uniform after
every prefix. The benefit disappears if we have to return
their original values. Start with the [three-tick example](one-clean-bit.md#a-three-tick-experiment).

How close to exact return is close enough? [ER69–73](return-error.md)
price both failure to return an individual label and deviation
from its distribution. [Vary the width and return error](return-width.html).
[ER74–76](local-marginals.md) study a different restriction.
Every set of a given number of physical bits must stay uniform
on every snapshot. The machine may still use global correlations.
[ER77–80](integer-vectors.md) settle the best exponent for
each fixed number of hidden bits. [ER81–83](exchangeable.md)
study the additional cost of being able to swap any two hidden
directions. [ER84–85](two-times.md) add one comparison across
time. [Choose the observed bits](two-times.html).
[ER88–90](observation-times.md) let the observer choose when
to look. [Try four observations](observation-times.html).

[ER91–94](hidden-histories.md) give a lower bound independent
of the encoding. The key inequality also applies when updates
lose information. [ER96–97](approximate-observations.md) compare
exact hiding with a small allowable difference in observed laws.

What if the answer can sometimes be wrong? At 10% error per request,
the optimal leading cost drops to **0.531 bits per input bit**.
The [bounded-error theorem](noisy.md) gives a matching construction
with a short private seed. For the last bit we can also pin down the
[extra memory beyond that rate](last-bit.md) to logarithmic order.
[Every finite table of questions](flat.md) admits logarithmic
overhead under reversible updates. For some tables we can prove
a [matching lower bound](volume.md) by counting paths backwards.
[Three letters](three.md) expose the limit of this counting argument.

**What if there are only two states?** Even with a free random
program the best success probability is $1/2+1/(2n)$ through
tick $n$. [The small-width comparison](small-width.md) connects
a branching-program weight bound to reversible memory and shows
where the comparison with a one-bit source code breaks down.

[Above square-root width](threshold.md), put $L=\ln(W/\sqrt n)$.
Whenever $L$ diverges and $L=o(n)$, the best bias (twice success
minus one) is asymptotic to $\sqrt{2L/n}$. Even when the information
in the predictions costs only order $\ln\ln n$ bits, maintaining
them reversibly can require about half a logarithm of $n$ extra bits.
At every fixed multiple of $\sqrt n$, [the small-width prediction
is strictly too high](critical-width.md).

**What happens at the transition?** A register with $W$ states
has exactly the same achievable per-tick biases as the lower
bounds on expected stakes in [a fair game](wagers.md) starting
with one coin and capped at $W$. The [critical limit](scaling.md)
exists and is continuous. [ER56](scaling-upper.md) gives
convergent bounds. [ER57](unit-starts.md) gives explicit
estimates and proves a cubic correction at small arguments.
[Explore the bounds interactively](critical-curve.html) in a local browser.

**How large is the loss?** [ER59](curve-certificate.md) gives
$0.914018<F(1)<0.915244$. [ER60](long-horizon.md) expresses
the finite bias as $(W-1)/(n+\theta W^2)$, with $\theta$
between 0.092604 and 0.094328 up to vanishing errors uniformly
over $n\ge W^2$. [ER61](terminal.md) proves that $\theta$
converges to a single constant $\kappa$ when $W$ and $n/W^2$
both diverge. The same constant gives the expansion
$F(a)=a-\kappa a^3+O(a^5)$ near zero.

**Can independent jobs affect each other's memory costs?** Give
the register a free random program. Mix $n$ bits with $\sqrt n$
three-letter inputs, testing the latest letter for equality at
each of those steps. [Doing the three-letter job first](order.md)
saves half a logarithm of memory at quarter error. [One such
letter at each square](squares.md) still costs logarithmic excess.
[The general criterion](scales.md) counts how often the register
has too few such letters on geometric scales. [Timing batches](scales.md#programming-the-excess-by-timing-alone)
can even produce iterated logarithmic excess.

**How many three-letter inputs keep the extra memory bounded?**
[The threshold](envelope.md) for regular schedules is of order
$\sqrt{t\ln\ln t}$ through bit $t$. [One register](bridge.md)
handles many scales by slightly changing the binary error
probabilities on rare states. [An explicit lower bound](coefficient.md)
depends on how fast the register can correct fluctuations in
the harder direction. The [sharp coefficient](sharp.md) gives
bounded excess strictly above it. [At equality](endpoint.md)
the excess still diverges. [The cost integral](integral.md)
gives order $(\ln\ln n)^{3/2}$ extra bits there. The same
integral governs boundary crossings by a separate random walk.

**Can two weak sources of correction suffice together?**
[Alternating three and five letters](portfolio.md) keeps the
excess bounded at a frequency where either alone fails. In this
extension time counts accumulated variance of the ordinary inputs,
which may include vectors of bits read in a single tick. The
[smaller cumulative drift](switching.md) governs the cost even
when the weaker direction changes infinitely often.

**Can a register regulate its own fluctuations?** With a free
random tape the [answer for equality queries](equality.md) depends
on both the alphabet and the permitted error. For four letters
there is a single error tolerance at which logarithmic overhead
returns. [The construction](transport.md) uses a random program
to choose permutations. Whether three letters can do as well when
retained randomness counts as memory remains open.

**What does the machine have to forget?** In the three-letter
example, count how often two questions would get a yes. A register
within a constant of the optimum leaves [half a logarithm of
uncertainty](hidden.md) about this count, even if we reveal all
random choices and the final state. With a free random program,
[reporting the count](audit.md) costs that much up to a constant.

**Can earlier input supply randomness?** The [17-state example](first.md)
shows exactly what changes if earlier letters are independent and
uniform. The time, current letter and question remain arbitrary.
[One initial draw](source.md) suffices for bounded overhead with
opposing drifts. With [no random seed at all](bootstrap.md) the
overhead is at most an iterated logarithm. These bounds rely on
the source law for the past. If [only a hidden prefix is random](prefix.md),
order $\log n$ uniform trits are necessary and sufficient to reach
the leading rate with logarithmic overhead at quarter error.

[Arbitrary initial probabilities](reweight.md) lead to a lower
bound obtained by changing the odds after the machine is built.
[Balanced schedules](balance.md) pass every such test and still
need to store the entire word.

The general construction in ER4 works for any finite menu of questions
about the latest letter and any schedule of permitted erasures.

Here we start with arbitrary exact computations, including ones
with just one answer at a known end time.

* [Counting copies](#counting-copies) gives the minimum memory at
  **every** step in a single run.
* [An entropy formula](#an-entropy-formula) finds the worst input law
  for each interval. No source distribution is assumed.
* [The schedule theorem](#the-schedule-theorem) describes precisely
  what one bit of erasure can buy when many computations share storage.
* [Four ordinary states](binary.md) suffice for a fixed-length Boolean
  task to force retention of a whole binary prefix. Three fall short
  by an exponential factor. [Exact finite maxima](ER9-review.md)
  and [a five-state limit that never stabilizes](five.md).

These are proof drafts. We count logical states and information.
The model makes no prediction of heat or time.

## A local experiment

A total function $F$ reads $n$ letters once in order. All alphabets
are finite and nonempty, the position is public and the transition
tables are free. At cut $t$ the entire persistent state is $S_t$.
Initially there is one state. After the last step a decoder reads the
answer. We charge for the whole terminal state, including garbage.
To require cleanup one can add a constant letter and cap the final
state count by the number of answers.

Fix positive integers $d_t$. For each fixed letter, at most $d_t$
reachable old states may go to any one new state. Equivalently we
could record a tag from $d_t$ choices that would let someone undo this
step given the new state and the letter. The tag is lost immediately.
There is no later access to old letters or tags. All logarithms are
base two. We call $\log d_t$ the erasure allowance. At $d_t=1$ each
letter acts injectively, hence by a permutation after padding the
layers to a common size.

This convention has close relatives. Kıyak and Say study predecessor
counts and costs along runs of a fixed automaton in
[Energy Complexity of Regular Languages](https://arxiv.org/abs/2204.06025).
Sauerhoff and Sieling discuss reversible ordered branching programs
in [section 6 of their paper](https://arxiv.org/abs/quant-ph/0403164).
Here a designer gets a separate worst-case allowance at each public
time and can change the machine with the horizon. We make no priority
claim for the results below.

## Counting copies

Call two prefixes equivalent if every common suffix gives the same
answer. The class of a prefix is the remaining function on suffixes,
its *residual*. Write $R_t$ for the set of residuals at cut $t$,
$r_t$ for the actual one and $f_t(r,a)$ for restriction to next
letter $a$. Every reachable machine state determines its residual,
since two histories with different futures cannot share a state.
The [ordinary minimum](../what-crosses-the-cut/architecture.tex)
is $|R_t|$.

For a nonnegative vector $v$ on $R_{t-1}$ set

$$
(T_t v)(u)=\max_a\sum_{r:f_t(r,a)=u}v(r).
$$

**ER1.** Start at $m_0=(1)$. The minimum number of states representing
each residual and the minimum width are

$$
m_t(u)=\left\lceil (T_t m_{t-1})(u)/d_t\right\rceil,
\qquad M_t=\sum_{u\in R_t} m_t(u).
$$

One machine attains all these minima simultaneously.

**Proof.** For each fixed letter, every copy of each contributing
residual can receive that letter. This uses totality. Each destination
copy can take at most $d_t$ of those sources. Induct on time for the
lower bound. For the construction, list the sources separately for
each destination residual and letter. Pack successive groups of at
most $d_t$ into copies numbered from one. Different letters can reuse
the same copies. A maximizing letter reaches every allocated copy.
This also proves that any larger state caps suffice. $\square$

For example, for OR after both residuals become reachable,
$T(z,w)=(z,z+w)$ with $w$ counting copies of the already-true state.
With reversible updates the first bit gives $(1,1)$ and $n$ bits cost
$n+1$ states. Counting the ones works. Parity also has two residuals
but only needs two states under the same rules.

## An entropy formula

Define the reversible cost of an interval of updates $(i,j]$ by

$$
W_{ij}=\left\|T_j\cdots T_{i+1}\mathbf 1_{R_i}\right\|_1,
\qquad W_{ii}=|R_i|.
$$

Start with just the ordinary states at $i$ and allow no erasures
through $j$. The following formula involves only the task and an
input distribution.

**ER2.** For each interval separately,

$$
\log W_{ij}=\max_{\text{laws of }X_1,\ldots,X_n}
\left[H(r_j)+\sum_{t=i+1}^{j}H(r_{t-1}\mid r_t,X_t)\right].
$$

The sum measures uncertainty about predecessors even when the current
letter is given. A maximizing law can be uniform on $W_{ij}$ inputs.

**Proof.** Set $v_i=\mathbf1$ and $v_t=T_t v_{t-1}$. In any nonempty
fiber of predecessors at $(u,a)$, give $r$ probability proportional
to $v_{t-1}(r)$. Nonnegativity of relative entropy against that law
gives, for any conditional law on the fiber,

$$
H(r_{t-1}\mid u,a)+
\mathbb E[\log v_{t-1}(r_{t-1})\mid u,a]\le\log v_t(u).
$$

Average and telescope. Apply the same inequality at the end against
$v_j/W_{ij}$. For equality, sample $r_j$ by those final weights.
Go backwards, always choosing a maximizing letter as a function of
the current residual, then sampling a predecessor proportionally to
its weight. This realizes all the equalities. Choose a representative
prefix for $r_i$ and a fixed tail after $j$. Totality makes each path
legal, and the probabilities telescope to $1/W_{ij}$. Distinct paths
give distinct full inputs. $\square$

This proof also produces a direct lower-bound certificate. On that
set of inputs a reversible machine at $j$ reveals the residual,
hence the letter chosen for it. Invert one step and repeat to recover
the whole path. With erasures, the state at $j$ and the intervening
tags still suffice.

## The schedule theorem

Run $k$ copies in parallel. At each step the machine receives a tuple
of letters and must eventually give the tuple of answers. All input
tuples are possible. Encoding, updates and erasure tags may be joint.
Let $M_j^{(k)}$ be the optimal width given joint allowances $d_t$.

**ER3.** Write $D_{ij}=\prod_{i<t\le j} d_t$. Then

$$
\max_{0\le i\le j}\frac{W_{ij}^k}{D_{ij}}
\ \le\ M_j^{(k)}\ \le\
\sum_{i=0}^{j}\frac{W_{ij}^k}{D_{ij}}.
$$

Consequently, nonnegative state rates $B_j$ and erasure rates $E_t$
in bits per copy are achievable up to $o(k)$ extra total bits at
each cut and step, for fixed $n$, exactly when

$$
\boxed{B_j+\sum_{i<t\le j}E_t\ \ge\ \log W_{ij}
\quad (0\le i\le j\le n).}
$$

**Proof.** The tuple residuals form a Cartesian product. Applied to
a product vector the tuple operator gives the product of the
individual results, since each letter can maximize separately.
In particular its interval counts are $W_{ij}^k$.

Every residual at $i$ needs at least one copy. Iterate ER1 from
there ignoring ceilings to get each lower bound. For the upper
bound replace each ceiling by its argument plus one. The operators
are monotone, positively homogeneous and subadditive by definition.
Thus the ones added at cut $i$ contribute at most the indicated
interval term at $j$, including the initial vector at zero. Sum
over all starts. Now choose $d_t=\lceil 2^{kE_t}\rceil$.
The extra state cost is at most $\log(j+1)$ bits before rounding
to whole bits. Conversely take logs of each lower bound and divide
by $k$. $\square$

**When should we erase?** Fix $B_j\ge\log |R_j|$. Starting at $C_0=0$,
compute

$$
C_j=\max\left(C_{j-1},\ \max_{0\le i<j}
(C_i+\log W_{ij}-B_j)\right).
$$

Then $E_j=C_j-C_{j-1}$ simultaneously minimizes cumulative erasure
through every time. Indeed every feasible cumulative sum satisfies
these lower bounds inductively, and the constructed sums satisfy
all the constraints. Expanding the recursion gives another description
of the minimum total. Pack disjoint update intervals to maximize the
sum of their positive deficits $\log W_{ij}-B_j$. The two branches
skip the last tick or end an interval there.

## Where rounding really costs memory

One copy can need almost the entire additive $\log(j+1)$ overhead.
Start in state $B$. Two letters reset to $A_0,A_1$ respectively and a
third does nothing. Report the final state. Identity suffixes separate
all states. Allow one erased bit at every step.

After the first step the operator sends $(a,a,b)$ to
$(2a+b,2a+b,b)$. Dividing by two and rounding up sends $(a,a,1)$ to
$(a+1,a+1,1)$. Thus $M_j=2j+1$. Without rounding, starting at any
positive cut with $(1,1,1)$, the third coordinate halves each time
and each of the others stays below two. The total stays below four,
and starting at zero it stays below two. Every individual interval
bound is below four. For many copies two bits per copy suffice at
every cut in the rate sense, whereas for one copy **no constant
width suffices** over growing horizons with these erasure caps.

## Reproduction

Run `.venv/bin/python -B research/track.py --check ER` from the root.
[The original checks](check.py), [random-tape checks](check_tape.py),
[input-source checks](check_source.py), [audit checks](check_audit.py),
[schedule checks](check_order.py), [threshold checks](check_envelope.py),
[critical coefficient checks](check_sharp.py), [integral checks](check_integral.py)
and [vector and drift checks](check_portfolio.py)
test finite parts of the arguments. They do not establish asymptotic claims.
