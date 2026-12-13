# Which resources compose?

[Project map](README.md) · [Open questions](FRONTIERS.md) · [Result register](RESULTS.md) · [Origins of the class question](structural-complexity/composition.md)

A summary of a component is useful if another component can use
it. To test one, fix the operations a caller may perform, decide
whether the guarantee must be exact or only polynomial, and ask
what happens when every component is replaced at once.

[DT95–96](structural-complexity/continuations.md) make the test
literal. Two histories can agree on every fixed path yet have
no common policy for a branching continuation. With one repeat,
even every proper subfamily may share a policy while the whole
family cannot. [DT98](structural-complexity/bank-updates.md)
charges for constructing and updating the memory below.

[DT99](structural-complexity/path-budgets.md) finds a policy
by assigning a separate budget to each future path. A choice
before a branch can spend several budgets at once.
[DT100–102](structural-complexity/path-witnesses.md) separate the
cost of deciding a merge from the number of pasts needed to
prove that it fails. Even on one path, pasts with two bank uses
can jointly impose any collection of forbidden pairs.

[DT103–106](structural-complexity/threshold-witnesses.md)
show that with $p$ future paths and a single past read per
history, a minimal conflict can contain $2^p$ histories. The
future can select which whole level of a guessed binary tree
to challenge. This forces the controller to commit to at least
one leaf of the guessed tree before learning the challenge.

## What does it mean to give memory back?

[ER63–67](erasure/one-clean-bit.md) let the program start with
one known bit and a uniform random register. Test the register
alone after each prefix and it still looks uniform. Test it
against a saved copy and the changes are visible. Requiring
that second test to pass even just at the end reduces the
best guaranteed prediction bias from order $1/\sqrt n$ with
enough labels to $1/n$. One proof uses only the all-zero
continuation. Its reversible action already separates the
possible pasts by original label.

[ER69–73](erasure/return-error.md) quantify the gap when a
few changes are allowed. Suppose the chance of failing the
identity check is at most $1/\sqrt{n\ln n}$. With $n$ random
labels this doubles the leading bias. Add a uniformity check
and the leading gain disappears at every width. [Explore the
two tests](erasure/return-width.html).

[ER74–76](erasure/local-marginals.md) change which coordinates
the next user sees. For $w$ physical bits, keeping a specified
$w-1$ bits uniform allows bias of order $n^{-1/2}$ with enough
memory. Keeping **every** such set uniform forces $1/n$.
Keeping every set of $w-2$ bits uniform gives an intermediate
order $\min(w,n^{1/3})/n$. These are tests on one snapshot.

[ER77–80](erasure/integer-vectors.md) extend the $n^{-2/3}$
ceiling to every fixed number of missing bits from two upward.
A family of correlated distributions can be split into simpler
pieces. Crucially, the split continues to represent the same
mixture for every future word. [ER81–83](erasure/exchangeable.md)
bound the number of freely rearrangeable directions.

[ER84–85](erasure/two-times.md) add a comparison across one
update. If the observer can see $s$ previous bits and one new
bit, hiding the input from that comparison forces the machine
to ignore it whenever $2w<3(s+1)$. [Try the smallest nontrivial
example with one bit at each time](erasure/two-times.html).

## When the answer forgets more than the machine can

Give a machine one read on each memory bank. In
[DT90](structural-complexity/bank-memory.md), after seeing $r$
bits the machine can forget every one of them if we ask only
which output is still needed. Yet it must remember **all** of
them to avoid using the same banks twice. Allow up to
$\lfloor\rho r\rfloor$ banks to be read twice for $\rho\le1/2$.
Peak memory drops to $r(1-h_2(\rho))+o(r)$ bits, where $h_2$
is binary entropy. [DT91](structural-complexity/last-level.md)
proves this even if the solver can spend every available extra
read on speculation. For five pairs and one repeat at minimum
depth, six states pass the volume test
at a fixed last reply but seven are necessary and sufficient.

This separates three questions.

* **Which inputs can still be distinguished?** [DT83–84 and DT87](structural-complexity/entropy-menus.md)
  show how much can be recovered from optimal guessing and
  Shannon information at different levels of precision.
* **Which actions can still be taken?** [DT85–88](structural-complexity/bank-games.md)
  give a polynomial rule for compulsory requests with two replicas
  and one read per bank. [DT92–94](structural-complexity/one-repeat.md)
  find PSPACE-complete feasibility with a single repeat allowed.
  With three, even one feedback bit can make placement NP-complete.
  Repeated feedback can make it PSPACE-complete.
* **Which past actions have to be remembered?** One controller
  state must admit a common continuation for every history it
  represents. In DT90 this requires those histories to fit in
  one Hamming ball. Min-entropy bounds the number inside. The
  exact state cost asks how many balls cover the space.

## What a single number leaves out

| Resource | A tempting measurement | What a larger computation needs |
|---|---|---|
| Information in a stream | Bits across each cut in isolation | [TM1](complexity-field-test/promise/timing.md) needs state encodings that update into one another. On promises, one bit at every cut permits arbitrary monotone requirements on when extra memory is available. |
| Work to maintain state | Number of useful states | [RU1–4](update-cost/README.md) charge gates at the busiest update. One spare bit can save an exponential factor, even as a deterministic cache. |
| Ability to forget | Information needed for future answers | [ER1](erasure/README.md) also counts predecessors that must remain distinct. An exact reversible last-bit register after $n$ inputs needs $2^n$ states. |
| Feedback | Number of tests across possible instructions | [IS6–7](independent-set-search/stages.md) need the time at which choices become distinguishable. [Two equal-capacity schedules](independent-set-search/stages.html) can differ to first order. |
| Time to return | Worst time for one completed call | [DT1](structural-complexity/calls.md) uses jointly attainable deadlines. [DT79](structural-complexity/branch-search.md) exposes timing even after measuring every standalone search cost. |
| Freedom to return to an unfinished call | Best answer to each experiment separately | [DT10](structural-complexity/online.md) requires replies consistent with one possible row after every prefix. [DT19](structural-complexity/private-coins.md) needs one law explaining every experiment under private coins and worst expected cost. |
| Load across resources | Optimal total under each linear price list | [DT80–82](structural-complexity/prices.md) measure how much must stay on one bank before a choice can be changed. Equal optimal totals for every caller can hide a factor of $d$ on $d$ budgets. |

These are different physical or mathematical operations. A bank
charge accumulates, a memory cell can be reused and a feedback
bit is useful only for decisions still to come. Adding them as
if all were units of work would discard the phenomena in the table.

## Four composition rules

1. **Finish a call and report the reached path.** To compose
   exactly, minimize over feasible deadline vectors the maximum
   of deadline plus the continuation cost for that answer.
   Forgetting branch times costs at most
   [$T(T+1)/2$ in total](structural-complexity/forgetting.md).
   Even preserving every standalone search optimum permits
   [that same jump](structural-complexity/branch-search.md) in
   a four-label loop accepting several answers.
2. **Interrupt freely and ask for an exact additive guarantee.**
   For all search clients, charge the largest extra number of
   probes the replacement ever has to get ahead of the original
   during an online simulation. Worst replacement prices
   [add on independent products](structural-complexity/replacement-cost.md#dt15--additivity-and-cancellation).
   The [private-coin analogue](structural-complexity/rate.md)
   adds too. It changes the simulation condition.
3. **Interrupt freely but ask only for polynomial feasibility.**
   For binary probes and one required result, preserving search
   feasibility separately on each device suffices for
   [any number of independent replacements](structural-complexity/many-devices.md).
   Even at constant-factor standalone cost, a source of depth
   $t$ can require quadratic cost. The upper bound is cubic,
   or quadratic with timed search. If either output bit can
   be legal, [one replacement can already cost exponentially
   more](structural-complexity/private-paths.md).
4. **Meet several budgets at once.** Under fixed linear prices
   a different plan may win at each price. If one can choose
   a fresh equivalent probe at each step, increasing the prices
   of heavily loaded banks gives a sharp leading loss of
   [$\ln d/\ln\ln d$](structural-complexity/prices.md) for
   unit capacities and unit maximum charges. Committing $C$
   units at a time changes the order to $C\ln d/\ln(C\ln d)$.

## What this says about complexity classes

There are two separate closure operations. With a *fixed*
polynomial-time algorithm answering a polynomial-time machine's
queries, writing the queries and running the answers still
costs polynomial time. This is the familiar
[$\mathsf P^{\mathsf P}=\mathsf P$](structural-complexity/composition.md#what-polynomial-time-lets-us-forget).

The replacement question quantifies over implementations. What
evidence about a black box suffices to transfer a budget for
every allowed surrounding computation? Under [DT42](structural-complexity/forgetting.md),
downward closure, linear budgets and repeated stability under
loss of branch times force inclusion of every polynomial.
[DT78](structural-complexity/many-devices.md) gives another
closure mechanism. The polynomial survives simultaneous
substitution even if the number of devices is enormous. A
proof that simply replaces devices one after another would
keep multiplying the exponent.

The latter result counts probes with free local work. In
particular the replacement might have to search for a strategy
in a huge finite table. Constructing a small, efficiently
executable strategy is a separate resource question.

## Which question would separate the explanations?

* [DT81](structural-complexity/many-devices.md#dt81--is-timing-needed-for-the-quadratic-bound)
  asks if **timing** can change the exponent when the answer
  is unique. [DT60](structural-complexity/helper-cube.md#remaining-question)
  asks if **search** can be dropped from the standalone tests
  under short addresses. The new argument uses search to buy
  progress, even when the final answer is just one bit.
* [RU10](update-cost/short.md) asks when a small recognition
  circuit supplies a cheap numbering and inverse. The parallel
  for replacement is to charge for finding the next useful
  probe after a history. Both ask what it costs to turn a description
  into an operation the next step can use.
* [IS3](independent-set-search/stages.md#what-remains) asks how
  staggered feedback scales to growing instructions. A related
  experiment in [DT82](structural-complexity/prices.md#how-much-work-must-be-committed-at-once)
  would permit repricing only at prescribed times and measure
  the extra peak. One changes the time information arrives,
  the other the time a choice can be revised.
