# When the input can supply the randomness

Consider a register receiving letters and answering one equality
question about the most recent one. There is a difference between
an unknown input and a source of randomness. A machine run twice
on the same word with the same initial state will give exactly the
same answer. But an earlier letter drawn at random can prepare
the distribution needed at the next step.

We keep the current letter, question and time arbitrary. We average
over earlier independent uniform letters. This changes one quantifier
in [the original register problem](noisy.md#the-experiment). No tape
is available. The machine never rereads a letter, and every update
for a fixed letter is a permutation.

**ER18.** Fix an alphabet of $m\ge2$ letters and tolerance
$0<p<1/2$. Use the [rate $c$ and drift test](equality.md#the-test),
in nats. Count all states including any random initial choice.

* When the two drifts have opposite signs, $nc+O(1)$ nats suffice.
  The initial state can have entropy bounded independently of $n$.
  Its support can be large and is included in the width.
* When all optimal drifts vanish, $nc+\Theta(\log n)$ nats are
  necessary and sufficient.

[ER19](bootstrap.md) removes the random initial choice as well,
with an iterated logarithm in the upper bound for opposite drifts.

In all cases the guarantee for a readout $A_t$ (the set of letters
answered yes) is

$$
\Pr\!\left[\mathbf1_{\{q\in A_t\}}\ne\mathbf1_{\{q=x\}}\mid X_t=x\right]
\le p\qquad\text{for every }t,x,q
$$

under independent uniform input. The initial choice is independent
of the letters. There is no guarantee conditional on an adversarial
past or a stopping decision based on earlier answers.

## Why the lower bounds survive

Both the elementary $nc$ bound and [ER16](centered.md) need only
a nonnegative expected total score on uniform words. This follows
by averaging the displayed guarantee. Fix one initial state for
which the expected total score is nonnegative and apply those
bounds. The upper bound when the drifts vanish is already
[ER8](flat.md) under the stronger accuracy requirement.

## One group that needs no tape

A small example explains the construction. With three equally
likely input letters, take three slots of masses $a,b,b$. On
letter $x\in\{0,1,2\}$ rotate the slots by $x$ positions. If
the letters are independent of the incoming state, the outgoing
masses averaged over $x$ are all $(a+2b)/3$. If the current
letter is fixed to $x$, the mass $a$ is at slot $x$. Answer yes
only to the name on the slot. The same operation both reports
a noisy observation of the present and prepares equal masses
for future use. It is invertible once $x$ is supplied.

In the general construction there are many groups. The tilt within
each group sets its accuracy, and the distribution of group sizes
in probability mass controls fluctuations. The complication is
that an equal-mass group today can produce unequal masses when
we design its predecessors. We need enough *exactly equal* masses
to do this again.

## A strengthened block statement

For a block of $n$ letters in the opposite-drift case we build
a width $M$ between $R e^{nc}$ and $R e^{nc}+m$, for a fixed
large $R$, with distributions $P_t$ on the slots. The distribution
under the source law is $P_t$ at every cut. Moreover

1. $P_n$ is exactly uniform.
2. For some fixed $0<\alpha<1$ and $K<\infty$,
   $\sum_i P_0(i)^{1-\alpha}\le K$.
3. Every conditional error at time $t$ is at most
   $p-\eta/(A+t)^2$ for constants $\eta>0$ and $A\ge1$.

The second item implies bounded entropy by Jensen's inequality
applied to $\mathbb E_{P_0}P_0(i)^{-\alpha}$. The extra margin in
the third item will pay for imperfect initialization in ER19.

## Building the distributions backwards

Start with uniform $P_n$. Use these two small parameters at step
$t$, when designing $P_{t-1}$ from $P_t$:

$$
e_t=(A+t)^{-2},\qquad \tau_t=e_t^2 .
$$

Use the notation of [ER15](transport.md#quantities-used-in-the-proof).
Choose the negative drift size for the heaviest fraction $\theta$
of slots by mass and the positive drift size for the rest, with the
rounding specified below.

Some slots have been set aside in later steps of this backwards
design. Carry them back unchanged. Group the remaining slots in
decreasing order of mass, separately at each distinct mass $s$.
Use groups of $m$ equal slots and set aside the fewer than $m$
leftovers at that mass. Those leftovers will stay unchanged at all
earlier steps. Sort all slots by mass, keeping each new group
contiguous. The top fraction includes the set-aside slots in the
ranking. Give a group crossing the threshold entirely the negative
drift size. Set-aside slots use identity updates and arbitrary
readouts.

For an active group of size parameter $k$, form the two-level
vector $r$ of ER15 with tilt $\lambda+e_t$ instead of $\lambda$.
The ideal incoming masses for this group are $s r_i$.
Reserve one index among the low entries. Round each of the
other $m-1$ masses **down** to a power of $1+\tau_t$ (integer
exponents of either sign). Give the reserved entry the remainder
to make the sum exactly $ms$.

Each ratio to $s$ changes by $O(\tau_t)$, uniformly in the group.
Since both low ratios at the original tilt are strictly below one,
the reserved mass is at most $\rho s$ for a fixed $\rho<1$ if $A$
is large. Choose the same order and rounding for groups with the
same $s,k$. These are the actual probabilities $P_{t-1}$.

**Forward update.** Label the positions modulo $m$. Fix a bijection
$\pi$ from input letters to positions in each group. Shift an old
index $i$ to $i+\pi(x)$ on letter $x$. At destination $j$ answer
yes to $q$ exactly when $j-\pi(q)$ is one of the $k$ high indices.
The uniform letter averages these incoming masses to $s$ at each
slot, exactly as required. This step uses deterministic readout
and deterministic permutations. Positions can be renamed between
layers without loss.

## The estimates that make iteration possible

We give the details because a separate leftover at every mass
value could otherwise cost a substantial fraction of the machine.

### Largest slot and moments

Set $a_t=e^{(n-t)c}/M$, $Z=\ln(P_t(i)/a_t)$ under $i\sim P_t$,
$B_t=\mathbb E Z$ and $U_t=\mathbb E\cosh(\alpha Z)$. Start at
$B_n=0$, $U_n=1$. Write $F_t$ for the total mass of slots set
aside through the backwards step at $t$, including its new
leftovers, and $s_t=\max_i P_t(i)$.

Compare to the [ideal divisible split](transport.md#contraction-for-the-ideal-split)
at the original tilt. It keeps the mean unchanged. For sufficiently
small fixed $\alpha>0$ it contracts the moment to at most
$(1-\kappa\alpha)U_t+C_1\alpha$ when $|B_t|\le1$. Briefly,
the mean increment of $Z$ is negative on the upper quantile
and positive on the rest. The resulting first-order change of
the moment is a negative multiple of the covariance of that
quantile indicator with $\sinh(\alpha Z)$. The linked proof
bounds this covariance below by a positive multiple of $U_t$
minus a constant.

In the actual step, with constants independent of $R,n,t$,

$$
\begin{aligned}
|B_{t-1}-B_t| &\le C_2(e_t+F_t+s_t),\\
U_{t-1}&\le(1-\kappa\alpha+C_3 e_t)U_t+C_4 .
\end{aligned}
$$

For the first estimate, changing ratios in an active group by
$O(e_t)$ changes its mean log increment by $O(e_t)$ per unit
mass, since all ratios stay bounded above and away from zero.
Inactive slots change the comparison by a bounded amount per
unit mass and the crossing group has mass at most $m s_t$.

For the second estimate, a group with ratios $v_i$ multiplies
its positive or negative exponential contribution by

$$
e^{\mp\alpha c}\,\frac1m\sum_i v_i^{1\pm\alpha}.
$$

The small change of ratios costs $O(e_t) U_t$. For the positive
exponential an identity update can only lower the ideal factor,
by convexity. Rounding the crossing group to negative drift
also lowers the original positive factor for sufficiently small
$\alpha$, since its derivative at zero is the drift. For the
negative exponential the mass-weighted contribution of all
slots before applying any factor is at most

$$
a_t^\alpha\sum_i P_t(i)^{1-\alpha}
\le (M a_t)^\alpha .
$$

This last bound alone would grow with the remaining horizon.
We need the contribution of **only the exceptional slots**.
For the crossing group it is at most $m a_t^\alpha s_t^{1-\alpha}$.
For the set-aside slots we now bound the sum of their
$(1-\alpha)$ powers directly.

### Why the leftovers stay small

For $u=1$ or $1-\alpha$, write $D_t(u)$ for the sum of $s^u$
over distinct active mass values before setting aside new leftovers
at step $t$. The global grid and the one reserved entry give

$$
D_{t-1}(u)\le \rho^u D_t(u)+C_5 s_t^u/\tau_t.
$$

Indeed the grid powers below a fixed multiple of $s_t$ have sum
of $u$-powers at most $O(s_t^u/\tau_t)$ by geometric summation.
The reserved entry contributes at most $\rho^u s^u$ for each
old distinct value. At most one value can be split between
the two size parameters, and that one extra entry is absorbed
by the second term. Set-aside slots never return to the active list.
The total $u$-power sum of all set-aside slots at this step is at
most $m\sum_{j=t}^n D_j(u)$, since each value leaves fewer than
$m$ slots and those probabilities remain unchanged.

### Closing the induction

Take $A$ large enough that $C_3 e_t\le\kappa\alpha/2$ and the
sum of $C_2e_t$ is below $1/3$. In the moment estimate choose
$C_4$ to cover the case where the set-aside $(1-\alpha)$-power
sum is at most one. This is sufficient since $a_t\le1$. Choose
a fixed moment bound $K_0$ at least one and at least
$2C_4/(\kappa\alpha)$. Whenever $U_t\le K_0$,

$$
s_t\le(2K_0)^{1/(1+\alpha)}
          (e^{-tc}/R)^{\alpha/(1+\alpha)}.
$$

This follows from the largest slot in the positive exponential.
Starting at $D_n(u)=M^{-u}$, the grid estimate now bounds
$m\sum_{j=t}^n D_j(u)$ by a constant times

$$
M^{-u}+\sum_{j=t}^n (A+j)^4
           (e^{-jc}/R)^{u\alpha/(1+\alpha)}.
$$

This decays exponentially in $t$ and is uniformly small for
large $R$. In particular choose $R$ so that the power-sum condition
holds, $\sum C_2(F_t+s_t)<1/3$, and $F_t+s_t$ is at most any
prescribed small constant times $e_t$ at every tick. These choices
use only bounds through cut $t$ when proving the step to $t-1$.
Thus by backwards induction the moment and mean bounds remain
valid. At cut zero the negative exponential moment gives
$\sum_i P_0(i)^{1-\alpha}\le 2K_0(M/e^{nc})^\alpha$, as required.

## Accuracy for each current letter and each question

Within each size parameter distribute the groups among the $m!$
renamings by giving the next group to a renaming with least
assigned mass. The final loads differ by at most $m s_t$.
With uniform renaming and exact ratios, each group includes
the true letter with probability $u_k$ and a specified false
letter with probability $(k-u_k)/(m-1)$, at the chosen tilt.
The group loads, set-aside slots and threshold rounding therefore
perturb each error by $O(s_t+F_t)$, and the grid contributes
$O(\tau_t)$.

At the original tilt the ideal mixture gives both errors exactly
$p$. Raising the tilt by $e_t$ improves both by at least a fixed
positive multiple of $e_t$, since $du_k/d\lambda=u_k(1-u_k)>0$.
Choose $A$ and then $R$ large enough for the perturbations to
consume at most half that improvement. This proves the claimed
margin and completes ER18. $\square$

The uniform-past assumption is used precisely in the shift that
prepares the next distribution. For a fixed past the same shift
just permutes its incoming probabilities. The proof supplies no
private random tape for a machine facing adversarial inputs.
