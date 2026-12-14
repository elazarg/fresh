# The first disagreement sets the price of two replays

[Question ER142](shared-seed.md#er142--when-can-a-program-simulate-independent-runs) · [One run](all-jumps.md) · [Checks](check_refresh.py)

## ER147 · The complete two-run curve

**The two-run question in ER142 is settled.** For four copies at width $O(n^3)$, the
supremal joint success on two runs of the same program is $7/16$.
Attaining it costs $\Theta(n^{11/3})$ states. The result holds
even when the two streams visit the copies in different orders.

Use [ER125's language](all-jumps.md). Each of $g$ copies alternates
an opener of a fixed type with a close. Report the parity test on
pending types, with permanent rejection on a violation. Start the
same reversible program afresh on two words chosen independently of
its coins. All reports on both words must be correct together with
probability at least $\alpha$ for **every pair**, including repeats.
The program does not see which run it is in.

Let $F_j(t)=\Pr[\mathrm{Bin}(j,1/2)\le t]$, zero for $t<0$.
For $g\ge1$ define
$$
 J_g(r)=F_{g-1}(r)F_{g-1}(r-1),\qquad 0\le r\le g.
$$
In particular $J_g(0)=0$ and $J_g(g)=1$. For fixed $0<\alpha\le1$
and $g\ge2$, the minimum width per run satisfies the following, with constants
depending on $g,\alpha$.

| Required joint success | Width |
|---|---|
| $J_g(r-1)<\alpha<J_g(r)$ | $\Theta(n^{r+1})$ |
| $\alpha=J_g(r)$, $1\le r<g$ | $\Theta(n^{r+2-1/(g-r+1)})$ |
| $\alpha=1$ | $\Theta(n^{g+1})$ |

Here are the interior thresholds for four copies. The independent
column allows a separate random program for each run.

| Width order | Supremum on one run | Independent pair | Replayed pair | Exponent at exact replay threshold |
|---|---:|---:|---:|---:|
| $n^2$ | $5/16$ | $25/256$ | $1/16$ | $11/4$ |
| $n^3$ | $11/16$ | $121/256$ | $7/16$ | $11/3$ |
| $n^4$ | $15/16$ | $225/256$ | $3/4$ | $9/2$ |

By the binomial recursion the exact gap in supremal probability is
$$
 F_g(r)^2-J_g(r)=
 \tfrac14\Pr[\mathrm{Bin}(g-1,1/2)=r]^2 .
$$
The adversary can force the two first predictions to have opposite
outcomes. Once the program can afford to **change its predictions
after a mistake**, that one disagreement explains the whole gap.

## ER148 · The lower bound uses opposite first arms

Use each experiment of [ER126](all-jumps.md#er126--a-prediction-determined-by-the-machine-state)
with the same slots and cut on the two runs. Choose opposite first
ordinary arms in random order, then independent uniform remaining
ordinary arms. In Conflict, each extra arm is forced from its own
word. Fixing the program and schedule, one first prediction is right
and the other wrong. The remaining prediction labels are independent
uniform strings by the bijection in ER126. Thus the probability
both words have at most $r$ mistakes is $J_g(r)$.

In Full, the chance that either word succeeds with more than $r$
mistakes is $O_g(W/m^{r+2})$, by the decoding count for each marginal.
For a target in the open interval $(J_g(r-1),J_g(r))$, use this
argument at budget $r-1$. It gives $W=\Omega(n^{r+1})$. At success
one use the same argument with budget $g-1$.

**Equality.** Take $1\le r<g$. In each test and fixed schedule,
let $D$ be the number of failed ordinary arm strings with at most
$r$ mistakes on one run. Let $E$ count successful strings with more.
The chance that the first word is one of the $D$ and the second
has at most $r$ mistakes is at least
$2^{-g}D F_{g-1}(r-1)$. Conditional on the first word the remaining
arms on the second are independent fair bits. Hence joint success
is at most
$$
          J_g(r)-2^{-g}D F_{g-1}(r-1)+2^{1-g}E .
$$
Average over programs and sum over schedules. At equality the
expected total of $D$ is at most a constant times that of $E$,
which is $O_g(Wm^{g-r-1})$ separately for every test and cut.
This is precisely the loss bound needed by
[ER127](all-jumps.md#er127--how-repeated-collisions-multiply-the-cost)
with $\eta=0$. Its collision argument involves one word at a time.
Since $J_g(r)>J_g(r-1)$ the preceding counting bound gives $W=\Omega_g(m^{r+1})$ as required
there. The resulting exponent is $r+2-1/(g-r+1)$.

## ER149 · Refresh only on a mistake

First play an abstract prediction game. Present a permutation of
$g$ coordinates with one type bit per coordinate. Each bit must be
guessed before seeing it. We use one random prediction rule on two
such lists. Their permutations and bits can be arbitrary.

Start with a vector of independent fair guesses. On a correct guess
keep the vector. On a mistake refresh the guesses for **all unseen**
coordinates independently. Index each new random vector by the
entire sequence of mistake records so far. Each record contains the
set of coordinate and bit pairs correctly guessed since the preceding
mistake, then the mistaken coordinate and its true bit. The order
within a correct set is immaterial. Equal indices access the same
random vector on replay. Once indices diverge, their descendants
use independent randomness.

A single list incurs a fair binomial number of errors. We prove
that both lists incur at most $r$ errors with probability at least
$J_g(r)$. The difficult case is when the two lists share some
randomness but later ask questions in different orders.

### Accounting for shared refreshes

Induct on $g$. For $r=0$ the bound is zero and for $r\ge g$ it
is one. For $1\le r<g$, given a first mistake at position $i$
the conditional probability of success is
$$
 u_i=F_{g-i}(r-1),\qquad u_{g+1}=1 .
$$
The last index denotes no mistake. Let $d_i=u_{i+1}-u_i\ge0$.
In particular $d_g=0$. For the first list let $A_i$ be the event
that its first $i$ bits match the initial guesses. Define $B_i$
similarly for the other list. Conditional on the initial vector
the two marginal successes are
$$
       U=u_1+\sum_{i=1}^g d_i\mathbf1_{A_i},
       \qquad V=u_1+\sum_{i=1}^g d_i\mathbf1_{B_i}.
$$

If the first refresh records differ the conditional joint success
is $UV$. If both records agree at position $i<g$, the induction
hypothesis bounds the possible loss relative to $u_i^2$ by
$$
 F_{g-i}(r-1)^2-J_{g-i}(r-1)=d_i^2 .
$$
Here the identity follows from $u_i$ being the average of
$F_{g-i-1}(r-1)$ and $F_{g-i-1}(r-2)$. A shared last mistake
causes no loss. If a shared refresh at $i$ is possible, the two
prefixes specify identical first $i$ coordinate and bit pairs as
sets and have the same last pair. Its probability is $2^{-i}$,
exactly the probability of $A_i\cap B_i$. Thus the **diagonal
terms** in $\mathbb E[UV]$ pay for every possible loss. The
off-diagonal terms are nonnegative. What remains is at least
$$
 u_1^2+2u_1(F_g(r)-u_1)=F_{g-1}(r-1)F_{g-1}(r).
$$
This proves the bound. If the first pairs agree and $g-r\ge2$,
the bound is strict by at least $d_1d_2/4$. Indeed $d_1,d_2>0$
and $A_1\cap B_2$ has probability $1/4$.

## ER150 · Implementing the rule reversibly

Apply ER149 to the first appearances in the longest valid prefix.
Append unused coordinates with arbitrary types for analysis only.
Truncating either list cannot increase its mistakes. The program
must recognize first appearances even with long gaps, repeated
openings, interleaved pending copies and malformed words.

Use the sparse counts, pending bits and permanent failure counter
of [ER128](all-jumps.md#er128--how-to-save-an-extra-case-without-keeping-the-unused-sums).
Maintain a sum modulo $h$ per ordinary coordinate, adding fresh
uniform increments on openings of its current default type. Each
exception has a positive count up to $n$ and a fixed actual type.
Retain the finite sequence of refresh records, independent of $n$
in size for fixed $g$. It determines which ordinary coordinates
were frozen at previous refreshes.

On opening against a current guess in an ordinary coordinate, require
that it is unfrozen and its sum is zero. Make it exceptional. At this
refresh, freeze each previously unfrozen ordinary coordinate with a
nonzero sum, keeping its current type. Record the newly frozen set
and the mistake as in ER149. Keep the old sums on all other ordinary
coordinates, including the frozen ones. Change only the guesses at
the still unfrozen coordinates. Repeated openings of an exception
must use its actual type. Signal permanent failure on a violated
requirement or a structural error. Use the pending bits and the
current types to report until failure.

**Inversion.** For a given letter a new exception has count one
where an old one would increment to at least two. On entry pop the
last record and restore the removed zero. All guesses then follow
from the old records. Default updates translate one sum. The refresh
records distinguish ordinary and exceptional copies. Hence these
are partial injections on well-formed records, even if an observed
sum is misleading. Complete and count failures as in ER128.

**Accuracy.** Conditional on the ideal prediction tables, the
refresh times on the valid prefix and the first actual violation
are fixed. Check the sums at these times just before the updates.
On the ideal path an ordinary copy that has opened has a nonempty
sum of independent increments. An unseen one has sum zero. Thus,
except on an event of probability at most $C_g/h$ for the pair,
all the tests of presence at these times are accurate. We can take
$C_g=2g(g+1)$. This comparison to the ideal trajectory avoids
conditioning on successful previous sum tests. On that event all
eligible paths follow the ideal predictions, including for
already pending copies. A switch of type cannot pass at the first
violation. No check is required at every repetition.

With at most $r$ exceptions allowed, the resulting width is
$O_g(n^{r+1}h^{g-r})$ for $1\le h\le n$. A sufficiently large
constant $h$ proves the upper bound strictly below $J_g(r)$.
For $r=g$ use the exact monitor.

### Paying for the errors at equality

For $g-r=1$ the equality upper bound already follows from [ER141](shared-seed.md).
Otherwise let $k=g-r\ge2$, $h=\lceil n^{1/(k+1)}\rceil$.
Allow one further exception as in ER128 only at a marked tick
and only when every remaining ordinary sum is zero **and no
ordinary type was frozen**. Drop these known zeros. Record the
mistake and refresh the remaining defaults one last time. Require
them thereafter, with no new exceptions. Count this last exception
only on marks. Choose $b=\lceil K_g n/h\rceil$ uniform marked ticks
without replacement, independently of the predictions and sums.
Inversion is as before since a sampled count can stay unchanged
only when no new sampled entry is allowed. The width is
$O_g(n^{r+1}(h^k+b))$.

If the two first appearances are the same coordinate and type,
the strict gain in ER149 already covers the sum errors for large
$n$. If one list is empty, the other succeeds with probability
at least $F_g(r)>J_g(r)$ before sum errors. If both lists have
length at most $r$, both always fit. In the remaining cases name
a list of length at least $r+1$ first. The first pairs differ.

With probability bounded below by a positive constant depending
only on $g$, the first list makes mistakes on exactly its first
$r+1$ appearances and the other makes at most $r$ mistakes. To
see this, prescribe the initial vector to miss the first pair of
the first list and match the first pair of the other. This is
consistent even for opposite bits on the same coordinate. Make the
other initial guesses match the second list wherever possible.
That list can make at most one initial mistake before a refresh.
Any such refresh has a different record from the first list's
immediate mistake, since at least one correct pair preceded it.
In the two separate subtrees prescribe the remaining guesses to
give the stated outcomes. There are only finitely many fair bets
to prescribe.

On this additional event the first list needs a mark at just one
fixed time. The zero and freezing conditions hold automatically,
since all earlier first appearances were mistakes. This gains at
least $c_g b/n$ in joint success before subtracting $C_g/h$, on
an event disjoint from the ordinary baseline. Take $K_g>C_g/c_g$.
This completes the equality upper bound.

[Checks](check_refresh.py) · [Research frontiers](../FRONTIERS.md)
