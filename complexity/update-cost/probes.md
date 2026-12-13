# RU8 · One bit can replace an exponential search

A stored table is available to a machine processing a short stream.
The table has $N=2^n$ rows and $M=2^n$ columns. Each row has **one**
entry containing a bit. The rest are blank. A probe names a cell and
returns its content, including the possibility of a blank.

With $s=2n+2$ bits of memory, a deterministic exact machine may need
$\Theta(2^n/n)$ probes in a single update. With $s+1$ bits, **one
probe in the entire run** suffices. The extra bit is needed at just
one cut. The stream has $2s+1$ bits, and every input word is legal.
Even after preprocessing the table into half as many advice bits as
there are rows, the lower bound holds for almost every table.

This is a query result. Local work is free and the machine's fixed
code is independent of the table. Table-dependent information outside
the probe interface must be supplied as advice. This distinction
matters, since unrestricted table-dependent code could just include
the answer for every row. The [ordinary circuit question](short.md)
has no probe oracle.

## What the machine actually has to answer

Write $h(x)$ for the bit hidden in row $x$. Read

* an $n$-bit row address $x$ and a bit $t$,
* $n+1$ data bits $d$ and a bit $p$,
* a selector $b$ and a final $2n+1$ bits $y$.

For $b=0$ output the inner product of $(d,x)$ and $y$ modulo two.
For $b=1$ let $j$ be the first $n$ bits of $y$. Return zero if cell
$(x,j)$ is blank. If it contains $v$, return $p\oplus tv$.

The input supplies the address of the **only** cell whose value the
answer might require. No search is inherent in evaluating the task.

Immediately after $p$ the residual is exactly
$$
                     (x,d,q),\qquad q=p\oplus t h(x).
$$
The first test distinguishes different data or addresses. For a
fixed address the marked column distinguishes the two values of
$q$. Both occur even at $t=0$. Hence there are exactly $2^s$
residuals, regardless of the table.

The larger machine keeps $(x,t,d,p)$ and waits one tick. For $b=0$
it drops $t,p$ and streams the inner product, reusing consumed slots
for parity. For $b=1$ it drops $d$ and keeps $x,t,p$ until the column
arrives. There are $2^n$ times four possible pending pairs of address
and control bits, and $2^j$ possible prefixes of the column after
$j<n$ bits. Thus at most $2^{2n+1}$ names suffice on this branch
before the probe. Use the final column bit in the probe update,
then keep just its answer. The other branch uses at most $2^{2n+1}$
names throughout. The sum fits in $s$ bits. The only larger cut is
the one just before $b$.

An $s$-bit machine can instead scan the row over the $n+1$ data
arrivals, reading at most $\lceil M/(n+1)\rceil$ cells per tick.
Initialize one accumulator with $t$ and clear it if the marked bit
is zero. At the end it holds $t h(x)$. XOR in $p$ and use the resulting
$q$ in place of the two controls. One final probe still checks whether
the requested cell is blank. This fits in $s$ bits, proving the exact
minimum memory and the claimed upper bound.

## Why preprocessing cannot usually avoid the search

Let the machine receive $A$ advice bits depending arbitrarily on the
table, accessible throughout. Fix a program before drawing the table.
Suppose the peak is bounded by $g$ probes. For each row $x$, compare
the two physical states after $p$ for zero data and $p=0$, with $t=0$
and $t=1$. Since the cut is saturated, the states differ exactly
when $h(x)=1$. This works for every encoding. Simulating these
prefixes for every row recovers **all** hidden bits in at most
$$
                      T=2N(s+1)g
$$
probes. Grant this simulation unlimited work and storage. Truncate
it at the cap even for bad advice.

Choose marked positions independently and uniformly, and likewise
their bits. For a fixed advice string, the probability that any such
deterministic simulation recovers the entire vector is at most
$$
                     2^{-N}(1+2/M)^T .
$$

To prove this, pad the simulation to $T$ queries and suppose it hits
a marked cell in $k$ different rows. Specify the $k$ times when each
of these rows was hit for the first time, and the $k$ returned bits.
This reconstructs the transcript. A previously discovered row has a
known mark, and all other unspecified probes return blank. Thus the
hit columns are determined. On success the final guess determines
the bits in the other rows too. At most $M^{N-k}$ choices of their
columns remain. Summing $\binom Tk2^k M^{N-k}$ and dividing by
$(2M)^N$ proves the bound.

Taking a union over the $2^A$ advice strings gives the explicit
success bound, with natural exponential,
$$
             \Pr(\text{some advice works on all inputs})
             \le 2^{A-N}\exp(4N(s+1)g/M).
$$
For $A\le N/2$ and $g\le (\ln 2) M/(16(s+1))$ this is at most
$2^{-N/4}$. The same calculation works at any advice rate bounded
away from one with a different constant. At $A=N$ bits the entire
hidden vector fits in advice. The small machine can then compute
$q$ immediately and only check the requested cell at the end.

## What made the separation possible?

Before the selector there are two ways to interpret the same
question. A machine with room for both controls can wait for an
address and inspect one cell. A saturated machine has to identify
which continuations agree **at every address**. Computing that
identification solves a search task that no individual continuation
ever asks it to solve.

The order of $t$ and $d$ was chosen so the small machine can spread
the search over many ticks. Moving $t$ just before $p$ would require
a separate argument about how it organizes the search. No claim about
that variant is needed here.

The [exact whole-table search law](search.md) sharpens the transcript
bound. The [streaming tradeoff](advice.md) gives matching orders
even as the number of advice bits approaches $N$ from below.

[Finite checks](check_short.py) · [Overview](README.md)
