# When should a computation revise its plan?

[Local price comparison](prices.md) · [General results](../GENERAL.md) · [Checks](check_repricing.py)

A consumer uses $d$ resources. Someone else chooses how to implement
each request. The controller can send a vector of prices to that
supplier, but can replace it only a few times. What does one more
opportunity to revise the plan buy?

## DT138 · Three timing rules

There are $d\ge 3$ ticks and $1\le k\le d$ price intervals, counting
the initial posting. Each tick has a reference charge $a\in[0,1]^d$,
with $\sum_t a_{tj}\le1$ on every bank. A supplier returns an actual
charge $b\in[0,1]^d$ satisfying the single current test
$$
                     w\cdot b\le w\cdot a.
$$
Prices must be strictly positive. Actual costs become visible after
the decision. Minimize worst-case peak cumulative charge on any bank.
Costs are additive, so released memory does not qualify. All policies
are deterministic with unrestricted working storage. Zero ticks are
legal. The bounds also apply to arbitrary lengths for the adaptive
upper bounds.

One realization uses a menu of implementations giving identical
answers to a probe. The cheapest option at today's prices is returned,
with adversarial ties, and the menu beats the reference at every price
as in [DT80](prices.md). Every permitted $(a,b)$ above is realized by
the menu $\{a,b\}$. A controller sees the reference when specified
below and never sees the hidden menu before committing. Hard plays
against a deterministic rule can be fixed as finite sequences by
running the adversary once. Even a stream of required bit copies can
use this interface.

Write $s=d/k$ and $F(d)=\ln d/\ln(2+\ln d)$. The optimal peak has
the following orders with absolute constants.

| When prices may change | Information when posting | Worst peak |
|---|---|---|
| At up to $k$ predetermined interval starts | Past only | $\Theta(s\ln d/\ln(1+s))$ |
| At up to $k$ adaptively chosen starts | Past only | $\Theta(s+\ln d)$ |
| At up to $k$ adaptively chosen starts | Past and current reference $a$ | $\Theta(s+F(d))$ |

For $k$ of order $d/\ln d$, a fixed timetable costs order
$(\ln d)^2/\ln\ln d$, while reactive posting costs order $\ln d$.
For $k=d$, even the difference between seeing $a$ just before and
just after posting is unbounded. In fact the last row is
$(1+o(1))(s+F(d))$ uniformly in $k$, by DT141 below.

These are timing restrictions on an online controller. In DT80 a
solver could inspect other probes in an arbitrary order. This result
isolates the timing question raised by [DT82](prices.md#how-much-work-must-be-committed-at-once)
under an explicit sequential interface.

### The unavoidable costs

**Few revisions.** On each tick take a cheapest bank under the
previous price, breaking ties by a fixed ordering, and use a fresh
bank as the unit reference. If prices persist, charge the cheapest
bank one. On a revision use the reference itself. Even when the
current reference is known, at least $d-k$ unchanged ticks fall in
at most $k$ intervals, each hitting one bank. A peak of one is
unavoidable separately. This gives $\Omega(s)$.

**Past only.** Pair the banks, charging one to the cheaper of
each pair and consuming the other's unit reference. Keep the
winners and repeat. Each comparison uses prices posted before its
reference is revealed. No winner has spent its reference. Starting
with $2^{\lfloor\log_2 d\rfloor}$ banks forces $\lfloor\log_2 d\rfloor$
on the last one.

**Even with preview.** Start with $h^h\le d$ banks, $h\ge2$.
In groups of $h$, charge reference $1/h$ to each member and put the
whole actual unit on a cheapest member. Regroup winners through
$h$ rounds. There are at most $d$ requests. A surviving bank pays
$h$ on reference budget one. The largest such $h$ is asymptotic to
$F(d)$, by taking logarithms. This is the online grouping argument
of [Lattanzi et al., Section 6.1](https://www.andrew.cmu.edu/user/moseleyb/papers/weights.pdf).

## DT139 · Fixed timetables and feedback from past loads

**Fixed timetable lower bound.** If $s<8$, the binary tournament
suffices. Otherwise let $t=\lfloor s/4\rfloor$. Split each fixed
interval into blocks of $t$ ticks, discarding remainders. There
are at least $d/t-k$ blocks. Within one block take $t+1$ survivors
and charge their cheapest member on every tick, using the other
$t$ members as successive unit references. Advance that winner.
Run the tournament on $(t+1)^\ell$ banks, where
$\ell=\lfloor\log_{t+1}(d/2)\rfloor$. It fits since it needs at most
$d/(2t)$ blocks. Here $\ell\ge1$ and the peak is at least $t\ell$,
of the required order. No uniform-spacing assumption was used.

**Fixed timetable upper bound.** Use intervals of length at most
$m=\lceil s\rceil$ and post $w_j=R^{L_j/m}$ for current loads $L$,
where $R=1+m/2$. On an interval the actual increment $B_j\le m$.
By convexity the increase of $\sum_j R^{L_j/m}$ is at most
$\frac12\sum_j w_j B_j$. Replace $B$ by the interval's reference
total in this upper bound. Over all intervals each bank's reference
costs at most its final price, by monotonicity. Thus the final sum
is at most $2d$, proving the bound.

**Reactive upper bound without preview.** Let $T=128s$. Each bank
starts at price one. After receiving at least $T$ cumulative load
it activates, at the end of that tick. Start its potential at $T/4$.
Thereafter multiply its potential $P$ by $1+b_j/8$ at every tick.
Maintain a price between $P/8$ and $P/2$, resetting to $P/4$ at
activation and whenever needed before a tick. Combine all changes
on a tick into one posting.

Let $N$ banks activate and $S$ be the sum of their final potentials.
Across all ticks total reference payments are at most $d+S/2$.
Actual payments are at least $NT+S-NT/4$, since active payments
cover potential increases. Thus $N\le 2d/T$ and $S\le2d$. Active
loads on one bank sum to at most $\ln(4P/T)/\ln(9/8)$ with $P$
its final potential. This bounds peak by $T+1+O(\ln d)$.
Each extra posting on an active bank requires a doubling of its
potential since its last reset, so together these resets number
at most $\sum_j 4P_j/T\le8d/T$. Including activation gives fewer
than $k$ changes, leaving room for the initial posting.

## DT140 · Using the current reference sparingly

Seeing $a$ lets prices *fall* on a newly expensive reference bank.
Updating every price every tick as in DT80 may exceed the revision
budget. We give the full counting argument because tiny fractional
requests need not be rare.

Use $T=128s$ again. A bank starts at price one. On activation after
a tick reaching load $T$, start potential $P=T/2$ with parameter
$r=2$. Fix an integer $R\ge 2$. Once the bank's potential reaches
$TR^3$ at the end of an active tick, **keep half aside permanently**
and continue with the remaining half at $r=R$. Promote only once.

At an active tick, on this bank set
$$
 x=\frac{(r-1)P}{1+4r a_j},\qquad
 P'=P\frac{1+(r-1)b_j}{1+4r a_j}.
$$
The first formula uses only the incoming reference. Maintain a price
$w_j\in[x,4x]$, resetting it to $2x$ on starting a stage or leaving
the permitted interval. As before, combine changes on the same tick.
Both coefficients in the identity
$$
 P'-P=x b_j-\frac{4rP}{1+4r a_j}a_j
                 \ \le\ w_j(b_j-a_j)
$$
have the needed signs. Summing over active banks and using the price
test bounds their increase by $\sum_{\rm inactive}(a_j-b_j)$.
Summing through time gives
$$
 S\le NT/2+d-NT,\qquad N\le 2d/T,\qquad S\le d,
$$
where $S$ includes the amounts kept aside. The inactive reference
payments sum to at most $d$.

### Counting changes

For any one stage of one bank, with start $P_0$ and end $P_1$ before
any split, write $B$ for the actual load in that stage. Concavity
and $\ln(1+u)\le u$ give
$$
 B\ln r\le \ln(P_1/P_0)+4r .
$$
Within the stage the ratio of successive targets $x$ is
$(1+(r-1)b_{\rm old})/(1+4r a_{\rm new})$. Thus total absolute
log variation is at most $(r-1)B+4r$. Each reset after the first
requires variation at least $\ln 2$.

* Low stages have $\sum P_1\le 2d$ by the reserved halves. Thus
  $\sum B\le(4d/T+8N)/\ln 2<29d/T$. Their resets after the
  first total at most $(29+16)d/(T\ln 2)<65d/T$.
* There are at most $M=2d/(TR^3)$ high stages, each starting at
  least at $TR^3/2$. Hence
  $R\sum B\le(2/R^2+8/R)d/(T\ln R)<7d/T$. Their resets after
  the first number at most $(7d/T+4RM)/\ln 2<14d/T$.

Including the at most $N+M$ first resets, the number of changes is
less than $128d/T=k$. This also covers a stage ending before its
first posting.

### Peak

The low stage ends at most at $2TR^3$, including the crossing tick.
A high stage ends at most at $d$. The resulting bound is
$$
 T+1+\frac{\ln(4R^3)+8}{\ln 2}
       +\frac{\ln d+4R}{\ln R}.
$$
For large $d$ take $R=\lceil\ln d/(\ln\ln d)^2\rceil$.
This proves DT138 including the leading constant in the preview-rich
regime. All update formulas permit rational arithmetic on rational
requests.

## DT141 · The two costs add to leading order

In the preview model the optimal peak is
$$
               (1+o(1))\left(\frac d k+F(d)\right)
$$
as $d\to\infty$, for every sequence of interval budgets. One needs
a buffer before active repricing for the upper bound. For the lower
bound the same banks must pay both costs.

### Spend revisions where the price has already been paid

Set $W=\lceil(128s)^{1/3}\rceil$, $T=s+W+1$. Start each bank at
price one. After load first reaches $T$, change its price to $W$.
Hold it there until it receives another $W^2$ actual load. Only then
start the two active stages of DT140 with its parameter $T$ replaced
by $U=W^3$ throughout those stages, including initial potential $U/2$.
Changes take effect on the next tick.

Let $N$ enter the buffer and $J$ enter the active stages. Before
activation, reference payments total at most $d+NW$, while actual
payments are at least $NT+JU$. Consequently
$$
 S\le D-JU/2,\qquad D=d-N(T-W).
$$
Repeat the change count in DT140 with $D,U,J$ in place of $d,T,N$.
It only used $S\le D$ and $J\le2D/U$. If $D=0$ there are no active
stages. Including entry into the buffer there are at most
$N+128D/U\le N+D/s\le k$ changes, strictly fewer than $k$ if $N>0$,
and zero otherwise. Initial posting fits. The peak increases through
the first two thresholds by at most $T+1+W^2+1$ before active loads.
Their contribution is still bounded by the two logarithmic terms of
DT140. The total is $s+O(s^{2/3})+(1+o(1))F(d)$.

### Load many banks first, then select among those banks

If $s/F(d)\to\infty$ the few-revisions bound already suffices.
Consider $s=O(F(d))$. For large $d$ set $\eta=1/\ln\ln d$.
For the first $\lfloor(1-\eta)d\rfloor$ ticks use reference $1/d$
on every bank. Charge one unit to a cheapest bank, breaking ties by
a fixed ordering. Even with preview, at most $k$ banks have positive
load. Each bank still has at least $\eta$ reference left.

Unless the peak already exceeds $s+F(d)$, at least
$\Omega(\eta d/(s+F(d)))$ banks have load at least $(1-2\eta)s$.
Indeed, the lighter banks together can carry at most
$k(1-2\eta)s=(1-2\eta)d$. The heavier banks must carry the difference.

Set $m=\lceil\ln d/\eta\rceil$ and
$h=\lfloor\log_m(d/(\ln d)^3)\rfloor$. Then $h\sim F(d)$ and
$m^h$ fits among the heavy banks. Run an $m$-ary tournament of
height $h$ on them, with reference $1/m$ on every group member and
one actual unit on its cheapest member. It fits in the remaining
ticks since it needs at most $m^h\le d/(\ln d)^3$. No bank uses
more than $h/m\le\eta$ additional reference. The winner pays
$(1-2\eta)s+h$ or more. The two regimes imply the uniform asymptotic
by passing to subsequences.

**Next question.** How much of the current request must the controller
see? A single bit telling it whether to revise still leaves it to
choose the next vector. Can a few bits identifying the risky banks
recover the preview bound uniformly over fractional requests?
