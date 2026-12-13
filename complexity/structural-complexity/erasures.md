# Private coins can reverse a comparison for all callers

**DT20.** An erasure device $E(N,h)$ holds a bit $y$.
Exactly $h$ of the $N$ positions are blank, where $0\le h<N$.
The rest contain $y$. Each question reads a position. Every
blank set is allowed. The answer is $y$.

For this family each of our two orders reduces to a scalar.
Define

$$
d(E)=h+1,\qquad r(E)=\frac{N+1}{N-h+1}.
$$

For **every** pair A, B of such devices,

$$
\boxed{\begin{aligned}
\Delta(A,B)&=\max(0,d(B)-d(A)),\\
\Delta_0(A,B)&=\max(0,r(B)-r(A)).
\end{aligned}}
$$

Both optima are attained by a single bit or a constant.
Here $\Delta$ measures deterministic cost and $\Delta_0$
measures zero-error worst expected cost over all interleaved
clients, including search tasks with independent external data.

## The stopping calculation

Under a uniform random blank set, the expected position of
the first hit in any fixed order is $r(E)$. The $h$ blanks
are uniformly distributed as a weak composition into the
$N-h+1$ gaps around the hits. After $j$ blanks the expected
additional wait is $(N-j+1)/(N-h+1)\le r(E)$.

For any adaptive policy, including one that can quit after a
miss, write $Q$ for its number of distinct reads and $H$ for
the event that it saw a hit. Then

$$
\mathbb E Q\ \ge\ r(E)\Pr(H).
\tag{1}
$$

To see this, stop at the first hit if there is one. Extend
every abandoned search to its first hit. The extended mean
is $r(E)$ by exchangeability, and the extension adds at most
$r(E)\Pr(\neg H)$ in expectation. This argument allows side
information and coins independent of the blank set.

Thus computing $y$ costs at least $r(E)$ in worst expectation,
by averaging over blank sets. A random order attains it on
each fixed input. Deterministically the first $h$ questions
can all miss and the next must hit.

## Why the comparison survives arbitrary callers

Deterministically simulate A by declaring the first $h_A$
distinct reads blank. On the next, buy $y$ from B and keep
it for all remaining replies. This has the indicated maximum
excess.

With private coins generate a uniform A blank set independently
and answer accordingly. Only at the first hit buy $y$ on B
using a fresh random order. This perfectly reproduces the law
of an A input drawn before the caller's coins. For each fixed
external input, B input and sequence of caller coins, (1)
shows that the expected excess is at most

$$
r(B)\Pr(H)-\mathbb E Q\le (r(B)-r(A))\Pr(H).
$$

Average over caller coins. This is a valid
[distribution-preserving simulation](private-coins.md).
Reading $y$ or asking for a constant proves the lower bounds.

## An unbounded reversal

Take $a\ge 2$, $b>a$, $A=E(a,a-1)$ and $B=E(b^2,b-1)$.
Then

$$
d(A)=a<b=d(B),\qquad
r(A)=(a+1)/2>r(B)=\frac{b^2+1}{b^2-b+2}.
$$

Indeed $r(B)<3/2$ for $b\ge3$.
Every deterministic client is at least as cheap on A.
Every zero-error randomized client in worst expectation is
at least as cheap on B. Take $b=2a$ to make both strict gaps
on the bit itself grow without bound.

For a tie in the first order set $b=a\ge3$. All deterministic
clients then have **identical** costs, while the randomized
cost ratio on the single bit grows without bound. A simulator
that always calls the first $a-1$ questions blanks is legal
in the deterministic game. A random first query exposes why
it cannot in general describe a fixed input.

The [next example](unattained.md) uses (1) with two positions
to show why even finite devices may require a limit of clients.
