# How expensive is a register that sometimes lies?

A register receives one bit per tick. If we require its updates to be
reversible, after a million ticks the exact register needs a million
bits. Suppose a reader can tolerate a 10% chance of a wrong answer
whenever they ask for the latest bit. How much storage can we save?

The optimal asymptotic cost is $1-h_2(0.1)=0.531004\ldots$ bits per
tick, where $h_2$ is binary entropy. The lower bound comes from the
information in a noisy answer. The hard direction is to realize
this rate while **every update remains invertible given its input**
and the answer is available immediately. A code that waits for a
block of bits before deciding what to keep would miss the deadline.

We give a construction for arbitrary finite questions and varying
erasure allowances. Each state has a label saying how to answer
any one question. Its position among states with that label stores
the remaining information needed for inversion.

## The experiment

Fix finite nonempty sets of letters $X$, questions $Q$ and replies
$Y$, a table $f:X\times Q\to Y$ and $0<\epsilon<1$. After any tick
$t=1,\ldots,n$, a reader can ask any one $q$ about $x_t$ and stop.
For **each fixed** input prefix, time and question, the chance of
a wrong reply must be at most $\epsilon$. We do not promise that
all hypothetical answers are simultaneously correct, or let the
reader inspect private randomness to select a question.

Use the [same update rules](README.md#a-local-experiment) with
one change. The initial state may be random, independently of the
input. Its support counts toward memory. All further operations
are deterministic, including readout. The transition tables can be
arbitrarily large and depend on $n$ and the schedule. There is no
free random tape. The number of reachable states at $t$ is $M_t$.

A possible answer sheet is $a\in A=Y^Q$. A channel $P$ assigns each
letter $x$ a law $P_x$ on sheets. Call it feasible if

$$
P_x\{a:a(q)\ne f(x,q)\}\le\epsilon\qquad\text{for every } x,q.
$$

Define the following single-letter quantity in bits, with mutual
information computed under input law $\pi$ and channel $P$.

$$
C=\min_{P\ \mathrm{feasible}}\ \max_{\pi} I_\pi(X;A).
$$

Both optima exist by compactness and continuity. Each channel can
answer all the allowed questions to the specified accuracy. Among
them we choose one with the least capacity.

## ER4 · A memory formula with deadlines

Given any positive integers $d_1,\ldots,d_n$, put $b_0=0$ and

$$
b_t=\max(0,b_{t-1}+C-\log d_t)
=\max_{0\le i\le t}\left((t-i)C-\sum_{i<s\le t}\log d_s\right).
$$

Every allowed machine has $\log M_t\ge b_t$. One machine achieves,
simultaneously at all times,

$$
\log M_t\le b_t+O\!\left(\sqrt n\,(\log n)^{3/2}\right).
$$

The constants depend on the fixed table and error tolerance. The
initial seed costs only $O(\log n)$ bits. This is an additive
asymptotic result and may be loose when $b_t$ is small.

**Lower bound.** Choose an input distribution one letter at a time.
Given the law of the past, draw $X_t$ independently of the old state
and past inputs. For each possible new letter, the distribution
of the answer sheet determined by $S_t$ gives a feasible channel,
by the pointwise error guarantee. Choose a capacity-achieving input
law for that channel. This choice uses just the distribution of
the old state. It never sees the realized random seed. Then

$$
\begin{aligned}
H(S_t)&= H(S_t\mid X_t)+I(X_t;S_t)\\
&\ge H(S_{t-1})-\log d_t+C.
\end{aligned}
$$

Indeed an old state needs at most $\log d_t$ more bits of conditional
entropy given the new state and letter. Reading a sheet from a state
can only reduce mutual information. Now use nonnegativity and
$H(S_t)\le\log M_t$. $\square$

The last-bit problem and this direction of the entropy argument
have close precedents in [Nayak's lower bound for quantum automata
and random access codes](https://arxiv.org/abs/quant-ph/9904093).
The construction below concerns a classical, nonuniform machine.
The task resembles [channel simulation](https://www.tcs.tifr.res.in/~prahladh/papers/HJMR/HJMR2010.pdf),
with additional obligations to produce a usable state every tick,
respect a predecessor cap and count the seed.

## Building the machine

Here is the idea for a reversible tick. Suppose there are $M$ source
slots. On letter $x$, send about $M P_x(a)$ of them into destinations
labelled $a$. If a fraction $R(a)$ of the destinations carry that
label, we need about $M P_x(a)/R(a)$ slots in that destination layer.
The logarithm of the expansion fluctuates with the answer. We allow
different answers to move to layers of different sizes. A small
reserve handles the fluctuations. The same letter and destination
label determine which layer we came from.

### A reference law and slack

For an optimal channel $P^*$ let $R^*$ be its output law at a
capacity-achieving prior. Then
$D(P^*_x\Vert R^*)\le C$ for every letter, where
$D(P\Vert R)=\sum_a P(a)\log(P(a)/R(a))$.
Indeed, shift a fraction $\theta$ of that prior to $x$.
The right derivative of mutual information at zero is
$D(P^*_x\Vert R^*)-C$, by differentiating output entropy minus
average row entropy. It is positive infinite if a new output of
positive mass appears. Maximality gives the claim.

For $n\ge2$, mix each row with weight $1/n$ of the following law.
Give the truthful sheet with probability $1-\epsilon/2$ and a
uniform sheet otherwise. Mix $R^*$ with weight $1/n$ of the uniform
law. Denote the resulting channel and reference by $P,R$.
Every entry is at least $\epsilon/(2n|A|)$. Error is at most
$\epsilon-\epsilon/(2n)$. By the log-sum inequality,

$$
D_x=D(P_x\Vert R)\le C'=C+(\log |A|)/n.
$$

Use $c_t$ given by the recurrence for $b_t$ with $C'$ in place
of $C$. Thus $b_t\le c_t\le b_t+\log |A|$.

### Layers and routing

Let $L$ be an integer of order $\sqrt n(\log n)^{3/2}$ with a
sufficiently large constant. Choose $K=L+6\lceil\log n\rceil$.
At time $t$ use integer layer indices $-nL\le z\le nL$ with

$$
N_{t,z}=\left\lceil 2^{K+c_t+t/n+z/n}\right\rceil
$$

ordinary slots per layer. Start in one fixed slot at $z=0$.
In each destination layer allocate disjoint groups of
$\lfloor R(a)N_{t,z}\rfloor$ slots labelled $a$. Any leftovers
may be labelled arbitrarily.

For each time, source layer and input letter independently, partition
the source slots at random among the sheets. Lay the slots equally
spaced on a circle of circumference one, rotate by a uniform random
offset and use arcs of lengths $P_x(a)$. Each individual slot is
assigned $a$ with probability $P_x(a)$. The number assigned to $a$
is at most $\lceil N_{t-1,z}P_x(a)\rceil$.

Send those assigned to $a$ to the group labelled $a$ at layer

$$
z'=z+\left\lceil n\left(\log\frac{P_x(a)}{R(a)}-D_x\right)\right\rceil.
$$

For a fixed $x,a,z'$ there is only one possible source layer. If
$z'$ is in range the group has enough room, using at most $d_t$
sources per slot. To see this, let $U,V$ be the unrounded sizes of
the two layers. Since $c_t-c_{t-1}+\log d_t\ge C'\ge D_x$,

$$
d_t R(a)V \ \ge\ 2^{1/n}P_x(a)U.
$$

Both $R(a)V$ and $P_x(a)U$ are at least a fixed positive constant
times $n^5$. Hence for all sufficiently large $n$ the relative slack
$2^{1/n}-1$ covers rounding down the destination group and rounding
up both the source size and its assigned count. In particular

$$
d_t\lfloor R(a)N_{t,z'}\rfloor
\ \ge\ \lceil P_x(a)N_{t-1,z}\rceil.
$$

Pack in slot order. This completes the ordinary transitions.

### Rare exits still have to obey the rules

If $z'$ leaves the range, enter a separate set of failure states
with arbitrary answers. Let $U_t=\sum_z N_{t,z}$. Reserve
$F_0=0$ and $F_t=\lceil(F_{t-1}+U_{t-1})/d_t\rceil$ failure
slots. Pack old failures and new exits together for each letter
with at most $d_t$ sources per slot. Even on a failure the machine
continues to respect the cap.

For some $G=2^{O(L+\log n)}$ we have $U_t\le G2^{c_t}$. As
$2^{c_{t-1}}/d_t\le 2^{c_t}$, induction gives
$F_t\le t(G+1)2^{c_t}$. Thus even a large erasure allowance late
in the computation can reduce the charged memory at that time.

### From random tables to a short private seed

Fix any input word. Averaged over the random tables, until an exit
the process draws a fresh sheet with law $P_{x_t}$ each tick, since
the next rotation is independent of the slot reached. Couple it to
independent draws continuing after an exit. In units of $z/n$ the
increments before rounding have mean zero and absolute value at most
$O(\log n)$ by the entry bounds. Upward rounding contributes at most
one over the entire run. The bounded-sum tail inequality gives

$$
\Pr(\text{any exit})\le
2n\exp\left(-\frac{(L-1)^2}{O(n\log^2 n)}\right)
\le \epsilon/(8n)
$$

for a sufficiently large constant in $L$. This follows by applying
the exponential moment bound $\mathbb E e^{sZ}\le e^{s^2h^2/2}$
for centered $|Z|\le h$ to each partial sum and both signs.
The moment bound follows by convexity between the two endpoints and
$\cosh(sh)\le e^{s^2h^2/2}$.

Each fixed request therefore has error at most
$\epsilon-3\epsilon/(8n)$ over random tables. Sample $O(n^3)$
independent whole tables. By the same tail bound applied to the
zero-one errors, the probability a given empirical error exceeds
$\epsilon$ is at most $\exp(-\Omega(n))$ with arbitrarily large
exponent constant. Union bound over at most $n|Q||X|^n$ requests.
Some polynomial list works for all of them. Fix that list as part
of the machine. Choose its index uniformly once, retain it as
part of every state and never merge across indices. This adds
$O(\log n)$ bits and preserves the predecessor caps. Small horizons
can simply store the input. This proves ER4. $\square$

## Two prices you can compute by hand

**Last bit.** Under a uniform input bit, the conditional entropy
given a guess is at most the entropy of the error indicator, at most
$h_2(\epsilon)$ for $0<\epsilon<1/2$. Flipping the bit independently
with probability $\epsilon$ attains capacity $1-h_2(\epsilon)$.
If one erased bit is allowed every second step, at 10% error the
leading cost becomes $0.031004\ldots$ bits per tick. Moving all
these allowances to the first half of the stream raises the terminal
cost to $0.265502\ldots$ bits per tick.

**Equality to one of six letters.** The reader names a letter and
asks whether it was the latest one. Allow 25% error. Identify a
sheet with the subset of guesses answered yes. With uniform $X$,
the event that the sheet contains $X$ has probability at least
$3/4$. Write $s$ for this true-positive rate. Under the product
of the marginals the event has probability equal to the expected
sheet size divided by six, at most $(s+5/4)/6$ by the five
false-positive bounds. Applying the log-sum inequality
to the event and its complement gives

$$
I(X;A)\ge D_{\rm bin}(s\Vert (s+5/4)/6)
\ge D_{\rm bin}(3/4\Vert 1/3)=0.523684\ldots
$$

The second inequality follows by joint convexity along this line
and its zero at $s=1/4$. For equality, choose a uniform pair
containing the input with probability $3/4$, otherwise a uniform
pair avoiding it. Each false positive has probability $1/4$.
Uniform input makes the output uniform on pairs, maximizing its
entropy, and row entropies are identical. The likelihood ratio is
constant on the event and on its complement. Thus the lower bound
is the capacity. Allowing internally inconsistent answers to
different hypothetical questions is part of this experiment.

## Beyond the leading term

For [the reversible last bit](last-bit.md), logarithmic overhead
is necessary and sufficient. [Feedback from accumulated cost](feedback.md)
gives logarithmic overhead with a positive variance assumption.
[ER8](flat.md) removes that assumption for all fixed tables with
reversible updates. [ER11](volume.md) proves necessity for some
tables, including the six-letter example above. The schedule bound
of ER4 still applies when the amount of erasure varies with time.
