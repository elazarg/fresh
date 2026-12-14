# What must a computation keep possible?

[Resource guide](RESOURCES.md) · [Results](RESULTS.md#open-questions) · [Earlier review](REVIEW.md) · [Project map](README.md)

**Working priorities, 14 December 2026.** Separate the cost of
choosing an observation from the cost of retaining what it said.
[TM25](complexity-field-test/promise/menu-entropy.md) is settled
for the cosine bank. We now know the memory cost at the earliest
useful saturation time and for polynomial time of unspecified
degree. Independently, [DT134](structural-complexity/posterior-lists.md)
rules out a noisy search strategy for obtaining the full replacement
price. The next test is whether shared verification or information
from failed checks can evade that argument.

## Current work

| Question | What changed | Next discriminating experiment |
|---|---|---|
| [TM16](complexity-field-test/promise/seed-repetition.md) · Can false positives buy time? | With $O(N)$ public seeds and fixed width just after each address, even $N$ times any fixed power of $\ln N$ blocks fail. For one-sided error [TM13](complexity-field-test/promise/seed-lists.md) needs exponentially many blocks in $N$ at fixed width. | Can weak correlations be made useful on every adversarial table? First try the model with unrestricted workspace between checkpoints, then compare with streaming throughout. |
| [TM32](complexity-field-test/promise/menu-memory.md) · How many states suffice at $q^3$ blocks? | At $q^2$ blocks order $q$ states are necessary to attain order $q/N$ advantage. Some polynomial horizon permits order $\log q$ states. Each fixed width has a sharp time exponent. | Can a tree of smaller counters approach cubic time? Does the changing input make amplification harder than for independent biased coins? |
| [DT114](structural-complexity/library-loss.md) · Must requests be long? | Polynomial-length addresses in the independent-plan construction lose a factor at least of order $q/\log q$ on some polynomially described standalone task. | Can shared answers between plans preserve exact standalone agreement with logarithmic addresses? Separately, can the factor for the existing architecture reach order $q$? |
| [DT122](structural-complexity/posterior-lists.md) · Can a linear menu attain the limiting price? | At unit slope a cheap noisy list with even occasional success rules out full price whenever all candidates together cost $O(k)$ to check. This allows any prior. | Can a linear number of shared probes support superlinear total checking cost and defeat the preview search? Can failed checks guide the next query? |
| [DT98](structural-complexity/bank-updates.md) · What does it cost to update the controller? | Slowly growing circuits suffice at the limiting rate. Any fixed excess rate needs only a constant gate budget. | Can a fixed number of gates attain the limit itself? Compare with [the spare-bit examples](update-cost/README.md). |
| [ER86](erasure/integer-vectors.md#er80--when-the-number-of-hidden-bits-grows) · How many missing bits change the prediction exponent? | Every fixed number from two upward gives $n^{-2/3}$ over widths. A logarithmic number can attain order $n^{-1/2}$. | Improve the common component bound or build a construction between doubly logarithmic and logarithmic hiding. |
| [ER87](erasure/exchangeable.md) · How much can three hidden bits use physical width? | Freely rearrangeable directions give at most linear total bias in width. General reversible programs have a quadratic upper bound. | Look for a family that changes with the tick or admits a restricted group of permutations. |
| [ER84–85](erasure/two-times.md) · What does a third observation buy? | Comparing $s$ bits before and one after already prevents a response if $2w<3(s+1)$. | Test two consecutive comparisons with a shared middle state. The alternating masks can be reused after two steps. |
| [DT107](structural-complexity/threshold-witnesses.md) · How many singleton pasts can a merge need? | The maximum minimal witness for $p$ future paths lies between $2^p$ and $2(1+e)^p$. | Can a direct rounding argument handle all assignments of the repeat at once? Is the binary tree construction optimal? |
| [ER73](erasure/return-error.md#er73--how-many-labels-must-be-available) · What sets the next term in prediction gain? | At error $1/\sqrt{n\ln n}$ the leading gain saturates as the label count reaches exponent one. | Identify the logarithmic width needed to attain the second term. Separate the costs of lending slots and rounding stakes. |
| [DT99](structural-complexity/path-budgets.md) · How many future paths matter? | The movable repeat now takes $2^{O(p^2\log(p+1))}$ times polynomial work for $p$ leaves. | Can the laminar sets of leaves below nodes give a singly exponential dependence, as for [DT97](structural-complexity/continuations.md)? |
| [ER68](erasure/one-clean-bit.md#er68--how-fast-does-the-penalty-disappear) · How much does finite memory cost above the threshold? | One known bit and $m$ uniform labels approach the prediction ceiling exactly when $m/\sqrt n$ diverges. | Determine the relative error for $\sqrt n\ll m\ll n$. Exact equality needs exponentially many labels. |
| [DT87](structural-complexity/entropy-menus.md#dt87--near-equality-at-every-prior-and-budget) · Which accuracy makes the menu identifiable? | Inverse-polynomial errors in the input bit length can hide linear cost, while exact binary Shannon scores determine the menu. | Try to reduce the address length for exponentially precise approximation, or derive a recovery theorem that uses short addresses. |
| [DT81](structural-complexity/many-devices.md#dt81--is-timing-needed-for-the-quadratic-bound) · Does timing change the exponent for unique results? | [DT78](structural-complexity/many-devices.md) gives a cubic ceiling for simultaneous replacement and a sharp quadratic ceiling with deadlines. | Try to charge a round according to every stopping depth without asking the replacement to meet a deadline. [DT79](structural-complexity/branch-search.md) rules out deriving the latter from agreement alone. |
| [DT82](structural-complexity/prices.md#how-much-work-must-be-committed-at-once) · When may a price change? | Holding one bank choice for $C$ units gives sharp order $C\log d/\log(C\log d)$. | Keep unit reads and fix the number of opportunities to revise prices. Compare a fixed timetable with repricing triggered by load. |
| [DT60](structural-complexity/helper-cube.md#remaining-question) · Does standalone power predict joint power? | [DT76–77](structural-complexity/path-tests.md) use different completions for different paths. The theorem covers fixed-degree answers on signed matchings, including an example where the matched bit determines the output. | Either eliminate the test that a whole record forces one answer, or show that even the best choice of tree can require expensive tests. A redundant zero certificate already defeats the test on a particular tree. |
| [IS3](independent-set-search/wide.md) · When can an archive help? | [IS8–10](independent-set-search/wide.md) eliminate recall with enough final instructions. For a common delay $\ell=\lfloor\lambda d\rfloor$ with $0<\lambda<1$, the smallest optimal width is $d/2+\sqrt{\ell/2}+O_\lambda(d^{1/4})$. | Compare the first width attaining the optimum with the first width where an archive saves nothing. Test widths just below the pairing threshold. |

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
4. **Other kinds of lookup.** [TM14](complexity-field-test/promise/seed-fourier.md)
   bounds the influence of individual table entries. Does the extra
   seed cost survive for inner product? A small machine can compute
   the parity of many entries, so the same first-level estimate
   does not automatically control this case.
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
