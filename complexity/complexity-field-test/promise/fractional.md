# Randomness changes which memory budgets suffice

## TM2 · Fractional covers describe bounded error

Use the [same stream and promise](timing.md). Block $i$ reads $x_i$
and then $y_i$, each of length $m$, and its bit is their inner product
modulo two. Let $N=2^m$. With the initial flag zero, either every block
bit is zero or their support belongs to $\mathcal H$. The machine
must distinguish these cases. Flag one means immediate acceptance.

The exact deterministic criterion requires a full allocation of
$N+1$ states somewhere in each $E\in\mathcal H$. Now allow public
randomness and worst-case error at most $1/3$ on every legal word.

**Lower bound.** For any such algorithm, if $w_i$ bounds the number
of states just after $x_i$, then
$$
        \sum_{i\in E}\frac{w_i-1}{N-1}\ge\frac1{18}
                  \qquad(E\in\mathcal H).
$$
**Upper bound.** Conversely, given any $p_i\in[0,1]$ with
$\sum_{i\in E}p_i\ge1$ for each $E$, there is an algorithm using at
most $4+8Np_i$ states throughout block $i$ and two states between
blocks. Its error is below $1/3$ and it never accepts incorrectly.

Thus up to universal constants the *extra state counts* can be
allocated according to a fractional hitting set. The distinction
between states and bits matters. With $h=\min_{E\in\mathcal H}|E|$,
the optimal peak number of states is $\Theta(1+2^m/h)$, giving
$$
        \max(0,m-\log_2 h)+O(1)\quad\text{bits}.
$$
For the upper bound take all $p_i=1/h$. For the lower bound use a
smallest $E$. With just two agreeing blocks the linear memory gap
from isolated cuts survives randomization. With $2^m$ agreeing
blocks a constant number of states suffices.

## Upper bound by guessing a prefix

Public coins mean a distribution over deterministic layered machines
of the stated widths, chosen independently of the input. Random
labels can be read again for free. This matters for the upper bound.

Skip blocks with $p_i=0$. Otherwise set $q=\min(1,2p_i)$ and
$k=\min(m,\lfloor\log_2(1/q)\rfloor)$. Guess the first $k$ bits of
$x_i$ uniformly, independently in each block. Check them as they
arrive. A mismatch skips the block. On a match, store only the
remaining $m-k$ bits of $x_i$. While reading $y_i$, compute the
inner product using the public guess and the stored bits. Keep a
success flag forever upon finding a one. This takes at most
$2+2\cdot 2^{m-k}$ states, allowing one for skipping and one for
prior success. If $k=m$ this is four. Otherwise $2^{-k}<2q$,
giving the stated bound.

A one block is detected with probability $2^{-k}\ge q$. If some
$i\in E$ has $q=1$, detection is certain. Otherwise the probability
of missing the entire support is at most
$\prod_{i\in E}(1-2p_i)\le\exp(-2\sum_{i\in E}p_i)\le e^{-2}$.

## Lower bound by tracking a distribution through time

Fix $E$ and flag zero. Compare the empty support to support $E$.
Generate the blocks independently in either case. In a block, start
with $x$ uniform on all binary $m$-vectors and $y$ independently
uniform on the nonzero vectors. Condition on the desired inner product
bit. Both values have unconditional probability $1/2$.

Fix the public coins and any incoming state. The midpoint state
partitions the $N$ possible $x$ values into $t\le w_i$ nonempty
classes $C$. Give the observer the class and the full $y$.
Relative to the unconditional law of $(C,y)$ the two conditional
laws have densities $1+b$ and $1-b$ where
$$
                 b(C,y)=\frac1{|C|}\sum_{x\in C}(-1)^{x\cdot y}.
$$
Their affinity, defined for laws $P,Q$ as
$\rho(P,Q)=\sum_s\sqrt{P(s)Q(s)}$, is therefore at least
$1-\mathbb E[b^2]$ since $\sqrt{1-b^2}\ge1-b^2$.
For each $C$, summing the squared character sum over all $y$
gives $N|C|$ by orthogonality. Remove the $y=0$ term $|C|^2$ and
average over classes to obtain exactly
$$
           \mathbb E[b^2]
           =\sum_C \frac{|C|}{N}\,
                 \frac{N/|C|-1}{N-1}=\frac{t-1}{N-1}.
$$
Since the outgoing state is a function of $(C,y)$, its two laws
have at least this affinity lower bound. Combining outcomes increases
affinity by Cauchy–Schwarz. This is the same character orthogonality
used in [communication bounds for inner product](https://www.cs.toronto.edu/~toni/Courses/CommComplexity/Lectures/lecture3.pdf).

Incoming state distributions need not agree. If they are $P,Q$
and the two block transition kernels are $K,L$, the joint laws of
incoming and outgoing state have affinity
$$
       \sum_s \sqrt{P(s)Q(s)}\ \rho(K_s,L_s).
$$
Discarding the incoming state only increases it. Off $E$ the kernels
coincide. Thus the final affinity is at least
$1-\sum_{i\in E}(w_i-1)/(N-1)$ by induction. This bound is uniform
over fixed coins and survives averaging by keeping the public coins
as part of the observation and then discarding them.

Success on both input laws requires total variation at least $1/3$
between output laws. Cauchy–Schwarz on the sum of
$|\sqrt P-\sqrt Q|(\sqrt P+\sqrt Q)$ gives total variation at most
$\sqrt{2(1-\rho)}$. This proves the lower bound.

## Can private coins do the same?

No. If the machine has to remember past random choices itself,
[even arbitrarily many agreeing blocks still need linear memory in
the block length](private.md). The lower bound in this note applies
to both models. Replaying the public guess is what makes the upper
bound specific to public coins.

[Exact rule](timing.md) · [Checks](check_timing.py) · [Complexity map](../../README.md)
