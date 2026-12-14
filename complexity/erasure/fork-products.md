# A regular task whose memory exponent depends on the permitted error

[Six-state example](forks.md) · [Finite checks](check_forks.py) · [Model](random-classes.md)

For a single fixed language, consider the minimum number of reversible
states required to give correct answers throughout one run. The error
tolerance is a constant independent of the horizon. Can changing it
affect the leading number of bits?

**Yes.** For two copies of the six-state example the cost is
$3\log_2 n+O(1)$ at error $1/5$, and $2\log_2 n+O(1)$ at error
$1/3$. Every prefix must receive the correct answer on the same
success event. The program may use random choices independent of
the input. Memory includes all mutable state.

## ER119 · A binomial law for a family of regular languages

Take $g\ge1$ independent copies of the [six-state automaton](forks.md).
The alphabet includes a blank, the three letters $d_i,e_i,a_i$
for each copy (acting only on it), and a global failure letter.
Any violation or the global failure letter sends the system to a
single permanent rejecting sink. Otherwise report yes iff the number
of copies waiting to close an $e_i$ is even. All strings are legal
inputs, including those with violations.

There are $5^g+1$ minimal states. Every combination of live states is
reachable by addressing copies separately. Every live combination
can reach acceptance by closing its pending pairs, so distinguishable
sets of valid continuations distinguish residuals. The next legal
letters in a differing coordinate determine its state except for
D versus E, distinguished after a close by their next legal opener.
Each copy can enter its chosen arm once, with a weight-one edge in
the [exact graph](regular-classes.md). Failure adds one further
charge. The exact degree is $g+1$.

The **delay height is always one**. A common word merging two runs
alive must merge each coordinate alive. In every coordinate the
intermediate pending answers agree by ER117, so all reports agree.
Only entering the sink can give a delay. The individual-error
sketch of ER117 works on each coordinate, tracking validity and
pending type separately, with one extra random sum for global
failure. Thus every task here passes both collision tests.

Let $X$ have the binomial distribution with $g$ trials and success
probability $1/2$, and write $F_r=\Pr[X\le r]$, with $F_{-1}=0$.
For fixed $g$ and $0<\epsilon<1/2$, if
$$
                    F_{r-1}<1-\epsilon<F_r,
$$
then the minimum simultaneous width satisfies
$$
                  W_\epsilon(n)=\Theta_{g,\epsilon}((n+1)^{r+1}).
$$
Equivalently the leading coefficient in bits is one plus a binomial
quantile. At the top endpoint $1-\epsilon=1$ use exact computation.
The strict upper inequality matters at the other endpoints.

| Copies | Exact degree | Delay height | Degree at error $1/5$ | Degree at error $1/3$ |
|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 2 | 2 |
| 2 | 3 | 1 | 3 | 2 |
| 3 | 4 | 1 | 3 | 3 |
| 4 | 5 | 1 | 4 | 3 |

### Upper bound by choosing a default independently in each copy

A fixed word has a longest valid prefix. Within it each active copy
uses just one type of opener. Guess that type by an independent
fair coin per copy, extending inactive copies by arbitrary types
for this calculation. With probability at least $F_r$, at most
$r$ active copies depart from their default.

Store the pending parity of each copy, toggling it on any local
letter. In addition count the occurrences of the **nondefault**
opener of each copy. The count vector has nonnegative entries at
most $n$ with at most $r$ positive coordinates. There are
$\sum_{j=0}^r {g\choose j} n^j$ such vectors. For each letter the
increment where it fits is a partial injection, which can be
completed to a permutation. Outside the promised number of active
exceptions this program can behave arbitrarily. On the good choices
of defaults the pending type throughout the valid prefix is known
exactly, since a positive count identifies the other opener.

Independently, keep a single counter modulo $n+1$ that certifies
permanent failure. Increment it on a global failure, on wrong
opening/closing parity, or if both opener types in some coordinate
have nonzero field sums after the update. These sums add fresh
uniform increments on occurrences of their own letter. There is
no false alarm. At the first violation, only a type conflict can
be missed, with probability at most $2/p$ over a prime field of
size $p$. That one tick is fixed independently of the coins.
The counter never wraps. Reverse its increment using the sums
and the parity (recover the previous parity from the letter),
then undo the other updates. While the counter is positive always
reject, so the sparse count vector need only be faithful on the
valid prefix. Choose $p$ with $2/p<F_r-(1-\epsilon)$.
All other registers cost a constant depending on $g,\epsilon$.

### Lower bound by counting how often arrival creates a new state

Let $m=\lfloor n/(2g+1)\rfloor$. Use $g$ consecutive phases, one
for each copy. In each phase choose uniformly one of $m$ possible
launch times and one of the two arms. As in ER117, use blank pairs
until launch, then repeat the chosen pair through the phase end.
At the end all coordinates are closed and the answer is yes. Append
$m$ ticks consisting of blanks followed by one or more global failure
letters, with a uniform choice of switch time. All choices are
independent. There are $(2m)^g m$ words.

Fix the entire program. Consider only prefixes with every answer so
far correct. At one phase, for a given arm, take the sets of phase-end
states realized by such prefixes for each launch time. Call a path
**fresh** if its end state did not occur at any earlier launch time
on that arm. Two facts hold, even if many different histories enter
this phase.

1. For any fixed incoming history and launch time, at most one arm
   can give a correct nonfresh extension. Otherwise earlier launches
   on both arms would reach the same prelaunch state by inversion of
   the remaining pairs. Inverting their preceding common close forces
   contradictory pending reports. The earlier launches may come
   from different histories. Other coordinates are closed or untouched.
2. Given the phase-end state of a correct prefix, the arm is determined
   by undoing the last close. For a fresh extension the launch time
   must be the earliest one for that arm and state. Hence the incoming
   state is also determined. For a nonfresh extension at most $m$
   choices remain.

For the first fact the earlier launches are strictly earlier, so the
preceding close always exists when needed. For the second, the decoder
can use the whole deterministic program and enumerate prefixes.

It follows that the fraction correct through the phases with fewer
than $r$ fresh steps is at most $F_{r-1}$. To see this on a full
probability tree, charge one at every failed extension and on all
steps after failure. Conditional on the past, the chance of a unit
charge (fresh or failed) is at least half. The total stochastically
dominates $X$, by coupling with independent uniform numbers at each
step. On correct paths the charges are precisely the fresh steps.

For a good word the final state determines the failure time by
undoing a common suffix. Given this state and the pattern of $j$
fresh phases, decode backwards. There are at most $m^{g-j}$ words
by the second fact. Thus any width $W$ program, also after averaging
over its randomness, satisfies
$$
  1-\epsilon \le F_{r-1}
    +\frac{W}{(2m)^g m}\sum_{j=r}^g {g\choose j}m^{g-j}
    \le F_{r-1}+\frac{W}{m^{r+1}}.
$$
The left inequality uses the worst-input guarantee on the chosen
uniform test distribution. This proves the lower bound.

## ER120 · A resource curve for amplification

For each $r$ from zero through $g$, the supremum of asymptotic
worst-input simultaneous success attainable at width $O(n^{r+1})$
is **exactly $F_r$**. The upper bound on success follows by using
$r+1$ in the counting argument, or directly for $r=g$. Every
smaller positive success is attained by the construction. The
supremum permits the constant multiplying the width to depend on
the target success.

For any two fixed success probabilities strictly between one half
and one, the required leading coefficients can differ by arbitrarily
many units as the task varies. Choose an increasing sequence of
$g$. By the central limit theorem the binomial quantiles at
probabilities $\alpha<\beta$ differ by
$$
 \tfrac12\left(\Phi^{-1}(\beta)-\Phi^{-1}(\alpha)\right)\sqrt g
       +o(\sqrt g).
$$
Here $\Phi$ is the standard normal distribution function. A tie at
a binomial endpoint costs at most one extra degree by the two
bounds. These are fixed-language asymptotics in $n$ first, then
a comparison between languages as $g$ grows. The proof does not
bound constants uniformly in $g$.

In particular there is no coefficient of $\log n$ determined solely
by the language that works at all fixed simultaneous errors below
one half. The three broad space classes in [ER105](random-classes.md)
are unaffected. Repeating a monitor and taking a majority is still
possible, but its multiplicative space cost can matter at this scale.

## At a jump of the success curve

At $1-\epsilon=F_r<1$, can one attain that success with
$O(n^{r+1})$ states? The construction has a small chance of missing
an invalid word, which cannot simply be absorbed at equality.
[ER121–123](fractional.md) settle the first case. Two copies at
error exactly $1/4$ require $\Theta(n^{5/2})$ states. [ER124](top-jump.md) extends
this to success $1-2^{-g}$ for every $g\ge2$, with width
$\Theta_g(n^{g+1/2})$. [ER125–128](all-jumps.md) settle
every remaining interior endpoint. Put $k=g-r$. At $F_r$ with
$1\le r<g$, the coefficient is $r+1+k/(k+1)$.

[Checks and quantile calculator](check_forks.py) · [General results](../GENERAL.md)
