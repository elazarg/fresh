# How many local tests must fail while one exact law becomes another?

Take a Boolean function on $V=\mathbb F_2^d$, $N=2^d$. Start and finish at
distinct linear functions. Change one truth-table entry per step, allowing
detours. For arity $k\ge3$, draw $k-1$ independent uniform inputs and let
the last be their XOR. Reject when the XOR of the $k$ answers is one.
Use any fixed finite probability mixture of such arities. Its **barrier**
is the minimum, over paths between the two functions, of the largest
rejection probability visited.

This combines the local tests of [linearity testing](https://people.csail.mit.edu/ronitt/papers/lin-encyc.pdf)
with the objective of [Maxmin CSP reconfiguration](https://arxiv.org/abs/2607.28099).
[Ohsaka's Hadamard paths](https://arxiv.org/abs/2402.10627) also move
between linear functions and control proximity to other codewords.
Here the cost is an exact fraction of failing equations at each step.
Even arities alone also accept affine functions. We still prescribe linear
endpoints.

## XB1 · A single optimal path for all mixtures

Subtract the starting function by XOR. This preserves every test. Choose
a basis so that the endpoint is the high bit. Identify the inputs with
binary integers. **Flip the points in the upper half in increasing order.**
At each distance $0\le t\le N/2$ from the start this path minimizes rejection
among all words at that distance, for every arity simultaneously.

Indeed let $A$ be the set already flipped an odd number of times, $t=|A|$,
$s=t/N$. Let $E_k(A)$ count ordered $k$-tuples in $A$ with XOR zero,
allowing repetition. The bias (acceptance minus rejection) is

$$
b_k(A)=(1-2s)^k-(-2s)^k+(-2)^k E_k(A)/N^{k-1}.
$$

Expand the product of the $k$ signs $1-2\mathbf1_A$. Every proper
subtuple is independent uniform. Only the term involving all positions
requires the count $E_k$.

For odd $k$ we want the count as small as possible. The upper half has
no odd zero-XOR tuples. For even $k$ we want the largest count.
Translation preserves it, so we can use the initial segment $[0,t)$
if it maximizes the count.

**Compression proof.** For any nonzero $v$, partition the space into
pairs $\{x,x+v\}$. In each pair with a single occupied point move it
to the smaller member. The smaller representatives form a subspace,
given by zero in the highest set bit of $v$. Fix an ordered tuple of
pairs summing to zero in the quotient by $\langle v\rangle$. If any
pair is empty, there are no lifts. With $h>0$ occurrences of doubly
occupied pairs, precisely $2^{h-1}$ lifts sum to zero regardless of
the singleton choices. Otherwise there is at most one lift, and after
compression it works because the representatives lie in a complement.
So the count never decreases. Any inversion (a missing smaller point
and an occupied larger one) can be removed using their XOR as direction.
The sum of occupied indices strictly decreases until an initial segment
is reached.

Every path visits every distance through $N/2$. Hence for mixture weights
$q_k$ the exact barrier is

$$
\max_{0\le t\le N/2}\frac{1-\sum_k q_k b_k([N/2,N/2+t))}{2}.
$$

The order of averaging and maximizing matters. For odd $k$ alone and
$d\ge2$ the barrier is $1/2-2^{-k}$ at $t=N/4$.

## The four-input test already behaves differently

For even $k$ write $E_k(t)=E_k([0,t))$ with $E_k(0)=0$. For $t=m+r$
where $m$ is the largest power of two at most $t$,

$$
E_k(t)=E_k(r)+\sum_{0\le j<k,\ j\ {\rm even}}
\binom{k}{j}m^{k-j-1}r^j .
$$

An even number $j$ of inputs must be in the partial upper half.
If any lower inputs remain, the last one is forced. Otherwise translate
the entire tuple. This gives the following [exact integer search](check.py).

| Dimension | First maximizing $t$ for $k=4$ | Barrier rounded |
|---|---|---|
| 4 | 3 | 0.39257813 |
| 6 | 13 | 0.39651489 |
| 8 | 53 | 0.39662218 |
| 12 | 845 | 0.39662987 |
| 16 | 13515 | 0.39662994 |

Doubling the space and ignoring the low bit preserves every old point
of the profile at twice its index. Flipping a point affects at most $k/N$
of tests by a union bound. Thus the limiting barrier exists by monotonicity
and is within $4/65536$ of the last entry for $k=4$, by rounding any
finer density down to the old grid. For instance it lies strictly between
0.39662 and 0.39670.

The [exact solution](thue_morse.md) identifies that last sequence of
distances by rounding multiples of the Thue–Morse constant. The
[limiting heights and positions](independence.md) are jointly
algebraically independent for a family of rational mixtures. The
[switch rule](switches.md) describes all mixtures of arities three
and four, including when a finite grid resolves two limiting peaks.

## XB2 · Where does the path stop being universal?

For $V=\mathbb F_3^d$ use ternary answers, uniform inputs conditioned
on sum zero, and test that the answers sum to zero. Allow one entry
to change to either other symbol. For endpoints zero and the first
coordinate, does one path minimize the barrier simultaneously for
arities three and four? Start by intersecting the two sublevel sets at
their individual minimax values and testing connectivity. In the binary
proof a singleton can always be compressed to a canonical representative.
A ternary fiber can also have two occupied points and two nonzero labels.

[Survey](README.md)
