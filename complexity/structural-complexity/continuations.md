# When is a continuation a test?

Suppose a controller has reached a particular point in its
program in several different ways. Can it forget which way
it got there? **Run the rest of the program from one shared
state.** If every possible way of doing this fails on some
allowed history and future, the continuation distinguishes
those histories.

The continuation can be ordinary work. It need never print
the identity of the past. The test is whether a common policy
exists. There are three different questions here.

1. Does the remaining output depend on the past?
2. Can each history finish within budget on its own?
3. Can all those histories finish using the same policy?

For the [DT90 example](bank-memory.md), two histories can have
identical remaining output functions and each can finish. If
one used the left bank and one the right, a required read
available on both banks can prevent them from sharing a state.

[Checks](check_continuations.py) · [Resource guide](../RESOURCES.md)

## DT95 · One continuation can contain a choice

Use the compulsory request model of [DT88](bank-games.md#dt88--two-replicas-close-under-composition).
A node requests a bit, with one or two eligible banks. The
controller chooses where to read it and then sees its reply.
All outgoing replies are possible after every history. Only
the reply is observed. The controller cannot inspect a bank's
remaining capacity. Histories at the cut differ only in earlier
usage, with the same requests and possible future data.

Give every bank capacity one. Two histories have used $C$
and $D$ respectively, with $A,B$ unused in both. The remaining
computation reads one control bit on $A$ or $B$ and returns
one more bit selected by that reply.

| Reply | Banks holding the selected bit | Safe common first choice if this reply is known in advance |
|---|---|---|
| 0 | $A,C$ | $B$ |
| 1 | $B,D$ | $A$ |

Each row in isolation permits a common plan. Each history in
isolation permits a plan for the entire table. If $C$ is gone
start on $B$, and if $D$ is gone start on $A$. Yet **no
common first choice works before the reply**. Agreement on
every fixed path omits when a choice has to be made.

### How many histories must be compared?

In this unit model a family can share the cut state precisely
when every subfamily of size at most two can. Subsequent state
is unbounded. This is a local test of one merge.

Write $F_h$ for the free banks after history $h$. A common
policy must work on the intersection $\bigcap_h F_h$. Indeed
each future reply path is possible from all histories, and
the policy makes the same bank choices along it. Conversely
a policy on the intersection works for everyone.

DT88 describes the feasible free sets by a conjunction of
positive clauses of size at most two. If the intersection
fails a clause, select one history missing each bank of
the clause. Those at most two histories already fail it.
If the continuation is impossible even with all banks free,
one history suffices. The example above shows the bound is
attained.

## DT96 · One repeat removes every fixed bound

Permit just one designated bank to serve twice. For **any**
$m\ge3$ there is one continuation and $m$ histories such that
every proper subfamily can share a state and the entire family
cannot. Every request still offers at most two choices.

For three histories, let each have used a different one of
$A,B,C$. Ask for three bits, each on its respective bank or
on a common double bank. Any two histories leave a common
unused bank. All three together leave none. The double bank
alone cannot serve all three requests.

### A general construction

For a positive clause of three bank availabilities $u,v,w$,
ask for one bit per literal, each available on that bank or
on the same double bank. This implements OR. Shorter clauses
need only a single request on their one or two banks.

A continuation can in fact recognize **any monotone Boolean
circuit** of the common free input banks, using linearly many
nodes and auxiliary banks for binary AND and OR gates. All
auxiliary banks start fresh. The following construction also
works for signed auxiliary literals.

* Guess proposed Boolean values for the circuit wires, including
  input wires. For each wire $z$ use a request on a fresh pair
  of banks. The bank left free represents the chosen truth
  value. The request has a single successor. No verification
  challenge is revealed yet.
* Require the output wire true. A true input wire requires its
  corresponding physical bank to be free. A true AND wire
  requires each child true. A true OR wire requires at least
  one child true. These implications are clauses of size at
  most three. A signed wire literal denotes the corresponding
  member of its pair.
* After the guesses, a free branch can challenge **any one**
  clause and issue its requests. The same double bank serves
  every challenge since just one is reached.

Truth of the circuit supplies the guesses. In the other direction
the policy has committed to the guessed values before seeing the
challenge. Every certified true wire really is true by induction.
This proves the assertion. Repeated literals may be simplified.
The argument for unit-capacity input banks again uses their
intersection. A policy can be chosen for the family, but receives
no indication of which history actually occurred.

Apply this construction to the OR of $m$ banks and let each
history consume exactly its own bank. This proves the claim.
The construction uses an explicit tree with a common prefix
and a choice of a single test. No repeated interrogation of
the controller is needed.

### When the extra unit can be spent anywhere

The same result holds if **any** one bank may be read twice.
All histories in the example used distinct banks once each
within a history and have the extra unit intact. There is a
subtle change. Taking the intersection and allowing one repeat
there need not describe a common policy. Different histories
may pay their repeat at different requests.

For a clause of size three use requests on $(u,v)$ and $(v,w)$.
If some bank is commonly free one can serve one request there
and the other on a distinct bank. But if none is commonly free,
two different histories might each pay for only one of the two
chosen banks. Thus this argument **alone** would fail for the
family of singleton past uses.

Instead put the physical input tests behind the guesses.
Replace each implication from a guessed input wire $z$ to
a physical free bank $u$ by a branch that first reads a fresh
dedicated bank twice, then requests one bit on $(\neg z,u)$.
This forces a common free option. Use the same forced repeat
before every other clause of size one or two. For clauses of
size three only auxiliary literals occur. Their availability
after the guesses is identical in every history, so the two
path edges above implement OR exactly. No repeat was spent
during the guesses, which use disjoint fresh pairs.
This proves the unbounded claim also for a freely placed repeat.

## DT97 · Few possible paths with a designated bank

[DT94](one-repeat.md#dt94--how-the-possible-futures-are-represented)
takes polynomial time at any fixed number $p$ of leaves, but
its exponent grows with $p$. For a designated bank $B$ of
capacity $c$ and every other bank unit, one can decide an
explicit request tree on $N$ nodes in

$$
                      O(2^{cp}\operatorname{poly}(N))
$$

time. In particular this applies to the designated repeat at
$c=2$. The controller may remember the path.

Give each request one Boolean choice variable, fixing singleton
requests by unit clauses. Whenever comparable requests can
both select the same ordinary bank, forbid that pair of
choices. This is a 2-CNF formula. Temporarily ignore the
capacity at $B$. Keep only the variables at requests offering
$B$, orienting them so true means using $B$.

Existentially eliminate the others. To eliminate $x$, resolve
every $x\lor a$ with every $\neg x\lor b$ to give $a\lor b$,
then remove the old clauses mentioning $x$. Empty remainders
are allowed. This is exact since conflicting demands on $x$
are the only obstruction to extending an assignment. Retain
only distinct clauses, of which there are quadratically many.
The projection is monotone because switching to $B$ only frees
ordinary banks. In this encoding all surviving occurrences of
kept variables are positive from the start.

Begin with no selected uses. Branch on the one or two ways
to satisfy an unmet clause by selecting a variable. Stop a
branch that exceeds $c$ selections on any root-to-leaf path.
An empty clause rejects. A surviving assignment satisfying
the projection extends to actual choices, and any feasible
solution contains one of the branches at each split.
A surviving branch selects at most $cp$ nodes, by summing
the allowances over all leaves. This proves the bound.

The key difference from the movable rule is that every use
of the special bank can be named by **one** existing Boolean
choice. Choosing to erase a charge while leaving two ordinary
options would introduce a third possibility.

## DT99 · What if the repeat can move?

Does the freely placed repeat on an explicit tree also admit
time $f(p)N^{O(1)}$ for some function $f$ of the number of
leaves alone? The marking algorithm of DT94 remains available.
The positive projection proof above only handles a designated
bank.

**Yes.** [DT99](path-budgets.md) gives a deterministic
$2^{O(p^2\log(p+1))}N^{O(1)}$ algorithm. Leaving a node
unassigned charges one unit to every path passing through it.
