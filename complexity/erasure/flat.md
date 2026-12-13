# What if an answer always costs the same?

**ER8.** Fix any finite question table and any $0<\epsilon<1$ in the
[register experiment](noisy.md#the-experiment). Require reversible
updates for each input letter. With $C$ the minimum feasible channel
capacity in ER4, the minimum peak memory, including the initial
private seed, satisfies

$$
nC\ \le\ \log_2 M_n\ \le\ nC+O(\log n).
$$

The lower bound is ER4. For the last bit at error below one half
the order of the remainder is [necessary](last-bit.md). The upper
bound here covers *all* fixed tables. We allow arbitrary transition
tables depending on the horizon. The constants in this proof can be
large. We make no computational efficiency claim.

## What was missing

[ER10](feedback.md) keeps the accumulated information near its target
by slightly favoring cheap answers after a run of expensive ones.
But a letter can have no cheap answers under the chosen channel.
Worse, a long sequence of such letters can fill the rest of the
stream, denying the machine the opportunity to correct an earlier
fluctuation.

Here is the way out. For that letter, occasionally use an answer
sheet the channel never produced. Some of these sheets already have
space reserved for them because other letters use them. Reaching
such a sheet is very cheap. Others need new space. A short cycle
ensures the cheap events arrive often enough. A counter of these
events lets the construction increase their frequency as the
deadline approaches. Once enough space has been saved we can stop
the feedback altogether.

The details below give two separate guarantees. A time interval
in which very little space was saved is unlikely to contain many
skipped feedback steps. If we did save space, it covers the
remaining uncertainty even when we stop correcting.

## Which rows need help?

Use an optimal channel $P$, a capacity-achieving output law $R$,
and logs in bits except where $\ln$ is written. As in ER4,
$D_x=D(P_x\Vert R)\le C$, so every row is supported on the support
of $R$. For $C=0$ all rows coincide. A single random sheet stored
unchanged forever suffices. Henceforth $C>0$.

We may append an auxiliary bit to each sheet, ignored at readout.
Use a fair bit in $R$. In each row with $D_x<C$ use an independent
slightly biased bit, with bias small enough that the new divergence
is still below $C$. In the other rows use a fair bit. Retain the
notation $P,R,D_x$ for these augmented laws. We need only the
divergence bounds, not optimality of the augmented laws.

Call a row *flat* if $\log(P_x(a)/R(a))$ is constant on its support
$S_x$. All other rows are called variable. Every flat row now has
$D_x=C$ and

$$
P_x=R(\cdot\mid S_x),\qquad R(S_x)=2^{-C}<1.
$$

In particular $F_x=\operatorname{supp}R\setminus S_x$ is nonempty.
If there are no flat rows, the proof of ER10 applies directly.

## The random experiment

First target error $\epsilon+O(m^{-2})$ over $m$ ticks. All
parameters other than $m$ and the quantities defined from it are
constants depending on the table and tolerance. Set
$h=\lceil H\ln m\rceil$ and, after $t$ ticks, let

$$
r=m-t+h,\qquad y=h+N,\qquad q=y/r,
$$

where $N$ counts the events defined below. Work in the first phase
while $q<\delta$ for a small constant $\delta$. The ratio cannot
decrease. After the first cut with $q\ge\delta$, switch permanently
to ordinary independent draws from $P$ and freeze $y$. This cut is
denoted by $t_*$, with remaining parameter $r_*$. It exists since
$r=h$ at the end. All asymptotic arguments concern large $m$.

**Variable rows before the switch.** Use exactly the feedback
rule of ER10. Start $z=0$. With $u=\log(P_x/R)-D_x$ and
$V_x=\mathbb E_{P_x}u^2$, sample a sheet with law

$$
G(a)=P_x(a)(1-z u(a)/(rV_x)),\qquad z'=z+[u(a)].
$$

Brackets round upward to a multiple of $m^{-4}$. Stop in failure
if $|z|>\gamma r$, for $\gamma$ small enough to keep all multipliers
between $1/2$ and $3/2$. Check this bound at every cut through
$t_*$. At a flat step or after the switch $z$ stays fixed.

**Flat rows before the switch.** For each such $x$ fix a strictly
positive feasible law $T_x$, for instance the truthful sheet mixed
with a small amount of uniform noise. Put $c_x=T_x(S_x^c)>0$.
Choose exponents $0<d<1<b$ as specified below. Aim for the mixture

$$
(1-q^d)P_x+q^d T_x.
$$

With probability $p=c_x q^d$ declare an event and increase $y$ by
one. Otherwise sample the mixture conditional on $S_x$. An event
always produces a sheet outside $S_x$.

The events share one private phase, initially uniform modulo a
fixed integer $L$. Advance the phase by one at each event. Choose
$L$ large enough that
$T_x(F_x)/c_x\ge 1/L$ for every flat row. When the old phase is
zero use $T_x$ conditioned on $F_x$. In other phases use the
same residual distribution obtained by subtracting $1/L$ times
that special law from $T_x(\cdot\mid S_x^c)$ and normalizing.
Take $L\ge 2$. Nonnegativity follows from the choice of $L$.

For any fixed word, event decisions depend only on time, letter
and count. They are independent of the initial phase and the
variable-row draws. Conditional on the event history up to the
previous tick the phase is still uniform. Averaging the current
decision and phase gives exactly the feasible mixture. Moreover,
in every $L$ consecutive events at least one sheet is in $F_x$,
even if the input letter changes at each tick.

We analyze the ideal experiment first, allowing event decisions
to continue independently if the feedback has already failed.

## Why feedback can skip these steps

With probability $1-O(m^{-7})$, the pre-switch flat steps satisfy

$$
\sum p\le K_1(N+h),\qquad \sum 1/r\le K_2,
\tag{1}
$$

where both sums are over those steps only. Here and below $N$ in
a bound for the whole first phase means the final event count.
The same first bound holds with the running count at all prefixes.

For a Bernoulli event indicator $I$ of predictable probability $p$
and any predictable $0\le v\le 1$, conditional expectation gives

$$
\mathbb E[\exp(vp/2-vI)\mid\text{past}]\le1
$$

since $1-e^{-v}\ge v/2$. Multiply these factors, taking $v=0$ at
all other steps. Markov's inequality and a union bound over prefixes
give $\sum vp\le2\sum vI+2h$ except with probability at most
$m e^{-h}$. Use $v=1$ first. Next use $v=c_{\min}h/(rp)$, with
$c_{\min}=\min c_x$ over flat rows. This is at most one since
$r,y\ge h$. The event contributions satisfy

$$
\sum\frac{I}{rp}
\le\frac{1}{c_{\min} r_*^{1-d}}
\sum_{j=h}^{h+N-1}j^{-d}=O(1).
$$

Indeed $h+N\le\delta(r_*+1)+1$ by the last pre-switch step.
This proves (1) for sufficiently large $H$.

Now condition on any event history satisfying (1). The positions
at which feedback is skipped are fixed. Write $w$ for the sum of
$\log(G(a)/P_x(a))$ over variable feedback steps. The potential
calculation of [ER10](feedback.md#controlling-the-rare-paths)
still yields, with conditional failure probability $O(m^{-7})$,

$$
|z|\le\gamma r,\qquad w\le B\ln m
\quad\text{throughout the first phase}.
\tag{2}
$$

Here is the modification. In $\eta z^2/r+\beta(\ln 2)w$ multiply
$\eta$ by $(r-1)/r$ on each skipped step. The potential then stays
unchanged there. By (1) the coefficient stays between two fixed
positive constants. Start it sufficiently small and use either
$\beta=0$ or a positive $\beta$ at most one quarter of the minimum
coefficient times the minimum variable-row variance. The quadratic
estimate in ER10 holds uniformly across this range. More explicitly
its quadratic coefficient after factoring out $z^2/r^2$ is at most
$-\eta+\beta/V_x+K(4\eta+\beta/V_x)^2$, which is nonpositive
for those choices. The exact log increment of $w$ used here only
removes a rounding term. Freeze at first exit as there, and take
$H,B$ sufficiently large. With no variable rows (2) holds trivially.

As in ER10, the mean of $z$ conditional on this event history is
$O(m^{-3})$ up to the switch. Each variable step contracts the
mean by $1-1/r$ up to rounding and the negligible stopped paths,
and skipped steps preserve it. Therefore each fixed variable-row
request has error at most $\epsilon+O(m^{-3})$ after averaging.
For flat requests we use the unconditional mixture argument above,
without conditioning the current event on (1). Exceptional paths
can change any of these error probabilities by only $O(m^{-7})$.

## Counting the slots

The following accounting is in bits. It will also specify an
injective realization. Let $U$ be the uniform sheet law. Reserve
a fraction of slots for every sheet at the destination with new
count $y'$ according to

$$
R'=(1-\eta')R+\eta' U,\qquad
\eta'=\min(\delta,y'/r)^b .
$$

Here $r$ is the public value *before* the step. A lower bound
valid for either possible destination count is the subprobability

$$
J=(1-\min(\delta,(y+1)/r)^b)R+\min(\delta,y/r)^b U .
$$

For each realized sheet charge $\log(G(a)/J(a))$, where $G$ is
the actual distribution in the current state, including the
current phase but averaging the current event decision. After
the switch $G=P_x$. Let $A_t$ denote cumulative charges.

**Cost of reserving slots.** Relative to $R$ the overhead for
sheets in its support is at most a constant times
$\min(\delta,(y+1)/r)^b$ per step. Through any time $t$ these
overheads sum to at most $K_3(h+N_t)$, using the running count
$N_t$. Indeed $y$ is nondecreasing and

$$
\sum_{r\ge1}\min(1,(y_t+1)/r)^b=O(y_t+1)
$$

by $b>1$. The bound is uniform for $\delta<1/2$.

**Cost of the flat steps.** Outside events the sheet has probability
$(1-q^d)P_x(a)+q^d T_x(a)$ on $S_x$. Its log charge is at most
$C+O(q^d)$ plus the reservation overhead. By (1) the sum of
these extra terms is $O(h+N_t)$ at every prefix.

On an event the probability of any specific sheet is at most
$q^d$. Put $l=\log(1/q)$ just before that event. For a sheet
from $F_x$ the charge is at most $-d l+O(1)$, since $J$ has
positive mass there bounded below independently of $m$. For any
other event sheet it is at most $(b-d)l+O(1)$ by the uniform
component. The sequence of $l$ at events is nonincreasing.
Among the first $k$ events at least $k/L-1$ are special. Thus by
summation by parts the special events have total weight at least
$1/L$ times the total weight minus the first weight, at most
$\log(m+h)$. Choose $d<1<b$ so close to one that
$\xi=b/L-(b-d)>0$. The total event charge up to any time is
bounded above by

$$
-\xi N_t\log(1/\delta)+O(N_t+\log m).
$$

All constants in these cost estimates can be chosen independently
of small $\delta$. First fix $L,d,b$. Then choose $\delta$ so
small that the negative term pays all the linear overheads above
and leaves at least one bit saved per event.

**Total.** During feedback the variable-row charges above $C$,
apart from reservations, sum to at most $z+w$ because $D_x\le C$
and we rounded $z$ upward. Combining the estimates, at all cuts
through the switch we have

$$
A_t\le t C+z+O(\log m)-N_t.
$$

Take $\gamma<\min(C,\delta/4)$ in (2). The right side is at most
$mC+O(\log m)$ at all such cuts. At the switch $h+N\ge\delta r_*$,
so $z-N\le h-3\delta r_*/4$. The remaining independent draws
contribute above $C$, apart from reservations already budgeted,
at most the sum of bounded centered increments $\log(P_x/R)-D_x$.
Conditional on the switch history the probability that any such
partial sum exceeds $\delta r_*/2$ is at most
$m\exp(-c\delta^2 r_*)$ by the bounded-sum estimate in ER4.
Since $r_*\ge h$, increasing $H$ makes this $O(m^{-7})$.
Thus, except with probability $O(m^{-7})$ for each fixed word,

$$
\max_t A_t\le mC+O(\log m).
\tag{3}
$$

## Turning the experiment into reversible updates

Keep the phase, $y$, $z$ and a coordinate $s$ initially zero.
Increase $s$ by the charge rounded up to the $m^{-4}$ grid.
All these coordinates have polynomially many possible values.
Indeed positive probabilities in the fixed laws are constants,
the feedback multipliers are bounded, and the varying powers of
$q$ are at worst inverse polynomial. Thus each charge is
$O(\log m)$ in absolute value. Cap $s$ at the upper bound in
(3) plus one, declaring failure on overflow.

At a kept layer use the real target size

$$
W=m^{12}2^{s+t/m}.
$$

If $W<m^4$, declare failure as well. The probability of ever doing
so is at most $m^{-7}$. For each fixed initial phase and input,
the product of the conditional laws $G$ along a path is at most
$2^s$ times the product of its $J$ factors. The latter products
sum to at most one at each time, even for history-dependent $J$,
by the subprobability property. Sum first over paths with
$2^s<m^{-8}$ and then over the times.

Use $\lceil W\rceil$ slots, with at least
$\lfloor R'(a)\lceil W\rceil\rfloor$ per sheet at the destination.
Use [ER4's random rotations](noisy.md#layers-and-routing) to split
source slots according to $G$. For a kept destination,

$$
R'(a)W'\ge 2^{1/m}G(a)W.
$$

We may and do take $b<2$. Every $R'(a)$ is at least a constant
times $m^{-b}$, so $R'(a)W'$ is at least of order $m^{4-b}$.
The relative slack covers all integer roundings for large $m$.

To check injectivity, fix the input and the destination slot.
Its label reveals the sheet. An event occurred exactly if the
row is flat and the sheet is outside $S_x$, since after the switch
the base law never leaves $S_x$. Undo the count and phase increment.
The recovered old count determines whether feedback was on.
Subtract the known increment of $z$ if appropriate, then compute
$G,J$ and undo the increment of $s$. Only one source layer could
have used this group. Pack its assigned slots injectively. As in
[ER5](last-bit.md), carry exits in fresh failure slots and preserve
old failures separately. This costs at most a polynomial factor
in width. In particular rare failures still obey reversibility.

Finally sample $O(m^5)$ full tables, including initial phases, and
fix a list that raises no fixed request's error by more than
$m^{-2}$, using the [ER4 sampling argument](noisy.md#from-random-tables-to-a-short-private-seed).
Store the random index. The [one exact tick](feedback.md#removing-the-error-slack)
trick with $m=n-1$ brings the error back to $\epsilon$. Every
additional factor in width is polynomial, giving the claimed
$nC+O(\log n)$ bits. $\square$

## Next question

When $C>0$, is a logarithmic correction always necessary?
[ER11](volume.md) proves it for a class of multiple-question
registers, including equality on six letters. It leaves open
the case of competing score distributions during inversion.
