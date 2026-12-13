# What must a computation keep possible?

[Resource guide](RESOURCES.md) · [Results](RESULTS.md#open-questions) · [Earlier review](REVIEW.md) · [Project map](README.md)

**Working priorities, 13 December 2026.** Start with a controller
that must remember past bank use even when the remaining output
no longer depends on the past. [DT91](structural-complexity/last-level.md)
shows that the memory rate survives unrestricted read order.
Separately, [DT92–94](structural-complexity/one-repeat.md)
pinpoint a change in feasibility with one extra unit of capacity.
We now have sharp changes in prediction under different tests
of borrowed memory, and a bound on how many histories suffice
to reject a merge. The following questions isolate what remains.

## Current work

| Question | What changed | Next discriminating experiment |
|---|---|---|
| [DT98](structural-complexity/bank-updates.md) · What does it cost to update the controller? | Slowly growing circuits suffice at the limiting rate. Any fixed excess rate needs only a constant gate budget. | Can a fixed number of gates attain the limit itself? Compare with [the spare-bit examples](update-cost/README.md). |
| [ER77](erasure/local-marginals.md#er76--one-operation-per-tick-suffices-for-the-order) · What if an observer misses three bits? | Missing two forces signed parities and an order $n^{-2/3}$ ceiling even with unlimited width. | For three missing bits, understand which families of quadratic Boolean functions a common permutation can transport. |
| [DT103](structural-complexity/path-witnesses.md#a-linear-lower-bound) · How many pasts witness merge failure? | With one prior use per history the witness size depends only on leaf count. Two prior uses remove any bound even on one path. | Close the gap between a linear lower bound and an exponential upper bound for singleton pasts. |
| [ER73](erasure/return-error.md#er73--how-many-labels-must-be-available) · What sets the next term in prediction gain? | At error $1/\sqrt{n\ln n}$ the leading gain saturates as the label count reaches exponent one. | Identify the logarithmic width needed to attain the second term. Separate the costs of lending slots and rounding stakes. |
| [DT99](structural-complexity/path-budgets.md) · How many future paths matter? | The movable repeat now takes $2^{O(p^2\log(p+1))}$ times polynomial work for $p$ leaves. | Can the laminar sets of leaves below nodes give a singly exponential dependence, as for [DT97](structural-complexity/continuations.md)? |
| [ER68](erasure/one-clean-bit.md#er68--how-fast-does-the-penalty-disappear) · How much does finite memory cost above the threshold? | One known bit and $m$ uniform labels approach the prediction ceiling exactly when $m/\sqrt n$ diverges. | Determine the relative error for $\sqrt n\ll m\ll n$. Exact equality needs exponentially many labels. |
| [DT87](structural-complexity/entropy-menus.md#dt87--near-equality-at-every-prior-and-budget) · Which accuracy makes the menu identifiable? | Inverse-polynomial errors in the input bit length can hide linear cost, while exact binary Shannon scores determine the menu. | Try to reduce the address length for exponentially precise approximation, or derive a recovery theorem that uses short addresses. |
| [DT81](structural-complexity/many-devices.md#dt81--is-timing-needed-for-the-quadratic-bound) · Does timing change the exponent for unique results? | [DT78](structural-complexity/many-devices.md) gives a cubic ceiling for simultaneous replacement and a sharp quadratic ceiling with deadlines. | Try to charge a round according to every stopping depth without asking the replacement to meet a deadline. [DT79](structural-complexity/branch-search.md) rules out deriving the latter from agreement alone. |
| [DT82](structural-complexity/prices.md#how-much-work-must-be-committed-at-once) · When may a price change? | Holding one bank choice for $C$ units gives sharp order $C\log d/\log(C\log d)$. | Keep unit reads and fix the number of opportunities to revise prices. Compare a fixed timetable with repricing triggered by load. |
| [DT60](structural-complexity/helper-cube.md#remaining-question) · Does standalone power predict joint power? | [DT76–77](structural-complexity/path-tests.md) use different completions for different paths. The theorem covers fixed-degree answers on signed matchings, including an example where the matched bit determines the output. | Either eliminate the test that a whole record forces one answer, or show that even the best choice of tree can require expensive tests. A redundant zero certificate already defeats the test on a particular tree. |
| [IS3](independent-set-search/stages.md#what-remains) · When must feedback arrive? | [IS6–7](independent-set-search/stages.md) price any fixed number of instruction bits within bounded error for linear waits. [101 equal-capacity schedules](independent-set-search/stages.html) have exact solutions at depth 600. | Let the number of bits grow. First take enough to address one part per instruction. Compare the size of rounding losses with the saving from a partial first test. |

The feedback and helper results point to a specific hazard. A test can do different
jobs depending on what is learned later. Counting how many distinct
raw observations occur can overstate what a simulator has to
preserve. Conversely, assigning each test to a single future use
can overstate the cost of a controller.

## Next independent investigations

1. **Recognition versus naming.** [RU10](update-cost/short.md) is
   the first choice for a separate attack. Hold set size fixed
   at half the cube. Try to remove the spare bit for sets specified
   by a small circuit with a restricted interaction graph, explicitly
   charging for both the encoder and its inverse. Check whether the
   argument actually uses access to the circuit. A proof using only
   the [membership oracle](update-cost/oracle-numbering.md) would
   run into an existing obstruction.
2. **Evidence versus discovery.** In [DT35](structural-complexity/boolean-barriers.md)
   an asymmetric total Boolean function beyond ten signs is the
   first useful search target. The nine-position construction and
   symmetric eight-position tasks supply controls. Retain a verified
   lower bound for the competing device alongside any proposed algorithm.
3. **Work still owed.** Compare [retaining a command](update-cost/retention.md)
   with [the terminal price](erasure/terminal.md). Impose a cleanup
   request after any prefix and measure the minimum extra gates
   given the state and required canonical output. First look for
   two encodings with identical residuals and conditional entropy
   but sharply different cleanup costs. Gate cost and reversible
   state count should be reported separately.
4. **Replayable randomness.** Use [TM4](complexity-field-test/promise/private.md)
   to vary seed bits and private states jointly. Then charge for
   public position on the same examples. Compare at a fixed number
   of blocks before permitting longer runs.
5. **Device identification.** In the [deadline model](structural-complexity/calls.md)
   first bound how many bounded-cost clients recover the profile.
   Use [DT26](structural-complexity/accessibility.md) to test what
   breaks with private randomness.

## How to assess progress

Keep the model, result, failed inference and check together. A
counterexample to a simulation strategy can leave the underlying
theorem true, as DT75 illustrates. The feedback enumeration checks
small games independently of the formula. It does not certify the
asymptotic proof. The new arguments have not had a separate
literature or priority audit. [The full register](RESULTS.md)
retains the other open questions, including [ER62](erasure/terminal.md#what-remains).
