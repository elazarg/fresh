# One more challenge can double the number of indispensable histories

[Merge model](path-witnesses.md) · [Budget algorithm](path-budgets.md) · [Checks](check_threshold_witnesses.py)

**DT103, resolved.** Suppose every past used at most one bank and
the future offers at most two banks per request. A single repeat
is allowed on the entire run. For a request tree with $p$ leaves,
let $B(p)$ be the largest possible size of a minimal family of
incompatible histories. Then

$$
                    2^p\le B(p)\le 2(1+e)^p .
$$

So the answer is exponential even if all the branching is a
single choice of which test to perform after a common prefix.
The upper bound applies to arbitrary trees and is independent
of their depth.

## DT104 · Rounding almost unanimous choices

Here is a general witness theorem. Fix a hard and soft 2-CNF
with arbitrary rules on **which** sets of soft clauses can be
violated. Require only that the allowed family is downward closed
and that any allowed set has size at most $k$. For example, the
overlapping color budgets of [DT101](path-witnesses.md#dt101--a-small-set-of-pins)
satisfy these assumptions with $k$ the sum of the budgets.

If added hard unary constraints (pins) make the system infeasible,
at most $2e^k$ of them already do. This controls witnesses even
for rules for which we have no efficient feasibility algorithm.

**Proof.** Choose a minimal incompatible list of $m$ pins.
For each $i$, take an assignment $A_i$ satisfying the base
system and all pins except $i$. The omitted pin must be false.
We can assume $m>2$.

For each integer threshold $1\le t<m/2$, make a new assignment
from each row $A_i$. Set every literal occurring as true on at
most $t$ rows to false and set its complement to true. Leave
all other choices unchanged. No complementary pair receives
inconsistent instructions. All pins are now satisfied in every
row.

Each rounded row must introduce a **new** violated clause.
Otherwise its violations would be a subset of an allowed set.
We count introductions with weight $1/t$, giving the last
threshold half this weight if $m$ is odd. Total weight is at least

$$
 m\int_1^{m/2}\frac{dx}{x}=m\ln(m/2)
$$

by the left endpoint rule.

Fix one clause $x\lor y$, writing a unit as a repeated literal.
Let $a,b$ count rows with $x,y$ true respectively. To lose a
true $x$ and end with both literals false, we need
$a\le t<m-b$. At most $a$ rows can lose that $x$. Their
combined weight at this threshold is at most $a/t\le1$,
with the half factor at the final odd threshold. Hence the
total weight charged through $x$ is at most

$$
                  (\min(m/2,m-b)-a)_+ .
$$

The analogous contribution through $y$ makes the sum exactly
$(m-a-b)_+$ for these two upper bounds. Indeed when both
counts are at most half, add the two shortfalls from half.
Otherwise only the smaller count can contribute.

At least $(m-a-b)_+$ rows originally violated the clause, by
the union bound. Thus the total weight of introductions is at
most the original number of violations over all rows, at most
$km$. This proves $\ln(m/2)\le k$. In particular no hard clause
can be newly violated. The rounding uses only the fact that
every valid repair has to fail somewhere new.

## DT105 · Exponential lower bound for pins

Even with $k$ disjoint colors of budget one and no other hard
clauses, $2^{k+1}$ pins can all be necessary.

For $k\ge1$ create four Boolean roots. The first color has two
clauses, each the OR of two of the roots, with the pairs disjoint.
At least one root must be true. Below each root put a complete
binary tree with another $k-1$ levels of edges. At each level
give all implications from a parent to its two children the
same new color. A true parent must have at least one true child,
since two failed implications would exceed the budget. Thus
some terminal vertex is true.

Pin all terminal vertices false. There are $4\cdot 2^{k-1}$
pins. Remove any pin and set exactly the path of ancestors of
its vertex, including that vertex, true. This fails one clause
of each color and satisfies all remaining pins. For $k=0$, one
hard binary clause with both literals pinned false gives the
same formula for the lower bound.

## DT106 · From colors to histories

**Upper bound.** Follow [DT102](path-witnesses.md#dt102--how-many-pasts-are-needed).
Guess the subset $A$ of future leaves allowed to contain a
duplicate. Paths in $A$ must avoid every bank already used by
any history. On other paths require distinct choices. This is
exact because a path with a duplicate has spent the extra use,
while a path with distinct choices can overlap each singleton
past at most once.

In the DT99 encoding of this guess each path in $A$ has budget
one, every other path budget zero. A singleton history adds
only unary pins, forbidding its bank at every request on the
paths in $A$. If some request loses all choices, at most two
histories suffice to rule out the guess. Otherwise each unserved
request can be restored with an available bank, as in DT102.
By DT104, at most $2e^{|A|}$ histories suffice to reject this
guess. If rejection is unconditional one can take an arbitrary
history. Union over all guesses gives $2(1+e)^p$.

**Lower bound.** For $p=k+1$, $k\ge1$, implement DT105 with
a common prefix of guesses, one challenge path per color and
one additional challenge path. The binary tree in DT105 describes
the guessed variables. It is separate from the tree of possible
replies.

* Guess a variable by requesting one of two fresh private banks
  marked positive and negative. The bank left free denotes the
  true literal. Make two guesses for each nonterminal variable.
  The first copy supplies the positive literal and the two copies
  supply one negative literal each in the two outgoing implications.
  Terminal variables need just one guess.
* For each color, challenge **all** its clauses in sequence along
  one path. Give one request per clause, choosing between its two
  literal banks. Distinct requests on that path use disjoint pairs.
  A satisfied clause can use a fresh bank. A failed clause forces
  a repeat. Thus exactly the desired allowance of one failure
  applies.
* Give each terminal vertex $v$ a fresh bank $a_v$ and one
  candidate history using only $a_v$. On the additional path
  first force a duplicate by requesting the same private bank
  twice. Check equality of every copy pair $x,x'$ with requests
  on $(\neg x,x')$ and $(x,\neg x')$. For every terminal
  vertex request $(\neg v,a_v)$. These tests all use disjoint
  options on this path. Since the repeat is spent, each needs
  a commonly free option. Thus the guesses must agree and
  every terminal with a history present must be false.

The prefix uses disjoint private pairs, so it cannot spend a
repeat. Tests on different paths can reuse the same bank names.
All guesses precede the challenge. A free binary branching tree
can select among the $p$ paths. Hence the histories are minimally
incompatible by DT105. The construction has $O(2^p)$ requests
and $2^p$ histories. For $p=1$ use the two-history example
of [DT100](path-witnesses.md#dt100--one-fixed-path).

The witness size does not bound the time needed to decide a
merge from its explicit input. DT102 still gives a fixed-parameter
algorithm. It is the number of histories that may have to be
kept together to demonstrate a conflict that grows exponentially.

**Open.** Are $2^{k+1}$ pins always enough in DT104? Is $2^p$
the exact extremum on request trees? The rounding proof treats
each threshold independently and the tree upper bound takes a
union over all ways of spending the repeat. Both stages may lose
information.
