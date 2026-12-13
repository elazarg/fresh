# The exact price of one retrospective question

Take the [equality register with a free random program](equality.md).
At shutdown also require an exact report of how many times the
machine's sheet had the larger of the two optimal sizes. This
counts the answers the chosen machine itself would have given,
including any corrections. There is no additional observation
or intermediate measurement. Even on a run where an equality
answer is wrong, the retrospective report must be correct.

**ER27.** For opposing drifts the minimum memory in bits is

$$
\boxed{\frac{nc}{\ln2}+\frac12\log_2 n+O(1).}
$$

The [lower bound](hidden.md) holds even if the report can use
all the initial randomness. We prove the upper bound with the
same pointwise accuracy guarantee as ER15. The input can be
any fixed word. Random choices are supplied by the program.
This result does not assume a solution of ER14 for a charged seed.

## Why the obvious counter is too expensive

The count takes values from zero through $n$. Storing it next to
every state costs a full logarithm. The natural fluctuations are
of order $\sqrt n$, but we cannot discard a run just because it
went further. Instead we use two facts.

* Near the beginning, almost all probability is in relatively
  few base slots. We can afford a wider counter there.
* When a path leaves the allocated range, preserve its full
  distinguishing information in a separate state. From there the
  machine can always use empty sheets. Its count stops changing.
  It still owes the reader a probability guarantee on each fixed
  request, which we restore with a single randomly placed exact
  answer.

## Two estimates from the base register

Run [ER15](transport.md) for $n$ ticks with nominal core width
$M=O(e^{nc})$. Include its original exact correction. Write $S_t$
for the core slot, $P_t$ for its distribution, and $K_t$ for the
count through tick $t$ in this base machine. With $r=n-t$ and
$a_t=e^{rc}/M$, the moment bound of ER15 gives

$$
\mathbb E\left(\frac{a_t}{P_t(S_t)}\right)^\alpha\le C,
\qquad 0<\alpha<1 .
$$

Moreover [ER26](hidden.md#matching-upper-bound-on-count-uncertainty)
gives $\mathbb E|K_n-an|\le C\sqrt n$ for the optimal larger-size
fraction $a$. That proof uses uniform letters. Both bounds actually
hold **for every fixed word** in this construction. The random
renaming at each step makes the index of the current letter uniform
independently of earlier program choices. Use a fixed pairing rule
depending only on that index and the group. Consequently the joint
law of the core slot path is the same on every word. The sheet size
is determined by the group, except at the independent original
correction time where it is one. Thus the joint law of the counts
also agrees. In particular, on each fixed word,

$$
\mathbb E|K_t-at|\le C\sqrt n+r.
$$

## How many paths need separate treatment?

Choose $0<\gamma<\beta<c$ and a sufficiently large constant $B$.
At cut $t$ keep the base slot and counter active only in the ranges

$$
P_t(S_t)\ge a_t B^{-1} e^{-(c-\beta)r},
\qquad |K_t-at|\le B\sqrt n\,e^{\gamma r}.
$$

There are at most $BM e^{-\beta r}$ eligible core slots and
at most $1+2B\sqrt n\,e^{\gamma r}$ eligible counter values.
Include the constant-size auxiliary register from ER15 as well.
Thus the active width budget $W_t$ is at most

$$
C_B M\sqrt n\, e^{-(\beta-\gamma)r},
\qquad
\sum_{t=0}^n W_t=O(M\sqrt n).
$$

By the two estimates and Markov's inequality, the probability
of violating either condition in the original process at $t$ is
at most

$$
q_t=C B^{-\alpha}e^{-\alpha(c-\beta)r}
       + C B^{-1}(1+r)e^{-\gamma r}.
$$

These are bounds for each fixed word, uniform over words.
The probability of a first exit by tick $t$ is therefore at most
$u_t=\sum_{s=0}^t q_s$. Crucially

$$
\sum_{t=1}^n u_t\le \sum_{s=0}^n(n-s+1) q_s\le p
$$

by choosing $B$ large independently of $n$. Both series with
the extra linear factor converge geometrically.

## Making every transition reversible

While active, update the base machine and add the indicator of
the new base sheet size to the counter. This is injective for a
fixed input letter and program. The new base state reveals the
increment, and the old base state is recovered by inversion.

On first exit use a fresh group of at most $W_{t-1}$ slots.
Store the **old** active state, including the old counter, in
that group and use the empty sheet at this tick and thereafter.
Each group carries forward by the identity. The count on this
path stays at its old value. Different exit times and active
states have disjoint destinations. If the initial slot already
lies outside the range, use one separate empty-sheet state with
count zero. For a fixed program there is just one initial state.
The total width including all exits remains $O(M\sqrt n)$.
All injections on reachable states can be extended to permutations
after padding. So far the error at a fixed request at tick $t$ is
at most $p+u_t$.

## Paying for the errors without losing the count

Independently choose one extra tick with probabilities $u_t/p$,
or none with the remaining probability. At that tick continue
the unmodified simulation, including its exit rule, but actually
return the singleton containing the current letter. A constant-size
extra register records that letter and whether the simulated
sheet would have contributed to the count. It is blank before
this tick, so the extra write preserves injectivity. Carry it
unchanged thereafter, including on exits. The larger optimal size
is at least two. Subtract the stored indicator at shutdown to
report the exact count of the sheets actually used.

The error on every fixed request is at most
$(1-u_t/p)(p+u_t)\le p$. This gives the required width and
completes the proof. $\square$

## When the earlier input supplies randomness

Under the [uniform-past assumption](source.md), the same formula
holds with a charged initial draw of bounded entropy and no tape.
For a deterministic start we obtain the same leading coefficient
of $\log n$, with remainder $O(1+\log^* n)$ instead of $O(1)$.
In both cases the shutdown report must be exact on every word.

Here are the changes for the initial-draw version. In ER18 replace
the tilt increment by

$$
e_t=(A+t)^{-2}+(A+n-t)^{-2},\qquad \tau_t=e_t^2 .
$$

All its estimates still apply. The sum of increments is $O(1/A)$,
the maximum is at most $2/A^2$, and $1/\tau_t\le(A+t)^4$ in the
grid bound. The error margin is thus at least $\eta e_t$ for a
fixed $\eta>0$. The unmodified block has width $O(e^{nc})$ and
the moment estimate used above. By ER26 and the same remaining-time
argument, the absolute-deviation estimate holds under uniform input.

Apply the ranges and exit construction above, folding any ineligible
initial mass into one empty-sheet initial state when choosing the law.
No transitions precede that choice. At any request, conditioning on
the current letter can multiply the probability of an exit by at
most $m$. Thus we need only ensure $m u_t\le\eta e_t/2$. Increasing
$B$ suffices uniformly, since the bounds on $u_t$ decay exponentially
in $r$ up to a linear factor, and $e_t\ge(A+r)^{-2}$. This pays for
exits without an extra random correction. The initial power sum in
ER18 cannot increase under merging, so the initial entropy remains
bounded. The count is stored explicitly even in the exit groups.

For a deterministic start use [ER19](bootstrap.md) on the first
$s=\lceil D_0\ln n\rceil$ letters, tracking their count in an
additional $s+1$ slots during the prefix. Use the prefix state
without that counter to initialize the remaining block by ER19's
interval sampling. Retain the prefix state. Put the prefix count
directly into the new counter as an initial offset. This initialization
is injective on pairs of prefix states and counts.

In the new block of length $l=n-s$ allow a total-count interval
$[at-B\sqrt l\,e^{\gamma r}, at+B\sqrt l\,e^{\gamma r}+s]$
at local time $t$ with $r=l-t$. This increases the number of
eligible counter values by only a constant factor since $s=O(\sqrt l)$.
The count on the separate initial exit state may likewise have
any of $s+1$ offsets. An exit for any offset can happen only if
the unshifted simulation would have exited by then. Before exit
the answers are the same. Thus the error is bounded by the error
of the untruncated simulation plus the probability of an unshifted
exit. Both terms depend on the sampled slot and later letters
alone. Use an empty sheet forever for a folded initial state.
A sufficiently large $D_0$ makes the initialization distance
smaller than one quarter of the least margin, covering both terms
even with the offset correlated with the sampled slot.

The earlier counter need no longer be stored separately. Thus
the suffix cost including the retained prefix state is at most
$sc+O(1+\log^*s)+lc+\tfrac12\ln l+O(1)$ nats. The prefix alone
with its counter also fits in this budget for large $n$. This proves
the stated remainder. The lower bound is again ER26.

## How much precision is worth paying for

Suppose the terminal observer need only recover a list of at most
$h$ consecutive integers containing the count, with
$1\le h\le n+1$. ER26 gives an excess lower bound of
$\max(0,\tfrac12\ln n-\ln h)-O(1)$ nats. The proof above stores
the exact counter during the run. Merely rounding its final value
does not give the corresponding space saving. Whether the same
precision law can be attained online is open.
