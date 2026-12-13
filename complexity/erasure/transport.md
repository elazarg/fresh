# Fitting the backwards paths into one register

**ER15.** In the [free-tape equality experiment](equality.md),
suppose the two optimal sheet sizes have opposite drifts.
Then $O(e^{nc})$ states suffice over $n$ ticks. The bound holds
simultaneously for every fixed prefix and question. For example
three letters at quarter error require $0.356726\ldots\,n+O(1)$
bits with a free tape.

Here is the difference from [the single backwards tree](three.md).
We specify a whole vector of state probabilities at each time, and
implement the step between consecutive vectors by permutations.
For each individual input word, the vector at a given cut is
the same after averaging over the random program. The readout
uses part of that program too, so it can still report information
about the latest letter.

## Quantities used in the proof

Use the notation of [ER17](equality.md#the-test). For a sheet of
size $k$ let $r_i$ be the likelihood ratio of letter $i$ under its
tilted law to uniform. There are $k$ copies of the larger value
$r_+=m e^\lambda/D_k$ and $m-k$ of the smaller $r_-=m/D_k$.
Thus $\sum_i r_i=m$. Under probabilities $r_i/m$, the increment
$\ln r_i-c$ has mean $d_k$. The negative drift size occurs with
probability $\theta\in(0,1)$ in the optimal mixture. Write its
drift as $d_-<0$ and the other as $d_+>0$, so
$\theta d_-+(1-\theta)d_+=0$. All constants below can depend on
the fixed problem.

Let $M$ be the smallest multiple of $m$ at least $R e^{nc}$,
for a sufficiently large constant $R$. Start with the uniform
vector $P_n$ on these slots. Compute probability vectors backwards.
At a step, write $P=P_t$ and $P'=P_{t-1}$, and put $p_*=\max_i P_i$.
The construction will prove

$$
\sum_{t=1}^n\max_i P_{t,i}\ \longrightarrow\ 0
\quad\text{as }R\to\infty,\quad\text{uniformly in }n.
\tag{1}
$$

The initial slot can then be sampled from $P_0$ using the tape.

## One exact step between vectors

Sort the slots of $P$ in decreasing order and make consecutive
groups of $m$. Give the negative drift size to groups from the
top through and including the group crossing cumulative mass
$\theta$. Give all others the positive drift size. Ties and
labels can be fixed in advance.

In one group write the probabilities as $p_1\ge\cdots\ge p_m$.
Set $s=p_m$, $l=p_1-s$ and $b_0=\max(0,s-Ll)$ with a fixed
large $L$ chosen below. Use the two-level vector $r$ for the
assigned size $k$, sorted in decreasing order. In this group put

$$
p'_i=p_i+b_0(r_i-1).
$$

These numbers are nonnegative and sum to the group's original
mass. They define the corresponding slots of $P'$.

Use $m$ sheets of size $k$, given by the cyclic intervals of
length $k$ on the letters. Each letter belongs to exactly $k$
of them. Independently at this time use a uniform permutation
of the letters on the tape to rename the sheets. For a given
actual letter and renaming, write $r_i^*$ for $r_+$ on the
slots whose sheet includes that letter and $r_-$ on the others.
The distribution we want across destination slots, conditional
on that renaming, is

$$
v_i=p_i+b_0(r_i^*-1).
$$

Pair the indices losing a high value with those gaining one.
For each such pair $i,j$ with $i\le k<j$ transfer
$w=b_0(r_+-r_-)$ of probability mass from $i$ to $j$ by swapping
them with probability

$$
\frac{w}{p_i-p_j+w}.
$$

Omit the swap if $w=0$. This works because $p'_i-p'_j=p_i-p_j+w$.
Pairs are disjoint. For any fixed tape and letter the update is a
permutation. The pairing and choices can be specified in advance
for each letter, independently of the incoming state. Even one
uniform variate per time suffices for all the swap thresholds, since
only the individual probabilities matter. There are finitely many
thresholds, so the experiment is a finite distribution on programs.

Averaging the renaming makes every $r_i^*$ have mean one. Thus
the result is exactly $P$ for **each** letter if the incoming
distribution is $P'$. Using independent tape choices across ticks
proves the desired assertion for every prefix by forward induction.

### Accuracy before a small correction

The common mass $b_0$ per slot in the group realizes exactly the
tilted experiment for size $k$. Indeed its joint weights after
renaming are proportional to $r_i^*$, so the true letter is included
with probability $u_k$ and other letters are symmetric. The excess
mass $\sum_i(p_i-b_0)$ is at most $m(1+L)l$. The spans $l$ sum to
at most $p_*$ because the groups are consecutive in sorted order.
The rounding of the mass split at $\theta$ costs at most $m p_*$.
Consequently for each fixed prefix and question the error is at
most $p+K_0 p_*$, with $p$ the requested error and $K_0$ a constant.

Assuming (1), take $R$ so large that the numbers
$\beta_t=K_0\max_i P_{t,i}/p$ sum to at most one. Independently
choose one tick $t$ with probability $\beta_t$ or none with the
remaining probability. Run the base machine unchanged and, on
that one tick, also put the letter in a separate register for
an exact answer. The register starts blank, can be updated by
swapping blank with the letter, and is preserved thereafter. The
tape specifies when to consult it. Error is then at most
$(1-\beta_t)(p+K_0\max_i P_{t,i})\le p$ at each tick. The extra
register costs only a constant factor in width.

## Why large slots stay under control

The rest proves (1). We give the comparison with an ideal split
explicitly, since a small rounding loss at every step could
otherwise change the leading rate.

Define the reference mass $a_t=e^{(n-t)c}/M$. At a slot of mass
$p_i$ let $Z=\ln(p_i/a_t)$ and use probabilities $p_i$ in taking
expectations. All masses stay positive because $r_->0$. Denote
the mass-weighted mean of $Z$ by $B_t$ and put
$U_t=\mathbb E\cosh(\alpha Z)$ for a small fixed $\alpha>0$.
Initially in this backwards recursion $B_n=0$, $U_n=1$.

For comparison allow a divisible mass at the boundary of the top
$\theta$ fraction. Use exactly that much negative drift, and positive
drift on the rest. At each mass element draw $r_i$ with probabilities
$r_i/m$ for its assigned size and put

$$
Z_{\rm ideal}'=Z+\ln r_i-c.
$$

The ideal mean is $B_t$, since the drifts cancel.

### Contraction for the ideal split

Whenever $|B_t|\le1$, there are fixed constants $A,\kappa>0$
such that for sufficiently small fixed $\alpha$,

$$
\mathbb E\cosh(\alpha Z_{\rm ideal}')
\le(1-\kappa\alpha) U_t+A\alpha .
\tag{2}
$$

To prove it, put $Y=\alpha Z$, $f=\sinh Y$ and let $H$ indicate
the top fraction. Taylor expansion, since the increments are bounded,
gives the left side as

$$
U_t-\alpha(d_+-d_-)\operatorname{Cov}(H,f)+O(\alpha^2 U_t).
$$

The covariance is $\theta(1-\theta)$ times the difference of
the upper and lower conditional means of $f$. That difference
is at least $\tfrac12\mathbb E|f-\tilde f|$ for an independent
copy $\tilde f$. Indeed the expected absolute distance to a value
at the split is at most the difference, then apply the triangle
inequality.

For completeness, $\mathbb E|f-\tilde f|$ is at least a positive
constant times $U_t$ minus a constant. Fix $y\ge2$. For $v\le y$,

$$
\sinh y-\sinh v\ge \frac{\sinh y}{2y}(y-v).
$$

Use convexity on $[0,y]$, the sign for $-y\le v\le0$, and the
monotonicity of $\sinh x/x$ for $x\ge y$ when $v<-y$.
Since $|\mathbb E Y|\le1$, averaging the positive part yields
$\mathbb E|\sinh y-\sinh Y|\ge\sinh y/4$.
Reflect for $y\le-2$ and use $\cosh y\le1+|\sinh y|$ on averaging
over $y$. This proves the covariance estimate and hence (2).

### Comparing the actual and ideal moments

We show, with constants for fixed $\alpha$,

$$
|B_{t-1}-B_t|\le K_1 p_*,
\qquad
U_{t-1}\le \mathbb E\cosh(\alpha Z_{\rm ideal}')+K_2 .
\tag{3}
$$

First compare within one group, using its actual assigned size
on the entire group. For $F(x)=x\ln x$ or $x^{1-\alpha}$, the
ideal contribution before subtracting the common log scale or
multiplying by the reference factor is

$$
\sum_i\frac1m\sum_j F(p_i r_j),
$$

and the actual contribution is $\sum_i F(p'_i)$. They agree
for equal masses. Their difference in absolute value is at most
a constant times $l$ for $x\ln x$, and a constant times
$p_1^{1-\alpha}-s^{1-\alpha}$ for the other function.

Here are details of the estimates. When $l\le s$, divide all
masses by $s$. The normalized arguments are bounded above and
away from zero, and the changes from the equal case are
$O(l/s)$, including the change of $b_0/s$. Derivatives are bounded
on this range. When $l>s$, divide by $p_1$ and use boundedness
of the functions down to zero. For $x\ln x$ the extra linear term
from rescaling cancels by equal total mass. For the power,
$s^{-\alpha}l$ when $l\le s$ and $p_1^{1-\alpha}$ when $l>s$
are each bounded by a constant times the claimed difference.

Sum using the disjoint group spans. The single boundary group
changes the ideal mean by $O(p_*)$ and the ideal negative
exponential moment by $O(a_{t-1}^\alpha p_*^{1-\alpha})$.
This proves the mean estimate and bounds the error for the
negative exponential by a constant since $a_{t-1}\le1$.

**The positive exponential needs a one-sided estimate.** Put
$F(x)=x^{1+\alpha}$ and
$J=m^{-1}\sum_j r_j^{1+\alpha}>1$. Choose $L$ so large that
in every group

$$
\sum_i F(p'_i)\le J\sum_i F(p_i).
\tag{4}
$$

Indeed the increase $\sum_i(F(p_i+b(r_i-1))-F(p_i))$ is convex
in $0\le b\le s$ and zero at zero. At $b=s$ it is at most
$s^{1+\alpha}(m(J-1)+K l/s)$ when $l\le s$, by the normalized
derivative argument above. Take $L\ge1$ and
$L\ge K/(m(J-1))$ for both sizes. Multiplication by
$b_0/s=(1-Ll/s)_+$ then bounds the increase by
$m(J-1)s^{1+\alpha}\le (J-1)\sum_i F(p_i)$.
When $b_0=0$ the claim is immediate.

For small positive $\alpha$ the negative drift size has smaller
$J$, since $J(0)=1$ and $J'(0)=c+d_k$. Assigning the whole
boundary group that size can only decrease this positive moment.
Thus (4) compares this part to the ideal split without any
additive error, even after multiplication by $a_{t-1}^{-\alpha}$.
Together the estimates prove (3).

### Closing the bounds

By (2) and (3), as long as the means stay within one, $U_t$ is
bounded by a constant $K_3$ independent of $n,R$. Looking at the
largest slot's contribution to the positive exponential gives

$$
p_*\le(2K_3)^{1/(1+\alpha)}
       a_t^{\alpha/(1+\alpha)}.
$$

Since $a_t\le e^{-tc}/R$, these bounds have sum
$O(R^{-\alpha/(1+\alpha)})$ over all times. Choose $R$ large
enough that $K_1$ times this sum is below one. The mean estimate
in (3) now excludes a first violation as we proceed backwards
from $n$. This proves (1) and completes the construction. $\square$

## What is being paid for?

The working state has at most $(m+1)M$ possibilities. The program
choice supplies the renamings, swaps and correction time. The
machine never needs to reread an input. Its initial slot itself
has entropy at most $\ln M-nc+1$ by the bound on $B_0$. This
does not bound the entropy of the program. With the original
[charged-seed convention](noisy.md#the-experiment) the cost of
retaining enough randomness for all the steps is still open.
