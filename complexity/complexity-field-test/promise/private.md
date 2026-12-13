# A weak computation plus two states

## TM3 · Arbitrarily many fresh encodings of one bit

Take any nonconstant Boolean function $f$ on fixed-length words.
A stream contains $r$ words in succession. They may differ arbitrarily,
subject to just one promise
$$
                  f(v_1)=f(v_2)=\cdots=f(v_r).
$$
Return the common bit. The position is public. The machine is a
sequence of stochastic state transitions, one per input symbol, with
a randomized final answer. Coins are fresh and private. Their only
influence on future steps is through the stored state. Inputs are
fixed independently of the random choices.

Define $u(f)$ as the smallest width for one word with success probability
**strictly greater than half on every input**. This is unbounded-error
computation. Its advantage may be tiny. Let $B_r(f)$ be the least width
achieving success at least $2/3$ on every legal $r$-word input. Count all
state layers, including word boundaries, and allow a randomized initial
state. For all sufficiently large $r$,
$$
                   u(f)\ \le\ B_r(f)\ \le\ u(f)+2 .
$$
The lower bound holds for every $r$. The upper bound can have a very
large requirement on $r$. The clock is essential to the construction.

### Why repetition cannot manufacture an advantage

Suppose width is less than $u(f)$. Start a block with any distribution
$\mu$ over its incoming states. For $b=0,1$, form the convex hull of
outgoing state distributions reachable by giving that block a word
with $f(v)=b$. These two compact polytopes must intersect.

Otherwise a linear functional strictly separates them. Subtracting a
constant from every coefficient centers the separating threshold at
zero, since each distribution sums to one. Rescale the functional and
add $1/2$ to put all coefficients in $[0,1]$. They are now probabilities
of answering one from the outgoing states. Starting at $\mu$, running
this block and using those probabilities solves one word with strictly
positive advantage on every input, contradicting the width assumption.

Begin with the actual starting distribution and choose an intersection
point. This gives two word distributions, one for each label, producing
the same outgoing law. Continue from that common law at the next block.
The choices depend only on previously calculated distributions. Thus
we obtain two distributions on whole streams, each a product of word
laws conditional on the label, independent of the machine's actual
coin flips. Final state laws are identical. Success above half on
every legal input is impossible.

With public coins this induction can fail. Two identical laws of a
stored state need not have identical correlations with a random choice
that can be consulted again later.

### Amplification for two extra states

By finiteness the one-word machine has a uniform advantage
$\epsilon>0$. Choose $0<\epsilon<1/2$ small enough, and put
$a=1/2+\epsilon$, $b=1/2-\epsilon$.
Group the words into $T$ trials of $L$ words each. Accept if some
trial gives all ones when the machine is restarted independently on
each word. Under label one the probability of a missed detection is
at most $(1-a^L)^T$. Under label zero false acceptance is at most
$Tb^L$. These bounds are valid even if the words differ.

Take $T=\lceil(\log 3)/a^L\rceil$ with natural logarithm.
The first error is at most $1/3$, and the second is at most
$(\log 3)(b/a)^L+b^L$, below $1/3$ for large $L$.
One extra state parks a failed trial until the next trial begins.
The other absorbs permanent success. Public position supplies trial
boundaries, and the final random decision and the next initialization
can be folded into a transition. Ignore any extra words. This proves
the claim. An initial unconditional accept flag as in [TM1](timing.md)
can use the same absorbing state.

[A two-state example](comparisons.md) gives an exact order for the
number of agreeing words needed when no extra state is available.
[TM8](repetition.md) bounds the time for any fixed state count
using the number of distinguishable prefixes in a single word.

## The cost of replaying randomness

Consider the [inner-product stream](timing.md) with
$\mathcal H=\{[r]\}$, so for flag zero all $r$ inner products agree.
Take $r=2^m$. Every interior cut individually needs exactly one bit.

| Machine | Peak retained bits |
|---|---|
| Exact deterministic | $m+1$ |
| Public random program, error at most $1/3$ | $O(1)$ |
| Fresh private coins, error at most $1/3$ | Between $\lceil m/2\rceil$ and $m+1$ |

The public upper bound uses [independent prefix guesses](fractional.md).
For the private lower bound, set the flag to zero. In a weak one-word
machine let $P_{xs}$ be the state probabilities just after $x$, and
$D_{sy}$ the conditional probability of answering zero minus that of
answering one on $y$ starting in state $s$. Then $PD$ has signs
$(-1)^{x\cdot y}$ and rank at most the width. The sign rank of a
sign matrix is the minimum real rank realizing all its signs strictly.
The displayed signs form a Hadamard matrix of order $N=2^m$ by
character orthogonality. [Forster's sign-rank bound](https://www.cs.princeton.edu/courses/archive/spr08/cos598D/scribe7.pdf#page=5)
is $N$ divided by spectral norm, hence $\sqrt N$ here. Apply the
repetition lower bound. The same argument works for every $r$.

### A second example with an elementary lower bound

Let $x$ be an $m$-bit address and $y$ an $N$-bit table in public order.
Output $y_x$. For agreeing blocks the private width is at least $N$
for every $r$. Indeed the signs of $PD$ now contain every possible
sign column. If a nonzero row vector annihilated $PD$, choose a column
having the signs of its nonzero entries. Their dot product is positive.
This forces full row rank. Conversely storing the address then waiting
for the named bit uses at most $N+2$ states, even with the flag.

At $r=N$, public coins guess the entire address independently in each
block. If a guess matches, its public label specifies exactly when
to read the table. Otherwise skip the block. The probability of no
match is $(1-1/N)^N\le e^{-1}$. A fair final guess in that case gives
error at most $1/(2e)$. Only a constant number of states is needed.
Here the table length is exponential in $m$, whereas the inner-product
example uses only $2m$ input bits per block.

## TM4 · How many random bits must be available twice?

Allow a public seed with $K$ possibilities, plus arbitrary fresh
private coins. Storing its index in the state gives a private machine
of width at most $K$ times the original width $w$. Thus for the address
example $Kw\ge 2^m$, regardless of the number of blocks. For inner
product $Kw\ge 2^{m/2}$. How sharp is this exchange at $r=2^m$?
The input may choose a different address in every block.

For both examples **$m+\log_2 m+O(1)$ public bits suffice** at
constant width. Take $K$ the next power of two at least $16Nm$.
Prepare a list of $K$ independent random programs, each guessing all
$N$ addresses independently. For a fixed address sequence let $M$
count programs with no match. Each program misses with probability
at most $1/e$, so
$$
 \Pr(M\ge 2K/3)\le \mathbb E[2^M]2^{-2K/3}
       \le ((1+1/e)2^{-2/3})^K < (9/10)^K .
$$
The union bound over $N^N=2^{mN}$ sequences is below one. Fix a good
list as part of the machine. Sample just its index and guess the
final answer fairly if no match occurs. Either kind of block can be
evaluated with constant width on a match because all bits of the
guessed address are available in the program. This charges seed
length and stored state, leaving the program description free.

For tables [TM14](seed-fourier.md) proves that the extra
$\log_2 m$ is necessary up to a bounded additive error, even for
two-sided error and arbitrary seed probabilities. With false
positives forbidden [TM11–13](seed-lists.md) also price replacing
these bits by extra states or more blocks. [TM17–19](seed-repetition.md) retain the linear-time
seed lower bound even if the width restriction applies only
just after each address. The corresponding sharp
bound for inner product remains open here.

[Exact rule](timing.md) · [Checks](check_timing.py) · [Complexity map](../../README.md)
