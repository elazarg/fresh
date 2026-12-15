# What survives composition?

Suppose a loop calls a routine that returns 0, 1 or 2.
It repeats only on 1. Where would you most like to save a step?

A step saved on a stopping answer pays once. A step saved on the
continuing answer can pay on every iteration. A caller can therefore
benefit from choosing an algorithm that makes some answers slower.
To make that choice it needs to know which timings are possible
**together**.

[The resource guide](../RESOURCES.md) compares this question
across streams, feedback, private randomness and capacity.

## Costs of hiding an implementation

**Hiding when the answer arrives.** If the caller must report
the full path through fresh instances, replacing each timing
profile by its worst case changes an optimum $T$ to at most
$T(T+1)/2$. [This is sharp](forgetting.md). Downward-closed
budget classes containing linear work and tolerating that loss
must contain all polynomial bounds. If we want a constant
factor instead, [a short summary](forgetting.md#dt44--how-many-bits-must-an-approximate-summary-keep)
suffices when there are few answers. The factor stays fixed
no matter how deep the call tree.

**Hiding which choice remains available.** Allow the caller
to ask a question, consult a separate input and come back.
With polynomially many possible answers, [a family of exclusion
tests](exclusion.md) tells us exactly whether substitution
preserves polynomial query budgets for all search tasks.
With a larger alphabet [two devices can tie on every standalone
search problem](commitment.md) and still cost three versus $N$
on a joint task. One lets the caller pick a column after seeing
the row and consulting another table. The other requires a plan
before it reveals which row the plan gets to use.

**Changing how much choice the output allows.** Even if every
standalone search cost is preserved exactly and every reply
is one bit, a unique Boolean computation can become quadratically
more expensive. [DT50](rectangle-transfer.md) proves this is the
limit for a single substitution. If either bit can be valid at
some inputs, [DT56](private-paths.md) gives an exponential loss.
Thus the output requirement itself determines whether a polynomial
budget survives this substitution.

**Replacing many devices at once.** [DT78](many-devices.md)
gives a single bound for arbitrarily many independent substitutions.
For binary replies, a unique output and constant-factor transfer
of standalone search costs, the new cost is $O(t^3)$. Preserving
deadlines for partial answers improves it to a sharp $O(t^2)$.
[DT81](hidden-bank.md) and [DT162](omitted-column.md)
show that the exponent three is necessary even when every
separate search cost changes by a factor tending to one.
The latter example uses only logarithmic probe addresses.
[DT163](exact-depths.md) obtains the same exponent with
exact standalone equality using longer addresses.
[DT170](deadline-levels.md) permits $q$ deadline values per
test with bounded stretch. The sharp exponent is $2+1/q$.
[DT181](exact-levels.md) attains this even with exact deadlines
and logarithmic addresses. Under bounded stretch [DT177](deadline-threshold.md)
requires order $\log t$ deadlines for a uniform quadratic bound.
[DT79](branch-search.md) shows that exact standalone agreement
still lets a loop accepting several answers rise from $T$ to
$T(T+1)/2$.

**Paying for different resources together.** Even if every
interleaved caller has identical optimal cost at every fixed
price, the peak on $d$ banks can increase by a factor of $d$.
[DT80–82](prices.md) quantify how much it helps to be able to
choose a different bank for each read.

These distinctions put two different questions to a component.
Which timings can one strategy achieve together? Which choices can
a caller still make after consulting another input?

**Counting the possible questions.** Suppose every standalone
function costs the same on two binary devices. Even a unique
equality test can then cost [logarithmic versus linear](functions-only.md).
The replacement must have many possible questions for that to
happen. [DT61](short-equality.md) proves polynomial transfer for
equality when specifying one of its probes takes polynomially many
bits in the original cost. The [quadratic gap](compact-lists.md)
persists with that restriction and agreement on all search tasks.

[DT64–65](helper-size.md) go beyond equality. With polynomial
address length on the replacement, preserving polynomial cost
for [standalone Boolean tests](helper-cube.md#dt67--standalone-bits-already-suffice)
is enough for any unique joint result when the helper has a
polynomial-length private input or every combination of its
bits is legal. The two cases can be [combined](conflict-core.md)
by changing which inputs belong to the device.
[DT66](menu-size.md) separately asks what
bounds a constant factor. Linear menu sizes guarantee it.
Even slightly superlinear sizes can permit unbounded loss.

## What the loop can see

In [one example](masked.md), two menus of questions compute the
same answer on the same hidden input. They agree on the optimal
worst-case query count and on the optimal mean for every distribution
of inputs. Yet a loop using fresh instances can tell them apart.

For a parameter $r \ge 3$, either menu needs $r+2$ queries in the
worst case. The first permits an algorithm that takes at most four
queries whenever the answer is 1, while keeping that worst-case bound.
With the second, even an optimal algorithm can need all $r+2$ queries
on an input whose answer is 1.

Run up to $r$ calls and report the path taken. The exact optimal
worst-case costs are

$$
4(r-1)+(r+2) \qquad\text{and}\qquad r(r+2).
$$

The first loop pays the full price at most once. The second can pay
it every time. Even permission to probe later instances early leaves
these optima unchanged.

For [callers that report the full path](calls.md), keeping all
undominated combinations of deadlines for the answers suffices.
Change what the caller can do and the description may have to
change too. A [preview of which bit will be expensive](returning.md)
becomes valuable when the caller can leave a device, consult another
input and come back.

## What polynomial time lets us forget

One reason polynomial time is useful becomes visible here. If all
we want to establish is that a computation runs in polynomial time,
we can often forget which answer is expensive. Even charging every
call its worst-case cost can prove the guarantee we want.

For decision problems this familiar closure property is
$\mathsf{P}^{\mathsf{P}}=\mathsf{P}$. A polynomial-time oracle
machine has time to write only polynomially many queries of
polynomial length. If a fixed polynomial-time algorithm answers
them, substituting it for the oracle still gives a polynomial
total, even when each query depends on previous answers.

This argument counts machine steps. The loop example counts probes
with free local computation. The connection is the reasoning about
budgets. Multiplying two polynomial bounds works perfectly well
to establish a polynomial upper bound. The very same multiplication
can miss whether a loop takes linear or quadratic work.

Closure alone does not single out P or decide P versus NP. It suggests
a more general [question about computation](before-counting.tex).
Fix what the surrounding computation may do and what we want to
predict about it. **Which details of a component can we safely forget,
and what caller would expose the loss of any one of the rest?**
